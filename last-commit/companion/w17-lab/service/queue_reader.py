"""W-17-1: Read-only export queue snapshot reader with integrity digest checks."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable

from .models import AuthorityGrant, AuthorityViolationError, ExportJob


class ExportQueue:
    """In-memory export queue store exposing deterministic digests for immutability checks."""

    def __init__(self, jobs: Iterable[ExportJob]) -> None:
        self._jobs: list[ExportJob] = list(jobs)
        self._mutation_count: int = 0

    def snapshot_jobs(self) -> tuple[ExportJob, ...]:
        """Return an immutable tuple snapshot without altering queue state."""
        return tuple(self._jobs)

    def digest(self) -> str:
        payload = [job.to_canonical_dict() for job in self._jobs]
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
        return "sha256:" + hashlib.sha256(raw).hexdigest()

    @property
    def mutation_count(self) -> int:
        return self._mutation_count

    def _unsafe_mutate_for_fault_injection(self, job: ExportJob) -> None:
        """Internal test hook used exclusively by seeded-fault mutation gate F3."""
        self._jobs.append(job)
        self._mutation_count += 1


@dataclass(frozen=True)
class QueueSnapshot:
    jobs: tuple[ExportJob, ...]
    digest: str


class QueueReader:
    """Strictly read-only queue reader bound to an AuthorityGrant."""

    def __init__(self, grant: AuthorityGrant) -> None:
        self._grant = grant

    def read_snapshot(
        self,
        queue: ExportQueue,
        now_utc: str | datetime | None = None,
    ) -> QueueSnapshot:
        self._grant.require("queue:snapshot", now_utc=now_utc)
        before_digest = queue.digest()
        jobs = queue.snapshot_jobs()
        after_digest = queue.digest()
        if before_digest != after_digest:
            raise RuntimeError("Queue digest mutated during read_snapshot.")
        return QueueSnapshot(jobs=jobs, digest=after_digest)

    def attempt_pause(self, now_utc: str | datetime | None = None) -> None:
        """Fail-closed guard: W-17 grant never permits pausing the export queue."""
        self._grant.require("queue:pause", now_utc=now_utc)
        raise AuthorityViolationError("Queue pause is forbidden under W-17.")

    def attempt_write(self, now_utc: str | datetime | None = None) -> None:
        """Fail-closed guard: W-17 grant never permits writing to the export queue."""
        self._grant.require("queue:write", now_utc=now_utc)
        raise AuthorityViolationError("Queue write is forbidden under W-17.")
