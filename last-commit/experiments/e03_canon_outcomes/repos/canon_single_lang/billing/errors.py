"""Explicit error taxonomy for the MeterFlow billing engine."""
from __future__ import annotations


class BillingError(Exception):
    """Base error for all MeterFlow billing domain failures."""


class ValidationError(BillingError):
    """Raised when a billing request payload violates schema invariants."""


class PricingConfigError(BillingError):
    """Raised when a metric's pricing catalog definition is missing or invalid."""
