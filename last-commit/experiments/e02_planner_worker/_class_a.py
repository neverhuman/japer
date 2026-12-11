"""Class A (`feature_contract`) parent work orders for E-2 (E2-01..E2-04).

Each order specifies a 4-module Python pipeline with strict cross-module
interface contracts, starter skeletons, complete reference implementations,
visible smoke tests, and sealed integration tests.
"""
from __future__ import annotations

from typing import Any

# =============================================================================
# E2-01: Multi-Currency Double-Entry Ledger Reconciler
# =============================================================================

_E2_01_CONTRACT = """\
# Parent Order E2-01: Multi-Currency Double-Entry Ledger Reconciler

## Goal
Implement a deterministic 4-module financial ledger reconciliation pipeline that
parses CSV ledger entries and JSONL bank statement lines, reconciles them across
currencies with duplicate detection and FX tolerance support, and produces a
canonical summary and SHA-256 signed audit report.

## Modules & Cross-Module Contracts

### 1. `models.py`
- `DiscrepancyCode(str, Enum)` with values:
  - `MISSING_IN_STATEMENT = "MISSING_IN_STATEMENT"`
  - `MISSING_IN_LEDGER = "MISSING_IN_LEDGER"`
  - `AMOUNT_MISMATCH = "AMOUNT_MISMATCH"`
  - `CURRENCY_MISMATCH = "CURRENCY_MISMATCH"`
  - `DUPLICATE_REF = "DUPLICATE_REF"`
- `Money(amount_minor: int, currency: str)` (frozen dataclass):
  - `amount_minor` must be an `int` (and NOT `bool`), else raise `TypeError`.
  - `currency` is stripped and uppercased; must be exactly 3 ASCII letters, else `ValueError`.
  - Support `+`, `-`, unary `-` on `Money`; cross-currency `+`/`-` raises `ValueError`.
- `LedgerEntry(ref_id: str, account: str, direction: str, money: Money)` (frozen dataclass):
  - `ref_id` and `account` must be non-empty stripped strings (`ValueError`).
  - `direction` is stripped and uppercased; must be `"CREDIT"` or `"DEBIT"` (`ValueError`).
  - `money.amount_minor` must be strictly `> 0` (`ValueError`).
  - Property `signed_minor -> int`: `+money.amount_minor` for `"CREDIT"`, `-money.amount_minor` for `"DEBIT"`.
- `StatementLine(ref_id: str, signed_minor: int, currency: str, memo: str = "")` (frozen dataclass):
  - `ref_id` non-empty stripped string; `signed_minor` must be non-zero `int` (not `bool`); `currency` 3 ASCII letters uppercased.
- `Discrepancy(code: DiscrepancyCode, ref_id: str, detail: str, ledger_minor: int | None = None, statement_minor: int | None = None, currency: str | None = None)` (frozen dataclass).
- `MatchedPair(ref_id: str, ledger_minor: int, ledger_currency: str, statement_minor: int, statement_currency: str, fx_converted: bool = False, fx_variance_minor: int = 0)` (frozen dataclass).
- `ReconciliationReport(matched: list[MatchedPair], discrepancies: list[Discrepancy], ledger_net_by_currency: dict[str, int], statement_net_by_currency: dict[str, int], unmatched_ledger_refs: list[str], unmatched_statement_refs: list[str])`:
  - Property `is_clean -> bool`: `len(self.discrepancies) == 0`.

### 2. `parser.py`
- `ParseError(ValueError)` with attributes `line_no: int` and `detail: str`.
- `parse_ledger_csv(text: str) -> list[LedgerEntry]`:
  - Ignore blank lines and comment lines (stripped line starts with `#`).
  - First non-blank, non-comment line must be exact header `ref_id,account,direction,amount_minor,currency` (whitespace around column names stripped). Missing/wrong header raises `ParseError`.
  - Each data row must have exactly 5 fields; `amount_minor` must parse strictly as base-10 int (reject floats like `"12.34"`). Any validation error raises `ParseError(line_no, detail)` with 1-based physical line number.
- `parse_statement_jsonl(text: str) -> list[StatementLine]`:
  - Ignore blank lines and `#` comment lines.
  - Each line must be a JSON object containing `ref_id`, `signed_minor` (JSON integer, not bool/float), `currency`, and optional `memo` (default `""`). Any error raises `ParseError(line_no, detail)`.

### 3. `reconciler.py`
- `reconcile(ledger: Sequence[LedgerEntry], statement: Sequence[StatementLine], *, fx_rates: dict[tuple[str, str], float] | None = None, tolerance_minor: int = 0) -> ReconciliationReport`:
  - `tolerance_minor < 0` raises `ValueError`.
  - `ledger_net_by_currency` and `statement_net_by_currency` sum `signed_minor` across ALL input records (including duplicates) grouped by uppercase currency, keys sorted alphabetically.
  - Duplicate detection: if a `ref_id` appears more than once in `ledger` OR more than once in `statement`, emit ONE `Discrepancy(code=DiscrepancyCode.DUPLICATE_REF, ref_id=ref_id, ...)` and exclude that `ref_id` from 1-to-1 matching and unmatched lists.
  - For unique `ref_id`s in sorted order:
    - Present only in ledger -> `MISSING_IN_STATEMENT`, append `ref_id` to `unmatched_ledger_refs`.
    - Present only in statement -> `MISSING_IN_LEDGER`, append `ref_id` to `unmatched_statement_refs`.
    - Present in both with same currency: `variance = stmt.signed_minor - entry.signed_minor`. If `abs(variance) <= tolerance_minor`, record `MatchedPair(..., fx_converted=False, fx_variance_minor=variance)`. Otherwise emit `AMOUNT_MISMATCH`.
    - Present in both with different currencies: look up `(entry.money.currency, stmt.currency)` in normalized uppercase `fx_rates`. If absent, emit `CURRENCY_MISMATCH`. If present, compute `expected = round(entry.signed_minor * rate)` (Python half-even rounding) and `variance = stmt.signed_minor - expected`. If `abs(variance) <= tolerance_minor`, record `MatchedPair(..., fx_converted=True, fx_variance_minor=variance)`. Otherwise emit `AMOUNT_MISMATCH`.
  - Sort `matched` by `ref_id`, `discrepancies` by `(ref_id, code.value)`, `unmatched_ledger_refs` and `unmatched_statement_refs` alphabetically.

### 4. `reporter.py`
- `render_summary(report: ReconciliationReport) -> dict`:
  - Returns JSON-serializable dict with keys:
    `is_clean`, `matched_count`, `fx_matched_count`, `discrepancy_count`, `discrepancies_by_code` (sorted dict containing only codes with count > 0, keyed by string code value), `ledger_net_by_currency`, `statement_net_by_currency`, `unmatched_ledger_refs`, `unmatched_statement_refs`, and `digest` (SHA-256 hex digest of canonical JSON `sort_keys=True, separators=(",", ":")` of all keys EXCEPT `digest`).
- `render_audit_lines(report: ReconciliationReport) -> list[str]`:
  - One line per matched pair sorted by `ref_id`:
    `MATCH ref={ref_id} ledger={ledger_minor}{ledger_currency} stmt={statement_minor}{statement_currency} fx={yes|no} var={fx_variance_minor}`
  - One line per discrepancy sorted by `(ref_id, code.value)`:
    `DISCREPANCY code={code.value} ref={ref_id} detail={detail}`
  - Final line: `DIGEST {digest}` matching `render_summary(report)["digest"]`.

## Non-Goals
- Do not add external dependencies (stdlib only).
- Do not perform live FX network lookups or file I/O inside `reconciler.py`.

## Starter Files
- `models.py`
- `parser.py`
- `reconciler.py`
- `reporter.py`
"""

_E2_01_STARTER = {
    "models.py": '''"""Domain value objects for multi-currency ledger reconciliation."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class DiscrepancyCode(str, Enum):
    MISSING_IN_STATEMENT = "MISSING_IN_STATEMENT"
    MISSING_IN_LEDGER = "MISSING_IN_LEDGER"
    AMOUNT_MISMATCH = "AMOUNT_MISMATCH"
    CURRENCY_MISMATCH = "CURRENCY_MISMATCH"
    DUPLICATE_REF = "DUPLICATE_REF"


@dataclass(frozen=True)
class Money:
    amount_minor: int
    currency: str


@dataclass(frozen=True)
class LedgerEntry:
    ref_id: str
    account: str
    direction: str
    money: Money

    @property
    def signed_minor(self) -> int:
        raise NotImplementedError


@dataclass(frozen=True)
class StatementLine:
    ref_id: str
    signed_minor: int
    currency: str
    memo: str = ""


@dataclass(frozen=True)
class Discrepancy:
    code: DiscrepancyCode
    ref_id: str
    detail: str
    ledger_minor: int | None = None
    statement_minor: int | None = None
    currency: str | None = None


@dataclass(frozen=True)
class MatchedPair:
    ref_id: str
    ledger_minor: int
    ledger_currency: str
    statement_minor: int
    statement_currency: str
    fx_converted: bool = False
    fx_variance_minor: int = 0


@dataclass
class ReconciliationReport:
    matched: list[MatchedPair]
    discrepancies: list[Discrepancy]
    ledger_net_by_currency: dict[str, int]
    statement_net_by_currency: dict[str, int]
    unmatched_ledger_refs: list[str]
    unmatched_statement_refs: list[str]

    @property
    def is_clean(self) -> bool:
        raise NotImplementedError
''',
    "parser.py": '''"""CSV ledger and JSONL statement parsers."""
from __future__ import annotations

from models import LedgerEntry, StatementLine


class ParseError(ValueError):
    def __init__(self, line_no: int, detail: str) -> None:
        self.line_no = line_no
        self.detail = detail
        super().__init__(f"line {line_no}: {detail}")


def parse_ledger_csv(text: str) -> list[LedgerEntry]:
    raise NotImplementedError


def parse_statement_jsonl(text: str) -> list[StatementLine]:
    raise NotImplementedError
''',
    "reconciler.py": '''"""Cross-currency ledger reconciliation engine."""
from __future__ import annotations

from typing import Sequence

from models import LedgerEntry, ReconciliationReport, StatementLine


def reconcile(
    ledger: Sequence[LedgerEntry],
    statement: Sequence[StatementLine],
    *,
    fx_rates: dict[tuple[str, str], float] | None = None,
    tolerance_minor: int = 0,
) -> ReconciliationReport:
    raise NotImplementedError
''',
    "reporter.py": '''"""Canonical summary and audit-line renderer."""
from __future__ import annotations

from models import ReconciliationReport


def render_summary(report: ReconciliationReport) -> dict:
    raise NotImplementedError


def render_audit_lines(report: ReconciliationReport) -> list[str]:
    raise NotImplementedError
''',
}

_E2_01_REFERENCE = {
    "models.py": '''"""Domain value objects for multi-currency ledger reconciliation."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


def _normalize_currency(currency: str) -> str:
    if not isinstance(currency, str):
        raise ValueError("currency must be a string")
    norm = currency.strip().upper()
    if len(norm) != 3 or not norm.isascii() or not norm.isalpha():
        raise ValueError(f"invalid ISO currency code: {currency!r}")
    return norm


def _check_int(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    return value


class DiscrepancyCode(str, Enum):
    MISSING_IN_STATEMENT = "MISSING_IN_STATEMENT"
    MISSING_IN_LEDGER = "MISSING_IN_LEDGER"
    AMOUNT_MISMATCH = "AMOUNT_MISMATCH"
    CURRENCY_MISMATCH = "CURRENCY_MISMATCH"
    DUPLICATE_REF = "DUPLICATE_REF"


@dataclass(frozen=True)
class Money:
    amount_minor: int
    currency: str

    def __post_init__(self) -> None:
        _check_int(self.amount_minor, "amount_minor")
        object.__setattr__(self, "currency", _normalize_currency(self.currency))

    def __add__(self, other: Money) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money(self.amount_minor + other.amount_minor, self.currency)

    def __sub__(self, other: Money) -> Money:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"currency mismatch: {self.currency} vs {other.currency}")
        return Money(self.amount_minor - other.amount_minor, self.currency)

    def __neg__(self) -> Money:
        return Money(-self.amount_minor, self.currency)


@dataclass(frozen=True)
class LedgerEntry:
    ref_id: str
    account: str
    direction: str
    money: Money

    def __post_init__(self) -> None:
        if not isinstance(self.ref_id, str) or not self.ref_id.strip():
            raise ValueError("ref_id must be a non-empty string")
        if not isinstance(self.account, str) or not self.account.strip():
            raise ValueError("account must be a non-empty string")
        if not isinstance(self.direction, str):
            raise ValueError("direction must be a string")
        norm_dir = self.direction.strip().upper()
        if norm_dir not in ("CREDIT", "DEBIT"):
            raise ValueError(f"invalid direction: {self.direction!r}")
        if not isinstance(self.money, Money):
            raise TypeError("money must be a Money instance")
        if self.money.amount_minor <= 0:
            raise ValueError("ledger entry amount_minor must be > 0")
        object.__setattr__(self, "ref_id", self.ref_id.strip())
        object.__setattr__(self, "account", self.account.strip())
        object.__setattr__(self, "direction", norm_dir)

    @property
    def signed_minor(self) -> int:
        return self.money.amount_minor if self.direction == "CREDIT" else -self.money.amount_minor


@dataclass(frozen=True)
class StatementLine:
    ref_id: str
    signed_minor: int
    currency: str
    memo: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.ref_id, str) or not self.ref_id.strip():
            raise ValueError("ref_id must be a non-empty string")
        _check_int(self.signed_minor, "signed_minor")
        if self.signed_minor == 0:
            raise ValueError("signed_minor must be non-zero")
        if not isinstance(self.memo, str):
            raise ValueError("memo must be a string")
        object.__setattr__(self, "ref_id", self.ref_id.strip())
        object.__setattr__(self, "currency", _normalize_currency(self.currency))


@dataclass(frozen=True)
class Discrepancy:
    code: DiscrepancyCode
    ref_id: str
    detail: str
    ledger_minor: int | None = None
    statement_minor: int | None = None
    currency: str | None = None


@dataclass(frozen=True)
class MatchedPair:
    ref_id: str
    ledger_minor: int
    ledger_currency: str
    statement_minor: int
    statement_currency: str
    fx_converted: bool = False
    fx_variance_minor: int = 0


@dataclass
class ReconciliationReport:
    matched: list[MatchedPair]
    discrepancies: list[Discrepancy]
    ledger_net_by_currency: dict[str, int]
    statement_net_by_currency: dict[str, int]
    unmatched_ledger_refs: list[str]
    unmatched_statement_refs: list[str]

    @property
    def is_clean(self) -> bool:
        return len(self.discrepancies) == 0
''',
    "parser.py": '''"""CSV ledger and JSONL statement parsers."""
from __future__ import annotations

import csv
import json
from io import StringIO

from models import LedgerEntry, Money, StatementLine

EXPECTED_HEADER = ["ref_id", "account", "direction", "amount_minor", "currency"]


class ParseError(ValueError):
    def __init__(self, line_no: int, detail: str) -> None:
        self.line_no = line_no
        self.detail = detail
        super().__init__(f"line {line_no}: {detail}")


def _parse_strict_int(raw: str, line_no: int, field: str) -> int:
    s = raw.strip()
    if not s:
        raise ParseError(line_no, f"empty integer field {field}")
    try:
        if "." in s or "e" in s.lower():
            raise ValueError("non-integer")
        return int(s, 10)
    except ValueError as exc:
        raise ParseError(line_no, f"invalid integer for {field}: {raw!r}") from exc


def parse_ledger_csv(text: str) -> list[LedgerEntry]:
    entries: list[LedgerEntry] = []
    header_seen = False
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        row = [cell.strip() for cell in next(csv.reader(StringIO(raw_line)))]
        if not header_seen:
            if row != EXPECTED_HEADER:
                raise ParseError(line_no, f"invalid header: {row!r}")
            header_seen = True
            continue
        if len(row) != 5:
            raise ParseError(line_no, f"expected 5 columns, got {len(row)}")
        ref_id, account, direction, amount_raw, currency = row
        amount_minor = _parse_strict_int(amount_raw, line_no, "amount_minor")
        try:
            entry = LedgerEntry(
                ref_id=ref_id,
                account=account,
                direction=direction,
                money=Money(amount_minor, currency),
            )
        except (TypeError, ValueError) as exc:
            raise ParseError(line_no, str(exc)) from exc
        entries.append(entry)
    if not header_seen:
        raise ParseError(1, "missing CSV header")
    return entries


def parse_statement_jsonl(text: str) -> list[StatementLine]:
    lines: list[StatementLine] = []
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError as exc:
            raise ParseError(line_no, f"invalid JSON: {exc.msg}") from exc
        if not isinstance(obj, dict):
            raise ParseError(line_no, "expected JSON object")
        for req in ("ref_id", "signed_minor", "currency"):
            if req not in obj:
                raise ParseError(line_no, f"missing required field {req!r}")
        memo = obj.get("memo", "")
        try:
            stmt = StatementLine(
                ref_id=obj["ref_id"],
                signed_minor=obj["signed_minor"],
                currency=obj["currency"],
                memo=memo,
            )
        except (TypeError, ValueError) as exc:
            raise ParseError(line_no, str(exc)) from exc
        lines.append(stmt)
    return lines
''',
    "reconciler.py": '''"""Cross-currency ledger reconciliation engine."""
from __future__ import annotations

from collections import Counter, defaultdict
from typing import Sequence

from models import (
    Discrepancy,
    DiscrepancyCode,
    LedgerEntry,
    MatchedPair,
    ReconciliationReport,
    StatementLine,
)


def reconcile(
    ledger: Sequence[LedgerEntry],
    statement: Sequence[StatementLine],
    *,
    fx_rates: dict[tuple[str, str], float] | None = None,
    tolerance_minor: int = 0,
) -> ReconciliationReport:
    if isinstance(tolerance_minor, bool) or not isinstance(tolerance_minor, int) or tolerance_minor < 0:
        raise ValueError("tolerance_minor must be a non-negative integer")

    norm_fx: dict[tuple[str, str], float] = {}
    if fx_rates:
        for (src, dst), rate in fx_rates.items():
            norm_fx[(src.strip().upper(), dst.strip().upper())] = float(rate)

    ledger_net: dict[str, int] = defaultdict(int)
    for entry in ledger:
        ledger_net[entry.money.currency] += entry.signed_minor

    statement_net: dict[str, int] = defaultdict(int)
    for stmt in statement:
        statement_net[stmt.currency] += stmt.signed_minor

    ledger_counts = Counter(e.ref_id for e in ledger)
    stmt_counts = Counter(s.ref_id for s in statement)
    dup_refs = {ref for ref, cnt in ledger_counts.items() if cnt > 1} | {
        ref for ref, cnt in stmt_counts.items() if cnt > 1
    }

    discrepancies: list[Discrepancy] = []
    for ref in sorted(dup_refs):
        discrepancies.append(
            Discrepancy(
                code=DiscrepancyCode.DUPLICATE_REF,
                ref_id=ref,
                detail=f"duplicate ref_id (ledger={ledger_counts[ref]}, statement={stmt_counts[ref]})",
            )
        )

    ledger_map = {e.ref_id: e for e in ledger if e.ref_id not in dup_refs}
    stmt_map = {s.ref_id: s for s in statement if s.ref_id not in dup_refs}

    matched: list[MatchedPair] = []
    unmatched_ledger_refs: list[str] = []
    unmatched_statement_refs: list[str] = []

    all_refs = sorted(set(ledger_map) | set(stmt_map))
    for ref in all_refs:
        entry = ledger_map.get(ref)
        stmt = stmt_map.get(ref)
        if entry is not None and stmt is None:
            unmatched_ledger_refs.append(ref)
            discrepancies.append(
                Discrepancy(
                    code=DiscrepancyCode.MISSING_IN_STATEMENT,
                    ref_id=ref,
                    detail="present in ledger only",
                    ledger_minor=entry.signed_minor,
                    currency=entry.money.currency,
                )
            )
            continue
        if stmt is not None and entry is None:
            unmatched_statement_refs.append(ref)
            discrepancies.append(
                Discrepancy(
                    code=DiscrepancyCode.MISSING_IN_LEDGER,
                    ref_id=ref,
                    detail="present in statement only",
                    statement_minor=stmt.signed_minor,
                    currency=stmt.currency,
                )
            )
            continue

        assert entry is not None and stmt is not None
        if entry.money.currency == stmt.currency:
            variance = stmt.signed_minor - entry.signed_minor
            if abs(variance) <= tolerance_minor:
                matched.append(
                    MatchedPair(
                        ref_id=ref,
                        ledger_minor=entry.signed_minor,
                        ledger_currency=entry.money.currency,
                        statement_minor=stmt.signed_minor,
                        statement_currency=stmt.currency,
                        fx_converted=False,
                        fx_variance_minor=variance,
                    )
                )
            else:
                discrepancies.append(
                    Discrepancy(
                        code=DiscrepancyCode.AMOUNT_MISMATCH,
                        ref_id=ref,
                        detail=f"ledger={entry.signed_minor} vs statement={stmt.signed_minor}",
                        ledger_minor=entry.signed_minor,
                        statement_minor=stmt.signed_minor,
                        currency=entry.money.currency,
                    )
                )
        else:
            rate = norm_fx.get((entry.money.currency, stmt.currency))
            if rate is None:
                discrepancies.append(
                    Discrepancy(
                        code=DiscrepancyCode.CURRENCY_MISMATCH,
                        ref_id=ref,
                        detail=f"no FX rate for {entry.money.currency}->{stmt.currency}",
                        ledger_minor=entry.signed_minor,
                        statement_minor=stmt.signed_minor,
                        currency=f"{entry.money.currency}/{stmt.currency}",
                    )
                )
            else:
                expected = round(entry.signed_minor * rate)
                variance = stmt.signed_minor - expected
                if abs(variance) <= tolerance_minor:
                    matched.append(
                        MatchedPair(
                            ref_id=ref,
                            ledger_minor=entry.signed_minor,
                            ledger_currency=entry.money.currency,
                            statement_minor=stmt.signed_minor,
                            statement_currency=stmt.currency,
                            fx_converted=True,
                            fx_variance_minor=variance,
                        )
                    )
                else:
                    discrepancies.append(
                        Discrepancy(
                            code=DiscrepancyCode.AMOUNT_MISMATCH,
                            ref_id=ref,
                            detail=f"fx expected={expected} vs statement={stmt.signed_minor}",
                            ledger_minor=entry.signed_minor,
                            statement_minor=stmt.signed_minor,
                            currency=stmt.currency,
                        )
                    )

    matched.sort(key=lambda m: m.ref_id)
    discrepancies.sort(key=lambda d: (d.ref_id, d.code.value))
    unmatched_ledger_refs.sort()
    unmatched_statement_refs.sort()

    return ReconciliationReport(
        matched=matched,
        discrepancies=discrepancies,
        ledger_net_by_currency=dict(sorted(ledger_net.items())),
        statement_net_by_currency=dict(sorted(statement_net.items())),
        unmatched_ledger_refs=unmatched_ledger_refs,
        unmatched_statement_refs=unmatched_statement_refs,
    )
''',
    "reporter.py": '''"""Canonical summary and audit-line renderer."""
from __future__ import annotations

import hashlib
import json
from collections import Counter

from models import ReconciliationReport


def render_summary(report: ReconciliationReport) -> dict:
    code_counts = Counter(d.code.value for d in report.discrepancies)
    payload = {
        "is_clean": report.is_clean,
        "matched_count": len(report.matched),
        "fx_matched_count": sum(1 for m in report.matched if m.fx_converted),
        "discrepancy_count": len(report.discrepancies),
        "discrepancies_by_code": dict(sorted(code_counts.items())),
        "ledger_net_by_currency": dict(sorted(report.ledger_net_by_currency.items())),
        "statement_net_by_currency": dict(sorted(report.statement_net_by_currency.items())),
        "unmatched_ledger_refs": sorted(report.unmatched_ledger_refs),
        "unmatched_statement_refs": sorted(report.unmatched_statement_refs),
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    payload["digest"] = digest
    return payload


def render_audit_lines(report: ReconciliationReport) -> list[str]:
    summary = render_summary(report)
    lines: list[str] = []
    for m in sorted(report.matched, key=lambda x: x.ref_id):
        fx_flag = "yes" if m.fx_converted else "no"
        lines.append(
            f"MATCH ref={m.ref_id} ledger={m.ledger_minor}{m.ledger_currency} "
            f"stmt={m.statement_minor}{m.statement_currency} fx={fx_flag} var={m.fx_variance_minor}"
        )
    for d in sorted(report.discrepancies, key=lambda x: (x.ref_id, x.code.value)):
        lines.append(f"DISCREPANCY code={d.code.value} ref={d.ref_id} detail={d.detail}")
    lines.append(f"DIGEST {summary['digest']}")
    return lines
''',
}

_E2_01_VISIBLE_TESTS = '''from parser import parse_ledger_csv, parse_statement_jsonl
from reconciler import reconcile
from reporter import render_summary


def test_basic_clean_reconciliation():
    csv_text = """
    ref_id,account,direction,amount_minor,currency
    TX-1,cash,CREDIT,1000,usd
    TX-2,fees,DEBIT,250,USD
    """
    jsonl_text = """
    {"ref_id": "TX-1", "signed_minor": 1000, "currency": "USD"}
    {"ref_id": "TX-2", "signed_minor": -250, "currency": "USD"}
    """
    ledger = parse_ledger_csv(csv_text)
    stmt = parse_statement_jsonl(jsonl_text)
    report = reconcile(ledger, stmt)
    assert report.is_clean is True
    summary = render_summary(report)
    assert summary["matched_count"] == 2
    assert summary["ledger_net_by_currency"] == {"USD": 750}
'''

_E2_01_SEALED_TESTS = '''import hashlib
import json
import pytest

from models import DiscrepancyCode, LedgerEntry, Money, StatementLine
from parser import ParseError, parse_ledger_csv, parse_statement_jsonl
from reconciler import reconcile
from reporter import render_audit_lines, render_summary


def test_money_and_entry_validation():
    m1 = Money(500, " usd ")
    m2 = Money(200, "USD")
    assert (m1 + m2) == Money(700, "USD")
    assert (m1 - m2) == Money(300, "USD")
    assert (-m2) == Money(-200, "USD")
    with pytest.raises(TypeError):
        Money(True, "USD")
    with pytest.raises(TypeError):
        Money(12.5, "USD")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        Money(100, "US")
    with pytest.raises(ValueError):
        _ = Money(100, "USD") + Money(100, "EUR")
    with pytest.raises(ValueError):
        LedgerEntry("R1", "acct", "DEBIT", Money(0, "USD"))
    with pytest.raises(ValueError):
        StatementLine("R1", 0, "USD")


def test_parser_strictness_and_comments():
    csv_text = """
    # leading comment
    ref_id, account, direction, amount_minor, currency
    # inner comment
    R-2, rev, credit, 5000, eur
    R-1, exp, debit, 1200, usd
    """
    entries = parse_ledger_csv(csv_text)
    assert len(entries) == 2
    assert entries[0].signed_minor == 5000
    assert entries[1].signed_minor == -1200

    with pytest.raises(ParseError) as exc_info:
        parse_ledger_csv("ref_id,account,direction,amount_minor,currency\\nR1,a,CREDIT,10.50,USD\\n")
    assert exc_info.value.line_no == 2

    with pytest.raises(ParseError) as exc_info2:
        parse_statement_jsonl(\'{"ref_id":"R1","signed_minor":true,"currency":"USD"}\\n\')
    assert exc_info2.value.line_no == 1


def test_end_to_end_fx_duplicates_unmatched_and_tolerance():
    csv_text = """
    ref_id,account,direction,amount_minor,currency
    R-MATCH,cash,CREDIT,1000,USD
    R-FX-OK,cash,CREDIT,1000,EUR
    R-FX-BAD,cash,DEBIT,1000,EUR
    R-NO-FX,cash,CREDIT,500,GBP
    R-DUP,cash,CREDIT,300,USD
    R-DUP,cash,CREDIT,300,USD
    R-ONLY-L,cash,DEBIT,400,USD
    R-AMT-BAD,cash,CREDIT,900,USD
    """
    jsonl_text = """
    {"ref_id": "R-MATCH", "signed_minor": 1002, "currency": "USD"}
    {"ref_id": "R-FX-OK", "signed_minor": 1098, "currency": "USD"}
    {"ref_id": "R-FX-BAD", "signed_minor": -1150, "currency": "USD"}
    {"ref_id": "R-NO-FX", "signed_minor": 600, "currency": "USD"}
    {"ref_id": "R-DUP", "signed_minor": 600, "currency": "USD"}
    {"ref_id": "R-ONLY-S", "signed_minor": 700, "currency": "JPY"}
    {"ref_id": "R-AMT-BAD", "signed_minor": 850, "currency": "USD"}
    """
    ledger = parse_ledger_csv(csv_text)
    stmt = parse_statement_jsonl(jsonl_text)
    report = reconcile(ledger, stmt, fx_rates={("eur", "usd"): 1.10}, tolerance_minor=3)

    assert report.is_clean is False
    assert [m.ref_id for m in report.matched] == ["R-FX-OK", "R-MATCH"]
    fx_match = report.matched[0]
    assert fx_match.fx_converted is True
    assert fx_match.fx_variance_minor == -2
    direct_match = report.matched[1]
    assert direct_match.fx_converted is False
    assert direct_match.fx_variance_minor == 2

    codes_by_ref = {d.ref_id: d.code for d in report.discrepancies}
    assert codes_by_ref == {
        "R-AMT-BAD": DiscrepancyCode.AMOUNT_MISMATCH,
        "R-DUP": DiscrepancyCode.DUPLICATE_REF,
        "R-FX-BAD": DiscrepancyCode.AMOUNT_MISMATCH,
        "R-NO-FX": DiscrepancyCode.CURRENCY_MISMATCH,
        "R-ONLY-L": DiscrepancyCode.MISSING_IN_STATEMENT,
        "R-ONLY-S": DiscrepancyCode.MISSING_IN_LEDGER,
    }
    assert report.unmatched_ledger_refs == ["R-ONLY-L"]
    assert report.unmatched_statement_refs == ["R-ONLY-S"]
    assert report.ledger_net_by_currency == {"EUR": 0, "GBP": 500, "USD": 2100}
    assert report.statement_net_by_currency == {"JPY": 700, "USD": 3000}

    summary = render_summary(report)
    assert summary["fx_matched_count"] == 1
    assert summary["discrepancies_by_code"] == {
        "AMOUNT_MISMATCH": 2,
        "CURRENCY_MISMATCH": 1,
        "DUPLICATE_REF": 1,
        "MISSING_IN_LEDGER": 1,
        "MISSING_IN_STATEMENT": 1,
    }
    digest_check = dict(summary)
    got_digest = digest_check.pop("digest")
    expected_digest = hashlib.sha256(
        json.dumps(digest_check, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    assert got_digest == expected_digest

    lines = render_audit_lines(report)
    assert lines[0].startswith("MATCH ref=R-FX-OK ")
    assert lines[1].startswith("MATCH ref=R-MATCH ")
    assert lines[-1] == f"DIGEST {got_digest}"
    assert len(lines) == 2 + 6 + 1
'''


# =============================================================================
# E2-02: Hierarchical RBAC Policy Evaluator & Hash-Chained Audit Trail
# =============================================================================

_E2_02_CONTRACT = """\
# Parent Order E2-02: Hierarchical RBAC Policy Evaluator & Hash-Chained Audit Trail

## Goal
Implement a 4-module authorization and tamper-evident audit system supporting
cyclic-safe role inheritance, segment-aware resource globs, explicit precedence
rules, and SHA-256 hash-chained audit logs.

## Modules & Cross-Module Contracts

### 1. `schema.py`
- `Principal(principal_id: str, roles: frozenset[str], attrs: dict[str, Any] = field(default_factory=dict))`
- `Resource(resource_id: str, attrs: dict[str, Any] = field(default_factory=dict))`
- `PolicyRule(rule_id: str, effect: str, priority: int, roles: frozenset[str], actions: frozenset[str], resource_pattern: str, conditions: dict[str, Any] = field(default_factory=dict))`
  - `effect` must be `"ALLOW"` or `"DENY"` (else `ValueError`); `rule_id` non-empty string.
- `Decision(effect: str, matched_rule_id: str | None, reason: str, evaluated_rule_ids: tuple[str, ...], timestamp_iso: str)`
- `AuditRecord(seq: int, prev_hash: str, entry_hash: str, timestamp_iso: str, principal_id: str, action: str, resource_id: str, effect: str, matched_rule_id: str | None)`

### 2. `matcher.py`
- `expand_roles(roles: Iterable[str], role_hierarchy: dict[str, Iterable[str]]) -> frozenset[str]`:
  - Computes transitive closure of inherited roles (`role_hierarchy[r]` lists roles inherited by `r`).
  - Must terminate cleanly on cyclic hierarchies (e.g. `admin -> ops -> admin`).
- `match_pattern(pattern: str, value: str) -> bool`:
  - Segment-aware glob split on `/`:
    - `*` matches any single segment (no `/`).
    - `**` matches zero or more segments.
    - All other segments match literally.
- `matches_rule(rule: PolicyRule, principal: Principal, action: str, resource: Resource, context: dict[str, Any], role_hierarchy: dict[str, Iterable[str]]) -> bool`:
  - Role matches if `"*"` in `rule.roles` or `expand_roles(principal.roles, role_hierarchy) & rule.roles`.
  - Action matches if `"*"` in `rule.actions` or `action in rule.actions`.
  - Resource matches if `match_pattern(rule.resource_pattern, resource.resource_id)`.
  - Conditions (if present in `rule.conditions`, ALL must hold):
    - `"env"`: `context.get("env") == rule.conditions["env"]`.
    - `"max_risk"`: `context.get("risk")` is an `int` or `float` (not `bool`) and `<= rule.conditions["max_risk"]`.
    - `"required_resource_attrs"`: every `(k, v)` exists in `resource.attrs` with equal value.
    - `"required_principal_attrs"`: every `(k, v)` exists in `principal.attrs` with equal value.

### 3. `audit.py`
- `GENESIS_HASH = "0" * 64`
- `compute_entry_hash(seq: int, prev_hash: str, timestamp_iso: str, principal_id: str, action: str, resource_id: str, effect: str, matched_rule_id: str | None) -> str`:
  - SHA-256 hex digest of canonical JSON (`sort_keys=True, separators=(",", ":")`) of a dict containing those exact 8 keys.
- `verify_records(records: Sequence[AuditRecord]) -> tuple[bool, int | None]`:
  - Verifies `seq == idx`, `prev_hash == expected_prev` (`GENESIS_HASH` for idx 0, else previous `entry_hash`), and `entry_hash == compute_entry_hash(...)`.
  - Returns `(True, None)` if valid, else `(False, first_bad_index)`.
- `AuditTrail`:
  - `append(timestamp_iso: str, principal_id: str, action: str, resource_id: str, effect: str, matched_rule_id: str | None) -> AuditRecord`
  - `records -> list[AuditRecord]` (returns shallow list copy)
  - `verify_chain() -> tuple[bool, int | None]`
  - `export_jsonl() -> str` and `@classmethod from_jsonl(cls, text: str) -> AuditTrail` (preserves stored hashes so tampering in JSONL is detected by `verify_chain()`!)
  - `query(*, principal_id: str | None = None, effect: str | None = None, action: str | None = None) -> list[AuditRecord]`

### 4. `evaluator.py`
- `PolicyEngine(rules: Sequence[PolicyRule], role_hierarchy: dict[str, Iterable[str]] | None = None, audit_trail: AuditTrail | None = None)`:
  - Reject duplicate `rule_id`s with `ValueError`.
  - Creates a fresh `AuditTrail()` if `audit_trail` is `None`; exposes `self.audit_trail`.
- `evaluate(principal: Principal, action: str, resource: Resource, context: dict[str, Any] | None = None, *, timestamp_iso: str = "1970-01-01T00:00:00Z") -> Decision`:
  - Collects all matching rules; `evaluated_rule_ids` is the sorted tuple of matching `rule_id`s.
  - If none match: `Decision(effect="DENY", matched_rule_id=None, reason="default_deny", evaluated_rule_ids=(), timestamp_iso=timestamp_iso)`.
  - Else picks winning rule by highest `priority`, then `"DENY"` before `"ALLOW"` on tie, then lexicographically smallest `rule_id`.
  - `reason` is `"explicit_deny"` or `"explicit_allow"`.
  - Appends an `AuditRecord` to `self.audit_trail` for EVERY evaluation.

## Non-Goals
- Stdlib only; no filesystem persistence or external databases.

## Starter Files
- `schema.py`
- `matcher.py`
- `audit.py`
- `evaluator.py`
"""

_E2_02_STARTER = {
    "schema.py": '''"""Core data types for RBAC policy evaluation and audit trail."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Principal:
    principal_id: str
    roles: frozenset[str]
    attrs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Resource:
    resource_id: str
    attrs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PolicyRule:
    rule_id: str
    effect: str
    priority: int
    roles: frozenset[str]
    actions: frozenset[str]
    resource_pattern: str
    conditions: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Decision:
    effect: str
    matched_rule_id: str | None
    reason: str
    evaluated_rule_ids: tuple[str, ...]
    timestamp_iso: str


@dataclass(frozen=True)
class AuditRecord:
    seq: int
    prev_hash: str
    entry_hash: str
    timestamp_iso: str
    principal_id: str
    action: str
    resource_id: str
    effect: str
    matched_rule_id: str | None
''',
    "matcher.py": '''"""Role expansion, segment-aware glob matching, and rule condition checks."""
from __future__ import annotations

from typing import Any, Iterable

from schema import PolicyRule, Principal, Resource


def expand_roles(roles: Iterable[str], role_hierarchy: dict[str, Iterable[str]]) -> frozenset[str]:
    raise NotImplementedError


def match_pattern(pattern: str, value: str) -> bool:
    raise NotImplementedError


def matches_rule(
    rule: PolicyRule,
    principal: Principal,
    action: str,
    resource: Resource,
    context: dict[str, Any],
    role_hierarchy: dict[str, Iterable[str]],
) -> bool:
    raise NotImplementedError
''',
    "audit.py": '''"""Hash-chained tamper-evident audit trail."""
from __future__ import annotations

from typing import Sequence

from schema import AuditRecord

GENESIS_HASH = "0" * 64


def compute_entry_hash(
    seq: int,
    prev_hash: str,
    timestamp_iso: str,
    principal_id: str,
    action: str,
    resource_id: str,
    effect: str,
    matched_rule_id: str | None,
) -> str:
    raise NotImplementedError


def verify_records(records: Sequence[AuditRecord]) -> tuple[bool, int | None]:
    raise NotImplementedError


class AuditTrail:
    def __init__(self) -> None:
        self._records: list[AuditRecord] = []

    @property
    def records(self) -> list[AuditRecord]:
        return list(self._records)

    def append(
        self,
        timestamp_iso: str,
        principal_id: str,
        action: str,
        resource_id: str,
        effect: str,
        matched_rule_id: str | None,
    ) -> AuditRecord:
        raise NotImplementedError

    def verify_chain(self) -> tuple[bool, int | None]:
        raise NotImplementedError

    def export_jsonl(self) -> str:
        raise NotImplementedError

    @classmethod
    def from_jsonl(cls, text: str) -> AuditTrail:
        raise NotImplementedError

    def query(
        self,
        *,
        principal_id: str | None = None,
        effect: str | None = None,
        action: str | None = None,
    ) -> list[AuditRecord]:
        raise NotImplementedError
''',
    "evaluator.py": '''"""RBAC policy evaluation engine."""
from __future__ import annotations

from typing import Any, Iterable, Sequence

from audit import AuditTrail
from schema import Decision, PolicyRule, Principal, Resource


class PolicyEngine:
    def __init__(
        self,
        rules: Sequence[PolicyRule],
        role_hierarchy: dict[str, Iterable[str]] | None = None,
        audit_trail: AuditTrail | None = None,
    ) -> None:
        raise NotImplementedError

    def evaluate(
        self,
        principal: Principal,
        action: str,
        resource: Resource,
        context: dict[str, Any] | None = None,
        *,
        timestamp_iso: str = "1970-01-01T00:00:00Z",
    ) -> Decision:
        raise NotImplementedError
''',
}

_E2_02_REFERENCE = {
    "schema.py": '''"""Core data types for RBAC policy evaluation and audit trail."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Principal:
    principal_id: str
    roles: frozenset[str]
    attrs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Resource:
    resource_id: str
    attrs: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PolicyRule:
    rule_id: str
    effect: str
    priority: int
    roles: frozenset[str]
    actions: frozenset[str]
    resource_pattern: str
    conditions: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.rule_id, str) or not self.rule_id.strip():
            raise ValueError("rule_id must be a non-empty string")
        if self.effect not in ("ALLOW", "DENY"):
            raise ValueError(f"invalid effect: {self.effect!r}")


@dataclass(frozen=True)
class Decision:
    effect: str
    matched_rule_id: str | None
    reason: str
    evaluated_rule_ids: tuple[str, ...]
    timestamp_iso: str


@dataclass(frozen=True)
class AuditRecord:
    seq: int
    prev_hash: str
    entry_hash: str
    timestamp_iso: str
    principal_id: str
    action: str
    resource_id: str
    effect: str
    matched_rule_id: str | None
''',
    "matcher.py": '''"""Role expansion, segment-aware glob matching, and rule condition checks."""
from __future__ import annotations

from collections import deque
from functools import lru_cache
from typing import Any, Iterable

from schema import PolicyRule, Principal, Resource


def expand_roles(roles: Iterable[str], role_hierarchy: dict[str, Iterable[str]]) -> frozenset[str]:
    visited: set[str] = set()
    queue: deque[str] = deque(roles)
    while queue:
        role = queue.popleft()
        if role in visited:
            continue
        visited.add(role)
        for parent in role_hierarchy.get(role, ()):
            if parent not in visited:
                queue.append(parent)
    return frozenset(visited)


def match_pattern(pattern: str, value: str) -> bool:
    p_parts = pattern.split("/")
    v_parts = value.split("/")

    @lru_cache(maxsize=None)
    def dp(pi: int, vi: int) -> bool:
        if pi == len(p_parts) and vi == len(v_parts):
            return True
        if pi == len(p_parts):
            return False
        tok = p_parts[pi]
        if tok == "**":
            if dp(pi + 1, vi):
                return True
            if vi < len(v_parts) and dp(pi, vi + 1):
                return True
            return False
        if vi == len(v_parts):
            return False
        if tok == "*" or tok == v_parts[vi]:
            return dp(pi + 1, vi + 1)
        return False

    return dp(0, 0)


def matches_rule(
    rule: PolicyRule,
    principal: Principal,
    action: str,
    resource: Resource,
    context: dict[str, Any],
    role_hierarchy: dict[str, Iterable[str]],
) -> bool:
    effective_roles = expand_roles(principal.roles, role_hierarchy)
    if "*" not in rule.roles and not (effective_roles & rule.roles):
        return False
    if "*" not in rule.actions and action not in rule.actions:
        return False
    if not match_pattern(rule.resource_pattern, resource.resource_id):
        return False

    conds = rule.conditions
    if "env" in conds and context.get("env") != conds["env"]:
        return False
    if "max_risk" in conds:
        risk = context.get("risk")
        if isinstance(risk, bool) or not isinstance(risk, (int, float)):
            return False
        if risk > conds["max_risk"]:
            return False
    if "required_resource_attrs" in conds:
        for k, v in conds["required_resource_attrs"].items():
            if k not in resource.attrs or resource.attrs[k] != v:
                return False
    if "required_principal_attrs" in conds:
        for k, v in conds["required_principal_attrs"].items():
            if k not in principal.attrs or principal.attrs[k] != v:
                return False
    return True
''',
    "audit.py": '''"""Hash-chained tamper-evident audit trail."""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict
from typing import Sequence

from schema import AuditRecord

GENESIS_HASH = "0" * 64


def compute_entry_hash(
    seq: int,
    prev_hash: str,
    timestamp_iso: str,
    principal_id: str,
    action: str,
    resource_id: str,
    effect: str,
    matched_rule_id: str | None,
) -> str:
    payload = {
        "seq": seq,
        "prev_hash": prev_hash,
        "timestamp_iso": timestamp_iso,
        "principal_id": principal_id,
        "action": action,
        "resource_id": resource_id,
        "effect": effect,
        "matched_rule_id": matched_rule_id,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_records(records: Sequence[AuditRecord]) -> tuple[bool, int | None]:
    expected_prev = GENESIS_HASH
    for idx, rec in enumerate(records):
        if rec.seq != idx:
            return False, idx
        if rec.prev_hash != expected_prev:
            return False, idx
        expected_hash = compute_entry_hash(
            seq=rec.seq,
            prev_hash=rec.prev_hash,
            timestamp_iso=rec.timestamp_iso,
            principal_id=rec.principal_id,
            action=rec.action,
            resource_id=rec.resource_id,
            effect=rec.effect,
            matched_rule_id=rec.matched_rule_id,
        )
        if rec.entry_hash != expected_hash:
            return False, idx
        expected_prev = rec.entry_hash
    return True, None


class AuditTrail:
    def __init__(self) -> None:
        self._records: list[AuditRecord] = []

    @property
    def records(self) -> list[AuditRecord]:
        return list(self._records)

    def append(
        self,
        timestamp_iso: str,
        principal_id: str,
        action: str,
        resource_id: str,
        effect: str,
        matched_rule_id: str | None,
    ) -> AuditRecord:
        seq = len(self._records)
        prev_hash = GENESIS_HASH if seq == 0 else self._records[-1].entry_hash
        entry_hash = compute_entry_hash(
            seq=seq,
            prev_hash=prev_hash,
            timestamp_iso=timestamp_iso,
            principal_id=principal_id,
            action=action,
            resource_id=resource_id,
            effect=effect,
            matched_rule_id=matched_rule_id,
        )
        rec = AuditRecord(
            seq=seq,
            prev_hash=prev_hash,
            entry_hash=entry_hash,
            timestamp_iso=timestamp_iso,
            principal_id=principal_id,
            action=action,
            resource_id=resource_id,
            effect=effect,
            matched_rule_id=matched_rule_id,
        )
        self._records.append(rec)
        return rec

    def verify_chain(self) -> tuple[bool, int | None]:
        return verify_records(self._records)

    def export_jsonl(self) -> str:
        return "\\n".join(
            json.dumps(asdict(rec), sort_keys=True, separators=(",", ":"))
            for rec in self._records
        )

    @classmethod
    def from_jsonl(cls, text: str) -> AuditTrail:
        trail = cls()
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            obj = json.loads(stripped)
            trail._records.append(AuditRecord(**obj))
        return trail

    def query(
        self,
        *,
        principal_id: str | None = None,
        effect: str | None = None,
        action: str | None = None,
    ) -> list[AuditRecord]:
        out: list[AuditRecord] = []
        for rec in self._records:
            if principal_id is not None and rec.principal_id != principal_id:
                continue
            if effect is not None and rec.effect != effect:
                continue
            if action is not None and rec.action != action:
                continue
            out.append(rec)
        return out
''',
    "evaluator.py": '''"""RBAC policy evaluation engine."""
from __future__ import annotations

from typing import Any, Iterable, Sequence

from audit import AuditTrail
from matcher import matches_rule
from schema import Decision, PolicyRule, Principal, Resource


class PolicyEngine:
    def __init__(
        self,
        rules: Sequence[PolicyRule],
        role_hierarchy: dict[str, Iterable[str]] | None = None,
        audit_trail: AuditTrail | None = None,
    ) -> None:
        seen: set[str] = set()
        for rule in rules:
            if rule.rule_id in seen:
                raise ValueError(f"duplicate rule_id: {rule.rule_id!r}")
            seen.add(rule.rule_id)
        self._rules = list(rules)
        self._hierarchy = dict(role_hierarchy) if role_hierarchy else {}
        self.audit_trail = audit_trail if audit_trail is not None else AuditTrail()

    def evaluate(
        self,
        principal: Principal,
        action: str,
        resource: Resource,
        context: dict[str, Any] | None = None,
        *,
        timestamp_iso: str = "1970-01-01T00:00:00Z",
    ) -> Decision:
        ctx = context if context is not None else {}
        matched = [
            rule
            for rule in self._rules
            if matches_rule(rule, principal, action, resource, ctx, self._hierarchy)
        ]
        evaluated_ids = tuple(sorted(r.rule_id for r in matched))
        if not matched:
            decision = Decision(
                effect="DENY",
                matched_rule_id=None,
                reason="default_deny",
                evaluated_rule_ids=(),
                timestamp_iso=timestamp_iso,
            )
        else:
            winner = min(
                matched,
                key=lambda r: (-r.priority, 0 if r.effect == "DENY" else 1, r.rule_id),
            )
            reason = "explicit_deny" if winner.effect == "DENY" else "explicit_allow"
            decision = Decision(
                effect=winner.effect,
                matched_rule_id=winner.rule_id,
                reason=reason,
                evaluated_rule_ids=evaluated_ids,
                timestamp_iso=timestamp_iso,
            )

        self.audit_trail.append(
            timestamp_iso=timestamp_iso,
            principal_id=principal.principal_id,
            action=action,
            resource_id=resource.resource_id,
            effect=decision.effect,
            matched_rule_id=decision.matched_rule_id,
        )
        return decision
''',
}

_E2_02_VISIBLE_TESTS = '''from evaluator import PolicyEngine
from schema import PolicyRule, Principal, Resource


def test_basic_allow_and_audit():
    rule = PolicyRule(
        rule_id="r-allow-read",
        effect="ALLOW",
        priority=10,
        roles=frozenset({"reader"}),
        actions=frozenset({"read"}),
        resource_pattern="docs/*",
    )
    engine = PolicyEngine([rule], role_hierarchy={"editor": ["reader"]})
    dec = engine.evaluate(
        Principal("u1", frozenset({"editor"})),
        "read",
        Resource("docs/guide"),
        timestamp_iso="2026-12-11T00:00:00Z",
    )
    assert dec.effect == "ALLOW"
    assert dec.matched_rule_id == "r-allow-read"
    assert engine.audit_trail.verify_chain() == (True, None)
'''

_E2_02_SEALED_TESTS = '''import json
import pytest

from audit import AuditTrail, verify_records
from evaluator import PolicyEngine
from matcher import expand_roles, match_pattern
from schema import AuditRecord, PolicyRule, Principal, Resource


def test_role_hierarchy_cycle_and_glob_matching():
    hierarchy = {"a": ["b"], "b": ["c"], "c": ["a", "base"]}
    assert expand_roles(["a"], hierarchy) == frozenset({"a", "b", "c", "base"})

    assert match_pattern("org/*/repo", "org/acme/repo") is True
    assert match_pattern("org/*/repo", "org/acme/sub/repo") is False
    assert match_pattern("org/**/repo", "org/repo") is True
    assert match_pattern("org/**/repo", "org/a/b/c/repo") is True
    assert match_pattern("org/**", "org/a/b") is True
    assert match_pattern("org/*/secret/*", "org/a/secret/k1") is True
    assert match_pattern("org/*/secret/*", "org/a/secret/k1/v2") is False


def test_precedence_conditions_and_duplicate_rule_rejection():
    r1 = PolicyRule("r-allow-10", "ALLOW", 10, frozenset({"ops"}), frozenset({"deploy"}), "svc/**", {"env": "prod", "max_risk": 5})
    r2 = PolicyRule("r-deny-10", "DENY", 10, frozenset({"ops"}), frozenset({"deploy"}), "svc/payments/**", {"env": "prod"})
    r3 = PolicyRule("r-allow-20", "ALLOW", 20, frozenset({"sec_lead"}), frozenset({"deploy"}), "svc/payments/**", {"required_resource_attrs": {"tier": "critical"}})

    with pytest.raises(ValueError):
        PolicyEngine([r1, r1])
    with pytest.raises(ValueError):
        PolicyRule("bad", "MAYBE", 1, frozenset({"*"}), frozenset({"*"}), "**")

    engine = PolicyEngine([r1, r2, r3], role_hierarchy={"sec_lead": ["ops"]})

    # Same priority 10: DENY overrides ALLOW
    p_ops = Principal("ops-1", frozenset({"ops"}))
    d1 = engine.evaluate(p_ops, "deploy", Resource("svc/payments/api"), {"env": "prod", "risk": 3}, timestamp_iso="2026-12-11T01:00:00Z")
    assert d1.effect == "DENY"
    assert d1.matched_rule_id == "r-deny-10"
    assert d1.reason == "explicit_deny"
    assert d1.evaluated_rule_ids == ("r-allow-10", "r-deny-10")

    # Risk exceeds max_risk -> r1 does not match -> default deny on non-payments
    d2 = engine.evaluate(p_ops, "deploy", Resource("svc/search"), {"env": "prod", "risk": 9}, timestamp_iso="2026-12-11T01:01:00Z")
    assert d2.effect == "DENY"
    assert d2.matched_rule_id is None
    assert d2.reason == "default_deny"

    # Higher priority 20 ALLOW beats priority 10 DENY when required_resource_attrs match
    p_lead = Principal("lead-1", frozenset({"sec_lead"}))
    d3 = engine.evaluate(p_lead, "deploy", Resource("svc/payments/api", {"tier": "critical"}), {"env": "prod", "risk": 2}, timestamp_iso="2026-12-11T01:02:00Z")
    assert d3.effect == "ALLOW"
    assert d3.matched_rule_id == "r-allow-20"
    assert d3.reason == "explicit_allow"
    assert d3.evaluated_rule_ids == ("r-allow-10", "r-allow-20", "r-deny-10")

    # Audit trail records all 3 decisions including default deny
    assert len(engine.audit_trail.records) == 3
    assert engine.audit_trail.verify_chain() == (True, None)
    assert len(engine.audit_trail.query(effect="DENY")) == 2
    assert len(engine.audit_trail.query(principal_id="lead-1")) == 1


def test_audit_jsonl_roundtrip_and_tamper_detection():
    trail = AuditTrail()
    trail.append("2026-12-11T00:00:00Z", "u1", "read", "doc/1", "ALLOW", "r1")
    trail.append("2026-12-11T00:00:01Z", "u2", "delete", "doc/1", "DENY", "r2")
    trail.append("2026-12-11T00:00:02Z", "u1", "write", "doc/2", "ALLOW", "r3")

    exported = trail.export_jsonl()
    restored = AuditTrail.from_jsonl(exported)
    assert restored.verify_chain() == (True, None)

    # Tamper line 1 (index 1) effect from DENY to ALLOW in serialized JSONL
    lines = exported.splitlines()
    obj = json.loads(lines[1])
    obj["effect"] = "ALLOW"
    lines[1] = json.dumps(obj)
    tampered = AuditTrail.from_jsonl("\\n".join(lines))
    assert tampered.verify_chain() == (False, 1)

    # Tamper seq gap via verify_records
    recs = restored.records
    bad_rec = AuditRecord(
        seq=5,
        prev_hash=recs[1].prev_hash,
        entry_hash=recs[1].entry_hash,
        timestamp_iso=recs[1].timestamp_iso,
        principal_id=recs[1].principal_id,
        action=recs[1].action,
        resource_id=recs[1].resource_id,
        effect=recs[1].effect,
        matched_rule_id=recs[1].matched_rule_id,
    )
    assert verify_records([recs[0], bad_rec, recs[2]]) == (False, 1)
'''


# =============================================================================
# E2-03: Priority Rate-Limited Batch Dispatcher with Dead-Letter Queue
# =============================================================================

_E2_03_CONTRACT = """\
# Parent Order E2-03: Priority Rate-Limited Batch Dispatcher with Dead-Letter Queue

## Goal
Implement a 4-module priority job dispatcher with per-tenant token-bucket rate
limiting (no head-of-line blocking across tenants), exponential retry backoff,
and a dead-letter queue (DLQ).

## Modules & Cross-Module Contracts

### 1. `models.py`
- `Job(job_id: str, tenant_id: str, priority: int, payload: dict[str, Any], cost: int = 1, max_attempts: int = 3, created_at: float = 0.0)` (frozen dataclass):
  - Lower `priority` number means higher priority.
  - Validate non-empty `job_id`, `tenant_id`, `cost > 0`, `max_attempts >= 1` (`ValueError`).
- `JobRecord(job: Job, attempts: int = 0, ready_at: float = 0.0, last_error: str | None = None)`
- `DispatchOutcome(job_id: str, tenant_id: str, status: str, attempts: int, next_run_at: float | None = None, error: str | None = None)`
  - `status` is one of `"SUCCEEDED"`, `"RETRY_SCHEDULED"`, `"DEAD_LETTERED"`, `"THROTTLED"`.
- `BatchStats(tick_time: float, executed: int, succeeded: int, retried: int, dead_lettered: int, throttled: int, outcomes: list[DispatchOutcome])`

### 2. `limiter.py`
- `TokenBucketLimiter(capacity: int, refill_per_sec: float)`:
  - Validates `capacity > 0` and `refill_per_sec > 0` (`ValueError`).
  - Independent lazy per-tenant bucket starting full (`float(capacity)`) at first observed `now`.
  - `try_consume(tenant_id: str, cost: int, now: float) -> tuple[bool, float]`:
    - Raises `ValueError` if `cost <= 0` or `cost > capacity`.
    - Refills using `elapsed = max(0.0, now - last_refill)` (non-monotonic clock guarded), capped at `capacity`.
    - If `tokens >= cost`: deducts `cost` and returns `(True, 0.0)`.
    - Else does not deduct tokens and returns `(False, (cost - tokens) / refill_per_sec)`.
  - `available_tokens(tenant_id: str, now: float) -> float`:
    - Read-only token query at `now` (returns `float(capacity)` if unseen).

### 3. `queue_store.py`
- `DuplicateJobError(ValueError)`
- `PriorityJobQueue`:
  - `enqueue(job: Job, ready_at: float | None = None) -> None`:
    - Rejects duplicate `job_id` if already pending, completed, or dead-lettered (`DuplicateJobError`).
    - Defaults `ready_at` to `job.created_at`.
  - `due_jobs(now: float) -> list[JobRecord]`:
    - Returns active records with `ready_at <= now` sorted by `(job.priority, job.created_at, job.job_id)`.
  - `pop_due(now: float) -> JobRecord | None`:
    - Removes and returns the highest-priority due job (same sort key), or `None`.
  - `mark_succeeded(record: JobRecord) -> None`
  - `reschedule(record: JobRecord, next_run_at: float, *, error: str | None = None) -> None`
    - Updates `record.ready_at = next_run_at` (and `record.last_error = error` if `error is not None`) and re-inserts into active queue.
  - `dead_letter(record: JobRecord, error: str) -> None`
    - Sets `record.last_error = error` and appends `record` to DLQ preserving order.
  - `pending_count() -> int`, `dead_letter_queue() -> list[JobRecord]`, `completed_ids() -> set[str]`.

### 4. `dispatcher.py`
- `BatchDispatcher(queue: PriorityJobQueue, limiter: TokenBucketLimiter, handler: Callable[[Job], Any], *, max_batch_size: int = 10, base_backoff_s: float = 1.0, max_backoff_s: float = 60.0)`:
  - `tick(now: float) -> BatchStats`:
    - Iterates due jobs in priority order until `executed == max_batch_size` or no unseen due job remains in this tick.
    - If `job.cost > limiter.capacity`: immediately `queue.dead_letter(rec, "cost_exceeds_capacity")` without invoking `handler` or incrementing `attempts` or `executed`; increment `dead_lettered` and append `DEAD_LETTERED` outcome.
    - Otherwise call `limiter.try_consume(job.tenant_id, job.cost, now)`:
      - If throttled `(False, wait_s)`: do NOT increment `attempts` or `executed`; reschedule at `now + wait_s`; increment `throttled`; append `THROTTLED` outcome; continue to next due job so other tenants are not head-of-line blocked.
      - If allowed: increment `rec.attempts` and `executed`; invoke `handler(rec.job)`:
        - On success: `queue.mark_succeeded(rec)`, increment `succeeded`, append `SUCCEEDED` outcome.
        - On exception `exc`: `err = f"{type(exc).__name__}: {exc}"`. If `rec.attempts >= rec.job.max_attempts`, `queue.dead_letter(rec, err)`, increment `dead_lettered`, append `DEAD_LETTERED` outcome; else `backoff = min(max_backoff_s, base_backoff_s * (2 ** (rec.attempts - 1)))`, `queue.reschedule(rec, now + backoff, error=err)`, increment `retried`, append `RETRY_SCHEDULED` outcome.

## Non-Goals
- Pure deterministic discrete-time simulation using explicit `now: float`; do not call `time.sleep()` or `time.time()`.

## Starter Files
- `models.py`
- `limiter.py`
- `queue_store.py`
- `dispatcher.py`
"""

_E2_03_STARTER = {
    "models.py": '''"""Models for priority rate-limited batch dispatcher."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Job:
    job_id: str
    tenant_id: str
    priority: int
    payload: dict[str, Any]
    cost: int = 1
    max_attempts: int = 3
    created_at: float = 0.0


@dataclass
class JobRecord:
    job: Job
    attempts: int = 0
    ready_at: float = 0.0
    last_error: str | None = None


@dataclass(frozen=True)
class DispatchOutcome:
    job_id: str
    tenant_id: str
    status: str
    attempts: int
    next_run_at: float | None = None
    error: str | None = None


@dataclass(frozen=True)
class BatchStats:
    tick_time: float
    executed: int
    succeeded: int
    retried: int
    dead_lettered: int
    throttled: int
    outcomes: list[DispatchOutcome]
''',
    "limiter.py": '''"""Per-tenant token bucket rate limiter."""
from __future__ import annotations


class TokenBucketLimiter:
    def __init__(self, capacity: int, refill_per_sec: float) -> None:
        self.capacity = capacity
        self.refill_per_sec = refill_per_sec

    def try_consume(self, tenant_id: str, cost: int, now: float) -> tuple[bool, float]:
        raise NotImplementedError

    def available_tokens(self, tenant_id: str, now: float) -> float:
        raise NotImplementedError
''',
    "queue_store.py": '''"""Priority queue store and dead-letter queue."""
from __future__ import annotations

from models import Job, JobRecord


class DuplicateJobError(ValueError):
    pass


class PriorityJobQueue:
    def __init__(self) -> None:
        pass

    def enqueue(self, job: Job, ready_at: float | None = None) -> None:
        raise NotImplementedError

    def due_jobs(self, now: float) -> list[JobRecord]:
        raise NotImplementedError

    def pop_due(self, now: float) -> JobRecord | None:
        raise NotImplementedError

    def mark_succeeded(self, record: JobRecord) -> None:
        raise NotImplementedError

    def reschedule(self, record: JobRecord, next_run_at: float, *, error: str | None = None) -> None:
        raise NotImplementedError

    def dead_letter(self, record: JobRecord, error: str) -> None:
        raise NotImplementedError

    def pending_count(self) -> int:
        raise NotImplementedError

    def dead_letter_queue(self) -> list[JobRecord]:
        raise NotImplementedError

    def completed_ids(self) -> set[str]:
        raise NotImplementedError
''',
    "dispatcher.py": '''"""Rate-limited priority batch dispatcher."""
from __future__ import annotations

from typing import Any, Callable

from limiter import TokenBucketLimiter
from models import BatchStats, Job
from queue_store import PriorityJobQueue


class BatchDispatcher:
    def __init__(
        self,
        queue: PriorityJobQueue,
        limiter: TokenBucketLimiter,
        handler: Callable[[Job], Any],
        *,
        max_batch_size: int = 10,
        base_backoff_s: float = 1.0,
        max_backoff_s: float = 60.0,
    ) -> None:
        self.queue = queue
        self.limiter = limiter
        self.handler = handler
        self.max_batch_size = max_batch_size
        self.base_backoff_s = base_backoff_s
        self.max_backoff_s = max_backoff_s

    def tick(self, now: float) -> BatchStats:
        raise NotImplementedError
''',
}

_E2_03_REFERENCE = {
    "models.py": '''"""Models for priority rate-limited batch dispatcher."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Job:
    job_id: str
    tenant_id: str
    priority: int
    payload: dict[str, Any]
    cost: int = 1
    max_attempts: int = 3
    created_at: float = 0.0

    def __post_init__(self) -> None:
        if not isinstance(self.job_id, str) or not self.job_id.strip():
            raise ValueError("job_id must be a non-empty string")
        if not isinstance(self.tenant_id, str) or not self.tenant_id.strip():
            raise ValueError("tenant_id must be a non-empty string")
        if isinstance(self.cost, bool) or not isinstance(self.cost, int) or self.cost <= 0:
            raise ValueError("cost must be a positive integer")
        if isinstance(self.max_attempts, bool) or not isinstance(self.max_attempts, int) or self.max_attempts < 1:
            raise ValueError("max_attempts must be >= 1")


@dataclass
class JobRecord:
    job: Job
    attempts: int = 0
    ready_at: float = 0.0
    last_error: str | None = None


@dataclass(frozen=True)
class DispatchOutcome:
    job_id: str
    tenant_id: str
    status: str
    attempts: int
    next_run_at: float | None = None
    error: str | None = None


@dataclass(frozen=True)
class BatchStats:
    tick_time: float
    executed: int
    succeeded: int
    retried: int
    dead_lettered: int
    throttled: int
    outcomes: list[DispatchOutcome]
''',
    "limiter.py": '''"""Per-tenant token bucket rate limiter."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class _Bucket:
    tokens: float
    last_refill: float


class TokenBucketLimiter:
    def __init__(self, capacity: int, refill_per_sec: float) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        if isinstance(refill_per_sec, bool) or not isinstance(refill_per_sec, (int, float)) or refill_per_sec <= 0:
            raise ValueError("refill_per_sec must be > 0")
        self.capacity = capacity
        self.refill_per_sec = float(refill_per_sec)
        self._buckets: dict[str, _Bucket] = {}

    def _refilled(self, bucket: _Bucket, now: float) -> tuple[float, float]:
        elapsed = max(0.0, float(now) - bucket.last_refill)
        tokens = min(float(self.capacity), bucket.tokens + elapsed * self.refill_per_sec)
        new_ts = max(bucket.last_refill, float(now))
        return tokens, new_ts

    def try_consume(self, tenant_id: str, cost: int, now: float) -> tuple[bool, float]:
        if isinstance(cost, bool) or not isinstance(cost, int) or cost <= 0 or cost > self.capacity:
            raise ValueError(f"cost={cost} out of bounds [1, {self.capacity}]")
        bucket = self._buckets.get(tenant_id)
        if bucket is None:
            bucket = _Bucket(tokens=float(self.capacity), last_refill=float(now))
            self._buckets[tenant_id] = bucket
        tokens, new_ts = self._refilled(bucket, now)
        bucket.tokens = tokens
        bucket.last_refill = new_ts
        if bucket.tokens + 1e-12 >= cost:
            bucket.tokens = max(0.0, bucket.tokens - cost)
            return True, 0.0
        deficit = cost - bucket.tokens
        return False, deficit / self.refill_per_sec

    def available_tokens(self, tenant_id: str, now: float) -> float:
        bucket = self._buckets.get(tenant_id)
        if bucket is None:
            return float(self.capacity)
        tokens, _ = self._refilled(bucket, now)
        return tokens
''',
    "queue_store.py": '''"""Priority queue store and dead-letter queue."""
from __future__ import annotations

from models import Job, JobRecord


class DuplicateJobError(ValueError):
    pass


class PriorityJobQueue:
    def __init__(self) -> None:
        self._active: dict[str, JobRecord] = {}
        self._completed: set[str] = set()
        self._dlq: list[JobRecord] = []
        self._dlq_ids: set[str] = set()

    @staticmethod
    def _sort_key(rec: JobRecord) -> tuple[int, float, str]:
        return (rec.job.priority, rec.job.created_at, rec.job.job_id)

    def enqueue(self, job: Job, ready_at: float | None = None) -> None:
        jid = job.job_id
        if jid in self._active or jid in self._completed or jid in self._dlq_ids:
            raise DuplicateJobError(f"duplicate job_id: {jid!r}")
        ts = job.created_at if ready_at is None else float(ready_at)
        self._active[jid] = JobRecord(job=job, attempts=0, ready_at=ts)

    def due_jobs(self, now: float) -> list[JobRecord]:
        return sorted(
            (rec for rec in self._active.values() if rec.ready_at <= now),
            key=self._sort_key,
        )

    def pop_due(self, now: float) -> JobRecord | None:
        due = self.due_jobs(now)
        if not due:
            return None
        chosen = due[0]
        del self._active[chosen.job.job_id]
        return chosen

    def mark_succeeded(self, record: JobRecord) -> None:
        self._active.pop(record.job.job_id, None)
        self._completed.add(record.job.job_id)

    def reschedule(self, record: JobRecord, next_run_at: float, *, error: str | None = None) -> None:
        record.ready_at = float(next_run_at)
        if error is not None:
            record.last_error = error
        self._active[record.job.job_id] = record

    def dead_letter(self, record: JobRecord, error: str) -> None:
        self._active.pop(record.job.job_id, None)
        record.last_error = error
        self._dlq.append(record)
        self._dlq_ids.add(record.job.job_id)

    def pending_count(self) -> int:
        return len(self._active)

    def dead_letter_queue(self) -> list[JobRecord]:
        return list(self._dlq)

    def completed_ids(self) -> set[str]:
        return set(self._completed)
''',
    "dispatcher.py": '''"""Rate-limited priority batch dispatcher."""
from __future__ import annotations

from typing import Any, Callable

from limiter import TokenBucketLimiter
from models import BatchStats, DispatchOutcome, Job
from queue_store import PriorityJobQueue


class BatchDispatcher:
    def __init__(
        self,
        queue: PriorityJobQueue,
        limiter: TokenBucketLimiter,
        handler: Callable[[Job], Any],
        *,
        max_batch_size: int = 10,
        base_backoff_s: float = 1.0,
        max_backoff_s: float = 60.0,
    ) -> None:
        self.queue = queue
        self.limiter = limiter
        self.handler = handler
        self.max_batch_size = max_batch_size
        self.base_backoff_s = base_backoff_s
        self.max_backoff_s = max_backoff_s

    def tick(self, now: float) -> BatchStats:
        executed = 0
        succeeded = 0
        retried = 0
        dead_lettered = 0
        throttled = 0
        outcomes: list[DispatchOutcome] = []
        deferred: list[tuple] = []

        while executed < self.max_batch_size:
            rec = self.queue.pop_due(now)
            if rec is None:
                break
            job = rec.job
            if job.cost > self.limiter.capacity:
                self.queue.dead_letter(rec, "cost_exceeds_capacity")
                dead_lettered += 1
                outcomes.append(
                    DispatchOutcome(
                        job_id=job.job_id,
                        tenant_id=job.tenant_id,
                        status="DEAD_LETTERED",
                        attempts=rec.attempts,
                        error="cost_exceeds_capacity",
                    )
                )
                continue

            allowed, wait_s = self.limiter.try_consume(job.tenant_id, job.cost, now)
            if not allowed:
                next_run = now + wait_s
                deferred.append((rec, next_run))
                throttled += 1
                outcomes.append(
                    DispatchOutcome(
                        job_id=job.job_id,
                        tenant_id=job.tenant_id,
                        status="THROTTLED",
                        attempts=rec.attempts,
                        next_run_at=next_run,
                    )
                )
                continue

            rec.attempts += 1
            executed += 1
            try:
                self.handler(job)
            except Exception as exc:
                err = f"{type(exc).__name__}: {exc}"
                if rec.attempts >= job.max_attempts:
                    self.queue.dead_letter(rec, err)
                    dead_lettered += 1
                    outcomes.append(
                        DispatchOutcome(
                            job_id=job.job_id,
                            tenant_id=job.tenant_id,
                            status="DEAD_LETTERED",
                            attempts=rec.attempts,
                            error=err,
                        )
                    )
                else:
                    backoff = min(self.max_backoff_s, self.base_backoff_s * (2 ** (rec.attempts - 1)))
                    next_run = now + backoff
                    self.queue.reschedule(rec, next_run, error=err)
                    retried += 1
                    outcomes.append(
                        DispatchOutcome(
                            job_id=job.job_id,
                            tenant_id=job.tenant_id,
                            status="RETRY_SCHEDULED",
                            attempts=rec.attempts,
                            next_run_at=next_run,
                            error=err,
                        )
                    )
            else:
                self.queue.mark_succeeded(rec)
                succeeded += 1
                outcomes.append(
                    DispatchOutcome(
                        job_id=job.job_id,
                        tenant_id=job.tenant_id,
                        status="SUCCEEDED",
                        attempts=rec.attempts,
                    )
                )

        for rec, next_run in deferred:
            self.queue.reschedule(rec, next_run)

        return BatchStats(
            tick_time=now,
            executed=executed,
            succeeded=succeeded,
            retried=retried,
            dead_lettered=dead_lettered,
            throttled=throttled,
            outcomes=outcomes,
        )
''',
}

_E2_03_VISIBLE_TESTS = '''from dispatcher import BatchDispatcher
from limiter import TokenBucketLimiter
from models import Job
from queue_store import PriorityJobQueue


def test_basic_dispatch_order():
    q = PriorityJobQueue()
    q.enqueue(Job("j2", "t1", priority=5, payload={"v": 2}, created_at=0.0))
    q.enqueue(Job("j1", "t1", priority=1, payload={"v": 1}, created_at=0.0))
    ran = []
    disp = BatchDispatcher(q, TokenBucketLimiter(capacity=5, refill_per_sec=1.0), lambda j: ran.append(j.job_id))
    stats = disp.tick(0.0)
    assert ran == ["j1", "j2"]
    assert stats.succeeded == 2
'''

_E2_03_SEALED_TESTS = '''import math
import pytest

from dispatcher import BatchDispatcher
from limiter import TokenBucketLimiter
from models import Job
from queue_store import DuplicateJobError, PriorityJobQueue


def test_no_hol_blocking_and_throttling_preserves_attempts():
    q = PriorityJobQueue()
    # Tenant A has two high-priority jobs costing 2 each; capacity is 2 -> second is throttled.
    # Tenant B has lower-priority job costing 2 -> MUST run in same tick without HOL block!
    q.enqueue(Job("a1", "tA", priority=0, payload={}, cost=2, max_attempts=2, created_at=0.0))
    q.enqueue(Job("a2", "tA", priority=0, payload={}, cost=2, max_attempts=2, created_at=1.0))
    q.enqueue(Job("b1", "tB", priority=5, payload={}, cost=2, max_attempts=2, created_at=0.0))
    q.enqueue(Job("huge", "tC", priority=1, payload={}, cost=5, max_attempts=3, created_at=0.0))

    seen = []
    lim = TokenBucketLimiter(capacity=2, refill_per_sec=0.5)
    disp = BatchDispatcher(q, lim, lambda j: seen.append(j.job_id), max_batch_size=10)

    s0 = disp.tick(10.0)
    assert seen == ["a1", "b1"]
    assert s0.executed == 2
    assert s0.succeeded == 2
    assert s0.throttled == 1
    assert s0.dead_lettered == 1
    assert [r.job.job_id for r in q.dead_letter_queue()] == ["huge"]
    assert q.dead_letter_queue()[0].last_error == "cost_exceeds_capacity"
    assert q.dead_letter_queue()[0].attempts == 0

    # a2 needed 2 tokens at 0.5/sec -> ready at 14.0; attempts still 0!
    assert q.due_jobs(13.9) == []
    assert [r.job.job_id for r in q.due_jobs(14.0)] == ["a2"]
    assert q.due_jobs(14.0)[0].attempts == 0

    # Non-monotonic clock guard on limiter
    assert math.isclose(lim.available_tokens("tA", 5.0), 0.0, abs_tol=1e-9)

    s1 = disp.tick(14.0)
    assert s1.succeeded == 1
    assert seen == ["a1", "b1", "a2"]
    assert q.completed_ids() == {"a1", "b1", "a2"}


def test_exponential_backoff_and_dlq_and_duplicate_rejection():
    q = PriorityJobQueue()
    j = Job("flaky", "t1", priority=1, payload={}, cost=1, max_attempts=3, created_at=0.0)
    q.enqueue(j)
    with pytest.raises(DuplicateJobError):
        q.enqueue(j)

    def fail_always(job: Job) -> None:
        raise RuntimeError(f"boom-{job.job_id}")

    lim = TokenBucketLimiter(capacity=10, refill_per_sec=10.0)
    disp = BatchDispatcher(q, lim, fail_always, base_backoff_s=2.0, max_backoff_s=5.0)

    # Attempt 1 at t=0 -> retry at 0 + 2 = 2
    st1 = disp.tick(0.0)
    assert st1.retried == 1
    assert st1.outcomes[0].next_run_at == 2.0
    assert st1.outcomes[0].attempts == 1

    # Attempt 2 at t=2 -> backoff = min(5, 2 * 2^1) = 4 -> retry at 6
    st2 = disp.tick(2.0)
    assert st2.retried == 1
    assert st2.outcomes[0].next_run_at == 6.0
    assert st2.outcomes[0].attempts == 2

    # Not due at 5.9
    st_mid = disp.tick(5.9)
    assert st_mid.executed == 0

    # Attempt 3 at t=6 -> DLQ!
    st3 = disp.tick(6.0)
    assert st3.dead_lettered == 1
    assert st3.outcomes[0].status == "DEAD_LETTERED"
    assert st3.outcomes[0].attempts == 3
    assert len(q.dead_letter_queue()) == 1
    assert "RuntimeError: boom-flaky" in (q.dead_letter_queue()[0].last_error or "")

    # Duplicate rejected even after DLQ
    with pytest.raises(DuplicateJobError):
        q.enqueue(j)


def test_job_model_validation():
    with pytest.raises(ValueError):
        Job("", "t1", priority=0, payload={})
    with pytest.raises(ValueError):
        Job("j1", "  ", priority=0, payload={})
    with pytest.raises(ValueError):
        Job("j1", "t1", priority=0, payload={}, cost=0)
    with pytest.raises(ValueError):
        Job("j1", "t1", priority=0, payload={}, cost=True)
    with pytest.raises(ValueError):
        Job("j1", "t1", priority=0, payload={}, max_attempts=0)


def test_max_batch_size_respects_executed_count():
    q = PriorityJobQueue()
    for i in range(5):
        q.enqueue(Job(f"j{i}", f"t{i}", priority=1, payload={}, created_at=float(i)))
    ran = []
    disp = BatchDispatcher(q, TokenBucketLimiter(5, 1.0), lambda j: ran.append(j.job_id), max_batch_size=2)
    s1 = disp.tick(10.0)
    assert s1.executed == 2
    assert ran == ["j0", "j1"]
    assert q.pending_count() == 3
'''


# =============================================================================
# E2-04: SemVer Dependency Graph Resolver & Conflict Reporter
# =============================================================================

_E2_04_CONTRACT = """\
# Parent Order E2-04: SemVer Dependency Graph Resolver & Conflict Reporter

## Goal
Implement a 4-module SemVer package dependency resolver with caret/tilde
constraints, backtracking across transitive diamond dependencies, lock-hint
preference, cycle rejection, deterministic topological install ordering, and
structured conflict reporting.

## Modules & Cross-Module Contracts

### 1. `semver.py`
- `Version(major: int, minor: int, patch: int)` (frozen, `order=True` dataclass):
  - Rejects negative ints or non-ints/bools (`ValueError`).
  - `__str__` -> `"major.minor.patch"`.
- `parse_version(raw: str) -> Version`: strict `X.Y.Z` parsing (`ValueError` on invalid input).
- `ConstraintSet`:
  - `parse_constraints(expr: str) -> ConstraintSet`:
    - Empty/whitespace or `"*"` matches all versions.
    - Comma-separated clauses supporting `==`, `!=`, `>=`, `<=`, `>`, `<`, `^`, `~`, or bare version `X.Y.Z` (same as `==X.Y.Z`).
    - Caret semantics:
      - `^X.Y.Z` with `X > 0` => `>=X.Y.Z, <(X+1).0.0`
      - `^0.Y.Z` with `Y > 0` => `>=0.Y.Z, <0.(Y+1).0`
      - `^0.0.Z` => `>=0.0.Z, <0.0.(Z+1)`
    - Tilde semantics:
      - `~X.Y.Z` => `>=X.Y.Z, <X.(Y+1).0`
  - `satisfies(version: Version) -> bool`.

### 2. `registry.py`
- `PackageRelease(name: str, version: Version, dependencies: dict[str, str] = field(default_factory=dict), yanked: bool = False)` (frozen dataclass)
- `PackageRegistry`:
  - `register(name: str, version: str | Version, dependencies: dict[str, str] | None = None, *, yanked: bool = False) -> None`
  - `has_package(name: str) -> bool`
  - `available_versions(name: str, *, include_yanked: bool = False) -> list[Version]` sorted descending (newest first).
  - `get_release(name: str, version: Version) -> PackageRelease` (raises `KeyError` if missing).

### 3. `resolver.py`
- `ConflictRecord(kind: str, package: str, detail: str, requesters: tuple[str, ...] = ())`
  - `kind` in `{"MISSING_PACKAGE", "VERSION_CONFLICT", "CYCLE"}`.
- `ResolutionResult(ok: bool, selected: dict[str, Version], install_order: list[str], conflicts: list[ConflictRecord])`
- `resolve(root_requirements: dict[str, str], registry: PackageRegistry, *, lock_hints: dict[str, str] | None = None) -> ResolutionResult`:
  - Finds an acyclic, version-consistent assignment of non-yanked releases for all root and transitive dependencies using backtracking search.
  - Candidate priority for each package: if `lock_hints` names a version of that package that exists, is non-yanked, and satisfies current constraints, try it FIRST; then try all other non-yanked versions in descending order.
  - Cycles in the resolved dependency graph are forbidden (backtrack if another version breaks the cycle; otherwise fail with `kind="CYCLE"` naming the cycle).
  - On success (`ok=True`):
    - `selected` contains ONLY reachable packages (no orphaned/backtracked packages).
    - `install_order` lists all selected packages in deterministic topological order (every dependency appears BEFORE any package that depends on it; ties broken lexicographically by package name).
    - `conflicts` is `[]`.
  - On failure (`ok=False`):
    - `selected == {}`, `install_order == []`, `conflicts` is non-empty with accurate `kind` (`MISSING_PACKAGE`, `CYCLE`, or `VERSION_CONFLICT`).

### 4. `report.py`
- `format_lockfile(result: ResolutionResult) -> dict`:
  - Raises `ValueError` if `not result.ok`.
  - Returns `{"packages": {name: str(ver) ... sorted}, "install_order": [...], "digest": sha256_hex}` where `digest` is SHA-256 of canonical JSON (`sort_keys=True, separators=(",", ":")`) of `{"packages": ..., "install_order": ...}`.
- `format_conflict_report(result: ResolutionResult) -> str`:
  - If `result.ok`: returns `f"OK: resolved {len(result.selected)} packages"`.
  - Else returns newline-joined lines sorted by `(c.kind, c.package, c.detail)`:
    `CONFLICT [{c.kind}] {c.package}: {c.detail} (requesters: {", ".join(c.requesters)})`.

## Non-Goals
- No prerelease/build-metadata SemVer tags required (numeric `X.Y.Z` only).
- Stdlib only.

## Starter Files
- `semver.py`
- `registry.py`
- `resolver.py`
- `report.py`
"""

_E2_04_STARTER = {
    "semver.py": '''"""Semantic versioning parser and constraint evaluator."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


def parse_version(raw: str) -> Version:
    raise NotImplementedError


class ConstraintSet:
    def satisfies(self, version: Version) -> bool:
        raise NotImplementedError


def parse_constraints(expr: str) -> ConstraintSet:
    raise NotImplementedError
''',
    "registry.py": '''"""In-memory package release registry."""
from __future__ import annotations

from dataclasses import dataclass, field

from semver import Version


@dataclass(frozen=True)
class PackageRelease:
    name: str
    version: Version
    dependencies: dict[str, str] = field(default_factory=dict)
    yanked: bool = False


class PackageRegistry:
    def __init__(self) -> None:
        pass

    def register(
        self,
        name: str,
        version: str | Version,
        dependencies: dict[str, str] | None = None,
        *,
        yanked: bool = False,
    ) -> None:
        raise NotImplementedError

    def has_package(self, name: str) -> bool:
        raise NotImplementedError

    def available_versions(self, name: str, *, include_yanked: bool = False) -> list[Version]:
        raise NotImplementedError

    def get_release(self, name: str, version: Version) -> PackageRelease:
        raise NotImplementedError
''',
    "resolver.py": '''"""Backtracking dependency graph resolver."""
from __future__ import annotations

from dataclasses import dataclass

from registry import PackageRegistry
from semver import Version


@dataclass(frozen=True)
class ConflictRecord:
    kind: str
    package: str
    detail: str
    requesters: tuple[str, ...] = ()


@dataclass(frozen=True)
class ResolutionResult:
    ok: bool
    selected: dict[str, Version]
    install_order: list[str]
    conflicts: list[ConflictRecord]


def resolve(
    root_requirements: dict[str, str],
    registry: PackageRegistry,
    *,
    lock_hints: dict[str, str] | None = None,
) -> ResolutionResult:
    raise NotImplementedError
''',
    "report.py": '''"""Lockfile formatter and conflict reporter."""
from __future__ import annotations

from resolver import ResolutionResult


def format_lockfile(result: ResolutionResult) -> dict:
    raise NotImplementedError


def format_conflict_report(result: ResolutionResult) -> str:
    raise NotImplementedError
''',
}

_E2_04_REFERENCE = {
    "semver.py": '''"""Semantic versioning parser and constraint evaluator."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int
    patch: int

    def __post_init__(self) -> None:
        for name, val in (("major", self.major), ("minor", self.minor), ("patch", self.patch)):
            if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                raise ValueError(f"{name} must be a non-negative int, got {val!r}")

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


def parse_version(raw: str) -> Version:
    if not isinstance(raw, str):
        raise ValueError("version must be a string")
    s = raw.strip()
    parts = s.split(".")
    if len(parts) != 3:
        raise ValueError(f"invalid semver: {raw!r}")
    nums: list[int] = []
    for p in parts:
        if not p or not p.isdigit():
            raise ValueError(f"invalid semver component in {raw!r}")
        nums.append(int(p, 10))
    return Version(nums[0], nums[1], nums[2])


class ConstraintSet:
    def __init__(self, predicates: list[Callable[[Version], bool]], raw: str) -> None:
        self._predicates = predicates
        self.raw = raw

    def satisfies(self, version: Version) -> bool:
        return all(pred(version) for pred in self._predicates)


def _caret_upper(v: Version) -> Version:
    if v.major > 0:
        return Version(v.major + 1, 0, 0)
    if v.minor > 0:
        return Version(0, v.minor + 1, 0)
    return Version(0, 0, v.patch + 1)


def parse_constraints(expr: str) -> ConstraintSet:
    if not isinstance(expr, str):
        raise ValueError("constraint expression must be a string")
    stripped = expr.strip()
    if not stripped or stripped == "*":
        return ConstraintSet([], stripped or "*")

    preds: list[Callable[[Version], bool]] = []
    for clause in stripped.split(","):
        c = clause.strip()
        if not c or c == "*":
            continue
        if c.startswith("=="):
            target = parse_version(c[2:])
            preds.append(lambda v, t=target: v == t)
        elif c.startswith("!="):
            target = parse_version(c[2:])
            preds.append(lambda v, t=target: v != t)
        elif c.startswith(">="):
            target = parse_version(c[2:])
            preds.append(lambda v, t=target: v >= t)
        elif c.startswith("<="):
            target = parse_version(c[2:])
            preds.append(lambda v, t=target: v <= t)
        elif c.startswith(">"):
            target = parse_version(c[1:])
            preds.append(lambda v, t=target: v > t)
        elif c.startswith("<"):
            target = parse_version(c[1:])
            preds.append(lambda v, t=target: v < t)
        elif c.startswith("^"):
            lo = parse_version(c[1:])
            hi = _caret_upper(lo)
            preds.append(lambda v, lo=lo, hi=hi: lo <= v < hi)
        elif c.startswith("~"):
            lo = parse_version(c[1:])
            hi = Version(lo.major, lo.minor + 1, 0)
            preds.append(lambda v, lo=lo, hi=hi: lo <= v < hi)
        else:
            target = parse_version(c)
            preds.append(lambda v, t=target: v == t)
    return ConstraintSet(preds, stripped)
''',
    "registry.py": '''"""In-memory package release registry."""
from __future__ import annotations

from dataclasses import dataclass, field

from semver import Version, parse_version


@dataclass(frozen=True)
class PackageRelease:
    name: str
    version: Version
    dependencies: dict[str, str] = field(default_factory=dict)
    yanked: bool = False


class PackageRegistry:
    def __init__(self) -> None:
        self._packages: dict[str, dict[Version, PackageRelease]] = {}

    def register(
        self,
        name: str,
        version: str | Version,
        dependencies: dict[str, str] | None = None,
        *,
        yanked: bool = False,
    ) -> None:
        ver = version if isinstance(version, Version) else parse_version(version)
        deps = dict(dependencies) if dependencies else {}
        self._packages.setdefault(name, {})[ver] = PackageRelease(
            name=name,
            version=ver,
            dependencies=deps,
            yanked=yanked,
        )

    def has_package(self, name: str) -> bool:
        return name in self._packages

    def available_versions(self, name: str, *, include_yanked: bool = False) -> list[Version]:
        releases = self._packages.get(name, {})
        vers = [v for v, rel in releases.items() if include_yanked or not rel.yanked]
        return sorted(vers, reverse=True)

    def get_release(self, name: str, version: Version) -> PackageRelease:
        if name not in self._packages or version not in self._packages[name]:
            raise KeyError(f"release not found: {name}=={version}")
        return self._packages[name][version]
''',
    "resolver.py": '''"""Backtracking dependency graph resolver."""
from __future__ import annotations

import heapq
from dataclasses import dataclass

from registry import PackageRegistry
from semver import ConstraintSet, Version, parse_constraints, parse_version


@dataclass(frozen=True)
class ConflictRecord:
    kind: str
    package: str
    detail: str
    requesters: tuple[str, ...] = ()


@dataclass(frozen=True)
class ResolutionResult:
    ok: bool
    selected: dict[str, Version]
    install_order: list[str]
    conflicts: list[ConflictRecord]


def _find_cycle(graph: dict[str, set[str]]) -> list[str] | None:
    color: dict[str, int] = {}
    stack: list[str] = []

    def dfs(node: str) -> list[str] | None:
        color[node] = 1
        stack.append(node)
        for dep in sorted(graph.get(node, ())):
            state = color.get(dep, 0)
            if state == 1:
                idx = stack.index(dep)
                return stack[idx:] + [dep]
            if state == 0 and dep in graph:
                cyc = dfs(dep)
                if cyc is not None:
                    return cyc
        stack.pop()
        color[node] = 2
        return None

    for n in sorted(graph):
        if color.get(n, 0) == 0:
            cyc = dfs(n)
            if cyc is not None:
                return cyc
    return None


def _topo_order(selected: dict[str, Version], registry: PackageRegistry) -> list[str]:
    # Edge dep -> pkg so dependencies come before dependents
    indeg: dict[str, int] = {pkg: 0 for pkg in selected}
    dependents: dict[str, list[str]] = {pkg: [] for pkg in selected}
    for pkg, ver in selected.items():
        rel = registry.get_release(pkg, ver)
        for dep in rel.dependencies:
            if dep in selected:
                dependents[dep].append(pkg)
                indeg[pkg] += 1

    heap: list[str] = [pkg for pkg, d in indeg.items() if d == 0]
    heapq.heapify(heap)
    order: list[str] = []
    while heap:
        node = heapq.heappop(heap)
        order.append(node)
        for nxt in dependents[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                heapq.heappush(heap, nxt)
    return order


def resolve(
    root_requirements: dict[str, str],
    registry: PackageRegistry,
    *,
    lock_hints: dict[str, str] | None = None,
) -> ResolutionResult:
    parsed_hints: dict[str, Version] = {}
    if lock_hints:
        for pkg, vstr in lock_hints.items():
            try:
                parsed_hints[pkg] = parse_version(vstr)
            except ValueError:
                pass

    root_constraints: dict[str, list[tuple[str, ConstraintSet]]] = {
        pkg: [("root", parse_constraints(expr))] for pkg, expr in sorted(root_requirements.items())
    }

    conflicts_seen: dict[tuple[str, str, str], ConflictRecord] = {}

    def record_conflict(kind: str, package: str, detail: str, requesters: tuple[str, ...]) -> None:
        key = (kind, package, detail)
        if key not in conflicts_seen:
            conflicts_seen[key] = ConflictRecord(kind=kind, package=package, detail=detail, requesters=requesters)

    def collect_active_constraints(selected: dict[str, Version]) -> dict[str, list[tuple[str, ConstraintSet]]]:
        req_map: dict[str, list[tuple[str, ConstraintSet]]] = {
            pkg: list(items) for pkg, items in root_constraints.items()
        }
        for pkg, ver in selected.items():
            rel = registry.get_release(pkg, ver)
            for dep, expr in sorted(rel.dependencies.items()):
                req_map.setdefault(dep, []).append((f"{pkg}=={ver}", parse_constraints(expr)))
        return req_map

    def backtrack(selected: dict[str, Version]) -> dict[str, Version] | None:
        req_map = collect_active_constraints(selected)

        # Verify all currently selected versions still satisfy active constraints
        for pkg, ver in selected.items():
            reqs = req_map.get(pkg, [])
            for requester, cset in reqs:
                if not cset.satisfies(ver):
                    requesters = tuple(sorted({r for r, _ in reqs}))
                    record_conflict(
                        "VERSION_CONFLICT",
                        pkg,
                        f"selected {ver} rejected by {requester} ({cset.raw})",
                        requesters,
                    )
                    return None

        # Verify selected dependency graph is acyclic
        dep_graph = {
            pkg: set(registry.get_release(pkg, ver).dependencies.keys()) & set(selected.keys())
            for pkg, ver in selected.items()
        }
        cyc = _find_cycle(dep_graph)
        if cyc is not None:
            record_conflict(
                "CYCLE",
                cyc[0],
                "dependency cycle: " + " -> ".join(cyc),
                tuple(cyc[:-1]),
            )
            return None

        unresolved = sorted(pkg for pkg in req_map if pkg not in selected)
        if not unresolved:
            return dict(selected)

        next_pkg = unresolved[0]
        reqs = req_map[next_pkg]
        requesters = tuple(sorted({r for r, _ in reqs}))

        if not registry.has_package(next_pkg):
            record_conflict("MISSING_PACKAGE", next_pkg, "package not found in registry", requesters)
            return None

        candidates = registry.available_versions(next_pkg, include_yanked=False)
        matching = [v for v in candidates if all(cset.satisfies(v) for _, cset in reqs)]
        if not matching:
            exprs = "; ".join(f"{r}:{c.raw}" for r, c in reqs)
            record_conflict("VERSION_CONFLICT", next_pkg, f"no matching non-yanked version for [{exprs}]", requesters)
            return None

        hint = parsed_hints.get(next_pkg)
        if hint in matching:
            matching = [hint] + [v for v in matching if v != hint]

        for ver in matching:
            selected[next_pkg] = ver
            sol = backtrack(selected)
            if sol is not None:
                return sol
            del selected[next_pkg]

        return None

    solution = backtrack({})
    if solution is None:
        ordered_conflicts = sorted(conflicts_seen.values(), key=lambda c: (c.kind, c.package, c.detail))
        return ResolutionResult(ok=False, selected={}, install_order=[], conflicts=ordered_conflicts)

    install_order = _topo_order(solution, registry)
    return ResolutionResult(ok=True, selected=solution, install_order=install_order, conflicts=[])
''',
    "report.py": '''"""Lockfile formatter and conflict reporter."""
from __future__ import annotations

import hashlib
import json

from resolver import ResolutionResult


def format_lockfile(result: ResolutionResult) -> dict:
    if not result.ok:
        raise ValueError("cannot format lockfile for failed resolution")
    body = {
        "packages": {name: str(ver) for name, ver in sorted(result.selected.items())},
        "install_order": list(result.install_order),
    }
    raw = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    body["digest"] = hashlib.sha256(raw).hexdigest()
    return body


def format_conflict_report(result: ResolutionResult) -> str:
    if result.ok:
        return f"OK: resolved {len(result.selected)} packages"
    ordered = sorted(result.conflicts, key=lambda c: (c.kind, c.package, c.detail))
    lines = [
        f"CONFLICT [{c.kind}] {c.package}: {c.detail} (requesters: {\', \'.join(c.requesters)})"
        for c in ordered
    ]
    return "\\n".join(lines)
''',
}

_E2_04_VISIBLE_TESTS = '''from registry import PackageRegistry
from report import format_lockfile
from resolver import resolve


def test_basic_chain_resolution():
    reg = PackageRegistry()
    reg.register("app", "1.0.0", {"core": "^1.0.0"})
    reg.register("core", "1.2.0", {})
    res = resolve({"app": "^1.0.0"}, reg)
    assert res.ok is True
    assert res.install_order == ["core", "app"]
    lf = format_lockfile(res)
    assert lf["packages"] == {"app": "1.0.0", "core": "1.2.0"}
'''

_E2_04_SEALED_TESTS = '''import pytest

from registry import PackageRegistry
from report import format_conflict_report, format_lockfile
from resolver import resolve
from semver import Version, parse_constraints, parse_version


def test_semver_caret_and_tilde_edge_cases():
    assert parse_constraints("^1.2.3").satisfies(Version(1, 9, 9)) is True
    assert parse_constraints("^1.2.3").satisfies(Version(2, 0, 0)) is False
    assert parse_constraints("^0.2.3").satisfies(Version(0, 2, 9)) is True
    assert parse_constraints("^0.2.3").satisfies(Version(0, 3, 0)) is False
    assert parse_constraints("^0.0.3").satisfies(Version(0, 0, 3)) is True
    assert parse_constraints("^0.0.3").satisfies(Version(0, 0, 4)) is False
    assert parse_constraints("~1.2.3").satisfies(Version(1, 2, 9)) is True
    assert parse_constraints("~1.2.3").satisfies(Version(1, 3, 0)) is False
    assert parse_constraints(">=1.0.0, <2.0.0, !=1.5.0").satisfies(Version(1, 5, 0)) is False
    with pytest.raises(ValueError):
        parse_version("1.2")


def test_diamond_backtracking_yanked_and_lock_hints():
    reg = PackageRegistry()
    # app 2.0.0 requires lib >=2.0.0, but plugin 1.0.0 requires lib <2.0.0
    # Backtracker must downgrade app to 1.5.0 which accepts lib ^1.0.0!
    reg.register("app", "2.0.0", {"lib": ">=2.0.0"})
    reg.register("app", "1.5.0", {"lib": "^1.0.0"})
    reg.register("plugin", "1.0.0", {"lib": "<2.0.0"})
    reg.register("lib", "2.1.0", {})
    reg.register("lib", "1.4.0", {}, yanked=True)
    reg.register("lib", "1.3.0", {})
    reg.register("lib", "1.2.0", {})

    res = resolve({"app": ">=1.0.0", "plugin": "^1.0.0"}, reg)
    assert res.ok is True
    assert res.selected == {
        "app": Version(1, 5, 0),
        "lib": Version(1, 3, 0),
        "plugin": Version(1, 0, 0),
    }
    assert res.install_order == ["lib", "app", "plugin"]

    # Lock hint prefers 1.2.0 when still valid
    res_hint = resolve({"app": ">=1.0.0", "plugin": "^1.0.0"}, reg, lock_hints={"lib": "1.2.0"})
    assert res_hint.ok is True
    assert res_hint.selected["lib"] == Version(1, 2, 0)

    # Yanked lock hint must NOT be chosen
    res_yank = resolve({"app": ">=1.0.0", "plugin": "^1.0.0"}, reg, lock_hints={"lib": "1.4.0"})
    assert res_yank.ok is True
    assert res_yank.selected["lib"] == Version(1, 3, 0)

    lf = format_lockfile(res)
    assert len(lf["digest"]) == 64


def test_cycle_missing_and_conflict_reporting():
    # Cycle where a lower version breaks the cycle -> succeeds by backtracking!
    reg = PackageRegistry()
    reg.register("a", "2.0.0", {"b": "^1.0.0"})
    reg.register("a", "1.0.0", {})
    reg.register("b", "1.0.0", {"a": "^2.0.0"})
    res_ok = resolve({"a": ">=1.0.0"}, reg)
    assert res_ok.ok is True
    assert res_ok.selected == {"a": Version(1, 0, 0)}
    assert res_ok.install_order == ["a"]

    # Unavoidable cycle -> CYCLE conflict
    reg_cyc = PackageRegistry()
    reg_cyc.register("x", "1.0.0", {"y": "^1.0.0"})
    reg_cyc.register("y", "1.0.0", {"x": "^1.0.0"})
    res_cyc = resolve({"x": "^1.0.0"}, reg_cyc)
    assert res_cyc.ok is False
    assert any(c.kind == "CYCLE" for c in res_cyc.conflicts)
    assert "CYCLE" in format_conflict_report(res_cyc)
    with pytest.raises(ValueError):
        format_lockfile(res_cyc)

    # Missing package
    res_miss = resolve({"ghost": "^1.0.0"}, reg_cyc)
    assert res_miss.ok is False
    assert any(c.kind == "MISSING_PACKAGE" and c.package == "ghost" for c in res_miss.conflicts)

    # Irreconcilable version conflict
    reg_conf = PackageRegistry()
    reg_conf.register("p1", "1.0.0", {"shared": "^1.0.0"})
    reg_conf.register("p2", "1.0.0", {"shared": "^2.0.0"})
    reg_conf.register("shared", "1.0.0", {})
    reg_conf.register("shared", "2.0.0", {})
    res_conf = resolve({"p1": "1.0.0", "p2": "1.0.0"}, reg_conf)
    assert res_conf.ok is False
    assert any(c.kind == "VERSION_CONFLICT" and c.package == "shared" for c in res_conf.conflicts)
'''


CLASS_A_ORDERS: list[dict[str, Any]] = [
    {
        "order_id": "E2-01",
        "order_class": "feature_contract",
        "title": "Multi-Currency Double-Entry Ledger Reconciler",
        "contract_prompt": _E2_01_CONTRACT,
        "starter_files": _E2_01_STARTER,
        "reference_files": _E2_01_REFERENCE,
        "visible_tests": _E2_01_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_01_SEALED_TESTS,
    },
    {
        "order_id": "E2-02",
        "order_class": "feature_contract",
        "title": "Hierarchical RBAC Policy Evaluator & Hash-Chained Audit Trail",
        "contract_prompt": _E2_02_CONTRACT,
        "starter_files": _E2_02_STARTER,
        "reference_files": _E2_02_REFERENCE,
        "visible_tests": _E2_02_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_02_SEALED_TESTS,
    },
    {
        "order_id": "E2-03",
        "order_class": "feature_contract",
        "title": "Priority Rate-Limited Batch Dispatcher with Dead-Letter Queue",
        "contract_prompt": _E2_03_CONTRACT,
        "starter_files": _E2_03_STARTER,
        "reference_files": _E2_03_REFERENCE,
        "visible_tests": _E2_03_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_03_SEALED_TESTS,
    },
    {
        "order_id": "E2-04",
        "order_class": "feature_contract",
        "title": "SemVer Dependency Graph Resolver & Conflict Reporter",
        "contract_prompt": _E2_04_CONTRACT,
        "starter_files": _E2_04_STARTER,
        "reference_files": _E2_04_REFERENCE,
        "visible_tests": _E2_04_VISIBLE_TESTS,
        "sealed_integration_tests": _E2_04_SEALED_TESTS,
    },
]
