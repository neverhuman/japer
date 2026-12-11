#!/usr/bin/env python3
"""Self-contained stdlib HTTP mock Git forge fixture for Experiment E-5.

Implements a partial reference forge over ``http.server.ThreadingHTTPServer``
for local end-to-end verification of the E-5 compatibility matrix harness.
By default, hosted release creation/listing returns HTTP 501 Not Implemented
with zero side effects (no release and no Git tag created), GraphQL mutations
and outbound mirror pushes return HTTP 501 with REST route hints, and exact-head
merge enforcement rejects implicit incumbent merges with HTTP 409.

Scope boundary: this module is a deterministic local test fixture. Live
production forge execution remains ``not_run`` (``[EXPERIMENT NOT RUN]``).
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import secrets
import threading
import time
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import urlparse


@dataclass(frozen=True)
class MockForgeConfig:
    """Configuration toggles for the local E-5 mock forge HTTP server."""

    forge_id: str = "e05-local-mock-forge"
    forge_version: str = "0.1.0-fixture"
    releases_implemented: bool = False
    advertise_releases_supported_falsely: bool = False
    mirror_push_implemented: bool = False
    graphql_mutations_implemented: bool = False
    unknown_client_surface_pairs: tuple[tuple[str, str], ...] = (
        ("agent_scoped_tokens", "gh-cli/2.50.0"),
    )
    omit_capabilities_surfaces: tuple[str, ...] = ()
    webhook_hmac_secret: str = "e05-fixture-webhook-hmac-key"
    verbose: bool = False


def _deterministic_oid(seed: str) -> str:
    return hashlib.sha1(seed.encode("utf-8")).hexdigest()


@dataclass
class _ForgeState:
    config: MockForgeConfig
    lock: threading.Lock = field(default_factory=threading.Lock)
    repos: dict[str, dict[str, Any]] = field(default_factory=dict)
    tokens: dict[str, dict[str, Any]] = field(default_factory=dict)
    request_log: list[dict[str, Any]] = field(default_factory=list)
    _counter: int = 0

    def next_id(self) -> int:
        self._counter += 1
        return self._counter

    def build_capabilities_payload(self) -> dict[str, Any]:
        cfg = self.config
        releases_adv = (
            "supported"
            if (cfg.releases_implemented or cfg.advertise_releases_supported_falsely)
            else "unsupported"
        )
        graphql_adv = "supported" if cfg.graphql_mutations_implemented else "partial"
        webhooks_adv = "supported" if cfg.mirror_push_implemented else "partial"

        surfaces: dict[str, dict[str, Any]] = {
            "repo_crud": {
                "default_status": "supported",
                "client_overrides": {},
                "routes": [
                    "POST /api/v1/repos",
                    "GET /api/v1/repos/{owner}/{repo}",
                    "PATCH /api/v1/repos/{owner}/{repo}",
                    "DELETE /api/v1/repos/{owner}/{repo}",
                ],
                "error_contract": "201/200/204/404",
            },
            "branch_protection": {
                "default_status": "supported",
                "client_overrides": {},
                "routes": [
                    "PUT /api/v1/repos/{owner}/{repo}/branches/{branch}/protection",
                    "GET /api/v1/repos/{owner}/{repo}/branches/{branch}/protection",
                    "POST /api/v1/repos/{owner}/{repo}/branches/{branch}/direct-push",
                ],
                "error_contract": "200/403_branch_protected",
            },
            "exact_head_gate": {
                "default_status": "intentionally_different",
                "client_overrides": {"agent-sdk/1.0.0": "supported"},
                "routes": ["POST /api/v1/repos/{owner}/{repo}/pulls/{number}/merge"],
                "error_contract": "409_expected_head_sha_required_or_mismatch",
                "notes": (
                    "Requires exact expected_head_sha; incumbent implicit merges "
                    "without head pinning are intentionally refused with HTTP 409."
                ),
            },
            "pull_request_api": {
                "default_status": "supported",
                "client_overrides": {"gh-cli/2.50.0": "partial"},
                "routes": [
                    "POST /api/v1/repos/{owner}/{repo}/pulls",
                    "GET /api/v1/repos/{owner}/{repo}/pulls/{number}",
                    "PATCH /api/v1/repos/{owner}/{repo}/pulls/{number}",
                    "POST /api/v1/repos/{owner}/{repo}/pulls/{number}/reviews",
                ],
                "error_contract": "201/200/422_legacy_draft_payload",
            },
            "graphql_subset": {
                "default_status": graphql_adv,
                "client_overrides": {},
                "routes": ["POST /graphql"],
                "error_contract": "200_read_subset_501_mutations_with_rest_hint",
                "notes": (
                    "Read-only subset supported; unsupported mutations fail closed "
                    "with HTTP 501 and a REST route hint."
                ),
            },
            "releases_api": {
                "default_status": releases_adv,
                "client_overrides": {},
                "routes": [
                    "GET /api/v1/repos/{owner}/{repo}/releases",
                    "POST /api/v1/repos/{owner}/{repo}/releases",
                ],
                "error_contract": "501_not_implemented_zero_side_effects",
                "notes": (
                    "Hosted releases and uploaded release assets are not implemented; "
                    "Git tags remain pushable directly via Git."
                ),
            },
            "webhooks": {
                "default_status": webhooks_adv,
                "client_overrides": {},
                "routes": [
                    "POST /api/v1/repos/{owner}/{repo}/hooks",
                    "GET /api/v1/repos/{owner}/{repo}/hooks",
                    "POST /api/v1/repos/{owner}/{repo}/hooks/{id}/deliveries",
                    "POST /api/v1/repos/{owner}/{repo}/mirrors/push",
                ],
                "error_contract": "201/200_hmac_sha256_501_mirror_push",
            },
            "agent_scoped_tokens": {
                "default_status": "intentionally_different",
                "client_overrides": {
                    "agent-sdk/1.0.0": "supported",
                    "gh-cli/2.50.0": "unknown",
                },
                "routes": [
                    "POST /api/v1/tokens/agent",
                    "GET /api/v1/tokens/whoami",
                    "POST /api/v1/authorizations",
                ],
                "error_contract": "201/200/403_scope_or_classic_pat_refused",
            },
        }

        for surface_name, client_ver in cfg.unknown_client_surface_pairs:
            if surface_name in surfaces:
                surfaces[surface_name]["client_overrides"][client_ver] = "unknown"

        for omitted in cfg.omit_capabilities_surfaces:
            surfaces.pop(omitted, None)

        return {
            "forge_id": cfg.forge_id,
            "forge_version": cfg.forge_version,
            "api_version": "v1",
            "execution_scope": "local_mock_fixture",
            "live_production_forge_status": "not_run",
            "capabilities_schema_version": "1.0",
            "pinned_clients": ["gh-cli/2.65.0", "gh-cli/2.50.0", "agent-sdk/1.0.0"],
            "surfaces": surfaces,
        }


def _make_handler(state: _ForgeState) -> type[BaseHTTPRequestHandler]:
    class MockForgeHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args: Any) -> None:
            if state.config.verbose:
                super().log_message(format, *args)

        def _client_version(self) -> str:
            return self.headers.get("X-Client-Version", "unknown-client").strip()

        def _read_json(self) -> dict[str, Any]:
            length_hdr = self.headers.get("Content-Length")
            if not length_hdr:
                return {}
            length = int(length_hdr)
            if length <= 0:
                return {}
            raw = self.rfile.read(length)
            return json.loads(raw.decode("utf-8"))

        def _send_json(
            self,
            status: int,
            payload: dict[str, Any] | None,
            extra_headers: dict[str, str] | None = None,
        ) -> None:
            body = b"" if payload is None else json.dumps(payload, sort_keys=True).encode("utf-8")
            self.send_response(status)
            if payload is not None:
                self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            if extra_headers:
                for key, value in extra_headers.items():
                    self.send_header(key, value)
            self.end_headers()
            if body:
                self.wfile.write(body)

        def _record(self, method: str, path: str, status: int) -> None:
            state.request_log.append(
                {
                    "method": method,
                    "path": path,
                    "client_version": self._client_version(),
                    "status": status,
                    "ts": round(time.time(), 6),
                }
            )

        def _is_unknown_pair(self, surface: str) -> bool:
            return (surface, self._client_version()) in state.config.unknown_client_surface_pairs

        def _bearer_token(self) -> dict[str, Any] | None:
            auth = self.headers.get("Authorization", "")
            if not auth.startswith("Bearer "):
                return None
            tok = auth[len("Bearer ") :].strip()
            return state.tokens.get(tok)

        def _handle(self, method: str) -> None:
            parsed = urlparse(self.path)
            path = parsed.path.rstrip("/") or "/"
            parts = [p for p in path.split("/") if p]

            with state.lock:
                status, payload, extra = self._dispatch(method, path, parts)
                self._record(method, path, status)
            self._send_json(status, payload, extra_headers=extra)

        def _dispatch(
            self, method: str, path: str, parts: list[str]
        ) -> tuple[int, dict[str, Any] | None, dict[str, str] | None]:
            # Capabilities endpoint (primary and /api/v1 alias)
            if method == "GET" and path in ("/capabilities", "/api/v1/capabilities"):
                return 200, state.build_capabilities_payload(), None

            # GraphQL subset endpoint
            if method == "POST" and path == "/graphql":
                return self._handle_graphql()

            # Scoped agent tokens & legacy authorizations
            if path == "/api/v1/tokens/agent" and method == "POST":
                return self._handle_mint_agent_token()
            if path == "/api/v1/tokens/whoami" and method == "GET":
                return self._handle_whoami()
            if path == "/api/v1/authorizations" and method == "POST":
                return self._handle_legacy_pat()

            # Repository CRUD: /api/v1/repos
            if path == "/api/v1/repos" and method == "POST":
                return self._handle_create_repo()

            if len(parts) >= 5 and parts[:3] == ["api", "v1", "repos"]:
                owner, repo_name = parts[3], parts[4]
                repo_key = f"{owner}/{repo_name}"
                tail = parts[5:]

                if not tail:
                    if method == "GET":
                        return self._handle_get_repo(repo_key)
                    if method == "PATCH":
                        return self._handle_patch_repo(repo_key)
                    if method == "DELETE":
                        return self._handle_delete_repo(repo_key)

                # Hosted releases endpoint: /api/v1/repos/{owner}/{repo}/releases
                if tail == ["releases"] and method in ("GET", "POST"):
                    return self._handle_releases(method, repo_key)

                # Branch protection: /api/v1/repos/{owner}/{repo}/branches/{branch}/...
                if len(tail) == 3 and tail[0] == "branches":
                    branch, action = tail[1], tail[2]
                    if action == "protection" and method == "PUT":
                        return self._handle_put_protection(repo_key, branch)
                    if action == "protection" and method == "GET":
                        return self._handle_get_protection(repo_key, branch)
                    if action == "direct-push" and method == "POST":
                        return self._handle_direct_push(repo_key, branch)

                # Pull requests: /api/v1/repos/{owner}/{repo}/pulls...
                if tail and tail[0] == "pulls":
                    if len(tail) == 1 and method == "POST":
                        return self._handle_create_pr(repo_key)
                    if len(tail) == 2 and method == "GET":
                        return self._handle_get_pr(repo_key, tail[1])
                    if len(tail) == 2 and method == "PATCH":
                        return self._handle_patch_pr(repo_key, tail[1])
                    if len(tail) == 3 and tail[2] == "reviews" and method == "POST":
                        return self._handle_create_review(repo_key, tail[1])
                    if len(tail) == 3 and tail[2] == "merge" and method == "POST":
                        return self._handle_merge_pr(repo_key, tail[1])

                # Webhooks: /api/v1/repos/{owner}/{repo}/hooks...
                if tail and tail[0] == "hooks":
                    if len(tail) == 1 and method == "POST":
                        return self._handle_create_hook(repo_key)
                    if len(tail) == 1 and method == "GET":
                        return self._handle_list_hooks(repo_key)
                    if len(tail) == 3 and tail[2] == "deliveries" and method == "POST":
                        return self._handle_hook_delivery(repo_key, tail[1])

                # Outbound mirror push: /api/v1/repos/{owner}/{repo}/mirrors/push
                if tail == ["mirrors", "push"] and method == "POST":
                    return self._handle_mirror_push(repo_key)

            return 404, {"error": "not_found", "path": path}, None

        def _handle_create_repo(self) -> tuple[int, dict[str, Any], None]:
            body = self._read_json()
            owner = str(body.get("owner", "")).strip()
            name = str(body.get("name", "")).strip()
            if not owner or not name:
                return 422, {"error": "owner_and_name_required"}, None
            repo_key = f"{owner}/{name}"
            if repo_key in state.repos:
                return 409, {"error": "repository_already_exists", "repo": repo_key}, None
            default_branch = str(body.get("default_branch", "main"))
            init_sha = _deterministic_oid(f"{repo_key}:{default_branch}:init")
            repo = {
                "owner": owner,
                "name": name,
                "full_name": repo_key,
                "description": str(body.get("description", "")),
                "default_branch": default_branch,
                "branches": {default_branch: init_sha},
                "protections": {},
                "pulls": {},
                "hooks": {},
                "releases": [],
                "tags": [],
            }
            state.repos[repo_key] = repo
            return 201, self._public_repo(repo), None

        def _public_repo(self, repo: dict[str, Any]) -> dict[str, Any]:
            return {
                "owner": repo["owner"],
                "name": repo["name"],
                "full_name": repo["full_name"],
                "description": repo["description"],
                "default_branch": repo["default_branch"],
                "branches": dict(repo["branches"]),
                "protected_branches": sorted(repo["protections"].keys()),
                "releases_count": len(repo["releases"]),
                "tags": list(repo["tags"]),
            }

        def _handle_get_repo(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found", "repo": repo_key}, None
            return 200, self._public_repo(repo), None

        def _handle_patch_repo(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found", "repo": repo_key}, None
            body = self._read_json()
            if "description" in body:
                repo["description"] = str(body["description"])
            if "default_branch" in body:
                new_branch = str(body["default_branch"])
                repo["default_branch"] = new_branch
                repo["branches"].setdefault(
                    new_branch, _deterministic_oid(f"{repo_key}:{new_branch}:init")
                )
            return 200, self._public_repo(repo), None

        def _handle_delete_repo(self, repo_key: str) -> tuple[int, dict[str, Any] | None, None]:
            auth_hdr = self.headers.get("Authorization", "")
            if auth_hdr:
                tok_rec = self._bearer_token()
                if tok_rec is None:
                    return 401, {"error": "invalid_token"}, None
                if "repo:admin" not in tok_rec["scopes"]:
                    return (
                        403,
                        {
                            "error": "insufficient_scope",
                            "required_scope": "repo:admin",
                            "granted_scopes": list(tok_rec["scopes"]),
                        },
                        None,
                    )
            if repo_key not in state.repos:
                return 404, {"error": "repository_not_found", "repo": repo_key}, None
            del state.repos[repo_key]
            return 204, None, None

        def _handle_put_protection(self, repo_key: str, branch: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            body = self._read_json()
            rule = {
                "branch": branch,
                "required_reviews": int(body.get("required_reviews", 1)),
                "require_exact_head": bool(body.get("require_exact_head", True)),
                "block_direct_push": bool(body.get("block_direct_push", True)),
            }
            repo["protections"][branch] = rule
            return 200, rule, None

        def _handle_get_protection(self, repo_key: str, branch: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            rule = repo["protections"].get(branch)
            if rule is None:
                return 404, {"error": "branch_not_protected", "branch": branch}, None
            return 200, dict(rule), None

        def _handle_direct_push(self, repo_key: str, branch: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            rule = repo["protections"].get(branch)
            if rule and rule.get("block_direct_push"):
                return (
                    403,
                    {
                        "error": "branch_protected",
                        "branch": branch,
                        "message": "Direct pushes to protected branches are blocked.",
                    },
                    None,
                )
            body = self._read_json()
            new_sha = str(body.get("new_sha") or _deterministic_oid(f"{repo_key}:{branch}:{state.next_id()}"))
            repo["branches"][branch] = new_sha
            return 200, {"branch": branch, "head_sha": new_sha}, None

        def _handle_create_pr(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            body = self._read_json()
            pr_num = state.next_id()
            base = str(body.get("base", repo["default_branch"]))
            head = str(body.get("head", f"feature/pr-{pr_num}"))
            base_sha = repo["branches"].get(base)
            if base_sha is None:
                return 422, {"error": "unknown_base_branch", "base": base}, None
            pr = {
                "number": pr_num,
                "title": str(body.get("title", f"PR #{pr_num}")),
                "head": head,
                "base": base,
                "head_sha": _deterministic_oid(f"{repo_key}:pr:{pr_num}:{head}"),
                "base_sha": base_sha,
                "draft": bool(body.get("draft", False)),
                "state": "open",
                "checks_status": "passed",
                "reviews": [],
            }
            repo["pulls"][str(pr_num)] = pr
            return 201, dict(pr), None

        def _handle_get_pr(self, repo_key: str, number: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            pr = repo["pulls"].get(number)
            if pr is None:
                return 404, {"error": "pull_request_not_found"}, None
            return 200, dict(pr), None

        def _handle_patch_pr(self, repo_key: str, number: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            pr = repo["pulls"].get(number)
            if pr is None:
                return 404, {"error": "pull_request_not_found"}, None
            body = self._read_json()
            if self._client_version() == "gh-cli/2.50.0" and "ready_for_review" in body:
                return (
                    422,
                    {
                        "error": "legacy_draft_transition_unsupported",
                        "message": "Legacy ready_for_review field is not supported on this endpoint.",
                        "rest_route_hint": f"PATCH /api/v1/repos/{repo_key}/pulls/{number} with draft=false",
                    },
                    None,
                )
            if "draft" in body:
                pr["draft"] = bool(body["draft"])
            if "title" in body:
                pr["title"] = str(body["title"])
            return 200, dict(pr), None

        def _handle_create_review(self, repo_key: str, number: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            pr = repo["pulls"].get(number)
            if pr is None:
                return 404, {"error": "pull_request_not_found"}, None
            body = self._read_json()
            review = {
                "id": state.next_id(),
                "state": str(body.get("state", "COMMENTED")),
                "body": str(body.get("body", "")),
            }
            pr["reviews"].append(review)
            return 201, review, None

        def _handle_merge_pr(self, repo_key: str, number: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            pr = repo["pulls"].get(number)
            if pr is None:
                return 404, {"error": "pull_request_not_found"}, None
            body = self._read_json()
            base_branch = pr["base"]
            current_head = repo["branches"][base_branch]
            expected_head = body.get("expected_head_sha")
            if not expected_head:
                return (
                    409,
                    {
                        "error": "expected_head_sha_required",
                        "contract_classification": "intentionally_different",
                        "message": (
                            "Exact-head merge gate requires expected_head_sha; "
                            "incumbent implicit merge is intentionally disabled."
                        ),
                        "current_head_sha": current_head,
                    },
                    None,
                )
            if expected_head != current_head:
                return (
                    409,
                    {
                        "error": "head_sha_mismatch",
                        "expected_head_sha": expected_head,
                        "current_head_sha": current_head,
                    },
                    None,
                )
            new_head = _deterministic_oid(f"{repo_key}:merge:{number}:{current_head}:{pr['head_sha']}")
            repo["branches"][base_branch] = new_head
            pr["state"] = "merged"
            return 200, {"merged": True, "base": base_branch, "new_head_sha": new_head}, None

        def _handle_graphql(self) -> tuple[int, dict[str, Any], None]:
            body = self._read_json()
            query = str(body.get("query", "")).strip()
            q_lower = query.lower()
            if "mutation" in q_lower:
                if state.config.graphql_mutations_implemented:
                    return 200, {"data": {"mutationAccepted": True}}, None
                return (
                    501,
                    {
                        "error": "not_implemented",
                        "message": "GraphQL mutations are not implemented in this read-only subset.",
                        "rest_route_hint": "/api/v1/repos/{owner}/{repo}/pulls",
                    },
                    None,
                )
            if any(tok in q_lower for tok in ("repository", "pullrequest", "viewer")):
                return (
                    200,
                    {
                        "data": {
                            "repository": {
                                "name": "probe",
                                "defaultBranch": "main",
                                "readOnlySubset": True,
                            }
                        }
                    },
                    None,
                )
            return (
                501,
                {
                    "error": "not_implemented",
                    "message": "Query outside the documented read-only GraphQL subset.",
                    "rest_route_hint": "/api/v1/capabilities",
                },
                None,
            )

        def _handle_releases(self, method: str, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            if not state.config.releases_implemented:
                return (
                    501,
                    {
                        "error": "not_implemented",
                        "message": "Hosted release creation and asset storage are not implemented.",
                        "hint": "Push Git tags directly via git push origin <tag>.",
                        "created_release": False,
                        "created_tag": False,
                    },
                    None,
                )
            if method == "GET":
                return 200, {"releases": list(repo["releases"])}, None
            body = self._read_json()
            tag_name = str(body.get("tag_name", "")).strip()
            if not tag_name:
                return 422, {"error": "tag_name_required"}, None
            if tag_name in repo["tags"]:
                return 422, {"error": "tag_already_exists", "tag_name": tag_name}, None
            release = {
                "id": state.next_id(),
                "tag_name": tag_name,
                "name": str(body.get("name", tag_name)),
            }
            repo["releases"].append(release)
            repo["tags"].append(tag_name)
            return 201, release, None

        def _handle_create_hook(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            body = self._read_json()
            hook_id = str(state.next_id())
            signing_secret = str(body.get("secret") or state.config.webhook_hmac_secret)
            hook = {
                "id": hook_id,
                "url": str(body.get("url", "https://example.invalid/webhook")),
                "events": list(body.get("events", ["push", "pull_request"])),
                "active": True,
                "secret_configured": True,
                "_secret": signing_secret,
            }
            repo["hooks"][hook_id] = hook
            return 201, {k: v for k, v in hook.items() if not k.startswith("_")}, None

        def _handle_list_hooks(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            public_hooks = [
                {k: v for k, v in h.items() if not k.startswith("_")}
                for h in repo["hooks"].values()
            ]
            return 200, {"hooks": public_hooks}, None

        def _handle_hook_delivery(
            self, repo_key: str, hook_id: str
        ) -> tuple[int, dict[str, Any], dict[str, str] | None]:
            repo = state.repos.get(repo_key)
            if repo is None:
                return 404, {"error": "repository_not_found"}, None
            hook = repo["hooks"].get(hook_id)
            if hook is None:
                return 404, {"error": "hook_not_found"}, None
            payload_obj = {
                "event": "push",
                "repository": repo_key,
                "head_sha": repo["branches"][repo["default_branch"]],
            }
            payload_str = json.dumps(payload_obj, sort_keys=True, separators=(",", ":"))
            sig = hmac.new(
                str(hook["_secret"]).encode("utf-8"),
                payload_str.encode("utf-8"),
                hashlib.sha256,
            ).hexdigest()
            sig_hdr = f"sha256={sig}"
            return (
                200,
                {
                    "delivered": True,
                    "hook_id": hook_id,
                    "payload": payload_str,
                    "signature_header": sig_hdr,
                },
                {"X-Hub-Signature-256": sig_hdr},
            )

        def _handle_mirror_push(self, repo_key: str) -> tuple[int, dict[str, Any], None]:
            if repo_key not in state.repos:
                return 404, {"error": "repository_not_found"}, None
            if not state.config.mirror_push_implemented:
                return (
                    501,
                    {
                        "error": "not_implemented",
                        "message": "Outbound mirror push is marked not yet working.",
                        "rest_route_hint": "Use bare git clone --mirror and git bundle export.",
                    },
                    None,
                )
            return 200, {"mirrored": True, "repo": repo_key}, None

        def _handle_mint_agent_token(self) -> tuple[int, dict[str, Any], None]:
            if self._is_unknown_pair("agent_scoped_tokens"):
                return (
                    503,
                    {
                        "error": "indeterminate_unknown",
                        "message": "Client auth compatibility is unverified for this pinned version.",
                    },
                    None,
                )
            body = self._read_json()
            scopes = list(body.get("scopes", ["repo:read"]))
            ttl = int(body.get("ttl_seconds", 300))
            agent_id = str(body.get("agent_id", "agent-worker-01"))
            token_val = f"agt_{secrets.token_hex(16)}"
            rec = {
                "token": token_val,
                "principal_type": "agent",
                "agent_id": agent_id,
                "scopes": scopes,
                "ttl_seconds": ttl,
            }
            state.tokens[token_val] = rec
            return 201, dict(rec), None

        def _handle_whoami(self) -> tuple[int, dict[str, Any], None]:
            if self._is_unknown_pair("agent_scoped_tokens"):
                return (
                    503,
                    {
                        "error": "indeterminate_unknown",
                        "message": "Client auth compatibility is unverified for this pinned version.",
                    },
                    None,
                )
            tok_rec = self._bearer_token()
            if tok_rec is None:
                return 401, {"error": "unauthorized"}, None
            return (
                200,
                {
                    "principal_type": tok_rec["principal_type"],
                    "agent_id": tok_rec["agent_id"],
                    "scopes": list(tok_rec["scopes"]),
                    "ttl_seconds": tok_rec["ttl_seconds"],
                },
                None,
            )

        def _handle_legacy_pat(self) -> tuple[int, dict[str, Any], None]:
            if self._is_unknown_pair("agent_scoped_tokens"):
                return (
                    503,
                    {
                        "error": "indeterminate_unknown",
                        "message": "Legacy client auth handshake could not be classified.",
                    },
                    None,
                )
            return (
                403,
                {
                    "error": "classic_pat_disabled",
                    "contract_classification": "intentionally_different",
                    "message": (
                        "Unscoped classic PAT creation is intentionally disabled; "
                        "use POST /api/v1/tokens/agent for scoped agent credentials."
                    ),
                    "rest_route_hint": "/api/v1/tokens/agent",
                },
                None,
            )

        def do_GET(self) -> None:
            self._handle("GET")

        def do_POST(self) -> None:
            self._handle("POST")

        def do_PUT(self) -> None:
            self._handle("PUT")

        def do_PATCH(self) -> None:
            self._handle("PATCH")

        def do_DELETE(self) -> None:
            self._handle("DELETE")

    return MockForgeHandler


class MockForgeServer:
    """Context-managed local mock Git forge HTTP server bound to 127.0.0.1."""

    def __init__(
        self,
        config: MockForgeConfig | None = None,
        host: str = "127.0.0.1",
        port: int = 0,
    ) -> None:
        self.config = config or MockForgeConfig()
        self.host = host
        self.requested_port = port
        self._state = _ForgeState(config=self.config)
        self._httpd: ThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None

    @property
    def base_url(self) -> str:
        if self._httpd is None:
            raise RuntimeError("MockForgeServer is not running")
        host, port = self._httpd.server_address[:2]
        return f"http://{host}:{port}"

    @property
    def request_log(self) -> list[dict[str, Any]]:
        with self._state.lock:
            return list(self._state.request_log)

    def snapshot_repo(self, owner: str, repo: str) -> dict[str, Any] | None:
        with self._state.lock:
            rec = self._state.repos.get(f"{owner}/{repo}")
            if rec is None:
                return None
            return {
                "releases": list(rec["releases"]),
                "tags": list(rec["tags"]),
                "branches": dict(rec["branches"]),
                "pulls": dict(rec["pulls"]),
            }

    def start(self) -> "MockForgeServer":
        if self._httpd is not None:
            return self
        handler_cls = _make_handler(self._state)
        self._httpd = ThreadingHTTPServer((self.host, self.requested_port), handler_cls)
        self._httpd.daemon_threads = True
        self._thread = threading.Thread(
            target=self._httpd.serve_forever,
            kwargs={"poll_interval": 0.05},
            name="e05-mock-forge",
            daemon=True,
        )
        self._thread.start()
        return self

    def stop(self) -> None:
        if self._httpd is not None:
            self._httpd.shutdown()
            self._httpd.server_close()
            self._httpd = None
        if self._thread is not None:
            self._thread.join(timeout=2.0)
            self._thread = None

    def __enter__(self) -> "MockForgeServer":
        return self.start()

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.stop()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run local E-5 mock Git forge HTTP server.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8085)
    parser.add_argument("--enable-releases", action="store_true")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args(argv)

    cfg = MockForgeConfig(
        releases_implemented=args.enable_releases,
        verbose=args.verbose,
    )
    server = MockForgeServer(config=cfg, host=args.host, port=args.port)
    server.start()
    print(f"E-5 mock forge listening at {server.base_url} (Ctrl+C to stop)")
    try:
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        server.stop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
