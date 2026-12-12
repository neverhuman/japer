"""Typed domain models, enums, and errors for the HookRelay webhook scheduler."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class WebhookError(Exception):
    """Base exception for all HookRelay webhook scheduler errors."""


class ValidationError(WebhookError):
    """Raised when a scheduler input payload violates schema invariants."""


class EndpointConfigError(WebhookError):
    """Raised when a delivery references an unconfigured webhook endpoint."""


class DeliveryAction(str, Enum):
    """Outcome action assigned to a webhook delivery attempt."""

    DELIVERED = "delivered"
    RETRY_SCHEDULED = "retry_scheduled"
    RATE_LIMITED = "rate_limited"
    CIRCUIT_BLOCKED = "circuit_blocked"
    DEAD_LETTERED = "dead_lettered"


class CircuitState(str, Enum):
    """Circuit-breaker state machine values."""

    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


@dataclass(frozen=True)
class RetryDecision:
    """Retry eligibility and computed backoff delay."""

    should_retry: bool
    delay_ms: int
    reason: str


@dataclass(frozen=True)
class RateLimitDecision:
    """Token-bucket admission decision and wait time."""

    allowed: bool
    delay_ms: int
    reason: str


@dataclass(frozen=True)
class CircuitCheck:
    """Circuit-breaker admission decision for a delivery attempt."""

    allowed: bool
    reason: str
    retry_after_epoch: int | None = None


@dataclass(frozen=True)
class VerificationResult:
    """Inbound webhook HMAC signature verification result."""

    valid: bool
    reason: str
