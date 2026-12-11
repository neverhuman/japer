"""Constructive AST structural novelty metric for E-7 (First-Artifact Test).

Computes normalized AST structural distance between a candidate Python source
artifact and every recipe in the frozen closed baseline catalog:

- Strip comments, whitespace, docstrings, and type annotations.
- Deterministically alpha-rename all user-defined identifiers (function names,
  class names, parameter names, local variable names, import aliases) in
  pre-order so cosmetic renaming yields distance == 0.0.
- Extract the multiset (Counter) of normalized AST node types and parent-child
  edges (excluding expression-context Load/Store/Del nodes).
- Compute weighted (multiset) Jaccard distance in [0.0, 1.0]:
      d(A, B) = 1.0 - sum(min(A[k], B[k])) / sum(max(A[k], B[k]))
- Pre-registered constructive-novelty gate: novel = (min_ast_distance >= 0.25).
"""
from __future__ import annotations

import ast
import builtins
from collections import Counter
from typing import Mapping

NOVELTY_THRESHOLD: float = 0.25

_BUILTIN_NAMES: frozenset[str] = frozenset(dir(builtins))


def _strip_docstring(body: list[ast.stmt]) -> list[ast.stmt]:
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
        and isinstance(body[0].value.value, str)
    ):
        return body[1:]
    return body


class _AlphaNormalizer(ast.NodeTransformer):
    """Canonicalize AST structure: strip docstrings/annotations and alpha-rename."""

    def __init__(self) -> None:
        self._id_map: dict[str, str] = {}
        self._imported_roots: set[str] = set()

    def _canon(self, name: str) -> str:
        if name in _BUILTIN_NAMES or name in self._imported_roots:
            return name
        mapped = self._id_map.get(name)
        if mapped is None:
            mapped = f"id_{len(self._id_map)}"
            self._id_map[name] = mapped
        return mapped

    def visit_Module(self, node: ast.Module) -> ast.Module:
        node.body = _strip_docstring(node.body)
        self.generic_visit(node)
        return node

    def visit_Import(self, node: ast.Import) -> ast.Import:
        for alias in node.names:
            root = alias.name.split(".", 1)[0]
            self._imported_roots.add(root)
            if alias.asname is not None:
                alias.asname = self._canon(alias.asname)
        return node

    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.ImportFrom:
        for alias in node.names:
            if alias.asname is not None:
                alias.asname = self._canon(alias.asname)
            elif alias.name != "*":
                self._imported_roots.add(alias.name)
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.FunctionDef:
        node.name = self._canon(node.name)
        node.returns = None
        node.body = _strip_docstring(node.body)
        self.generic_visit(node)
        return node

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> ast.AsyncFunctionDef:
        node.name = self._canon(node.name)
        node.returns = None
        node.body = _strip_docstring(node.body)
        self.generic_visit(node)
        return node

    def visit_ClassDef(self, node: ast.ClassDef) -> ast.ClassDef:
        node.name = self._canon(node.name)
        node.body = _strip_docstring(node.body)
        self.generic_visit(node)
        return node

    def visit_arg(self, node: ast.arg) -> ast.arg:
        node.arg = self._canon(node.arg)
        node.annotation = None
        return node

    def visit_AnnAssign(self, node: ast.AnnAssign) -> ast.AST:
        node.annotation = None
        if node.value is not None:
            new_node = ast.Assign(targets=[node.target], value=node.value)
            self.generic_visit(new_node)
            return new_node
        return ast.Pass()

    def visit_Name(self, node: ast.Name) -> ast.Name:
        node.id = self._canon(node.id)
        return node

    def visit_ExceptHandler(self, node: ast.ExceptHandler) -> ast.ExceptHandler:
        if node.name is not None:
            node.name = self._canon(node.name)
        self.generic_visit(node)
        return node

    def visit_Global(self, node: ast.Global) -> ast.Global:
        node.names = [self._canon(n) for n in node.names]
        return node

    def visit_Nonlocal(self, node: ast.Nonlocal) -> ast.Nonlocal:
        node.names = [self._canon(n) for n in node.names]
        return node

    def visit_Constant(self, node: ast.Constant) -> ast.Constant:
        # Normalize literal values by type so numeric/string constant tweaks
        # cannot claim structural novelty.
        val = node.value
        if isinstance(val, bool):
            node.value = False
        elif isinstance(val, int):
            node.value = 0
        elif isinstance(val, float):
            node.value = 0.0
        elif isinstance(val, str):
            node.value = ""
        elif isinstance(val, bytes):
            node.value = b""
        return node


def normalize_ast(source: str) -> ast.Module:
    """Parse Python source and return its alpha-renamed, normalized AST."""
    tree = ast.parse(source)
    normalizer = _AlphaNormalizer()
    norm = normalizer.visit(tree)
    ast.fix_missing_locations(norm)
    return norm  # type: ignore[return-value]


def canonical_ast_dump(source: str) -> str:
    """Return deterministic string dump of the normalized AST (for verification)."""
    return ast.dump(normalize_ast(source), include_attributes=False)


def _node_tag(node: ast.AST) -> str:
    if isinstance(node, ast.Constant):
        return f"Constant:{type(node.value).__name__}"
    return type(node).__name__


def extract_ast_multiset(source: str) -> Counter[tuple[str, ...]]:
    """Extract normalized AST node-type + parent-child edge multiset."""
    tree = normalize_ast(source)
    features: Counter[tuple[str, ...]] = Counter()

    def _walk(node: ast.AST) -> None:
        if isinstance(node, ast.expr_context):
            return
        ptag = _node_tag(node)
        features[("N", ptag)] += 1
        for field_name, value in ast.iter_fields(node):
            if isinstance(value, ast.AST):
                if isinstance(value, ast.expr_context):
                    continue
                ctag = _node_tag(value)
                features[("E", ptag, field_name, ctag)] += 1
                _walk(value)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, ast.AST) and not isinstance(item, ast.expr_context):
                        ctag = _node_tag(item)
                        features[("E", ptag, field_name, ctag)] += 1
                        _walk(item)

    _walk(tree)
    return features


def multiset_jaccard_distance(
    a: Counter[tuple[str, ...]],
    b: Counter[tuple[str, ...]],
) -> float:
    """Return weighted multiset Jaccard distance in [0.0, 1.0]."""
    if not a and not b:
        return 0.0
    union = sum((a | b).values())
    if union == 0:
        return 0.0
    inter = sum((a & b).values())
    return 1.0 - (inter / union)


def ast_structural_distance(source_a: str, source_b: str) -> float:
    """Compute normalized AST structural distance between two Python sources."""
    return multiset_jaccard_distance(
        extract_ast_multiset(source_a),
        extract_ast_multiset(source_b),
    )


def catalog_novelty(
    candidate_source: str,
    catalog: Mapping[str, str],
    threshold: float = NOVELTY_THRESHOLD,
) -> dict:
    """Compare candidate source against every recipe in the closed catalog.

    Returns:
      {
        "parse_ok": bool,
        "min_ast_distance": float,
        "closest_catalog_family": str | None,
        "distances": dict[str, float],
        "novel": bool,
      }
    """
    try:
        cand_ms = extract_ast_multiset(candidate_source)
    except (SyntaxError, ValueError, TypeError):
        return {
            "parse_ok": False,
            "min_ast_distance": 0.0,
            "closest_catalog_family": None,
            "distances": {},
            "novel": False,
        }

    if not catalog:
        return {
            "parse_ok": True,
            "min_ast_distance": 1.0,
            "closest_catalog_family": None,
            "distances": {},
            "novel": True,
        }

    distances: dict[str, float] = {}
    for fid, recipe_src in catalog.items():
        recipe_ms = extract_ast_multiset(recipe_src)
        distances[fid] = multiset_jaccard_distance(cand_ms, recipe_ms)

    closest_fid = min(distances, key=lambda k: (distances[k], k))
    min_dist = distances[closest_fid]
    return {
        "parse_ok": True,
        "min_ast_distance": round(min_dist, 6),
        "closest_catalog_family": closest_fid,
        "distances": {k: round(v, 6) for k, v in sorted(distances.items())},
        "novel": bool(min_dist >= threshold),
    }
