"""Deterministic harness filename-key normalization seam for E-2v2.

Pre-registered in `experiments/PREREGISTRATION_V4.md` (commit `bff3fc4`):
Small workers in E-2 omitted `.py` extensions on JSON output keys in 18 of 24
runs (`8/12` under frontier planning, `10/12` under small planning). Rather than
post-hoc rescoring, this harness seam deterministically maps emitted keys to
declared `owned_paths` before writing files to the isolated workspace:

  1. Exact match in `owned_paths` -> kept verbatim.
  2. Bare module stem (`foo` -> `foo.py`) or dotted module name (`pkg.foo` ->
     `pkg/foo.py`) that uniquely matches a declared file in `owned_paths` ->
     canonicalized to that exact declared path and logged in `normalized_keys`.
  3. Any key outside `owned_paths` (or ambiguous match) -> rejected closed and
     logged in `rejected_keys` without touching the workspace.
"""
from __future__ import annotations

from pathlib import PurePosixPath
from typing import Any, Sequence


def normalize_output_keys(
    raw_files: dict[str, Any],
    owned_paths: Sequence[str],
) -> tuple[dict[str, str], dict[str, Any]]:
    """Deterministically map worker JSON keys onto declared `owned_paths`.

    Returns `(normalized_files, seam_report)` where `seam_report` records exact
    renames (`normalized_keys`) and closed rejections (`rejected_keys`).
    """
    allowed = tuple(sorted(set(owned_paths)))
    allowed_set = set(allowed)

    # Build unambiguous stem and dotted-module lookup tables strictly over allowed paths.
    stem_index: dict[str, list[str]] = {}
    dotted_index: dict[str, list[str]] = {}
    for rel in allowed:
        p = PurePosixPath(rel)
        if p.suffix == ".py":
            no_ext = rel[:-3]
            stem_index.setdefault(p.stem, []).append(rel)
            stem_index.setdefault(no_ext, []).append(rel)
            dotted_index.setdefault(no_ext.replace("/", "."), []).append(rel)

    out: dict[str, str] = {}
    normalized_keys: dict[str, str] = {}
    rejected_keys: list[str] = []

    if not isinstance(raw_files, dict):
        return out, {
            "seam_applied": False,
            "normalized_count": 0,
            "normalized_keys": {},
            "rejected_keys": ["<non-dict-payload>"],
        }

    for raw_k, content in raw_files.items():
        if not isinstance(raw_k, str) or not isinstance(content, str):
            rejected_keys.append(str(raw_k))
            continue
        k = raw_k.strip().lstrip("./").replace("\\", "/")
        if k in allowed_set:
            out[k] = content
            continue
        # Try unambiguous stem / extensionless path / dotted module match within owned_paths.
        candidates = []
        if k in stem_index:
            candidates.extend(stem_index[k])
        elif f"{k}.py" in allowed_set:
            candidates.append(f"{k}.py")
        elif k in dotted_index:
            candidates.extend(dotted_index[k])
        unique = sorted(set(candidates))
        if len(unique) == 1:
            target = unique[0]
            if target not in out:
                out[target] = content
                normalized_keys[raw_k] = target
            else:
                rejected_keys.append(raw_k)
        else:
            rejected_keys.append(raw_k)

    return out, {
        "seam_applied": bool(normalized_keys),
        "normalized_count": len(normalized_keys),
        "normalized_keys": normalized_keys,
        "rejected_keys": rejected_keys,
    }
