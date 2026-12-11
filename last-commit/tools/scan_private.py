#!/usr/bin/env python3
"""Fail-closed, zero-leak scanner for tab-delimited private-term patterns.

Reads rules from $LC_PRIVATE_TERMS or ~/.config/last-commit/private-terms.txt
(one ``regex<TAB>label`` entry per non-comment line), wraps each expression with
alphanumeric boundaries ``(?<![A-Za-z0-9])...(?![A-Za-z0-9])`` so underscore-
delimited ``snake_case`` identifiers are matched (unlike ``\\b``), runs a startup
positive-control canary so a broken rule loader cannot report a false green, and
prints only ``path:line [rule #N: label]`` — never matched text or context.

Exit codes:
  0  clean (zero hits)
  1  one or more pattern hits found
  2  configuration error (missing/empty/malformed rules file or canary failure)
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_RULES = Path.home() / ".config" / "last-commit" / "private-terms.txt"
HOME_PATH_RE = re.compile(r"(?<![A-Za-z0-9.-])(?:/home/|/Users/|C:\\Users\\)[A-Za-z0-9_.-]+")
Rule = tuple[int, re.Pattern[str], str]


def compile_rule(raw_line: str, line_no: int) -> Rule:
    rx, sep, label = raw_line.partition("\t")
    rx = rx.strip()
    if not rx:
        raise ValueError(f"rules line {line_no}: empty regex before tab")
    tag = label.strip() if sep else "restricted"
    pat = re.compile(r"(?<![A-Za-z0-9])(?:" + rx + r")(?![A-Za-z0-9])", re.I)
    return (line_no, pat, tag or "restricted")


def run_canary() -> None:
    """Abort if the compiler fails to catch a tab-delimited snake_case canary."""
    _, pat, label = compile_rule("zzcanarytoken\tcanary label", 0)
    if label != "canary label":
        raise RuntimeError("canary failed: label parser broken")
    if not pat.search("prefix_zzcanarytoken_suffix"):
        raise RuntimeError("canary failed: underscore-delimited token missed")
    if pat.search("otherzzcanarytokenword"):
        raise RuntimeError("canary failed: alphanumeric boundary too wide")


def load_rules(path: Path) -> list[Rule]:
    if not path.is_file():
        raise FileNotFoundError(f"private-terms file not found: {path}")
    rules: list[Rule] = []
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        rules.append(compile_rule(line, idx))
    if not rules:
        raise ValueError(f"private-terms file contains zero active rules: {path}")
    return rules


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


def staged_paths() -> list[Path]:
    root = Path(
        subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    )
    out = subprocess.check_output(
        ["git", "-C", str(root), "diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR"],
        text=True,
    )
    return [Path(os.path.relpath(root / p)) for p in out.split("\0") if p]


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
    ap.add_argument("--staged", action="store_true", help="scan git-staged added/modified files")
    ap.add_argument("--stdin", action="store_true", help="read UTF-8 text from standard input")
    ap.add_argument("--check-home-paths", action="store_true", help="also flag absolute /home/, /Users/, and C:\\Users\\ paths")
    ap.add_argument("--skip-pdf", action="store_true", default=True, help="skip binary .pdf files (default: on)")
    ap.add_argument("--allow-missing", action="store_true", help="exit 0 with warning if rules file is absent")
    ap.add_argument("--summary-only", action="store_true", help="print matching file and line counts only")
    args = ap.parse_args(argv)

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
    except (ValueError, re.error) as exc:
        print(f"error: invalid rules file: {exc}", file=sys.stderr)
        return 2

    targets: list[tuple[str, str]] = []
    if args.stdin:
        targets.append(("<stdin>", sys.stdin.read()))
    file_list = list(args.paths) + (staged_paths() if args.staged else [])
    for f in iter_files(file_list):
        if args.skip_pdf and f.suffix.lower() == ".pdf":
            continue
        if not f.is_file():
            print(f"error: path not found: {f}", file=sys.stderr)
            return 2
        raw = f.read_bytes()
        if b"\x00" in raw[:8192]:
            continue
        targets.append((str(f), raw.decode("utf-8", errors="replace")))

    if not targets:
        print("error: specify --paths, --staged, or --stdin", file=sys.stderr)
        return 2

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
        f"matching_files={hit_files} matching_lines={hit_lines_total}"
    )
    return 1 if hit_files else 0


if __name__ == "__main__":
    sys.exit(main())
