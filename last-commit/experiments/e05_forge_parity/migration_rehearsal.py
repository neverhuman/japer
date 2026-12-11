#!/usr/bin/env python3
"""E-5 Real-Git Migration & Clean-Room Restore Rehearsal Harness.

Executes a real, self-contained local Git migration and restore drill:
  1. Bare-Git mirror backup (``git clone --mirror`` + ``git fsck --full --strict``).
  2. Portable bundle export (``git bundle create --all`` + SHA-256 + ``bundle verify``).
  3. Clean-room restore into a fresh isolated bare repository strictly from the
     bundle artifact (``git init --bare`` + ``git fetch <bundle>`` + ``git fsck``).
  4. SHA-256 ref-parity and cryptographic signature check across branch tips,
     lightweight/annotated tags, all reachable commit objects, and signed commit
     trees, verifying zero lost commits.
  5. Forge metadata secret-scrubbing helper ensuring live secrets are never
     copied across migration boundaries (Chapter 12, Section 12.12.2).

Scope boundary: local real-Git rehearsal; live production forge migration
remains ``not_run`` (``[EXPERIMENT NOT RUN]``).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


_SECRET_KEY_MARKERS = (
    "secret",
    "token",
    "password",
    "private_key",
    "signing_key",
    "api_key",
    "credential",
)


def _clean_git_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_TERMINAL_PROMPT": "0",
        "LC_ALL": "C",
    }
    if extra:
        env.update(extra)
    return env


def _run_git(
    args: list[str],
    *,
    cwd: Path | None = None,
    env_extra: dict[str, str] | None = None,
    check: bool = True,
) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", *args],
        cwd=str(cwd) if cwd is not None else None,
        env=_clean_git_env(env_extra),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_json(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return _sha256_bytes(raw)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


@dataclass(frozen=True)
class RepoManifest:
    """Deterministic cryptographic manifest of a Git repository's refs and trees."""

    repo_label: str
    head_symref: str
    branches: dict[str, dict[str, str]]
    tags: dict[str, dict[str, str]]
    commits: dict[str, dict[str, Any]]
    signed_commit_trees: dict[str, dict[str, Any]]
    signed_tags: dict[str, dict[str, Any]]
    branches_sha256: str
    tags_sha256: str
    commits_sha256: str
    signed_trees_sha256: str
    manifest_sha256: str
    total_commits: int
    signed_commit_count: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "repo_label": self.repo_label,
            "head_symref": self.head_symref,
            "branches": self.branches,
            "tags": self.tags,
            "commits": self.commits,
            "signed_commit_trees": self.signed_commit_trees,
            "signed_tags": self.signed_tags,
            "branches_sha256": self.branches_sha256,
            "tags_sha256": self.tags_sha256,
            "commits_sha256": self.commits_sha256,
            "signed_trees_sha256": self.signed_trees_sha256,
            "manifest_sha256": self.manifest_sha256,
            "total_commits": self.total_commits,
            "signed_commit_count": self.signed_commit_count,
        }


@dataclass(frozen=True)
class RefParityResult:
    """Comparison outcome between source and target (mirror or clean-room restored) repos."""

    parity_ok: bool
    zero_lost_commits: bool
    head_symref_match: bool
    branches_sha256_match: bool
    tags_sha256_match: bool
    commits_sha256_match: bool
    signed_trees_sha256_match: bool
    manifest_sha256_match: bool
    source_commit_count: int
    target_commit_count: int
    signed_commits_verified: int
    signed_tags_verified: int
    lost_commits: tuple[str, ...]
    extra_commits: tuple[str, ...]
    missing_branches: tuple[str, ...]
    mismatched_branches: tuple[str, ...]
    missing_tags: tuple[str, ...]
    mismatched_tags: tuple[str, ...]
    mismatched_signed_trees: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "parity_ok": self.parity_ok,
            "zero_lost_commits": self.zero_lost_commits,
            "head_symref_match": self.head_symref_match,
            "branches_sha256_match": self.branches_sha256_match,
            "tags_sha256_match": self.tags_sha256_match,
            "commits_sha256_match": self.commits_sha256_match,
            "signed_trees_sha256_match": self.signed_trees_sha256_match,
            "manifest_sha256_match": self.manifest_sha256_match,
            "source_commit_count": self.source_commit_count,
            "target_commit_count": self.target_commit_count,
            "signed_commits_verified": self.signed_commits_verified,
            "signed_tags_verified": self.signed_tags_verified,
            "lost_commits": list(self.lost_commits),
            "extra_commits": list(self.extra_commits),
            "missing_branches": list(self.missing_branches),
            "mismatched_branches": list(self.mismatched_branches),
            "missing_tags": list(self.missing_tags),
            "mismatched_tags": list(self.mismatched_tags),
            "mismatched_signed_trees": list(self.mismatched_signed_trees),
        }


@dataclass(frozen=True)
class MigrationRehearsalReport:
    """End-to-end E-5 migration/restore rehearsal report."""

    experiment_id: str
    execution_scope: str
    live_production_forge_status: str
    mirror_fsck_ok: bool
    bundle_verify_ok: bool
    restored_fsck_ok: bool
    bundle_sha256: str
    bundle_bytes: int
    source_manifest: RepoManifest
    mirror_manifest: RepoManifest
    restored_manifest: RepoManifest
    source_vs_mirror: RefParityResult
    source_vs_restored: RefParityResult
    overall_ok: bool
    generated_at_utc: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "experiment_id": self.experiment_id,
            "execution_scope": self.execution_scope,
            "live_production_forge_status": self.live_production_forge_status,
            "mirror_fsck_ok": self.mirror_fsck_ok,
            "bundle_verify_ok": self.bundle_verify_ok,
            "restored_fsck_ok": self.restored_fsck_ok,
            "bundle_sha256": self.bundle_sha256,
            "bundle_bytes": self.bundle_bytes,
            "source_manifest": self.source_manifest.to_dict(),
            "mirror_manifest": self.mirror_manifest.to_dict(),
            "restored_manifest": self.restored_manifest.to_dict(),
            "source_vs_mirror": self.source_vs_mirror.to_dict(),
            "source_vs_restored": self.source_vs_restored.to_dict(),
            "overall_ok": self.overall_ok,
            "generated_at_utc": self.generated_at_utc,
        }

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent, sort_keys=True)


def _extract_commit_header_fields(raw_commit: bytes) -> tuple[str, list[str], bytes | None]:
    """Parse tree OID, parent OIDs, and optional gpgsig payload from raw Git commit bytes."""
    header_bytes, _, _ = raw_commit.partition(b"\n\n")
    lines = header_bytes.splitlines()
    tree_oid = ""
    parents: list[str] = []
    sig_lines: list[bytes] = []
    in_sig = False

    for line in lines:
        if in_sig:
            if line.startswith(b" "):
                sig_lines.append(line[1:])
                continue
            in_sig = False
        if line.startswith(b"tree "):
            tree_oid = line[5:].decode("ascii").strip()
        elif line.startswith(b"parent "):
            parents.append(line[7:].decode("ascii").strip())
        elif line.startswith(b"gpgsig "):
            in_sig = True
            sig_lines.append(line[7:])

    sig_payload = b"\n".join(sig_lines) if sig_lines else None
    return tree_oid, parents, sig_payload


def compute_repo_manifest(
    repo_path: Path,
    *,
    allowed_signers: Path | None = None,
    repo_label: str | None = None,
) -> RepoManifest:
    """Compute a complete SHA-256 ref, commit, tag, and signed-tree manifest."""
    repo_path = Path(repo_path)
    label = repo_label or repo_path.name

    head_proc = _run_git(["-C", str(repo_path), "symbolic-ref", "HEAD"], check=False)
    head_symref = (
        head_proc.stdout.decode("utf-8").strip()
        if head_proc.returncode == 0
        else "DETACHED"
    )

    # 1. Branch tips (refname -> commit_oid, tree_oid)
    branches: dict[str, dict[str, str]] = {}
    br_proc = _run_git(
        [
            "-C",
            str(repo_path),
            "for-each-ref",
            "--sort=refname",
            "--format=%(refname)\t%(objectname)\t%(tree)",
            "refs/heads",
        ]
    )
    for line in br_proc.stdout.decode("utf-8").splitlines():
        if not line.strip():
            continue
        refname, oid, tree_oid = line.split("\t")
        branches[refname] = {"commit_oid": oid, "tree_oid": tree_oid}

    # 2. Tags (lightweight and annotated)
    tags: dict[str, dict[str, str]] = {}
    signed_tags: dict[str, dict[str, Any]] = {}
    tag_proc = _run_git(
        [
            "-C",
            str(repo_path),
            "for-each-ref",
            "--sort=refname",
            "--format=%(refname)\t%(objectname)\t%(objecttype)\t%(*objectname)",
            "refs/tags",
        ]
    )
    for line in tag_proc.stdout.decode("utf-8").splitlines():
        if not line.strip():
            continue
        refname, oid, obj_type, peeled = line.split("\t")
        if not peeled:
            peel_proc = _run_git(
                ["-C", str(repo_path), "rev-parse", f"{refname}^{{commit}}"], check=False
            )
            peeled_commit = (
                peel_proc.stdout.decode("utf-8").strip()
                if peel_proc.returncode == 0
                else oid
            )
        else:
            peeled_commit = peeled
        tags[refname] = {
            "object_oid": oid,
            "object_type": obj_type,
            "peeled_commit_oid": peeled_commit,
        }
        if obj_type == "tag":
            raw_tag = _run_git(["-C", str(repo_path), "cat-file", "tag", oid]).stdout
            if (
                b"-----BEGIN SSH SIGNATURE-----" in raw_tag
                or b"-----BEGIN PGP SIGNATURE-----" in raw_tag
            ):
                verified: bool | None = None
                if allowed_signers is not None:
                    vproc = _run_git(
                        [
                            "-C",
                            str(repo_path),
                            "-c",
                            "gpg.format=ssh",
                            "-c",
                            f"gpg.ssh.allowedSignersFile={allowed_signers}",
                            "verify-tag",
                            refname,
                        ],
                        check=False,
                    )
                    verified = vproc.returncode == 0
                signed_tags[refname] = {
                    "object_oid": oid,
                    "peeled_commit_oid": peeled_commit,
                    "tag_payload_sha256": _sha256_bytes(raw_tag),
                    "signature_verified": verified,
                }

    # 3. All reachable commits + signed commit trees
    rev_proc = _run_git(["-C", str(repo_path), "rev-list", "--all"])
    commit_oids = sorted(
        line.strip() for line in rev_proc.stdout.decode("utf-8").splitlines() if line.strip()
    )
    commits: dict[str, dict[str, Any]] = {}
    signed_commit_trees: dict[str, dict[str, Any]] = {}

    for oid in commit_oids:
        raw_commit = _run_git(["-C", str(repo_path), "cat-file", "commit", oid]).stdout
        tree_oid, parents, sig_payload = _extract_commit_header_fields(raw_commit)
        commits[oid] = {
            "tree_oid": tree_oid,
            "parents": parents,
            "raw_commit_sha256": _sha256_bytes(raw_commit),
        }
        if sig_payload is not None:
            tree_listing = _run_git(
                ["-C", str(repo_path), "ls-tree", "-r", "--full-tree", tree_oid]
            ).stdout
            verified_commit: bool | None = None
            if allowed_signers is not None:
                vc_proc = _run_git(
                    [
                        "-C",
                        str(repo_path),
                        "-c",
                        "gpg.format=ssh",
                        "-c",
                        f"gpg.ssh.allowedSignersFile={allowed_signers}",
                        "verify-commit",
                        oid,
                    ],
                    check=False,
                )
                verified_commit = vc_proc.returncode == 0
            signed_commit_trees[oid] = {
                "tree_oid": tree_oid,
                "signature_sha256": _sha256_bytes(sig_payload),
                "tree_entries_sha256": _sha256_bytes(tree_listing),
                "signature_verified": verified_commit,
            }

    branches_sha256 = _sha256_json(branches)
    tags_sha256 = _sha256_json(tags)
    commits_sha256 = _sha256_json(commits)
    # Exclude verification boolean from structural signed-tree digest if None, or include consistently
    signed_trees_sha256 = _sha256_json(
        {
            "signed_commit_trees": {
                k: {
                    "tree_oid": v["tree_oid"],
                    "signature_sha256": v["signature_sha256"],
                    "tree_entries_sha256": v["tree_entries_sha256"],
                }
                for k, v in signed_commit_trees.items()
            },
            "signed_tags": {
                k: {
                    "object_oid": v["object_oid"],
                    "peeled_commit_oid": v["peeled_commit_oid"],
                    "tag_payload_sha256": v["tag_payload_sha256"],
                }
                for k, v in signed_tags.items()
            },
        }
    )
    manifest_sha256 = _sha256_json(
        {
            "head_symref": head_symref,
            "branches_sha256": branches_sha256,
            "tags_sha256": tags_sha256,
            "commits_sha256": commits_sha256,
            "signed_trees_sha256": signed_trees_sha256,
        }
    )

    return RepoManifest(
        repo_label=label,
        head_symref=head_symref,
        branches=branches,
        tags=tags,
        commits=commits,
        signed_commit_trees=signed_commit_trees,
        signed_tags=signed_tags,
        branches_sha256=branches_sha256,
        tags_sha256=tags_sha256,
        commits_sha256=commits_sha256,
        signed_trees_sha256=signed_trees_sha256,
        manifest_sha256=manifest_sha256,
        total_commits=len(commits),
        signed_commit_count=len(signed_commit_trees),
    )


def verify_ref_parity(source: RepoManifest, target: RepoManifest) -> RefParityResult:
    """Compare source and target manifests across branches, tags, commits, and signed trees."""
    source_commits = set(source.commits.keys())
    target_commits = set(target.commits.keys())
    lost_commits = tuple(sorted(source_commits - target_commits))
    extra_commits = tuple(sorted(target_commits - source_commits))

    missing_branches = tuple(sorted(set(source.branches) - set(target.branches)))
    mismatched_branches = tuple(
        sorted(
            ref
            for ref in set(source.branches) & set(target.branches)
            if source.branches[ref] != target.branches[ref]
        )
    )

    missing_tags = tuple(sorted(set(source.tags) - set(target.tags)))
    mismatched_tags = tuple(
        sorted(
            ref
            for ref in set(source.tags) & set(target.tags)
            if source.tags[ref] != target.tags[ref]
        )
    )

    all_signed = set(source.signed_commit_trees) | set(target.signed_commit_trees)
    mismatched_signed_trees = tuple(
        sorted(
            oid
            for oid in all_signed
            if source.signed_commit_trees.get(oid) != target.signed_commit_trees.get(oid)
        )
    )

    head_match = source.head_symref == target.head_symref
    branches_match = source.branches_sha256 == target.branches_sha256
    tags_match = source.tags_sha256 == target.tags_sha256
    commits_match = source.commits_sha256 == target.commits_sha256
    signed_match = source.signed_trees_sha256 == target.signed_trees_sha256
    manifest_match = source.manifest_sha256 == target.manifest_sha256

    signed_commits_verified = sum(
        1 for rec in target.signed_commit_trees.values() if rec.get("signature_verified") is True
    )
    signed_tags_verified = sum(
        1 for rec in target.signed_tags.values() if rec.get("signature_verified") is True
    )
    all_target_sigs_ok = all(
        rec.get("signature_verified") is not False
        for rec in target.signed_commit_trees.values()
    ) and all(
        rec.get("signature_verified") is not False
        for rec in target.signed_tags.values()
    )

    zero_lost = len(lost_commits) == 0
    parity_ok = (
        zero_lost
        and len(extra_commits) == 0
        and head_match
        and branches_match
        and tags_match
        and commits_match
        and signed_match
        and manifest_match
        and len(missing_branches) == 0
        and len(mismatched_branches) == 0
        and len(missing_tags) == 0
        and len(mismatched_tags) == 0
        and len(mismatched_signed_trees) == 0
        and all_target_sigs_ok
    )

    return RefParityResult(
        parity_ok=parity_ok,
        zero_lost_commits=zero_lost,
        head_symref_match=head_match,
        branches_sha256_match=branches_match,
        tags_sha256_match=tags_match,
        commits_sha256_match=commits_match,
        signed_trees_sha256_match=signed_match,
        manifest_sha256_match=manifest_match,
        source_commit_count=source.total_commits,
        target_commit_count=target.total_commits,
        signed_commits_verified=signed_commits_verified,
        signed_tags_verified=signed_tags_verified,
        lost_commits=lost_commits,
        extra_commits=extra_commits,
        missing_branches=missing_branches,
        mismatched_branches=mismatched_branches,
        missing_tags=missing_tags,
        mismatched_tags=mismatched_tags,
        mismatched_signed_trees=mismatched_signed_trees,
    )


def create_sample_source_repo(
    workspace: Path,
    *,
    sign_commits: bool = True,
) -> tuple[Path, Path | None]:
    """Build a realistic multi-branch bare Git repository with tags and SSH-signed commits.

    Returns ``(source_bare_repo_path, allowed_signers_path_or_none)``.
    """
    workspace = Path(workspace)
    workspace.mkdir(parents=True, exist_ok=True)
    source_bare = workspace / "source_origin.git"
    work_tree = workspace / "author_worktree"
    _run_git(["init", "--bare", "-b", "main", str(source_bare)])
    _run_git(["init", "-b", "main", str(work_tree)])

    signer_email = "e05-signer@example.invalid"
    allowed_signers: Path | None = None
    sign_cfg: list[str] = [
        "-c",
        "user.name=E5 Rehearsal Author",
        "-c",
        f"user.email={signer_email}",
    ]
    commit_sign_flag: list[str] = []
    tag_sign_flag: list[str] = []

    if sign_commits:
        key_dir = workspace / "ephemeral_keys"
        key_dir.mkdir(parents=True, exist_ok=True)
        key_path = key_dir / "id_ed25519"
        subprocess.run(
            [
                "ssh-keygen",
                "-q",
                "-t",
                "ed25519",
                "-N",
                "",
                "-C",
                signer_email,
                "-f",
                str(key_path),
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        pub_text = key_path.with_suffix(".pub").read_text(encoding="utf-8").strip()
        pub_parts = pub_text.split()
        allowed_signers = key_dir / "allowed_signers"
        allowed_signers.write_text(
            f"{signer_email} {pub_parts[0]} {pub_parts[1]}\n",
            encoding="utf-8",
        )
        sign_cfg.extend(
            [
                "-c",
                "gpg.format=ssh",
                "-c",
                f"user.signingkey={key_path}",
            ]
        )
        commit_sign_flag = ["-S"]
        tag_sign_flag = ["-s"]

    def _commit(msg: str, ts: str, signed: bool = True) -> None:
        env_ts = {"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts}
        _run_git(["-C", str(work_tree), "add", "-A"], env_extra=env_ts)
        flags = commit_sign_flag if (signed and sign_commits) else []
        _run_git(
            ["-C", str(work_tree), *sign_cfg, "commit", *flags, "-m", msg],
            env_extra=env_ts,
        )

    # Commit 1 on main (signed)
    (work_tree / "README.md").write_text("# Sample Forge Service\n", encoding="utf-8")
    (work_tree / "src").mkdir()
    (work_tree / "src" / "service.py").write_text("def version() -> str:\n    return '0.1.0'\n", encoding="utf-8")
    _commit("feat: initialize service core", "2026-12-11T10:00:00Z", signed=True)

    # Lightweight tag on initial commit
    _run_git(["-C", str(work_tree), "tag", "v0.1.0-rc1"])

    # Feature branch with signed commit
    _run_git(["-C", str(work_tree), "checkout", "-b", "feature/exact-head"])
    (work_tree / "src" / "gate.py").write_text(
        "def verify_head(expected: str, actual: str) -> bool:\n    return expected == actual\n",
        encoding="utf-8",
    )
    _commit("feat: add exact-head verification helper", "2026-12-11T10:05:00Z", signed=True)

    # Second commit on main (unsigned to test mixed signed/unsigned commit trees)
    _run_git(["-C", str(work_tree), "checkout", "main"])
    (work_tree / "docs").mkdir()
    (work_tree / "docs" / "contract.md").write_text("Exact-head gate contract.\n", encoding="utf-8")
    _commit("docs: record exact-head contract", "2026-12-11T10:10:00Z", signed=False)

    # Signed merge commit bringing feature/exact-head into main
    env_merge = {
        "GIT_AUTHOR_DATE": "2026-12-11T10:15:00Z",
        "GIT_COMMITTER_DATE": "2026-12-11T10:15:00Z",
    }
    _run_git(
        [
            "-C",
            str(work_tree),
            *sign_cfg,
            "merge",
            "--no-ff",
            *commit_sign_flag,
            "feature/exact-head",
            "-m",
            "merge: integrate feature/exact-head",
        ],
        env_extra=env_merge,
    )

    # Annotated (signed) release tag on merged main tip
    _run_git(
        [
            "-C",
            str(work_tree),
            *sign_cfg,
            "tag",
            *(tag_sign_flag or ["-a"]),
            "v0.1.0",
            "-m",
            "Release v0.1.0",
        ],
        env_extra=env_merge,
    )

    # Unmerged side branch (must also survive mirror -> bundle -> clean-room restore!)
    _run_git(["-C", str(work_tree), "checkout", "-b", "release/v0.1-hotfix"])
    (work_tree / "src" / "service.py").write_text("def version() -> str:\n    return '0.1.1'\n", encoding="utf-8")
    _commit("fix: bump patch version on hotfix branch", "2026-12-11T10:20:00Z", signed=True)

    # Push all branches and tags into the bare origin repository
    _run_git(["-C", str(work_tree), "remote", "add", "origin", str(source_bare)])
    _run_git(["-C", str(work_tree), "push", "--all", "origin"])
    _run_git(["-C", str(work_tree), "push", "--tags", "origin"])

    return source_bare, allowed_signers


def run_migration_rehearsal(
    source_repo: Path,
    rehearsal_dir: Path,
    *,
    allowed_signers: Path | None = None,
) -> MigrationRehearsalReport:
    """Execute bare mirror backup, bundle export, clean-room restore, and SHA-256 ref-parity check."""
    source_repo = Path(source_repo)
    rehearsal_dir = Path(rehearsal_dir)
    rehearsal_dir.mkdir(parents=True, exist_ok=True)

    mirror_bare = rehearsal_dir / "mirror_backup.git"
    bundle_path = rehearsal_dir / "export.bundle"
    cleanroom_dir = rehearsal_dir / "cleanroom"
    cleanroom_dir.mkdir(parents=True, exist_ok=True)
    restored_bare = cleanroom_dir / "restored_origin.git"

    # Manifest of source before backup
    source_manifest = compute_repo_manifest(
        source_repo, allowed_signers=allowed_signers, repo_label="source_origin.git"
    )

    # 1. Bare-Git mirror backup
    _run_git(["clone", "--mirror", str(source_repo), str(mirror_bare)])
    mirror_fsck_ok = (
        _run_git(["-C", str(mirror_bare), "fsck", "--full", "--strict"], check=False).returncode == 0
    )

    # 2. Portable bundle export (--all captures all heads, tags, and reachable objects)
    _run_git(["-C", str(mirror_bare), "bundle", "create", str(bundle_path), "--all"])
    bundle_verify_ok = (
        _run_git(
            ["-C", str(mirror_bare), "bundle", "verify", str(bundle_path)], check=False
        ).returncode
        == 0
    )
    bundle_sha256 = _sha256_file(bundle_path)
    bundle_bytes = bundle_path.stat().st_size

    # 3. Clean-room restore strictly from the portable bundle artifact
    _run_git(["init", "--bare", str(restored_bare)])
    _run_git(
        [
            "-C",
            str(restored_bare),
            "fetch",
            str(bundle_path),
            "+refs/heads/*:refs/heads/*",
            "+refs/tags/*:refs/tags/*",
        ]
    )
    if source_manifest.head_symref.startswith("refs/heads/"):
        _run_git(
            ["-C", str(restored_bare), "symbolic-ref", "HEAD", source_manifest.head_symref]
        )
    restored_fsck_ok = (
        _run_git(["-C", str(restored_bare), "fsck", "--full", "--strict"], check=False).returncode
        == 0
    )

    # 4. SHA-256 ref-parity & signed-tree verification
    mirror_manifest = compute_repo_manifest(
        mirror_bare, allowed_signers=allowed_signers, repo_label="mirror_backup.git"
    )
    restored_manifest = compute_repo_manifest(
        restored_bare, allowed_signers=allowed_signers, repo_label="restored_origin.git"
    )

    vs_mirror = verify_ref_parity(source_manifest, mirror_manifest)
    vs_restored = verify_ref_parity(source_manifest, restored_manifest)
    overall_ok = (
        mirror_fsck_ok
        and bundle_verify_ok
        and restored_fsck_ok
        and vs_mirror.parity_ok
        and vs_restored.parity_ok
    )

    return MigrationRehearsalReport(
        experiment_id="E-5",
        execution_scope="local_git_rehearsal",
        live_production_forge_status="not_run",
        mirror_fsck_ok=mirror_fsck_ok,
        bundle_verify_ok=bundle_verify_ok,
        restored_fsck_ok=restored_fsck_ok,
        bundle_sha256=bundle_sha256,
        bundle_bytes=bundle_bytes,
        source_manifest=source_manifest,
        mirror_manifest=mirror_manifest,
        restored_manifest=restored_manifest,
        source_vs_mirror=vs_mirror,
        source_vs_restored=vs_restored,
        overall_ok=overall_ok,
        generated_at_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )


def sanitize_forge_metadata(
    metadata: dict[str, Any],
) -> tuple[dict[str, Any], tuple[str, ...]]:
    """Strip live secrets from exported forge metadata prior to migration transfer.

    Follows Section 12.12.2: transfer repository, webhook, and app structure
    while stripping live credentials so fresh scoped tokens are minted on arrival.
    """
    stripped: list[str] = []

    def _scrub(node: Any, prefix: str) -> Any:
        if isinstance(node, dict):
            out: dict[str, Any] = {}
            had_secret = False
            for k, v in node.items():
                path = f"{prefix}.{k}" if prefix else k
                k_low = k.lower()
                if any(marker in k_low for marker in _SECRET_KEY_MARKERS) and v is not None:
                    stripped.append(path)
                    out[k] = None
                    had_secret = True
                else:
                    out[k] = _scrub(v, path)
            if had_secret:
                out["remint_required"] = True
            return out
        if isinstance(node, list):
            return [_scrub(item, f"{prefix}[{i}]") for i, item in enumerate(node)]
        return node

    sanitized = _scrub(metadata, "")
    return sanitized, tuple(sorted(stripped))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run E-5 local Git migration & restore rehearsal.")
    parser.add_argument(
        "--rehearse",
        action="store_true",
        help="Create a temporary signed multi-branch repo and run full mirror/bundle/restore drill.",
    )
    parser.add_argument("--source-repo", type=Path, help="Existing bare/local Git repo to rehearse.")
    args = parser.parse_args(argv)

    with tempfile.TemporaryDirectory(prefix="e05-migration-") as tmp:
        tmp_path = Path(tmp)
        if args.rehearse:
            source_bare, signers = create_sample_source_repo(tmp_path / "src", sign_commits=True)
            report = run_migration_rehearsal(
                source_bare, tmp_path / "rehearsal", allowed_signers=signers
            )
        elif args.source_repo:
            report = run_migration_rehearsal(args.source_repo, tmp_path / "rehearsal")
        else:
            parser.error("Specify --rehearse or --source-repo")
            return 2
        print(report.to_json())
        return 0 if report.overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
