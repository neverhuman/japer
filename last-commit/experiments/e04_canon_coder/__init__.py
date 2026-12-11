"""Experiment E-4: Canon-Tuned 30-100B Coder Drop-In Harness.

Status: not_run_gpu_blocked (authoring host has no usable GPU and limited disk).
Protocol reference: Appendix C.4, Chapter 14 (Figures 14-3, 14-4, 14-6), and
experiments/PREREGISTRATION.md (Section 9).
"""
from __future__ import annotations

EXPERIMENT_ID = "E-4"
EXPERIMENT_STATUS = "not_run_gpu_blocked"
EXPERIMENT_RESULT = "Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)"

__all__ = [
    "EXPERIMENT_ID",
    "EXPERIMENT_STATUS",
    "EXPERIMENT_RESULT",
]
