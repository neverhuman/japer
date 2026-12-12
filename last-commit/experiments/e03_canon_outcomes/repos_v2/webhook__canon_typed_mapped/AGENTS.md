# AGENTS.md — HookRelay Webhook Delivery & Retry Scheduler

This repository implements the HookRelay deterministic webhook dispatch,
HMAC signing, exponential backoff, token-bucket rate limiting, circuit-breaker,
and dead-letter queue scheduler in strictly typed Python modules.

## Control Maps

- Ownership & routing map: `agent/owner-map.json`
- Verification test map: `agent/test-map.json`

## Pipeline Architecture

```text
cli.py (stdin/--input JSON entrypoint)
  └─ webhook/pipeline.py (cycle orchestration & state assembly)
       ├─ 1. webhook/circuit_breaker.py (closed/open/half-open admission & transitions)
       ├─ 2. webhook/rate_limit.py      (per-endpoint token-bucket refill & consumption)
       ├─ 3. webhook/signing.py         (canonical JSON & HMAC-SHA256 signing/verification)
       ├─ 4. webhook/backoff.py         (exponential retry delay & retry budget checks)
       └─ 5. webhook/dead_letter.py     (dead-letter enqueueing & replay selection)
```

## Module Index

| File | Responsibility | Key Symbols |
| ---- | -------------- | ----------- |
| `cli.py` | JSON stdin/`--input` CLI entrypoint | `main`, `run_scheduler` |
| `webhook/models.py` | Frozen dataclasses, enums, domain errors | `WebhookError`, `ValidationError`, `EndpointConfigError`, `DeliveryAction`, `CircuitState`, `RetryDecision`, `RateLimitDecision`, `CircuitCheck`, `VerificationResult` |
| `webhook/signing.py` | Canonical JSON & HMAC-SHA256 signing/verification | `canonical_payload_json`, `compute_hmac_hex`, `build_signature_header`, `verify_signature` |
| `webhook/backoff.py` | Exponential retry delay & retry budget checks | `compute_backoff_delay_ms`, `decide_retry` |
| `webhook/rate_limit.py` | Token-bucket rate limiter | `refill_and_consume` |
| `webhook/circuit_breaker.py` | Endpoint circuit-breaker state machine | `check_circuit`, `record_outcome` |
| `webhook/dead_letter.py` | Dead-letter queue storage & replay selection | `enqueue_dead_letter`, `select_replayable` |
| `webhook/pipeline.py` | Top-level dispatch cycle orchestration | `process_delivery_cycle` |

## Invariants & Verification

- Execution is 100% deterministic from `now_epoch` and input state (never call wall-clock time or unseeded randomness).
- Keep `endpoints_state` keys sorted alphabetically by endpoint ID.
- Run the full verification lane from repository root before submitting edits:

```bash
pytest -q
```
