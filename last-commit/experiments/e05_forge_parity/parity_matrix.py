#!/usr/bin/env python3
"""E-5 Forge Compatibility & Conformance Matrix Harness.

Queries a target Git forge's ``/capabilities`` JSON endpoint and executes a
frozen conformance probe matrix across eight API surfaces and pinned client
versions:

  - ``repo_crud``
  - ``branch_protection``
  - ``exact_head_gate``
  - ``pull_request_api``
  - ``graphql_subset``
  - ``releases_api``
  - ``webhooks``
  - ``agent_scoped_tokens``

Every ``(surface, client_version)`` cell is strictly classified into the closed
5-value vocabulary:
  ``supported``, ``partial``, ``unsupported``, ``unknown``, ``intentionally_different``.

Fail-closed invariants (Appendix C.5 & PREREGISTRATION.md Section 9):
  1. Unsupported and unknown cells ALWAYS remain in the denominator.
  2. Live HTTP probe observations override ``/capabilities`` advertisements;
     e.g., an HTTP 501 response on hosted releases always classifies as
     ``unsupported`` and flags ``capabilities_consistent=False`` if the server
     advertised ``supported``.
  3. Local fixture runs are explicitly labeled ``execution_scope="local_mock_fixture"``
     and ``live_production_forge_status="not_run"``.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import math
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Sequence


class ParityStatus(str, Enum):
    """Closed 5-value compatibility matrix vocabulary."""

    SUPPORTED = "supported"
    PARTIAL = "partial"
    UNSUPPORTED = "unsupported"
    UNKNOWN = "unknown"
    INTENTIONALLY_DIFFERENT = "intentionally_different"


PARITY_VOCABULARY: tuple[str, ...] = tuple(status.value for status in ParityStatus)
_VOCAB_SET: frozenset[str] = frozenset(PARITY_VOCABULARY)

FROZEN_SURFACES: tuple[str, ...] = (
    "repo_crud",
    "branch_protection",
    "exact_head_gate",
    "pull_request_api",
    "graphql_subset",
    "releases_api",
    "webhooks",
    "agent_scoped_tokens",
)

DEFAULT_CLIENT_VERSIONS: tuple[str, ...] = (
    "gh-cli/2.65.0",
    "gh-cli/2.50.0",
    "agent-sdk/1.0.0",
)


class CapabilitiesError(RuntimeError):
    """Raised when the target forge /capabilities endpoint fails validation."""


def validate_status(value: str | ParityStatus) -> ParityStatus:
    """Strictly validate and coerce a cell status into the closed 5-value enum."""
    if isinstance(value, ParityStatus):
        return value
    if not isinstance(value, str) or value not in _VOCAB_SET:
        raise ValueError(
            f"Invalid parity status {value!r}; must be one of {PARITY_VOCABULARY}"
        )
    return ParityStatus(value)


def _wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Exact Wilson score 95% confidence interval (lower, upper)."""
    if n <= 0:
        raise ValueError("Denominator n must be positive")
    if k < 0 or k > n:
        raise ValueError(f"k={k} out of range [0, {n}]")
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z / denom) * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)
    lo = 0.0 if k == 0 else max(0.0, center - half)
    hi = 1.0 if k == n else min(1.0, center + half)
    return round(lo, 6), round(hi, 6)


def _sha256_json(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


@dataclass(frozen=True)
class ProbeResult:
    """Single HTTP conformance probe observation."""

    probe_id: str
    method: str
    path: str
    expected_statuses: tuple[int, ...]
    actual_status: int | None
    passed: bool
    error_contract: str
    route_hint: str | None
    detail: str
    latency_ms: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "probe_id": self.probe_id,
            "method": self.method,
            "path": self.path,
            "expected_statuses": list(self.expected_statuses),
            "actual_status": self.actual_status,
            "passed": self.passed,
            "error_contract": self.error_contract,
            "route_hint": self.route_hint,
            "detail": self.detail,
            "latency_ms": round(self.latency_ms, 3),
        }


@dataclass(frozen=True)
class MatrixCell:
    """Evaluated cell for one (surface, client_version) intersection."""

    surface: str
    client_version: str
    status: ParityStatus
    advertised_status: str | None
    capabilities_consistent: bool
    error_contract: str
    probes: tuple[ProbeResult, ...]
    notes: str
    evidence_digest: str

    def __post_init__(self) -> None:
        coerced = validate_status(self.status)
        if not isinstance(self.status, ParityStatus):
            object.__setattr__(self, "status", coerced)

    def to_dict(self) -> dict[str, Any]:
        return {
            "surface": self.surface,
            "client_version": self.client_version,
            "status": self.status.value,
            "advertised_status": self.advertised_status,
            "capabilities_consistent": self.capabilities_consistent,
            "error_contract": self.error_contract,
            "probes": [p.to_dict() for p in self.probes],
            "notes": self.notes,
            "evidence_digest": self.evidence_digest,
        }


@dataclass(frozen=True)
class ParitySummary:
    """Aggregate denominator-preserving statistics over the compatibility matrix."""

    total_cells: int
    counts: dict[str, int]
    supported_fraction: float
    supported_or_intentional_fraction: float
    unsupported_fraction: float
    unknown_fraction: float
    supported_wilson_95ci: tuple[float, float]
    per_surface: dict[str, dict[str, int]]
    per_client_version: dict[str, dict[str, int]]
    unsupported_journeys: tuple[dict[str, str], ...]
    capabilities_mismatches: tuple[dict[str, str], ...]
    fail_closed_verdict: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "total_cells": self.total_cells,
            "counts": dict(self.counts),
            "supported_fraction": round(self.supported_fraction, 6),
            "supported_or_intentional_fraction": round(
                self.supported_or_intentional_fraction, 6
            ),
            "unsupported_fraction": round(self.unsupported_fraction, 6),
            "unknown_fraction": round(self.unknown_fraction, 6),
            "supported_wilson_95ci": list(self.supported_wilson_95ci),
            "per_surface": self.per_surface,
            "per_client_version": self.per_client_version,
            "unsupported_journeys": list(self.unsupported_journeys),
            "capabilities_mismatches": list(self.capabilities_mismatches),
            "fail_closed_verdict": self.fail_closed_verdict,
        }


@dataclass(frozen=True)
class ParityMatrixReport:
    """Complete E-5 compatibility matrix report."""

    experiment_id: str
    execution_scope: str
    live_production_forge_status: str
    base_url: str
    capabilities_endpoint: str
    capabilities_snapshot: dict[str, Any]
    capabilities_sha256: str
    surfaces: tuple[str, ...]
    client_versions: tuple[str, ...]
    cells: tuple[MatrixCell, ...]
    summary: ParitySummary
    generated_at_utc: str

    def cell_for(self, surface: str, client_version: str) -> MatrixCell:
        for cell in self.cells:
            if cell.surface == surface and cell.client_version == client_version:
                return cell
        raise KeyError(f"Cell not found: ({surface!r}, {client_version!r})")

    def to_dict(self) -> dict[str, Any]:
        return {
            "experiment_id": self.experiment_id,
            "execution_scope": self.execution_scope,
            "live_production_forge_status": self.live_production_forge_status,
            "base_url": self.base_url,
            "capabilities_endpoint": self.capabilities_endpoint,
            "capabilities_sha256": self.capabilities_sha256,
            "capabilities_snapshot": self.capabilities_snapshot,
            "surfaces": list(self.surfaces),
            "client_versions": list(self.client_versions),
            "cells": [c.to_dict() for c in self.cells],
            "summary": self.summary.to_dict(),
            "generated_at_utc": self.generated_at_utc,
        }

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent, sort_keys=True)

    def to_markdown(self) -> str:
        lines: list[str] = [
            f"# E-5 Forge Compatibility Matrix ({self.execution_scope})",
            "",
            f"- **Live production forge status:** `{self.live_production_forge_status}`"
            + (" `[EXPERIMENT NOT RUN]`" if self.live_production_forge_status == "not_run" else ""),
            f"- **Target base URL:** `{self.base_url}`",
            f"- **Capabilities SHA-256:** `{self.capabilities_sha256}`",
            f"- **Fail-closed verdict:** `{self.summary.fail_closed_verdict}`",
            f"- **Denominator (all cells retained):** `{self.summary.total_cells}` "
            f"({len(self.surfaces)} surfaces x {len(self.client_versions)} pinned clients)",
            "",
        ]
        header = "| Surface | " + " | ".join(self.client_versions) + " | Error contract |"
        sep = "| --- | " + " | ".join("---" for _ in self.client_versions) + " | --- |"
        lines.extend([header, sep])
        for surface in self.surfaces:
            row_vals: list[str] = []
            contracts: list[str] = []
            for client in self.client_versions:
                cell = self.cell_for(surface, client)
                marker = "" if cell.capabilities_consistent else " (mismatch!)"
                row_vals.append(f"`{cell.status.value}`{marker}")
                if cell.error_contract not in contracts:
                    contracts.append(cell.error_contract)
            lines.append(
                f"| `{surface}` | "
                + " | ".join(row_vals)
                + f" | `{', '.join(contracts)}` |"
            )

        s = self.summary
        lo, hi = s.supported_wilson_95ci
        lines.extend(
            [
                "",
                "## Closed-Vocabulary Counts (Unsupported & Unknown Kept in Denominator)",
                "",
                "| Status | Count | Fraction |",
                "| --- | ---: | ---: |",
            ]
        )
        for status_key in PARITY_VOCABULARY:
            cnt = s.counts[status_key]
            lines.append(f"| `{status_key}` | {cnt} | {cnt / s.total_cells:.1%} |")
        lines.append(
            f"\nSupported fraction: `{s.counts['supported']}/{s.total_cells}` "
            f"(`{s.supported_fraction:.1%}`, 95% Wilson CI `[{lo:.1%}, {hi:.1%}]`)."
        )

        if s.unsupported_journeys:
            lines.extend(["", "## Unsupported Journeys (Fail-Closed Exclusions)", ""])
            for journey in s.unsupported_journeys:
                lines.append(
                    f"- `{journey['surface']}` @ `{journey['client_version']}`: "
                    f"`{journey['error_contract']}` — {journey['notes']}"
                )
        if s.capabilities_mismatches:
            lines.extend(["", "## Capabilities Advertisement Mismatches", ""])
            for mm in s.capabilities_mismatches:
                lines.append(
                    f"- `{mm['surface']}` @ `{mm['client_version']}`: "
                    f"advertised=`{mm['advertised']}`, observed=`{mm['observed']}`"
                )
        return "\n".join(lines) + "\n"


def _http_request(
    base_url: str,
    method: str,
    path: str,
    *,
    client_version: str,
    payload: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 5.0,
) -> tuple[int | None, dict[str, Any], dict[str, str], float, str]:
    """Perform a single stdlib HTTP JSON request without raising on HTTP error codes."""
    url = base_url.rstrip("/") + path
    req_headers: dict[str, str] = {
        "Accept": "application/json",
        "X-Client-Version": client_version,
        "User-Agent": f"e05-conformance/{client_version}",
    }
    data: bytes | None = None
    if payload is not None:
        data = json.dumps(payload, sort_keys=True).encode("utf-8")
        req_headers["Content-Type"] = "application/json"
    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            status = resp.getcode()
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            parsed = _parse_json_body(raw)
            return status, parsed, resp_headers, elapsed_ms, ""
    except urllib.error.HTTPError as exc:
        raw = exc.read() if exc.fp is not None else b""
        resp_headers = {k.lower(): v for k, v in exc.headers.items()} if exc.headers else {}
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        parsed = _parse_json_body(raw)
        return exc.code, parsed, resp_headers, elapsed_ms, str(exc.reason)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return None, {}, {}, elapsed_ms, f"transport_error: {exc}"


def _parse_json_body(raw: bytes) -> dict[str, Any]:
    if not raw:
        return {}
    try:
        obj = json.loads(raw.decode("utf-8"))
        return obj if isinstance(obj, dict) else {"_value": obj}
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {"_non_json": True}


def fetch_capabilities(
    base_url: str,
    endpoint: str = "/capabilities",
    timeout: float = 5.0,
) -> tuple[dict[str, Any], str]:
    """Query the forge /capabilities JSON endpoint and return (payload, sha256)."""
    status, body, _, _, err = _http_request(
        base_url,
        "GET",
        endpoint,
        client_version="e05-harness/1.0.0",
        timeout=timeout,
    )
    if status != 200 or "_non_json" in body or not isinstance(body.get("surfaces"), dict):
        raise CapabilitiesError(
            f"Invalid /capabilities response from {base_url}{endpoint}: "
            f"status={status}, error={err or body.get('error', 'malformed_payload')}"
        )
    return body, _sha256_json(body)


def _advertised_for(
    capabilities: dict[str, Any], surface: str, client_version: str
) -> str | None:
    surfaces_map = capabilities.get("surfaces", {})
    if not isinstance(surfaces_map, dict):
        return None
    entry = surfaces_map.get(surface)
    if not isinstance(entry, dict):
        return None
    overrides = entry.get("client_overrides", {})
    if isinstance(overrides, dict) and client_version in overrides:
        return str(overrides[client_version])
    default_val = entry.get("default_status")
    return str(default_val) if default_val is not None else None


def _error_contract_label(status: int | None, body: dict[str, Any]) -> str:
    if status is None:
        return "transport_error"
    if body.get("_non_json"):
        return f"{status}_non_json"
    if body.get("contract_classification") == "intentionally_different":
        err = body.get("error", "intentional_divergence")
        return f"intentionally_different:{status}_{err}"
    if status == 501:
        return "501_not_implemented"
    if status in (502, 503, 504) or body.get("error") == "indeterminate_unknown":
        return "indeterminate_unknown"
    err = body.get("error")
    if err:
        return f"{status}_{err}"
    return f"{status}_ok"


def _make_probe(
    probe_id: str,
    method: str,
    path: str,
    expected: tuple[int, ...],
    status: int | None,
    body: dict[str, Any],
    latency_ms: float,
    *,
    extra_check: bool = True,
    detail: str = "",
) -> ProbeResult:
    passed = (status is not None) and (status in expected) and extra_check and ("_non_json" not in body)
    contract = _error_contract_label(status, body)
    hint = body.get("rest_route_hint") or body.get("hint")
    return ProbeResult(
        probe_id=probe_id,
        method=method,
        path=path,
        expected_statuses=expected,
        actual_status=status,
        passed=passed,
        error_contract=contract,
        route_hint=str(hint) if hint else None,
        detail=detail or str(body.get("message", "")),
        latency_ms=latency_ms,
    )


def _ensure_ephemeral_repo(
    base_url: str,
    client_version: str,
    owner: str,
    repo_name: str,
    timeout: float,
) -> tuple[int | None, dict[str, Any]]:
    status, body, _, _, _ = _http_request(
        base_url,
        "POST",
        "/api/v1/repos",
        client_version=client_version,
        payload={
            "owner": owner,
            "name": repo_name,
            "description": "E-5 ephemeral conformance fixture repo",
            "default_branch": "main",
        },
        timeout=timeout,
    )
    return status, body


def _cleanup_repo(base_url: str, client_version: str, owner: str, repo_name: str, timeout: float) -> None:
    _http_request(
        base_url,
        "DELETE",
        f"/api/v1/repos/{owner}/{repo_name}",
        client_version=client_version,
        timeout=timeout,
    )


def _probe_repo_crud(base_url: str, client_version: str, run_tag: str, timeout: float) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"crud-{run_tag}"
    probes: list[ProbeResult] = []

    st, body, _, ms, _ = _http_request(
        base_url,
        "POST",
        "/api/v1/repos",
        client_version=client_version,
        payload={"owner": owner, "name": repo, "description": "initial", "default_branch": "main"},
        timeout=timeout,
    )
    probes.append(
        _make_probe(
            "repo_create",
            "POST",
            "/api/v1/repos",
            (201,),
            st,
            body,
            ms,
            extra_check=body.get("full_name") == f"{owner}/{repo}",
            detail="Create ephemeral repository",
        )
    )

    st, body, _, ms, _ = _http_request(
        base_url, "GET", f"/api/v1/repos/{owner}/{repo}", client_version=client_version, timeout=timeout
    )
    probes.append(
        _make_probe(
            "repo_read",
            "GET",
            f"/api/v1/repos/{owner}/{repo}",
            (200,),
            st,
            body,
            ms,
            extra_check=body.get("name") == repo,
            detail="Read created repository metadata",
        )
    )

    st, body, _, ms, _ = _http_request(
        base_url,
        "PATCH",
        f"/api/v1/repos/{owner}/{repo}",
        client_version=client_version,
        payload={"description": "updated"},
        timeout=timeout,
    )
    probes.append(
        _make_probe(
            "repo_update",
            "PATCH",
            f"/api/v1/repos/{owner}/{repo}",
            (200,),
            st,
            body,
            ms,
            extra_check=body.get("description") == "updated",
            detail="Update repository description",
        )
    )

    st, body, _, ms, _ = _http_request(
        base_url, "DELETE", f"/api/v1/repos/{owner}/{repo}", client_version=client_version, timeout=timeout
    )
    probes.append(
        _make_probe(
            "repo_delete",
            "DELETE",
            f"/api/v1/repos/{owner}/{repo}",
            (204,),
            st,
            body,
            ms,
            detail="Delete ephemeral repository",
        )
    )

    st, body, _, ms, _ = _http_request(
        base_url, "GET", f"/api/v1/repos/{owner}/{repo}", client_version=client_version, timeout=timeout
    )
    probes.append(
        _make_probe(
            "repo_confirm_deleted",
            "GET",
            f"/api/v1/repos/{owner}/{repo}",
            (404,),
            st,
            body,
            ms,
            detail="Confirm deleted repository returns 404",
        )
    )
    return probes


def _probe_branch_protection(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"prot-{run_tag}"
    probes: list[ProbeResult] = []
    _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        path = f"/api/v1/repos/{owner}/{repo}/branches/main/protection"
        st, body, _, ms, _ = _http_request(
            base_url,
            "PUT",
            path,
            client_version=client_version,
            payload={"required_reviews": 1, "require_exact_head": True, "block_direct_push": True},
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "protection_set",
                "PUT",
                path,
                (200,),
                st,
                body,
                ms,
                extra_check=bool(body.get("require_exact_head")) and bool(body.get("block_direct_push")),
                detail="Configure branch protection rule on main",
            )
        )

        st, body, _, ms, _ = _http_request(
            base_url, "GET", path, client_version=client_version, timeout=timeout
        )
        probes.append(
            _make_probe(
                "protection_get",
                "GET",
                path,
                (200,),
                st,
                body,
                ms,
                extra_check=body.get("required_reviews") == 1,
                detail="Read back persisted branch protection rule",
            )
        )

        push_path = f"/api/v1/repos/{owner}/{repo}/branches/main/direct-push"
        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            push_path,
            client_version=client_version,
            payload={"new_sha": "1111111111111111111111111111111111111111"},
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "protection_blocks_direct_push",
                "POST",
                push_path,
                (403, 409, 422),
                st,
                body,
                ms,
                detail="Verify direct push to protected branch is rejected",
            )
        )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


def _probe_exact_head_gate(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"gate-{run_tag}"
    probes: list[ProbeResult] = []
    _, repo_body = _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        current_head = repo_body.get("branches", {}).get("main", "")
        _, pr_body, _, _, _ = _http_request(
            base_url,
            "POST",
            f"/api/v1/repos/{owner}/{repo}/pulls",
            client_version=client_version,
            payload={"title": "Exact-head probe PR", "head": "feature/gate", "base": "main"},
            timeout=timeout,
        )
        pr_num = pr_body.get("number", 1)
        merge_path = f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}/merge"

        # Probe 1: stale expected_head_sha must be rejected with 409
        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            merge_path,
            client_version=client_version,
            payload={"expected_head_sha": "0000000000000000000000000000000000000000"},
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "exact_head_rejects_stale_sha",
                "POST",
                merge_path,
                (409,),
                st,
                body,
                ms,
                extra_check=body.get("error") == "head_sha_mismatch",
                detail="Stale expected_head_sha refused with 409 Conflict",
            )
        )

        # Probe 2: client-specific merge contract
        if client_version.startswith("agent-sdk/"):
            merge_payload = {"expected_head_sha": current_head}
            probe_id = "exact_head_accepts_pinned_sha"
            detail = "Agent SDK supplies exact expected_head_sha and merges cleanly"
        else:
            # Incumbent CLI merge omits expected_head_sha (relies on implicit head)
            merge_payload = {"merge_method": "squash"}
            probe_id = "incumbent_implicit_merge_contract"
            detail = "Incumbent CLI implicit merge without expected_head_sha"

        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            merge_path,
            client_version=client_version,
            payload=merge_payload,
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                probe_id,
                "POST",
                merge_path,
                (200,),
                st,
                body,
                ms,
                extra_check=bool(body.get("merged")) and body.get("new_head_sha") != current_head,
                detail=detail,
            )
        )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


def _probe_pull_request_api(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"pr-{run_tag}"
    probes: list[ProbeResult] = []
    _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            f"/api/v1/repos/{owner}/{repo}/pulls",
            client_version=client_version,
            payload={"title": "Draft PR probe", "head": "feature/pr", "base": "main", "draft": True},
            timeout=timeout,
        )
        pr_num = body.get("number", 1)
        probes.append(
            _make_probe(
                "pr_create_draft",
                "POST",
                f"/api/v1/repos/{owner}/{repo}/pulls",
                (201,),
                st,
                body,
                ms,
                extra_check=body.get("draft") is True,
                detail="Create draft pull request",
            )
        )

        st, body, _, ms, _ = _http_request(
            base_url,
            "GET",
            f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}",
            client_version=client_version,
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "pr_read_checks",
                "GET",
                f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}",
                (200,),
                st,
                body,
                ms,
                extra_check=body.get("checks_status") == "passed",
                detail="Read pull request and check status",
            )
        )

        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}/reviews",
            client_version=client_version,
            payload={"state": "APPROVED", "body": "LGTM from E-5 probe"},
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "pr_submit_review",
                "POST",
                f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}/reviews",
                (201,),
                st,
                body,
                ms,
                extra_check=body.get("state") == "APPROVED",
                detail="Submit approving review",
            )
        )

        # Older gh-cli/2.50.0 emits legacy ready_for_review payload on PATCH
        patch_payload = (
            {"ready_for_review": True} if client_version == "gh-cli/2.50.0" else {"draft": False}
        )
        st, body, _, ms, _ = _http_request(
            base_url,
            "PATCH",
            f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}",
            client_version=client_version,
            payload=patch_payload,
            timeout=timeout,
        )
        probes.append(
            _make_probe(
                "pr_mark_ready",
                "PATCH",
                f"/api/v1/repos/{owner}/{repo}/pulls/{pr_num}",
                (200,),
                st,
                body,
                ms,
                extra_check=body.get("draft") is False,
                detail="Transition draft pull request to ready-for-review",
            )
        )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


def _probe_graphql_subset(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    del run_tag
    probes: list[ProbeResult] = []
    st, body, _, ms, _ = _http_request(
        base_url,
        "POST",
        "/graphql",
        client_version=client_version,
        payload={"query": 'query { repository(owner: "demo", name: "probe") { name defaultBranch } }'},
        timeout=timeout,
    )
    probes.append(
        _make_probe(
            "graphql_readonly_query",
            "POST",
            "/graphql",
            (200,),
            st,
            body,
            ms,
            extra_check=isinstance(body.get("data"), dict) and "repository" in body["data"],
            detail="Read-only GraphQL repository query",
        )
    )

    st, body, _, ms, _ = _http_request(
        base_url,
        "POST",
        "/graphql",
        client_version=client_version,
        payload={"query": 'mutation { createRelease(input: { tagName: "v0.1.0" }) { id } }'},
        timeout=timeout,
    )
    probes.append(
        _make_probe(
            "graphql_mutation_contract",
            "POST",
            "/graphql",
            (200,),
            st,
            body,
            ms,
            extra_check=isinstance(body.get("data"), dict),
            detail="GraphQL mutation probe (fails closed with 501 + REST hint if unsupported)",
        )
    )
    return probes


def _probe_releases_api(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"rel-{run_tag}"
    probes: list[ProbeResult] = []
    _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        rel_path = f"/api/v1/repos/{owner}/{repo}/releases"
        st_list, body_list, _, ms_list, _ = _http_request(
            base_url, "GET", rel_path, client_version=client_version, timeout=timeout
        )
        probes.append(
            _make_probe(
                "releases_list",
                "GET",
                rel_path,
                (200,),
                st_list,
                body_list,
                ms_list,
                extra_check=isinstance(body_list.get("releases"), list),
                detail="List hosted releases",
            )
        )

        st_create, body_create, _, ms_create, _ = _http_request(
            base_url,
            "POST",
            rel_path,
            client_version=client_version,
            payload={"tag_name": "v0.1.0", "name": "Probe Release 0.1.0"},
            timeout=timeout,
        )
        # Verify zero side effects when server refuses with 501
        side_effect_note = "Create hosted release"
        if st_create == 501:
            _, repo_after, _, _, _ = _http_request(
                base_url,
                "GET",
                f"/api/v1/repos/{owner}/{repo}",
                client_version=client_version,
                timeout=timeout,
            )
            clean_refusal = (
                body_create.get("created_release") is False
                and body_create.get("created_tag") is False
                and repo_after.get("releases_count", -1) == 0
                and "v0.1.0" not in repo_after.get("tags", [])
            )
            side_effect_note = (
                "HTTP 501 refusal verified with zero release/tag side effects"
                if clean_refusal
                else "HTTP 501 refusal leaked release or tag state"
            )
        probes.append(
            _make_probe(
                "releases_create",
                "POST",
                rel_path,
                (201,),
                st_create,
                body_create,
                ms_create,
                extra_check=body_create.get("tag_name") == "v0.1.0",
                detail=side_effect_note,
            )
        )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


def _probe_webhooks(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"hook-{run_tag}"
    probes: list[ProbeResult] = []
    _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        ephemeral_secret = f"e05-probe-secret-{run_tag}"
        hooks_path = f"/api/v1/repos/{owner}/{repo}/hooks"
        st, body, _, ms, _ = _http_request(
            base_url,
            "POST",
            hooks_path,
            client_version=client_version,
            payload={
                "url": "https://example.invalid/e05-hook",
                "events": ["push", "pull_request"],
                "secret": ephemeral_secret,
            },
            timeout=timeout,
        )
        hook_id = body.get("id", "1")
        probes.append(
            _make_probe(
                "webhook_register",
                "POST",
                hooks_path,
                (201,),
                st,
                body,
                ms,
                extra_check=bool(body.get("active")) and "secret" not in body,
                detail="Register webhook without echoing secret",
            )
        )

        st, body, _, ms, _ = _http_request(
            base_url, "GET", hooks_path, client_version=client_version, timeout=timeout
        )
        probes.append(
            _make_probe(
                "webhook_list",
                "GET",
                hooks_path,
                (200,),
                st,
                body,
                ms,
                extra_check=isinstance(body.get("hooks"), list) and len(body["hooks"]) >= 1,
                detail="List registered webhooks",
            )
        )

        deliv_path = f"/api/v1/repos/{owner}/{repo}/hooks/{hook_id}/deliveries"
        st, body, resp_headers, ms, _ = _http_request(
            base_url, "POST", deliv_path, client_version=client_version, payload={}, timeout=timeout
        )
        payload_str = str(body.get("payload", ""))
        expected_sig = "sha256=" + hmac.new(
            ephemeral_secret.encode("utf-8"),
            payload_str.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        observed_sig = resp_headers.get("x-hub-signature-256") or str(body.get("signature_header", ""))
        sig_ok = bool(payload_str) and hmac.compare_digest(expected_sig, observed_sig)
        probes.append(
            _make_probe(
                "webhook_signed_delivery",
                "POST",
                deliv_path,
                (200,),
                st,
                body,
                ms,
                extra_check=bool(body.get("delivered")) and sig_ok,
                detail="Verify HMAC-SHA256 webhook delivery signature",
            )
        )

        mirror_path = f"/api/v1/repos/{owner}/{repo}/mirrors/push"
        st, body, _, ms, _ = _http_request(
            base_url, "POST", mirror_path, client_version=client_version, payload={}, timeout=timeout
        )
        probes.append(
            _make_probe(
                "downstream_mirror_push",
                "POST",
                mirror_path,
                (200,),
                st,
                body,
                ms,
                extra_check=bool(body.get("mirrored")),
                detail="Trigger outbound downstream mirror push",
            )
        )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


def _probe_agent_scoped_tokens(
    base_url: str, client_version: str, run_tag: str, timeout: float
) -> list[ProbeResult]:
    owner = "e05-conformance"
    repo = f"tok-{run_tag}"
    probes: list[ProbeResult] = []
    _ensure_ephemeral_repo(base_url, client_version, owner, repo, timeout)
    try:
        if client_version.startswith("agent-sdk/"):
            st, body, _, ms, _ = _http_request(
                base_url,
                "POST",
                "/api/v1/tokens/agent",
                client_version=client_version,
                payload={
                    "agent_id": f"agent-{run_tag}",
                    "scopes": ["repo:read", "pr:write"],
                    "ttl_seconds": 300,
                },
                timeout=timeout,
            )
            token = str(body.get("token", ""))
            probes.append(
                _make_probe(
                    "agent_token_mint",
                    "POST",
                    "/api/v1/tokens/agent",
                    (201,),
                    st,
                    body,
                    ms,
                    extra_check=bool(token) and body.get("principal_type") == "agent",
                    detail="Mint short-lived scoped agent token",
                )
            )

            st, body, _, ms, _ = _http_request(
                base_url,
                "GET",
                "/api/v1/tokens/whoami",
                client_version=client_version,
                headers={"Authorization": f"Bearer {token}"},
                timeout=timeout,
            )
            probes.append(
                _make_probe(
                    "agent_token_whoami",
                    "GET",
                    "/api/v1/tokens/whoami",
                    (200,),
                    st,
                    body,
                    ms,
                    extra_check=body.get("principal_type") == "agent"
                    and set(body.get("scopes", [])) == {"repo:read", "pr:write"},
                    detail="Verify agent principal identity and scopes",
                )
            )

            # Least-privilege enforcement: DELETE requires repo:admin, must return 403
            st, body, _, ms, _ = _http_request(
                base_url,
                "DELETE",
                f"/api/v1/repos/{owner}/{repo}",
                client_version=client_version,
                headers={"Authorization": f"Bearer {token}"},
                timeout=timeout,
            )
            probes.append(
                _make_probe(
                    "agent_token_blocks_out_of_scope_delete",
                    "DELETE",
                    f"/api/v1/repos/{owner}/{repo}",
                    (403,),
                    st,
                    body,
                    ms,
                    extra_check=body.get("error") == "insufficient_scope",
                    detail="Verify read/pr-scoped agent token fails closed (403) on repo delete",
                )
            )
        else:
            # Incumbent CLI exercises classic unscoped PAT authorization endpoint
            st, body, _, ms, _ = _http_request(
                base_url,
                "POST",
                "/api/v1/authorizations",
                client_version=client_version,
                payload={"note": "incumbent-classic-pat", "scopes": ["repo"]},
                timeout=timeout,
            )
            probes.append(
                _make_probe(
                    "incumbent_classic_pat_flow",
                    "POST",
                    "/api/v1/authorizations",
                    (201,),
                    st,
                    body,
                    ms,
                    detail="Incumbent classic PAT authorization flow",
                )
            )
    finally:
        _cleanup_repo(base_url, client_version, owner, repo, timeout)
    return probes


_SURFACE_PROBES = {
    "repo_crud": _probe_repo_crud,
    "branch_protection": _probe_branch_protection,
    "exact_head_gate": _probe_exact_head_gate,
    "pull_request_api": _probe_pull_request_api,
    "graphql_subset": _probe_graphql_subset,
    "releases_api": _probe_releases_api,
    "webhooks": _probe_webhooks,
    "agent_scoped_tokens": _probe_agent_scoped_tokens,
}


def classify_probes(probes: Sequence[ProbeResult]) -> tuple[ParityStatus, str, str]:
    """Fail-closed classifier mapping probe observations to the closed 5-value vocabulary."""
    if not probes:
        return ParityStatus.UNKNOWN, "no_probes_executed", "No probes executed for surface."

    all_passed = all(p.passed for p in probes)
    any_passed = any(p.passed for p in probes)
    all_501 = all(p.actual_status == 501 for p in probes)
    any_indeterminate = any(
        (p.actual_status is None)
        or (p.actual_status in (502, 503, 504))
        or (p.error_contract == "indeterminate_unknown")
        for p in probes
    )
    intentional_probes = [
        p for p in probes if p.error_contract.startswith("intentionally_different:")
    ]

    if all_501:
        hints = [p.route_hint for p in probes if p.route_hint]
        note = "All operations returned HTTP 501 Not Implemented (fail-closed)."
        if hints:
            note += f" Hint: {hints[0]}"
        return ParityStatus.UNSUPPORTED, "501_not_implemented", note

    if any_indeterminate and not all_passed:
        first = next(
            p
            for p in probes
            if (p.actual_status is None)
            or (p.actual_status in (502, 503, 504))
            or (p.error_contract == "indeterminate_unknown")
        )
        return (
            ParityStatus.UNKNOWN,
            first.error_contract,
            f"Indeterminate probe outcome on {first.probe_id}: {first.detail or first.error_contract}",
        )

    if intentional_probes:
        non_intentional = [p for p in probes if p not in intentional_probes]
        if all(p.passed for p in non_intentional):
            first = intentional_probes[0]
            return (
                ParityStatus.INTENTIONALLY_DIFFERENT,
                first.error_contract,
                first.detail or "Documented intentional behavioral divergence from incumbent.",
            )
        if any_passed:
            return (
                ParityStatus.PARTIAL,
                intentional_probes[0].error_contract,
                "Mixed pass/divergence/failure across probes.",
            )
        return (
            ParityStatus.UNSUPPORTED,
            intentional_probes[0].error_contract,
            "Surface probes failed without passing baseline checks.",
        )

    if all_passed:
        contracts = sorted({p.error_contract for p in probes})
        return ParityStatus.SUPPORTED, "+".join(contracts), "All conformance probes passed."

    if any_passed:
        failed = [p for p in probes if not p.passed]
        first_fail = failed[0]
        note = (
            f"{len(probes) - len(failed)}/{len(probes)} probes passed; "
            f"failed on {first_fail.probe_id} ({first_fail.error_contract})."
        )
        if first_fail.route_hint:
            note += f" Hint: {first_fail.route_hint}"
        return ParityStatus.PARTIAL, first_fail.error_contract, note

    first = probes[0]
    return (
        ParityStatus.UNSUPPORTED,
        first.error_contract,
        f"0/{len(probes)} probes passed ({first.error_contract}).",
    )


def summarize_cells(
    cells: Sequence[MatrixCell],
    surfaces: Sequence[str],
    client_versions: Sequence[str],
) -> ParitySummary:
    """Compute denominator-preserving summary statistics across every matrix cell."""
    expected_total = len(surfaces) * len(client_versions)
    if len(cells) != expected_total:
        raise ValueError(
            f"Denominator integrity violation: expected {expected_total} cells, got {len(cells)}"
        )

    counts: dict[str, int] = {k: 0 for k in PARITY_VOCABULARY}
    per_surface: dict[str, dict[str, int]] = {
        s: {k: 0 for k in PARITY_VOCABULARY} for s in surfaces
    }
    per_client: dict[str, dict[str, int]] = {
        c: {k: 0 for k in PARITY_VOCABULARY} for c in client_versions
    }
    unsupported_journeys: list[dict[str, str]] = []
    mismatches: list[dict[str, str]] = []

    for cell in cells:
        status_str = validate_status(cell.status).value
        counts[status_str] += 1
        per_surface[cell.surface][status_str] += 1
        per_client[cell.client_version][status_str] += 1
        if cell.status == ParityStatus.UNSUPPORTED:
            unsupported_journeys.append(
                {
                    "surface": cell.surface,
                    "client_version": cell.client_version,
                    "error_contract": cell.error_contract,
                    "notes": cell.notes,
                }
            )
        if not cell.capabilities_consistent:
            mismatches.append(
                {
                    "surface": cell.surface,
                    "client_version": cell.client_version,
                    "advertised": str(cell.advertised_status),
                    "observed": cell.status.value,
                }
            )

    total = expected_total
    assert sum(counts.values()) == total
    supported_k = counts[ParityStatus.SUPPORTED.value]
    intentional_k = counts[ParityStatus.INTENTIONALLY_DIFFERENT.value]
    unsupported_k = counts[ParityStatus.UNSUPPORTED.value]
    unknown_k = counts[ParityStatus.UNKNOWN.value]

    verdict = (
        "PASS"
        if (unsupported_k == 0 and unknown_k == 0 and len(mismatches) == 0)
        else "FAIL_CLOSED"
    )
    return ParitySummary(
        total_cells=total,
        counts=counts,
        supported_fraction=supported_k / total,
        supported_or_intentional_fraction=(supported_k + intentional_k) / total,
        unsupported_fraction=unsupported_k / total,
        unknown_fraction=unknown_k / total,
        supported_wilson_95ci=_wilson_ci(supported_k, total),
        per_surface=per_surface,
        per_client_version=per_client,
        unsupported_journeys=tuple(unsupported_journeys),
        capabilities_mismatches=tuple(mismatches),
        fail_closed_verdict=verdict,
    )


def run_parity_matrix(
    base_url: str,
    *,
    surfaces: Sequence[str] = FROZEN_SURFACES,
    client_versions: Sequence[str] = DEFAULT_CLIENT_VERSIONS,
    capabilities_endpoint: str = "/capabilities",
    timeout: float = 5.0,
    execution_scope: str | None = None,
) -> ParityMatrixReport:
    """Query /capabilities and execute the full frozen E-5 conformance matrix."""
    surfaces_t = tuple(surfaces)
    clients_t = tuple(client_versions)
    unknown_surfaces = [s for s in surfaces_t if s not in _SURFACE_PROBES]
    if unknown_surfaces:
        raise ValueError(f"Unrecognized surfaces requested: {unknown_surfaces}")

    caps_payload, caps_sha = fetch_capabilities(
        base_url, endpoint=capabilities_endpoint, timeout=timeout
    )
    inferred_scope = execution_scope or str(caps_payload.get("execution_scope", "local_mock_fixture"))
    live_prod_status = str(caps_payload.get("live_production_forge_status", "not_run"))

    cells: list[MatrixCell] = []
    idx = 0
    for surface in surfaces_t:
        probe_fn = _SURFACE_PROBES[surface]
        for client_version in clients_t:
            idx += 1
            run_tag = f"{_slug(client_version)}-{idx}"
            probes = tuple(probe_fn(base_url, client_version, run_tag, timeout))
            observed_status, contract, notes = classify_probes(probes)
            advertised = _advertised_for(caps_payload, surface, client_version)
            consistent = (advertised in _VOCAB_SET) and (advertised == observed_status.value)
            evidence_digest = _sha256_json(
                {
                    "surface": surface,
                    "client_version": client_version,
                    "status": observed_status.value,
                    "advertised_status": advertised,
                    "probes": [p.to_dict() for p in probes],
                }
            )
            cells.append(
                MatrixCell(
                    surface=surface,
                    client_version=client_version,
                    status=observed_status,
                    advertised_status=advertised,
                    capabilities_consistent=consistent,
                    error_contract=contract,
                    probes=probes,
                    notes=notes,
                    evidence_digest=evidence_digest,
                )
            )

    summary = summarize_cells(cells, surfaces_t, clients_t)
    return ParityMatrixReport(
        experiment_id="E-5",
        execution_scope=inferred_scope,
        live_production_forge_status=live_prod_status,
        base_url=base_url.rstrip("/"),
        capabilities_endpoint=capabilities_endpoint,
        capabilities_snapshot=caps_payload,
        capabilities_sha256=caps_sha,
        surfaces=surfaces_t,
        client_versions=clients_t,
        cells=tuple(cells),
        summary=summary,
        generated_at_utc=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run E-5 Forge Parity Matrix harness.")
    parser.add_argument("--base-url", help="Target forge base URL (e.g. http://127.0.0.1:8085)")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Start ephemeral local MockForgeServer and execute the frozen matrix.",
    )
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args(argv)

    if args.self_test:
        try:
            from .mock_forge import MockForgeServer
        except ImportError:
            from mock_forge import MockForgeServer

        with MockForgeServer() as server:
            report = run_parity_matrix(server.base_url, timeout=args.timeout)
    elif args.base_url:
        report = run_parity_matrix(args.base_url, timeout=args.timeout)
    else:
        parser.error("Specify --self-test or --base-url")
        return 2

    print(report.to_json() if args.format == "json" else report.to_markdown())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
