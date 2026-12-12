"""Prevent outer pytest runs from collecting embedded template repos directly.

Each repo under ``repos_v2/`` is tested in isolation inside a temporary directory
by ``test_suite_integrity_v2.py`` and ``evaluator_v2.py``.
"""
from __future__ import annotations

collect_ignore_glob = ["*"]
