"""W-17-6: Bit-for-bit legacy CSV export parity guard."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass


class CsvParityViolationError(ValueError):
    """Raised when exported CSV bytes differ by even one bit from the reference copy."""


@dataclass(frozen=True)
class CsvParityReport:
    identical: bool
    reference_sha256: str
    candidate_sha256: str
    reference_length: int
    candidate_length: int
    first_diff_offset: int | None = None


def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


class CsvParityGuard:
    """Verifies legacy CSV export bytes remain bit-for-bit identical."""

    def __init__(self, reference_bytes: bytes) -> None:
        if not isinstance(reference_bytes, (bytes, bytearray)):
            raise TypeError("reference_bytes must be bytes.")
        self._reference_bytes = bytes(reference_bytes)
        self._reference_sha256 = sha256_bytes(self._reference_bytes)

    @property
    def reference_sha256(self) -> str:
        return self._reference_sha256

    def verify(self, candidate_bytes: bytes, *, raise_on_mismatch: bool = True) -> CsvParityReport:
        if not isinstance(candidate_bytes, (bytes, bytearray)):
            raise TypeError("candidate_bytes must be bytes.")
        cand = bytes(candidate_bytes)
        cand_sha = sha256_bytes(cand)
        identical = (cand == self._reference_bytes) and (cand_sha == self._reference_sha256)

        first_diff: int | None = None
        if not identical:
            limit = min(len(self._reference_bytes), len(cand))
            for i in range(limit):
                if self._reference_bytes[i] != cand[i]:
                    first_diff = i
                    break
            if first_diff is None:
                first_diff = limit

        report = CsvParityReport(
            identical=identical,
            reference_sha256=self._reference_sha256,
            candidate_sha256=cand_sha,
            reference_length=len(self._reference_bytes),
            candidate_length=len(cand),
            first_diff_offset=first_diff,
        )
        if not identical and raise_on_mismatch:
            raise CsvParityViolationError(
                f"Legacy CSV parity violation at byte offset {first_diff}: "
                f"expected {self._reference_sha256}, got {cand_sha}."
            )
        return report
