#!/usr/bin/env python3
"""Fail-closed, zero-leak scanner for tab-delimited private-term patterns.

Reads rules from $LC_PRIVATE_TERMS or ~/.config/last-commit/private-terms.txt
(one ``regex<TAB>label`` entry per non-comment line), wraps each expression with
alphanumeric boundaries ``(?<![A-Za-z0-9])...(?![A-Za-z0-9])`` so underscore-
delimited ``snake_case`` identifiers are matched (unlike ``\\b``), runs a startup
positive-control canary so a broken rule loader cannot report a false green, and
prints only ``path:line [rule #N: label]`` — never matched text or context.

With ``--staged``, reads Git index blobs via ``git show :<path>`` (resolved from
the Git top-level directory and displayed relative to the current working
directory), so worktree edits, removed worktree files, and symlinks cannot skew
or crash a staged check.

Exit codes:
  0  clean (zero hits, including an empty --staged set)
  1  one or more pattern hits found
  2  configuration, Git, or I/O error (missing/empty/malformed rules or canary failure)
"""

from __future__ import annotations

import argparse
import codecs
import os
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_RULES = Path.home() / ".config" / "last-commit" / "private-terms.txt"
HOME_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9.-])(?:/home/|/Users/|C:\\Users\\)[A-Za-z0-9_.-]+",
    re.I,
)
Rule = tuple[int, re.Pattern[str], str]


def compile_rule(raw_line: str, line_no: int) -> Rule:
    rx, sep, label = raw_line.partition("\t")
    if sep != "\t":
        raise ValueError(f"rules line {line_no}: missing tab delimiter")
    rx = rx.strip()
    if not rx:
        raise ValueError(f"rules line {line_no}: empty regex before tab")
    tag = label.strip() or "restricted"
    pat = re.compile(r"(?<![A-Za-z0-9])(?:" + rx + r")(?![A-Za-z0-9])", re.I)
    return (line_no, pat, tag)


def scan_text(text: str, rules: list[Rule], check_home_paths: bool = False) -> list[tuple[int, str]]:
    """Return ``(line_no, category_tag)`` hits with zero matched literals."""
    hits: list[tuple[int, str]] = []
    for lno, line in enumerate(text.splitlines(), 1):
        for rno, pat, label in rules:
            if pat.search(line):
                hits.append((lno, f"rule #{rno}: {label}"))
        if check_home_paths and HOME_PATH_RE.search(line):
            hits.append((lno, "local-home-path"))
    return hits


def run_canary() -> None:
    """Abort if the compiler, scanner, tab requirement, or home-path regex breaks."""
    rule = compile_rule("zzcanarytoken\tcanary label", 0)
    if rule[2] != "canary label":
        raise RuntimeError("canary failed: label parser broken")
    try:
        compile_rule("zzcanarytoken  missing tab", 0)
    except ValueError:
        pass
    else:
        raise RuntimeError("canary failed: missing tab delimiter accepted")
    if scan_text("prefix_zzcanarytoken_suffix", [rule]) != [(1, "rule #0: canary label")]:
        raise RuntimeError("canary failed: underscore-delimited token missed")
    if scan_text("otherzzcanarytokenword", [rule]):
        raise RuntimeError("canary failed: alphanumeric boundary too wide")
    if not scan_text("c:\\users\\zzcanary\\doc", [], check_home_paths=True):
        raise RuntimeError("canary failed: absolute home path missed")
    if scan_text("https://example.com/home/bio", [], check_home_paths=True):
        raise RuntimeError("canary failed: public URL /home/ false positive")


def load_rules(path: Path) -> list[Rule]:
    if not path.is_file():
        raise FileNotFoundError(f"private-terms file not found: {path}")
    rules: list[Rule] = []
    for idx, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        rules.append(compile_rule(line, idx))
    if not rules:
        raise ValueError(f"private-terms file contains zero active rules: {path}")
    return rules


def decode_bytes(raw: bytes) -> str | None:
    """Decode UTF-32/UTF-16 (with BOM) or UTF-8 bytes; return None for binary blobs."""
    for bom, enc in (
        (codecs.BOM_UTF32_LE, "utf-32"),
        (codecs.BOM_UTF32_BE, "utf-32"),
        (codecs.BOM_UTF16_LE, "utf-16"),
        (codecs.BOM_UTF16_BE, "utf-16"),
    ):
        if raw.startswith(bom):
            return raw.decode(enc, errors="replace")
    if b"\x00" in raw[:8192]:
        return None
    return raw.decode("utf-8", errors="replace")


def staged_blobs(skip_pdf: bool) -> tuple[list[tuple[str, bytes]], int]:
    """Read staged Git index blobs without consulting working-tree copies."""
    root_bytes = subprocess.check_output(["git", "rev-parse", "--show-toplevel"]).rstrip(b"\r\n")
    out = subprocess.check_output(
        [b"git", b"-C", root_bytes, b"diff", b"--cached", b"--name-only", b"-z", b"--diff-filter=ACMR"]
    )
    cwd_bytes = os.fsencode(Path.cwd())
    blobs: list[tuple[str, bytes]] = []
    skipped_pdf = 0
    for rel_bytes in out.split(b"\0"):
        if not rel_bytes:
            continue
        disp = os.fsdecode(os.path.relpath(os.path.join(root_bytes, rel_bytes), cwd_bytes))
        if skip_pdf and disp.lower().endswith(".pdf"):
            skipped_pdf += 1
            continue
        raw = subprocess.check_output([b"git", b"-C", root_bytes, b"show", b":" + rel_bytes])
        blobs.append((disp, raw))
    return blobs, skipped_pdf


def iter_files(inputs: list[Path]) -> list[Path]:
    out: list[Path] = []
    for p in inputs:
        if p.is_dir():
            out.extend(sorted(x for x in p.rglob("*") if x.is_file()))
        else:
            out.append(p)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--rules", type=Path, default=Path(os.environ.get("LC_PRIVATE_TERMS", str(DEFAULT_RULES))))
    ap.add_argument("--paths", nargs="*", type=Path, default=[])
    ap.add_argument("--staged", action="store_true", help="scan git-staged index blobs (added/copied/modified/renamed)")
    ap.add_argument("--stdin", action="store_true", help="read text from standard input")
    ap.add_argument(
        "--check-home-paths",
        action="store_true",
        help="also flag absolute /home/, /Users/, and C:\\Users\\ paths (case-insensitive)",
    )
    ap.add_argument(
        "--skip-pdf",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="skip .pdf files (default: enabled; pass --no-skip-pdf to scan raw bytes)",
    )
    ap.add_argument("--allow-missing", action="store_true", help="exit 0 with warning if rules file is absent")
    ap.add_argument("--summary-only", action="store_true", help="print matching file and line counts only")
    args = ap.parse_args(argv)

    if not (args.stdin or args.staged or args.paths):
        print("error: specify --paths, --staged, or --stdin", file=sys.stderr)
        return 2

    try:
        run_canary()
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    try:
        rules = load_rules(args.rules)
    except FileNotFoundError as exc:
        if args.allow_missing:
            print(f"warning: {exc} (skipped via --allow-missing)", file=sys.stderr)
            return 0
        print(f"error: {exc} (refusing to fail open)", file=sys.stderr)
        return 2
    except (OSError, ValueError, re.error) as exc:
        print(f"error: invalid rules file: {exc}", file=sys.stderr)
        return 2

    raw_targets: list[tuple[str, bytes]] = []
    skipped_binary = 0
    if args.stdin:
        raw_targets.append(("<stdin>", sys.stdin.buffer.read()))

    for f in iter_files(list(args.paths)):
        if args.skip_pdf and f.suffix.lower() == ".pdf":
            skipped_binary += 1
            continue
        if not f.is_file():
            print(f"error: path not found: {f}", file=sys.stderr)
            return 2
        try:
            raw_targets.append((str(f), f.read_bytes()))
        except OSError as exc:
            print(f"error: could not read {f}: {exc}", file=sys.stderr)
            return 2

    if args.staged:
        try:
            blobs, skipped_pdf = staged_blobs(skip_pdf=args.skip_pdf)
        except (OSError, subprocess.CalledProcessError) as exc:
            print(f"error: failed to read git staged index blobs: {exc}", file=sys.stderr)
            return 2
        raw_targets.extend(blobs)
        skipped_binary += skipped_pdf

    targets: list[tuple[str, str]] = []
    for name, raw in raw_targets:
        decoded = decode_bytes(raw)
        if decoded is None:
            skipped_binary += 1
            continue
        targets.append((name, decoded))

    hit_files = 0
    hit_lines_total = 0
    for name, content in targets:
        hits = scan_text(content, rules, check_home_paths=args.check_home_paths)
        if not hits:
            continue
        hit_files += 1
        unique_lines = sorted({lno for lno, _ in hits})
        hit_lines_total += len(unique_lines)
        if args.summary_only:
            print(f"{name}: {len(unique_lines)} matching lines")
        else:
            for lno, tag in hits:
                print(f"{name}:{lno} [{tag}]")

    print(
        f"scan_private: canary=ok rules={len(rules)} scanned={len(targets)} "
        f"skipped_binary={skipped_binary} matching_files={hit_files} matching_lines={hit_lines_total}"
    )
    return 1 if hit_files else 0


if __name__ == "__main__":
    sys.exit(main())
