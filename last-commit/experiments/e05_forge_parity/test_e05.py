"""End-to-end pytest suite for Experiment E-5 (Forge Parity & Migration Rehearsal)."""
from __future__ import annotations

import json
import socket
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from migration_rehearsal import (
    compute_repo_manifest,
    create_sample_source_repo,
    run_migration_rehearsal,
    sanitize_forge_metadata,
    verify_ref_parity,
)
from mock_forge import MockForgeConfig, MockForgeServer
from parity_matrix import (
    DEFAULT_CLIENT_VERSIONS,
    FROZEN_SURFACES,
    PARITY_VOCABULARY,
    CapabilitiesError,
    MatrixCell,
    ParityStatus,
    ProbeResult,
    classify_probes,
    fetch_capabilities,
    run_parity_matrix,
    summarize_cells,
    validate_status,
)


def _unused_local_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


# ---------------------------------------------------------------------------
# Parity Matrix & Mock Forge HTTP Tests
# ---------------------------------------------------------------------------


def test_capabilities_endpoint_schema_and_scope():
    with MockForgeServer() as server:
        caps, digest = fetch_capabilities(server.base_url, endpoint="/capabilities")
        caps_alias, digest_alias = fetch_capabilities(
            server.base_url, endpoint="/api/v1/capabilities"
        )
        assert caps == caps_alias
        assert digest == digest_alias
        assert len(digest) == 64
        assert caps["execution_scope"] == "local_mock_fixture"
        assert caps["live_production_forge_status"] == "not_run"
        assert set(caps["surfaces"].keys()) == set(FROZEN_SURFACES)


def test_frozen_parity_matrix_live_mock_forge_end_to_end():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url)

        expected_total = len(FROZEN_SURFACES) * len(DEFAULT_CLIENT_VERSIONS)
        assert expected_total == 24
        assert report.experiment_id == "E-5"
        assert report.execution_scope == "local_mock_fixture"
        assert report.live_production_forge_status == "not_run"
        assert len(report.cells) == expected_total
        assert report.summary.total_cells == expected_total
        assert sum(report.summary.counts.values()) == expected_total

        # Strict closed 5-value vocabulary check across every cell
        observed_values = {cell.status.value for cell in report.cells}
        assert observed_values.issubset(set(PARITY_VOCABULARY))
        # Default partial forge exercises all five statuses organically
        assert observed_values == set(PARITY_VOCABULARY)

        # Honest partial forge matches its own /capabilities declaration
        assert report.summary.capabilities_mismatches == ()
        assert all(cell.capabilities_consistent for cell in report.cells)
        # Because releases_api is unsupported (501) and one legacy pair is unknown, verdict fails closed
        assert report.summary.fail_closed_verdict == "FAIL_CLOSED"


def test_releases_api_http_501_fail_closed_and_zero_side_effects():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url, surfaces=("releases_api",))
        assert report.summary.total_cells == len(DEFAULT_CLIENT_VERSIONS)
        assert report.summary.counts["unsupported"] == len(DEFAULT_CLIENT_VERSIONS)
        assert report.summary.supported_fraction == 0.0
        assert report.summary.fail_closed_verdict == "FAIL_CLOSED"

        for client in DEFAULT_CLIENT_VERSIONS:
            cell = report.cell_for("releases_api", client)
            assert cell.status == ParityStatus.UNSUPPORTED
            assert cell.error_contract == "501_not_implemented"
            assert all(p.actual_status == 501 for p in cell.probes)
            create_probe = next(p for p in cell.probes if p.probe_id == "releases_create")
            assert "zero release/tag side effects" in create_probe.detail

        # Also verify direct HTTP 501 call leaves server repo with zero releases and zero tags
        import urllib.request

        create_req = urllib.request.Request(
            f"{server.base_url}/api/v1/repos",
            data=json.dumps({"owner": "audit", "name": "relcheck"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(create_req, timeout=5) as resp:
            assert resp.getcode() == 201

        rel_req = urllib.request.Request(
            f"{server.base_url}/api/v1/repos/audit/relcheck/releases",
            data=json.dumps({"tag_name": "v9.9.9"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with pytest.raises(urllib.error.HTTPError) as exc_info:
            urllib.request.urlopen(rel_req, timeout=5)
        assert exc_info.value.code == 501
        snap = server.snapshot_repo("audit", "relcheck")
        assert snap is not None
        assert snap["releases"] == []
        assert snap["tags"] == []


def test_capabilities_lie_detection_fails_closed_on_501():
    """If /capabilities claims releases_api=supported while returning 501, harness MUST fail closed."""
    cfg = MockForgeConfig(
        releases_implemented=False,
        advertise_releases_supported_falsely=True,
    )
    with MockForgeServer(config=cfg) as server:
        report = run_parity_matrix(server.base_url, surfaces=("releases_api",))
        for client in DEFAULT_CLIENT_VERSIONS:
            cell = report.cell_for("releases_api", client)
            assert cell.advertised_status == "supported"
            assert cell.status == ParityStatus.UNSUPPORTED
            assert cell.capabilities_consistent is False

        assert len(report.summary.capabilities_mismatches) == len(DEFAULT_CLIENT_VERSIONS)
        assert report.summary.fail_closed_verdict == "FAIL_CLOSED"


def test_unsupported_and_unknown_stay_in_denominator():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url)
        s = report.summary
        assert s.total_cells == 24
        # Exact counts for default partial forge:
        # supported=10, partial=7, unsupported=3, intentionally_different=3, unknown=1
        assert s.counts["supported"] == 10
        assert s.counts["partial"] == 7
        assert s.counts["unsupported"] == 3
        assert s.counts["intentionally_different"] == 3
        assert s.counts["unknown"] == 1
        assert pytest.approx(s.supported_fraction, rel=1e-9) == 10 / 24
        assert pytest.approx(s.unsupported_fraction, rel=1e-9) == 3 / 24
        assert pytest.approx(s.unknown_fraction, rel=1e-9) == 1 / 24
        lo, hi = s.supported_wilson_95ci
        assert 0.0 < lo < s.supported_fraction < hi < 1.0
        assert len(s.unsupported_journeys) == 3
        assert {j["surface"] for j in s.unsupported_journeys} == {"releases_api"}

        # Denominator integrity guard rejects dropped cells
        with pytest.raises(ValueError, match="Denominator integrity violation"):
            summarize_cells(report.cells[:-1], report.surfaces, report.client_versions)


def test_closed_vocabulary_validation_rejects_invalid_status():
    for valid in PARITY_VOCABULARY:
        assert validate_status(valid).value == valid

    for bad in ("mostly_supported", "100%_parity", "drop_in", "pass", ""):
        with pytest.raises(ValueError, match="Invalid parity status"):
            validate_status(bad)
        with pytest.raises(ValueError, match="Invalid parity status"):
            MatrixCell(
                surface="repo_crud",
                client_version="gh-cli/2.65.0",
                status=bad,  # type: ignore[arg-type]
                advertised_status="supported",
                capabilities_consistent=False,
                error_contract="invalid",
                probes=(),
                notes="",
                evidence_digest="0" * 64,
            )


def test_graphql_subset_partial_and_501_route_hint():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url, surfaces=("graphql_subset",))
        for client in DEFAULT_CLIENT_VERSIONS:
            cell = report.cell_for("graphql_subset", client)
            assert cell.status == ParityStatus.PARTIAL
            read_p = next(p for p in cell.probes if p.probe_id == "graphql_readonly_query")
            mut_p = next(p for p in cell.probes if p.probe_id == "graphql_mutation_contract")
            assert read_p.passed is True
            assert read_p.actual_status == 200
            assert mut_p.passed is False
            assert mut_p.actual_status == 501
            assert mut_p.route_hint and "/api/v1/" in mut_p.route_hint


def test_exact_head_gate_supported_vs_intentionally_different():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url, surfaces=("exact_head_gate",))
        sdk_cell = report.cell_for("exact_head_gate", "agent-sdk/1.0.0")
        cli_cell = report.cell_for("exact_head_gate", "gh-cli/2.65.0")

        assert sdk_cell.status == ParityStatus.SUPPORTED
        assert all(p.passed for p in sdk_cell.probes)

        assert cli_cell.status == ParityStatus.INTENTIONALLY_DIFFERENT
        assert cli_cell.error_contract.startswith("intentionally_different:409_")


def test_agent_scoped_tokens_least_privilege_and_unknown_legacy_client():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url, surfaces=("agent_scoped_tokens",))

        sdk_cell = report.cell_for("agent_scoped_tokens", "agent-sdk/1.0.0")
        assert sdk_cell.status == ParityStatus.SUPPORTED
        esc_probe = next(
            p for p in sdk_cell.probes if p.probe_id == "agent_token_blocks_out_of_scope_delete"
        )
        assert esc_probe.passed is True
        assert esc_probe.actual_status == 403

        cli_new = report.cell_for("agent_scoped_tokens", "gh-cli/2.65.0")
        assert cli_new.status == ParityStatus.INTENTIONALLY_DIFFERENT

        cli_old = report.cell_for("agent_scoped_tokens", "gh-cli/2.50.0")
        assert cli_old.status == ParityStatus.UNKNOWN
        assert cli_old.probes[0].actual_status == 503


def test_webhooks_hmac_signature_verified_and_mirror_push_501():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url, surfaces=("webhooks",))
        cell = report.cell_for("webhooks", "agent-sdk/1.0.0")
        assert cell.status == ParityStatus.PARTIAL
        deliv = next(p for p in cell.probes if p.probe_id == "webhook_signed_delivery")
        mirror = next(p for p in cell.probes if p.probe_id == "downstream_mirror_push")
        assert deliv.passed is True
        assert deliv.actual_status == 200
        assert mirror.passed is False
        assert mirror.actual_status == 501


def test_unreachable_or_indeterminate_probes_classify_unknown_and_fail_capabilities():
    dead_port = _unused_local_port()
    with pytest.raises(CapabilitiesError):
        fetch_capabilities(f"http://127.0.0.1:{dead_port}", timeout=0.5)

    # Transport error in probe classifier yields UNKNOWN (never silently SUPPORTED)
    status, contract, _ = classify_probes(
        [
            ProbeResult(
                probe_id="transport_probe",
                method="GET",
                path="/api/v1/repos",
                expected_statuses=(200,),
                actual_status=None,
                passed=False,
                error_contract="transport_error",
                route_hint=None,
                detail="connection refused",
                latency_ms=1.0,
            )
        ]
    )
    assert status == ParityStatus.UNKNOWN
    assert contract == "transport_error"


def test_markdown_and_json_report_rendering():
    with MockForgeServer() as server:
        report = run_parity_matrix(server.base_url)
        md = report.to_markdown()
        assert "[EXPERIMENT NOT RUN]" in md
        assert "not_run" in md
        assert "FAIL_CLOSED" in md
        assert "10/24" in md
        for surface in FROZEN_SURFACES:
            assert f"`{surface}`" in md
        for client in DEFAULT_CLIENT_VERSIONS:
            assert client in md

        parsed = json.loads(report.to_json())
        assert parsed["experiment_id"] == "E-5"
        assert parsed["live_production_forge_status"] == "not_run"
        assert parsed["summary"]["total_cells"] == 24
        assert len(parsed["cells"]) == 24


# ---------------------------------------------------------------------------
# Real-Git Migration & Clean-Room Restore Rehearsal Tests
# ---------------------------------------------------------------------------


def test_migration_rehearsal_full_end_to_end_zero_lost_commits(tmp_path: Path):
    source_bare, allowed_signers = create_sample_source_repo(tmp_path / "src", sign_commits=True)
    report = run_migration_rehearsal(
        source_bare, tmp_path / "rehearsal", allowed_signers=allowed_signers
    )

    assert report.experiment_id == "E-5"
    assert report.execution_scope == "local_git_rehearsal"
    assert report.live_production_forge_status == "not_run"
    assert report.mirror_fsck_ok is True
    assert report.bundle_verify_ok is True
    assert report.restored_fsck_ok is True
    assert report.bundle_bytes > 0
    assert len(report.bundle_sha256) == 64
    assert report.overall_ok is True

    # Multiple branches, tags (lightweight + annotated), and commits preserved
    assert set(report.source_manifest.branches.keys()) == {
        "refs/heads/main",
        "refs/heads/feature/exact-head",
        "refs/heads/release/v0.1-hotfix",
    }
    assert set(report.source_manifest.tags.keys()) == {
        "refs/tags/v0.1.0-rc1",
        "refs/tags/v0.1.0",
    }
    assert report.source_manifest.total_commits == 5
    assert report.source_manifest.signed_commit_count == 4

    # Source vs mirror and source vs clean-room restored match bit-for-bit on SHA-256
    for parity in (report.source_vs_mirror, report.source_vs_restored):
        assert parity.parity_ok is True
        assert parity.zero_lost_commits is True
        assert parity.lost_commits == ()
        assert parity.extra_commits == ()
        assert parity.head_symref_match is True
        assert parity.branches_sha256_match is True
        assert parity.tags_sha256_match is True
        assert parity.commits_sha256_match is True
        assert parity.signed_trees_sha256_match is True
        assert parity.manifest_sha256_match is True

    assert report.source_manifest.manifest_sha256 == report.restored_manifest.manifest_sha256
    # JSON serialization round-trips cleanly
    decoded = json.loads(report.to_json())
    assert decoded["overall_ok"] is True
    assert decoded["source_vs_restored"]["lost_commits"] == []


def test_migration_rehearsal_verifies_cryptographic_commit_and_tag_signatures(tmp_path: Path):
    source_bare, allowed_signers = create_sample_source_repo(tmp_path / "src", sign_commits=True)
    assert allowed_signers is not None and allowed_signers.is_file()

    report = run_migration_rehearsal(
        source_bare, tmp_path / "rehearsal", allowed_signers=allowed_signers
    )
    assert report.overall_ok is True
    assert report.source_vs_restored.signed_commits_verified == 4
    assert report.source_vs_restored.signed_tags_verified == 1

    # Every signed commit in the clean-room restored repo passes real ssh-signature verification
    for oid, rec in report.restored_manifest.signed_commit_trees.items():
        assert len(oid) >= 40
        assert len(rec["signature_sha256"]) == 64
        assert len(rec["tree_entries_sha256"]) == 64
        assert rec["signature_verified"] is True

    assert report.restored_manifest.signed_tags["refs/tags/v0.1.0"]["signature_verified"] is True


def test_migration_rehearsal_detects_lost_commit_and_moved_branch(tmp_path: Path):
    source_bare, allowed_signers = create_sample_source_repo(tmp_path / "src", sign_commits=True)
    rehearsal_dir = tmp_path / "rehearsal"
    report = run_migration_rehearsal(source_bare, rehearsal_dir, allowed_signers=allowed_signers)
    assert report.overall_ok is True

    # Tamper with clean-room restored bare repo: roll back hotfix branch by 1 commit, losing its tip
    restored_bare = rehearsal_dir / "cleanroom" / "restored_origin.git"
    lost_tip = subprocess.check_output(
        ["git", "-C", str(restored_bare), "rev-parse", "refs/heads/release/v0.1-hotfix"]
    ).decode("utf-8").strip()
    parent_oid = subprocess.check_output(
        ["git", "-C", str(restored_bare), "rev-parse", "refs/heads/release/v0.1-hotfix~1"]
    ).decode("utf-8").strip()
    subprocess.run(
        [
            "git",
            "-C",
            str(restored_bare),
            "update-ref",
            "refs/heads/release/v0.1-hotfix",
            parent_oid,
        ],
        check=True,
    )

    tampered_manifest = compute_repo_manifest(restored_bare, allowed_signers=allowed_signers)
    parity = verify_ref_parity(report.source_manifest, tampered_manifest)

    assert parity.parity_ok is False
    assert parity.zero_lost_commits is False
    assert lost_tip in parity.lost_commits
    assert "refs/heads/release/v0.1-hotfix" in parity.mismatched_branches
    assert parity.branches_sha256_match is False
    assert parity.signed_trees_sha256_match is False
    assert parity.manifest_sha256_match is False


def test_migration_rehearsal_detects_missing_tag_and_scrubs_live_secrets(tmp_path: Path):
    source_bare, allowed_signers = create_sample_source_repo(tmp_path / "src", sign_commits=True)
    rehearsal_dir = tmp_path / "rehearsal"
    report = run_migration_rehearsal(source_bare, rehearsal_dir, allowed_signers=allowed_signers)

    # Delete signed release tag from restored repo and verify parity fails closed
    restored_bare = rehearsal_dir / "cleanroom" / "restored_origin.git"
    subprocess.run(
        ["git", "-C", str(restored_bare), "update-ref", "-d", "refs/tags/v0.1.0"],
        check=True,
    )
    tampered_manifest = compute_repo_manifest(restored_bare, allowed_signers=allowed_signers)
    parity = verify_ref_parity(report.source_manifest, tampered_manifest)
    assert parity.parity_ok is False
    assert "refs/tags/v0.1.0" in parity.missing_tags
    assert parity.tags_sha256_match is False

    # Metadata transfer helper strips live secrets and marks remint_required
    exported = {
        "repository": "org/service",
        "branch_protection": {"main": {"required_reviews": 1}},
        "webhooks": [
            {
                "url": "https://example.invalid/hook",
                "webhook_secret": "live-hmac-secret-do-not-copy",
                "events": ["push"],
            }
        ],
        "apps": [
            {
                "app_id": "ci-bot",
                "api_token": "live-bearer-token-do-not-copy",
                "private_key": "live-key-do-not-copy",
            }
        ],
    }
    sanitized, stripped = sanitize_forge_metadata(exported)
    assert sanitized["repository"] == "org/service"
    assert sanitized["webhooks"][0]["webhook_secret"] is None
    assert sanitized["webhooks"][0]["remint_required"] is True
    assert sanitized["apps"][0]["api_token"] is None
    assert sanitized["apps"][0]["private_key"] is None
    assert sanitized["apps"][0]["remint_required"] is True
    assert set(stripped) == {
        "apps[0].api_token",
        "apps[0].private_key",
        "webhooks[0].webhook_secret",
    }
