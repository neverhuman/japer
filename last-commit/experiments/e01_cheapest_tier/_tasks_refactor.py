"""Refactor task class (E1-13 .. E1-18) for the E-1 sealed benchmark suite."""

from __future__ import annotations

E1_13_STARTER = '''"""Legacy invoice pricing script with global mutable state and binary floats."""

from __future__ import annotations

TAX_RATES = {"US": 0.08, "EU": 0.20, "UK": 0.20, "OR": 0.0}
COUPONS = {"SAVE10": ("percent", 10.0, 0.0), "FLAT5": ("fixed", 5.0, 20.0)}
LAST_TOTAL = 0.0


def process_invoice(items: list[dict], coupon: str | None = None, region: str = "US") -> dict:
    """Legacy entrypoint: mutates input dicts, uses float math, writes globals."""
    global LAST_TOTAL
    subtotal = 0.0
    for item in items:
        item["line_total"] = item["unit_price"] * item["quantity"]
        subtotal += item["line_total"]
    discount = 0.0
    if coupon and coupon in COUPONS:
        kind, val, _ = COUPONS[coupon]
        discount = subtotal * (val / 100.0) if kind == "percent" else val
    tax = (subtotal - discount) * TAX_RATES.get(region, 0.08)
    total = subtotal - discount + tax
    LAST_TOTAL = total
    return {"subtotal": subtotal, "discount": discount, "tax": tax, "total": total}
'''

E1_13_REFERENCE = '''"""Stateless Decimal pricing engine with backward-compatible wrapper."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Any, Mapping, Sequence

_TWO_DP = Decimal("0.01")
_ZERO = Decimal("0.00")


def _q(val: Decimal) -> Decimal:
    return val.quantize(_TWO_DP, rounding=ROUND_HALF_UP)


def _to_decimal(val: Decimal | int | str) -> Decimal:
    if isinstance(val, bool) or isinstance(val, float):
        if isinstance(val, bool):
            raise ValueError("boolean is not a valid monetary amount")
        return Decimal(str(val))
    if isinstance(val, Decimal):
        if not val.is_finite():
            raise ValueError("monetary amount must be finite")
        return val
    return Decimal(str(val))


@dataclass(frozen=True)
class LineItem:
    sku: str
    unit_price: Decimal
    quantity: int
    tax_exempt: bool = False

    def __post_init__(self) -> None:
        if not self.sku:
            raise ValueError("sku must be non-empty")
        if not isinstance(self.unit_price, Decimal) or not self.unit_price.is_finite() or self.unit_price < 0:
            raise ValueError("unit_price must be a finite non-negative Decimal")
        if isinstance(self.quantity, bool) or not isinstance(self.quantity, int) or self.quantity < 0:
            raise ValueError("quantity must be a non-negative integer")


@dataclass(frozen=True)
class CouponRule:
    code: str
    kind: str
    value: Decimal
    min_subtotal: Decimal = _ZERO

    def __post_init__(self) -> None:
        if not self.code:
            raise ValueError("code must be non-empty")
        if self.kind not in ("percent", "fixed"):
            raise ValueError(f"unsupported coupon kind: {self.kind!r}")
        if not isinstance(self.value, Decimal) or not self.value.is_finite() or self.value < 0:
            raise ValueError("coupon value must be a finite non-negative Decimal")
        if self.kind == "percent" and self.value > Decimal("100"):
            raise ValueError("percent coupon cannot exceed 100")
        if not isinstance(self.min_subtotal, Decimal) or not self.min_subtotal.is_finite() or self.min_subtotal < 0:
            raise ValueError("min_subtotal must be a finite non-negative Decimal")


@dataclass(frozen=True)
class InvoiceTotals:
    subtotal: Decimal
    discount: Decimal
    taxable_amount: Decimal
    tax: Decimal
    total: Decimal


class PricingEngine:
    def __init__(
        self,
        tax_rates: Mapping[str, Decimal],
        coupons: Mapping[str, CouponRule] | None = None,
    ) -> None:
        self._tax_rates: dict[str, Decimal] = {}
        for region, rate in tax_rates.items():
            if not isinstance(rate, Decimal) or not rate.is_finite() or rate < 0:
                raise ValueError(f"invalid tax rate for {region!r}")
            self._tax_rates[region] = rate
        self._coupons: dict[str, CouponRule] = dict(coupons) if coupons else {}

    def price(
        self,
        items: Sequence[LineItem],
        *,
        coupon_code: str | None = None,
        region: str,
    ) -> InvoiceTotals:
        if region not in self._tax_rates:
            raise ValueError(f"unknown tax region: {region!r}")

        raw_subtotal = sum((it.unit_price * it.quantity for it in items), Decimal("0"))
        raw_taxable = sum((it.unit_price * it.quantity for it in items if not it.tax_exempt), Decimal("0"))
        subtotal = _q(raw_subtotal)
        taxable_subtotal = _q(raw_taxable)

        discount = _ZERO
        if coupon_code is not None:
            if coupon_code not in self._coupons:
                raise ValueError(f"unknown coupon code: {coupon_code!r}")
            rule = self._coupons[coupon_code]
            if subtotal >= rule.min_subtotal:
                if rule.kind == "percent":
                    discount = _q(subtotal * rule.value / Decimal("100"))
                else:
                    discount = min(subtotal, _q(rule.value))

        if subtotal == _ZERO or taxable_subtotal == _ZERO:
            taxable_amount = _ZERO
        else:
            taxable_discount = _q(discount * taxable_subtotal / subtotal)
            taxable_amount = max(_ZERO, _q(taxable_subtotal - taxable_discount))

        tax = _q(taxable_amount * self._tax_rates[region])
        total = _q(subtotal - discount + tax)
        return InvoiceTotals(
            subtotal=subtotal,
            discount=discount,
            taxable_amount=taxable_amount,
            tax=tax,
            total=total,
        )


def _default_engine() -> PricingEngine:
    return PricingEngine(
        tax_rates={
            "US": Decimal("0.08"),
            "EU": Decimal("0.20"),
            "UK": Decimal("0.20"),
            "OR": Decimal("0.00"),
        },
        coupons={
            "SAVE10": CouponRule("SAVE10", "percent", Decimal("10"), Decimal("0.00")),
            "FLAT5": CouponRule("FLAT5", "fixed", Decimal("5.00"), Decimal("20.00")),
        },
    )


def process_invoice(
    items: Sequence[Mapping[str, Any]],
    coupon: str | None = None,
    region: str = "US",
) -> dict[str, Decimal]:
    """Pure, non-mutating backward-compatible wrapper around PricingEngine."""
    parsed_items = [
        LineItem(
            sku=str(item.get("sku", f"item-{idx}")),
            unit_price=_to_decimal(item["unit_price"]),
            quantity=int(item["quantity"]),
            tax_exempt=bool(item.get("tax_exempt", False)),
        )
        for idx, item in enumerate(items)
    ]
    totals = _default_engine().price(parsed_items, coupon_code=coupon, region=region)
    return {
        "subtotal": totals.subtotal,
        "discount": totals.discount,
        "taxable_amount": totals.taxable_amount,
        "tax": totals.tax,
        "total": totals.total,
    }
'''

E1_13_TESTS = '''import copy
from decimal import Decimal
import pytest
from solution import CouponRule, InvoiceTotals, LineItem, PricingEngine, process_invoice


def test_exact_decimal_arithmetic_no_binary_float_drift():
    eng = PricingEngine(tax_rates={"US": Decimal("0.0825")})
    items = [
        LineItem("A", Decimal("0.10"), 1),
        LineItem("B", Decimal("0.20"), 1),
    ]
    res = eng.price(items, region="US")
    assert isinstance(res, InvoiceTotals)
    assert res.subtotal == Decimal("0.30")
    assert res.discount == Decimal("0.00")
    assert res.taxable_amount == Decimal("0.30")
    assert res.tax == Decimal("0.02")  # 0.02475 -> 0.02
    assert res.total == Decimal("0.32")


def test_proportional_discount_with_mixed_tax_exempt_items():
    eng = PricingEngine(
        tax_rates={"EU": Decimal("0.20")},
        coupons={"TENOFF": CouponRule("TENOFF", "fixed", Decimal("10.00"), Decimal("50.00"))},
    )
    items = [
        LineItem("book", Decimal("30.00"), 1, tax_exempt=True),
        LineItem("lamp", Decimal("70.00"), 1, tax_exempt=False),
    ]
    res = eng.price(items, coupon_code="TENOFF", region="EU")
    assert res.subtotal == Decimal("100.00")
    assert res.discount == Decimal("10.00")
    # 70% of discount ($7.00) applies to taxable $70 -> $63.00 taxable
    assert res.taxable_amount == Decimal("63.00")
    assert res.tax == Decimal("12.60")
    assert res.total == Decimal("102.60")


def test_coupon_min_subtotal_and_fixed_discount_clamp():
    eng = PricingEngine(
        tax_rates={"OR": Decimal("0.00")},
        coupons={
            "MIN50": CouponRule("MIN50", "fixed", Decimal("25.00"), Decimal("50.00")),
            "HUGE": CouponRule("HUGE", "fixed", Decimal("500.00"), Decimal("0.00")),
        },
    )
    small = [LineItem("x", Decimal("10.00"), 2)]
    assert eng.price(small, coupon_code="MIN50", region="OR").discount == Decimal("0.00")
    clamped = eng.price(small, coupon_code="HUGE", region="OR")
    assert clamped.discount == Decimal("20.00")
    assert clamped.total == Decimal("0.00")


def test_instance_isolation_when_mutating_caller_dicts():
    rates = {"US": Decimal("0.10")}
    coupons = {"C1": CouponRule("C1", "percent", Decimal("10"))}
    eng1 = PricingEngine(rates, coupons)
    rates["US"] = Decimal("0.50")
    coupons.clear()
    eng2 = PricingEngine({"US": Decimal("0.05")})
    items = [LineItem("p", Decimal("100.00"), 1)]
    assert eng1.price(items, coupon_code="C1", region="US").tax == Decimal("9.00")
    assert eng2.price(items, region="US").tax == Decimal("5.00")


def test_backward_compatible_process_invoice_does_not_mutate_inputs():
    raw = [{"sku": "s1", "unit_price": "12.50", "quantity": 2}]
    snapshot = copy.deepcopy(raw)
    out = process_invoice(raw, coupon="FLAT5", region="US")
    assert raw == snapshot
    assert out["subtotal"] == Decimal("25.00")
    assert out["discount"] == Decimal("5.00")
    assert out["tax"] == Decimal("1.60")
    assert out["total"] == Decimal("21.60")


def test_unknown_region_coupon_and_invalid_models_raise():
    eng = PricingEngine({"US": Decimal("0.08")})
    with pytest.raises(ValueError):
        eng.price([], region="MARS")
    with pytest.raises(ValueError):
        eng.price([], coupon_code="NOPE", region="US")
    with pytest.raises(ValueError):
        LineItem("a", Decimal("-1.00"), 1)
    with pytest.raises(ValueError):
        CouponRule("BAD", "percent", Decimal("150"))
'''

E1_14_STARTER = '''"""Legacy unsafe expression evaluator using eval() and naive recursion."""

from __future__ import annotations


class ExpressionError(ValueError):
    """Raised on syntax, unknown variable/function, or math errors."""


def evaluate(expr: str, variables: dict[str, float] | None = None) -> float:
    # LEGACY DEFECT: unsafe eval(), no tokenize/parse_to_rpn API, crashes on deep nesting
    env = dict(variables or {})
    try:
        return float(eval(expr, {"__builtins__": {}}, env))
    except Exception as exc:
        raise ExpressionError(str(exc)) from exc
'''

E1_14_REFERENCE = '''"""Safe iterative math expression lexer, shunting-yard parser, and RPN evaluator."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


class ExpressionError(ValueError):
    """Raised on syntax, unknown variable/function, or math errors."""


@dataclass(frozen=True)
class Token:
    kind: str  # NUMBER, IDENT, OP, UNARY, FUNC, LPAREN, RPAREN, COMMA
    value: str
    arity: int = 0


_PREC: dict[str, tuple[int, bool]] = {
    "+": (1, False),
    "-": (1, False),
    "*": (2, False),
    "/": (2, False),
    "//": (2, False),
    "%": (2, False),
    "u+": (3, True),
    "u-": (3, True),
    "**": (4, True),
}

_FUNCTIONS = frozenset({"min", "max", "abs", "round"})


def tokenize(expr: str) -> list[Token]:
    if not isinstance(expr, str) or not expr.strip():
        raise ExpressionError("expression must be a non-empty string")
    tokens: list[Token] = []
    i = 0
    n = len(expr)

    while i < n:
        ch = expr[i]
        if ch.isspace():
            i += 1
            continue

        if ch.isdigit() or (ch == "." and i + 1 < n and expr[i + 1].isdigit()):
            start = i
            has_dot = False
            while i < n and (expr[i].isdigit() or (expr[i] == "." and not has_dot)):
                if expr[i] == ".":
                    has_dot = True
                i += 1
            if i < n and expr[i] in ("e", "E"):
                exp_pos = i
                i += 1
                if i < n and expr[i] in ("+", "-"):
                    i += 1
                exp_digits = i
                while i < n and expr[i].isdigit():
                    i += 1
                if i == exp_digits:
                    raise ExpressionError(f"invalid scientific notation near index {exp_pos}")
            tokens.append(Token("NUMBER", expr[start:i]))
            continue

        if ch.isalpha() or ch == "_":
            start = i
            i += 1
            while i < n and (expr[i].isalnum() or expr[i] == "_"):
                i += 1
            tokens.append(Token("IDENT", expr[start:i]))
            continue

        if expr[i : i + 2] in ("**", "//"):
            tokens.append(Token("OP", expr[i : i + 2]))
            i += 2
            continue

        if ch in ("+", "-", "*", "/", "%"):
            tokens.append(Token("OP", ch))
            i += 1
            continue

        if ch == "(":
            tokens.append(Token("LPAREN", "("))
            i += 1
            continue

        if ch == ")":
            tokens.append(Token("RPAREN", ")"))
            i += 1
            continue

        if ch == ",":
            tokens.append(Token("COMMA", ","))
            i += 1
            continue

        raise ExpressionError(f"unexpected character {ch!r} at index {i}")

    return tokens


def parse_to_rpn(tokens: Sequence[Token]) -> list[Token]:
    if not tokens:
        raise ExpressionError("empty token stream")
    output: list[Token] = []
    op_stack: list[Token] = []
    # Track function call frames: list of [func_name, arg_count, expecting_first_arg]
    call_stack: list[list[object]] = []
    expect_operand = True

    i = 0
    n = len(tokens)
    while i < n:
        tok = tokens[i]

        if tok.kind == "NUMBER":
            if not expect_operand:
                raise ExpressionError(f"unexpected number {tok.value!r}")
            output.append(tok)
            expect_operand = False
            i += 1
            continue

        if tok.kind == "IDENT":
            if not expect_operand:
                raise ExpressionError(f"unexpected identifier {tok.value!r}")
            if i + 1 < n and tokens[i + 1].kind == "LPAREN":
                if tok.value not in _FUNCTIONS:
                    raise ExpressionError(f"unknown function: {tok.value!r}")
                op_stack.append(Token("FUNC", tok.value))
                op_stack.append(Token("LPAREN", "("))
                call_stack.append([tok.value, 0, True])
                expect_operand = True
                i += 2
                continue
            output.append(tok)
            expect_operand = False
            i += 1
            continue

        if tok.kind == "LPAREN":
            if not expect_operand:
                raise ExpressionError("unexpected '('")
            op_stack.append(tok)
            expect_operand = True
            i += 1
            continue

        if tok.kind == "COMMA":
            if expect_operand or not call_stack:
                raise ExpressionError("unexpected ','")
            while op_stack and op_stack[-1].kind != "LPAREN":
                output.append(op_stack.pop())
            if not op_stack:
                raise ExpressionError("mismatched ',' or parentheses")
            call_stack[-1][1] = int(call_stack[-1][1]) + 1
            call_stack[-1][2] = False
            expect_operand = True
            i += 1
            continue

        if tok.kind == "RPAREN":
            if expect_operand:
                raise ExpressionError("empty parentheses or missing operand before ')'")
            while op_stack and op_stack[-1].kind != "LPAREN":
                output.append(op_stack.pop())
            if not op_stack:
                raise ExpressionError("unmatched ')'")
            op_stack.pop()  # pop LPAREN
            if op_stack and op_stack[-1].kind == "FUNC":
                fn_tok = op_stack.pop()
                frame = call_stack.pop()
                arity = int(frame[1]) + 1
                output.append(Token("FUNC", fn_tok.value, arity=arity))
            expect_operand = False
            i += 1
            continue

        if tok.kind == "OP":
            if expect_operand:
                if tok.value in ("+", "-"):
                    # Prefix unary NEVER pops preceding operators so 2 ** -3 parses as 2 ** (-3)
                    op_stack.append(Token("UNARY", "u" + tok.value))
                    expect_operand = True
                    i += 1
                    continue
                raise ExpressionError(f"unexpected binary operator {tok.value!r}")
            prec, right_assoc = _PREC[tok.value]
            while op_stack and op_stack[-1].kind in ("OP", "UNARY"):
                top_prec, _ = _PREC[op_stack[-1].value]
                if (not right_assoc and top_prec >= prec) or (right_assoc and top_prec > prec):
                    output.append(op_stack.pop())
                else:
                    break
            op_stack.append(tok)
            expect_operand = True
            i += 1
            continue

        raise ExpressionError(f"unsupported token: {tok!r}")

    if expect_operand:
        raise ExpressionError("expression ends unexpectedly expecting operand")

    while op_stack:
        top = op_stack.pop()
        if top.kind in ("LPAREN", "FUNC"):
            raise ExpressionError("unclosed '('")
        output.append(top)

    return output


def evaluate(expr: str, variables: Mapping[str, float] | None = None) -> float:
    rpn = parse_to_rpn(tokenize(expr))
    env: Mapping[str, float] = {} if variables is None else variables
    stack: list[float] = []

    for tok in rpn:
        if tok.kind == "NUMBER":
            stack.append(float(tok.value))
        elif tok.kind == "IDENT":
            if tok.value not in env:
                raise ExpressionError(f"unknown variable: {tok.value!r}")
            val = env[tok.value]
            if isinstance(val, bool) or not isinstance(val, (int, float)):
                raise ExpressionError(f"variable {tok.value!r} must be numeric")
            stack.append(float(val))
        elif tok.kind == "UNARY":
            if not stack:
                raise ExpressionError("missing unary operand")
            a = stack.pop()
            stack.append(a if tok.value == "u+" else -a)
        elif tok.kind == "OP":
            if len(stack) < 2:
                raise ExpressionError("missing binary operand")
            b = stack.pop()
            a = stack.pop()
            try:
                if tok.value == "+":
                    stack.append(a + b)
                elif tok.value == "-":
                    stack.append(a - b)
                elif tok.value == "*":
                    stack.append(a * b)
                elif tok.value == "/":
                    stack.append(a / b)
                elif tok.value == "//":
                    stack.append(a // b)
                elif tok.value == "%":
                    stack.append(a % b)
                elif tok.value == "**":
                    stack.append(a ** b)
                else:
                    raise ExpressionError(f"unknown operator: {tok.value!r}")
            except (ZeroDivisionError, OverflowError) as exc:
                raise ExpressionError(str(exc)) from exc
        elif tok.kind == "FUNC":
            if len(stack) < tok.arity:
                raise ExpressionError(f"not enough arguments for {tok.value}")
            args = stack[-tok.arity :]
            del stack[-tok.arity :]
            if tok.value == "abs":
                if tok.arity != 1:
                    raise ExpressionError("abs() takes exactly 1 argument")
                stack.append(abs(args[0]))
            elif tok.value == "min":
                if tok.arity < 1:
                    raise ExpressionError("min() takes at least 1 argument")
                stack.append(min(args))
            elif tok.value == "max":
                if tok.arity < 1:
                    raise ExpressionError("max() takes at least 1 argument")
                stack.append(max(args))
            elif tok.value == "round":
                if tok.arity == 1:
                    stack.append(float(round(args[0])))
                elif tok.arity == 2:
                    stack.append(float(round(args[0], int(args[1]))))
                else:
                    raise ExpressionError("round() takes 1 or 2 arguments")
        else:
            raise ExpressionError(f"unexpected RPN token: {tok!r}")

    if len(stack) != 1:
        raise ExpressionError("malformed expression")
    return float(stack[0])
'''

E1_14_TESTS = '''import ast
import inspect
import math
import pytest
import solution
from solution import ExpressionError, Token, evaluate, parse_to_rpn, tokenize


def test_no_unsafe_eval_exec_or_compile_in_source():
    tree = ast.parse(inspect.getsource(solution))
    forbidden = {"eval", "exec", "compile"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in forbidden, f"forbidden call {node.func.id}"


def test_python_precedence_for_right_associative_power_and_unary():
    assert evaluate("2 ** 3 ** 2") == 512.0
    assert evaluate("-2 ** 2") == -4.0
    assert math.isclose(evaluate("2 ** -3"), 0.125)
    assert math.isclose(evaluate("2 ** -3 ** 2"), 2.0 ** -9)
    assert evaluate("--5 + -3 * -2") == 11.0


def test_variables_and_builtin_functions():
    assert math.isclose(
        evaluate("max(abs(-x), min(y + 1, 10)) + round(3.14159, 2)", {"x": 4.5, "y": 2.0}),
        7.64,
    )
    assert evaluate("1e3 // 3 + 10 % 3") == 334.0


def test_deep_nesting_and_long_chains_without_recursion_error():
    long_sum = " + ".join(["1"] * 2000)
    assert evaluate(long_sum) == 2000.0
    deep_parens = "(" * 1500 + "42" + ")" * 1500
    assert evaluate(deep_parens) == 42.0
    deep_unary = "-" * 1501 + "7"
    assert evaluate(deep_unary) == -7.0


def test_tokenize_and_rpn_public_contract():
    toks = tokenize("1 + 2 * 3")
    assert all(isinstance(t, Token) for t in toks)
    rpn = parse_to_rpn(toks)
    assert [t.value for t in rpn] == ["1", "2", "3", "*", "+"]


def test_errors_raise_expression_error():
    for bad in (
        "",
        "1 / 0",
        "unknown_var + 1",
        "__import__('os')",
        "1 + * 2",
        "(1 + 2",
        "1 + 2)",
        "abs(1, 2)",
        "1 2",
    ):
        with pytest.raises(ExpressionError):
            evaluate(bad, {"x": 1.0})
'''

E1_15_STARTER = '''"""Legacy synchronous job runner tightly coupled to real time and globals."""

from __future__ import annotations

import time
from typing import Callable

REGISTRY: list[tuple[str, Callable[[], object]]] = []


def register_job(job_id: str, fn: Callable[[], object]) -> None:
    REGISTRY.append((job_id, fn))


def run_all() -> dict[str, object]:
    # LEGACY DEFECT: global registry, real time.sleep, no DAG/priority/retry_on support
    results = {}
    for job_id, fn in REGISTRY:
        try:
            results[job_id] = fn()
        except Exception:
            time.sleep(0.01)
            results[job_id] = fn()
    return results
'''

E1_15_REFERENCE = '''"""Pure deterministic DAG workflow scheduler with injectable clock and sleeper."""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from typing import Any, Callable, Sequence


@dataclass(frozen=True)
class JobSpec:
    job_id: str
    fn: Callable[[], Any]
    deps: tuple[str, ...] = ()
    priority: int = 0
    max_retries: int = 0
    retry_delay: float = 0.0
    retry_on: tuple[type[BaseException], ...] = (Exception,)

    def __post_init__(self) -> None:
        if not self.job_id:
            raise ValueError("job_id must be non-empty")
        if self.max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        if self.retry_delay < 0:
            raise ValueError("retry_delay must be non-negative")


@dataclass(frozen=True)
class JobResult:
    job_id: str
    status: str  # "succeeded", "failed", "skipped"
    attempts: int
    started_at: float | None
    finished_at: float | None
    value: Any = None
    error: BaseException | None = None


class WorkflowScheduler:
    def __init__(
        self,
        clock: Callable[[], float],
        sleeper: Callable[[float], None],
    ) -> None:
        self._clock = clock
        self._sleeper = sleeper

    def _validate_dag(self, specs: dict[str, JobSpec]) -> tuple[dict[str, set[str]], dict[str, list[str]]]:
        deps_map: dict[str, set[str]] = {}
        dependents: dict[str, list[str]] = {jid: [] for jid in specs}
        for jid, spec in specs.items():
            uniq = set(spec.deps)
            for d in uniq:
                if d not in specs:
                    raise ValueError(f"job {jid!r} depends on unknown job {d!r}")
                dependents[d].append(jid)
            deps_map[jid] = uniq

        # Cycle check via Kahn's algorithm
        in_deg = {jid: len(dset) for jid, dset in deps_map.items()}
        ready = [jid for jid, deg in in_deg.items() if deg == 0]
        visited = 0
        while ready:
            cur = ready.pop()
            visited += 1
            for nxt in dependents[cur]:
                in_deg[nxt] -= 1
                if in_deg[nxt] == 0:
                    ready.append(nxt)
        if visited != len(specs):
            raise ValueError("dependency cycle detected in workflow jobs")
        return deps_map, dependents

    def run(self, jobs: Sequence[JobSpec]) -> dict[str, JobResult]:
        specs: dict[str, JobSpec] = {}
        for job in jobs:
            if job.job_id in specs:
                raise ValueError(f"duplicate job_id: {job.job_id!r}")
            specs[job.job_id] = job

        deps_map, dependents = self._validate_dag(specs)
        remaining_deps = {jid: len(dset) for jid, dset in deps_map.items()}
        heap: list[tuple[int, str]] = [
            (-specs[jid].priority, jid) for jid, deg in remaining_deps.items() if deg == 0
        ]
        heapq.heapify(heap)

        results: dict[str, JobResult] = {}
        failed_or_skipped: set[str] = set()

        while heap:
            _, jid = heapq.heappop(heap)
            spec = specs[jid]

            if any(d in failed_or_skipped for d in deps_map[jid]):
                failed_or_skipped.add(jid)
                results[jid] = JobResult(
                    job_id=jid,
                    status="skipped",
                    attempts=0,
                    started_at=None,
                    finished_at=None,
                    value=None,
                    error=None,
                )
            else:
                started_at = float(self._clock())
                attempts = 0
                value: Any = None
                last_err: BaseException | None = None
                succeeded = False

                while True:
                    attempts += 1
                    try:
                        value = spec.fn()
                        succeeded = True
                        break
                    except BaseException as exc:
                        last_err = exc
                        retryable = isinstance(exc, spec.retry_on)
                        if retryable and attempts <= spec.max_retries:
                            if spec.retry_delay > 0:
                                self._sleeper(spec.retry_delay)
                            continue
                        break

                finished_at = float(self._clock())
                if succeeded:
                    results[jid] = JobResult(
                        job_id=jid,
                        status="succeeded",
                        attempts=attempts,
                        started_at=started_at,
                        finished_at=finished_at,
                        value=value,
                        error=None,
                    )
                else:
                    failed_or_skipped.add(jid)
                    results[jid] = JobResult(
                        job_id=jid,
                        status="failed",
                        attempts=attempts,
                        started_at=started_at,
                        finished_at=finished_at,
                        value=None,
                        error=last_err,
                    )

            for nxt in dependents[jid]:
                remaining_deps[nxt] -= 1
                if remaining_deps[nxt] == 0:
                    heapq.heappush(heap, (-specs[nxt].priority, nxt))

        return results
'''

E1_15_TESTS = '''import pytest
from solution import JobResult, JobSpec, WorkflowScheduler


class FakeEnv:
    def __init__(self) -> None:
        self.t = 0.0
        self.sleeps: list[float] = []

    def clock(self) -> float:
        return self.t

    def sleep(self, dt: float) -> None:
        self.sleeps.append(dt)
        self.t += dt


def test_priority_and_lexicographical_execution_order():
    env = FakeEnv()
    order: list[str] = []

    def mk(name: str):
        def _fn():
            order.append(name)
            env.t += 1.0
            return name
        return _fn

    jobs = [
        JobSpec("low", mk("low"), priority=1),
        JobSpec("high_b", mk("high_b"), priority=10),
        JobSpec("high_a", mk("high_a"), priority=10),
        JobSpec("after_a", mk("after_a"), deps=("high_a",), priority=20),
    ]
    res = WorkflowScheduler(env.clock, env.sleep).run(jobs)
    # high_a runs first (prio 10, 'high_a' < 'high_b'), unlocking after_a (prio 20) BEFORE high_b!
    assert order == ["high_a", "after_a", "high_b", "low"]
    assert all(r.status == "succeeded" for r in res.values())
    assert res["high_a"].started_at == 0.0 and res["high_a"].finished_at == 1.0


def test_retry_policy_sleeps_between_attempts_only_for_retryable_errors():
    env = FakeEnv()
    calls = {"flaky": 0, "fatal": 0}

    def flaky():
        calls["flaky"] += 1
        if calls["flaky"] < 3:
            raise TimeoutError("transient")
        return "ok"

    def fatal():
        calls["fatal"] += 1
        raise ValueError("bad input")

    jobs = [
        JobSpec("flaky", flaky, max_retries=2, retry_delay=2.5, retry_on=(TimeoutError,)),
        JobSpec("fatal", fatal, max_retries=3, retry_delay=1.0, retry_on=(TimeoutError,)),
    ]
    res = WorkflowScheduler(env.clock, env.sleep).run(jobs)
    assert res["flaky"].status == "succeeded"
    assert res["flaky"].attempts == 3
    assert res["flaky"].value == "ok"
    assert res["fatal"].status == "failed"
    assert res["fatal"].attempts == 1
    assert isinstance(res["fatal"].error, ValueError)
    assert env.sleeps == [2.5, 2.5]


def test_failed_dependency_skips_transitive_dependents_without_calling_fn():
    env = FakeEnv()
    called: list[str] = []

    def fail():
        called.append("a")
        raise RuntimeError("boom")

    def make_ok(name: str):
        def _fn():
            called.append(name)
            return name
        return _fn

    jobs = [
        JobSpec("a", fail),
        JobSpec("b", make_ok("b"), deps=("a",)),
        JobSpec("c", make_ok("c"), deps=("b",)),
        JobSpec("independent", make_ok("independent")),
    ]
    res = WorkflowScheduler(env.clock, env.sleep).run(jobs)
    assert called == ["a", "independent"]
    assert res["a"].status == "failed"
    assert res["b"].status == "skipped" and res["b"].attempts == 0
    assert res["c"].status == "skipped" and res["c"].attempts == 0
    assert res["independent"].status == "succeeded"


def test_cycle_and_missing_dep_raise_before_running_any_job():
    env = FakeEnv()
    ran = []

    def side_effect():
        ran.append(True)

    with pytest.raises(ValueError):
        WorkflowScheduler(env.clock, env.sleep).run([
            JobSpec("ok", side_effect),
            JobSpec("x", side_effect, deps=("y",)),
            JobSpec("y", side_effect, deps=("x",)),
        ])
    assert ran == []

    with pytest.raises(ValueError):
        WorkflowScheduler(env.clock, env.sleep).run([
            JobSpec("ok", side_effect),
            JobSpec("bad", side_effect, deps=("ghost",)),
        ])
    assert ran == []


def test_duplicate_job_id_rejected_and_multiple_instances_isolated():
    env1, env2 = FakeEnv(), FakeEnv()
    s1 = WorkflowScheduler(env1.clock, env1.sleep)
    s2 = WorkflowScheduler(env2.clock, env2.sleep)
    with pytest.raises(ValueError):
        s1.run([JobSpec("dup", lambda: 1), JobSpec("dup", lambda: 2)])
    r1 = s1.run([JobSpec("j", lambda: 10)])
    r2 = s2.run([JobSpec("j", lambda: 20)])
    assert r1["j"].value == 10 and r2["j"].value == 20


def test_retry_exhaustion_does_not_sleep_after_final_failure():
    env = FakeEnv()
    def always_fail():
        raise IOError("down")
    res = WorkflowScheduler(env.clock, env.sleep).run([
        JobSpec("j", always_fail, max_retries=2, retry_delay=3.0, retry_on=(IOError,))
    ])
    assert res["j"].status == "failed"
    assert res["j"].attempts == 3
    assert env.sleeps == [3.0, 3.0]
'''

E1_16_STARTER = '''"""Legacy O(N^2) global-list log latency aggregator."""

from __future__ import annotations

EVENTS: list[dict] = []


def record_event(event: dict) -> None:
    event["recorded"] = True
    EVENTS.append(event)


def summarize(now: float, window_seconds: float, service: str | None = None) -> dict:
    # LEGACY DEFECT: global mutable state, full O(N) scan without eviction, mutates input
    lats = [
        e["latency_ms"]
        for e in EVENTS
        if now - window_seconds <= e["ts"] <= now and (service is None or e["service"] == service)
    ]
    lats.sort()
    return {"count": len(lats), "max_ms": lats[-1] if lats else 0.0}
'''

E1_16_REFERENCE = '''"""Indexed streaming sliding-window latency and error-rate analyzer."""

from __future__ import annotations

import heapq
import math
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class WindowSummary:
    count: int
    error_count: int
    error_rate: float
    p50_ms: float | None
    p95_ms: float | None
    max_ms: float | None


def _percentile(sorted_vals: list[float], q: float) -> float:
    pos = q * (len(sorted_vals) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] + (pos - lo) * (sorted_vals[hi] - sorted_vals[lo])


class SlidingWindowMetrics:
    def __init__(self, window_seconds: float) -> None:
        if isinstance(window_seconds, bool) or not isinstance(window_seconds, (int, float)):
            raise ValueError("window_seconds must be a finite positive number")
        w = float(window_seconds)
        if not math.isfinite(w) or w <= 0.0:
            raise ValueError("window_seconds must be a finite positive number")
        self.window_seconds = w
        self._seq = 0
        self._evicted_before: float | None = None
        # Min-heaps of (timestamp, seq, latency_ms, is_error)
        self._all_heap: list[tuple[float, int, float, bool]] = []
        self._by_service: dict[str, list[tuple[float, int, float, bool]]] = defaultdict(list)

    def ingest(
        self,
        timestamp: float,
        service: str,
        latency_ms: float,
        is_error: bool = False,
    ) -> None:
        if isinstance(timestamp, bool) or not isinstance(timestamp, (int, float)) or not math.isfinite(float(timestamp)):
            raise ValueError("timestamp must be finite")
        if not service:
            raise ValueError("service must be non-empty")
        if isinstance(latency_ms, bool) or not isinstance(latency_ms, (int, float)):
            raise ValueError("latency_ms must be a finite non-negative number")
        lat = float(latency_ms)
        if not math.isfinite(lat) or lat < 0.0:
            raise ValueError("latency_ms must be a finite non-negative number")

        ts = float(timestamp)
        if self._evicted_before is not None and ts < self._evicted_before:
            # Already outside the evicted horizon; ignore safely.
            return

        self._seq += 1
        entry = (ts, self._seq, lat, bool(is_error))
        heapq.heappush(self._all_heap, entry)
        heapq.heappush(self._by_service[service], entry)

    def evict(self, now: float) -> int:
        if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(float(now)):
            raise ValueError("now must be finite")
        cutoff = float(now) - self.window_seconds
        if self._evicted_before is None or cutoff > self._evicted_before:
            self._evicted_before = cutoff
        eff_cutoff = self._evicted_before

        removed = 0
        while self._all_heap and self._all_heap[0][0] < eff_cutoff:
            heapq.heappop(self._all_heap)
            removed += 1

        empty_services: list[str] = []
        for svc, h in self._by_service.items():
            while h and h[0][0] < eff_cutoff:
                heapq.heappop(h)
            if not h:
                empty_services.append(svc)
        for svc in empty_services:
            del self._by_service[svc]
        return removed

    def query(self, now: float, service: str | None = None) -> WindowSummary:
        if isinstance(now, bool) or not isinstance(now, (int, float)) or not math.isfinite(float(now)):
            raise ValueError("now must be finite")
        hi = float(now)
        lo = hi - self.window_seconds
        source = self._all_heap if service is None else self._by_service.get(service, ())

        lats: list[float] = []
        errors = 0
        for ts, _, lat, is_err in source:
            if lo <= ts <= hi:
                lats.append(lat)
                if is_err:
                    errors += 1

        if not lats:
            return WindowSummary(
                count=0,
                error_count=0,
                error_rate=0.0,
                p50_ms=None,
                p95_ms=None,
                max_ms=None,
            )
        lats.sort()
        count = len(lats)
        return WindowSummary(
            count=count,
            error_count=errors,
            error_rate=errors / count,
            p50_ms=_percentile(lats, 0.50),
            p95_ms=_percentile(lats, 0.95),
            max_ms=lats[-1],
        )
'''

E1_16_TESTS = '''import math
import time
import pytest
from solution import SlidingWindowMetrics, WindowSummary


def test_inclusive_window_bounds_and_out_of_order_events():
    m = SlidingWindowMetrics(window_seconds=10.0)
    m.ingest(105.0, "api", 20.0, is_error=False)
    m.ingest(100.0, "api", 10.0, is_error=True)   # exact lower boundary for now=110.0
    m.ingest(110.0, "api", 30.0, is_error=False)  # exact upper boundary for now=110.0
    m.ingest(99.99, "api", 999.0, is_error=True)  # just outside lower bound
    m.ingest(110.01, "api", 888.0, is_error=True) # future relative to now=110.0

    s = m.query(110.0, service="api")
    assert isinstance(s, WindowSummary)
    assert s.count == 3
    assert s.error_count == 1
    assert math.isclose(s.error_rate, 1.0 / 3.0)
    assert math.isclose(s.p50_ms, 20.0)
    assert math.isclose(s.p95_ms, 29.0)  # linear interp at 0.95 * 2 = 1.9 -> 20 + 0.9*10 = 29
    assert math.isclose(s.max_ms, 30.0)


def test_per_service_and_global_queries_and_empty_window():
    m = SlidingWindowMetrics(window_seconds=60.0)
    m.ingest(10.0, "auth", 10.0, is_error=False)
    m.ingest(20.0, "auth", 50.0, is_error=True)
    m.ingest(30.0, "billing", 100.0, is_error=False)

    g = m.query(50.0)
    assert g.count == 3 and g.error_count == 1 and math.isclose(g.p50_ms, 50.0)
    a = m.query(50.0, service="auth")
    assert a.count == 2 and math.isclose(a.p50_ms, 30.0)
    none_svc = m.query(50.0, service="missing")
    assert none_svc == WindowSummary(0, 0, 0.0, None, None, None)


def test_evict_prunes_expired_and_ignores_stale_late_arrivals():
    m = SlidingWindowMetrics(window_seconds=10.0)
    m.ingest(1.0, "svc", 5.0)
    m.ingest(5.0, "svc", 15.0)
    m.ingest(12.0, "svc", 25.0)
    assert m.evict(15.0) == 1  # cutoff 5.0 -> removes ts=1.0 only (ts=5.0 stays!)
    assert m.query(15.0).count == 2
    # Late arrival older than evicted horizon 5.0 is dropped
    m.ingest(2.0, "svc", 500.0)
    assert m.query(15.0).count == 2


def test_multiple_instances_have_zero_shared_state():
    m1 = SlidingWindowMetrics(10.0)
    m2 = SlidingWindowMetrics(10.0)
    m1.ingest(5.0, "a", 12.0)
    assert m1.query(10.0).count == 1
    assert m2.query(10.0).count == 0


def test_linear_scaling_20k_events_under_half_second():
    m = SlidingWindowMetrics(window_seconds=50.0)
    t0 = time.perf_counter()
    for i in range(20_000):
        ts = float(i)
        m.ingest(ts, "s1" if i % 2 == 0 else "s2", float(i % 100), is_error=(i % 10 == 0))
        if i % 200 == 0:
            m.evict(ts)
            s = m.query(ts, service="s1")
            assert s.count <= 26
    elapsed = time.perf_counter() - t0
    assert elapsed < 0.8


def test_invalid_inputs_raise_value_error():
    with pytest.raises(ValueError):
        SlidingWindowMetrics(0.0)
    with pytest.raises(ValueError):
        SlidingWindowMetrics(-5.0)
    m = SlidingWindowMetrics(10.0)
    with pytest.raises(ValueError):
        m.ingest(1.0, "", 5.0)
    with pytest.raises(ValueError):
        m.ingest(1.0, "svc", -1.0)
'''

E1_17_STARTER = '''"""Legacy nested if-else RBAC access checker with mutable global role map."""

from __future__ import annotations

ADMIN_USERS = {"root"}


def can_access(user: dict, action: str, resource: str) -> bool:
    # LEGACY DEFECT: hardcoded globals, bare bool without audit trail, inconsistent deny/allow
    if user.get("id") in ADMIN_USERS:
        return True
    roles = user.get("roles", [])
    if "admin" in roles:
        return True
    if "editor" in roles and action in ("read", "write"):
        if resource.startswith("docs/"):
            return True
    if "viewer" in roles and action == "read":
        return True
    return False
'''

E1_17_REFERENCE = '''"""Composable, explainable RBAC/ABAC PolicyEngine with deny-overrides and role DAG."""

from __future__ import annotations

import re
from collections import deque
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Sequence


@dataclass(frozen=True)
class Principal:
    id: str
    roles: tuple[str, ...]
    attributes: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PolicyRule:
    rule_id: str
    effect: str  # "allow" or "deny"
    actions: tuple[str, ...]
    resource_pattern: str
    roles: tuple[str, ...] = ()
    condition: Callable[[Principal, Mapping[str, Any]], bool] | None = None

    def __post_init__(self) -> None:
        if not self.rule_id:
            raise ValueError("rule_id must be non-empty")
        if self.effect not in ("allow", "deny"):
            raise ValueError(f"effect must be 'allow' or 'deny', got {self.effect!r}")


@dataclass(frozen=True)
class Decision:
    allowed: bool
    matched_rule_ids: tuple[str, ...]
    reason: str


def _compile_glob(pattern: str) -> re.Pattern[str]:
    out: list[str] = ["^"]
    i = 0
    n = len(pattern)
    while i < n:
        ch = pattern[i]
        if ch == "*":
            if i + 1 < n and pattern[i + 1] == "*":
                # '**' matches zero or more segments; handle optional trailing '/'
                if i + 2 < n and pattern[i + 2] == "/":
                    out.append("(?:.*/)?")
                    i += 3
                else:
                    out.append(".*")
                    i += 2
            else:
                out.append("[^/]*")
                i += 1
        elif ch == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(ch))
            i += 1
    out.append("$")
    return re.compile("".join(out))


class PolicyEngine:
    def __init__(
        self,
        rules: Sequence[PolicyRule],
        role_hierarchy: Mapping[str, Sequence[str]] | None = None,
    ) -> None:
        self._rules: tuple[tuple[PolicyRule, re.Pattern[str]], ...] = tuple(
            (r, _compile_glob(r.resource_pattern)) for r in rules
        )
        self._hierarchy: dict[str, tuple[str, ...]] = (
            {k: tuple(v) for k, v in role_hierarchy.items()} if role_hierarchy else {}
        )

    def expand_roles(self, roles: Sequence[str]) -> frozenset[str]:
        seen: set[str] = set()
        q = deque(roles)
        while q:
            r = q.popleft()
            if r in seen:
                continue
            seen.add(r)
            for parent in self._hierarchy.get(r, ()):
                if parent not in seen:
                    q.append(parent)
        return frozenset(seen)

    def evaluate(
        self,
        principal: Principal,
        action: str,
        resource: str,
        context: Mapping[str, Any] | None = None,
    ) -> Decision:
        ctx: Mapping[str, Any] = {} if context is None else context
        eff_roles = self.expand_roles(principal.roles)

        matched_denies: list[str] = []
        matched_allows: list[str] = []
        deny_had_error = False

        for rule, regex in self._rules:
            if "*" not in rule.actions and action not in rule.actions:
                continue
            if rule.roles and not (eff_roles & set(rule.roles)):
                continue
            if not regex.match(resource):
                continue

            if rule.condition is not None:
                try:
                    cond_ok = bool(rule.condition(principal, ctx))
                except Exception:
                    if rule.effect == "deny":
                        matched_denies.append(rule.rule_id)
                        deny_had_error = True
                    # For 'allow', fail closed by treating rule as non-matching.
                    continue
                if not cond_ok:
                    continue

            if rule.effect == "deny":
                matched_denies.append(rule.rule_id)
            else:
                matched_allows.append(rule.rule_id)

        if matched_denies:
            reason = "deny_condition_error" if deny_had_error else "explicit_deny"
            return Decision(False, tuple(matched_denies), reason)
        if matched_allows:
            return Decision(True, tuple(matched_allows), "explicit_allow")
        return Decision(False, (), "default_deny")
'''

E1_17_TESTS = '''import pytest
from solution import Decision, PolicyEngine, PolicyRule, Principal


def test_explicit_deny_overrides_allow_and_preserves_declaration_order():
    rules = [
        PolicyRule("a1", "allow", ("read", "write"), "docs/**", roles=("editor",)),
        PolicyRule("d1", "deny", ("write",), "docs/locked/*", roles=("editor",)),
        PolicyRule("a2", "allow", ("*",), "**", roles=("admin",)),
        PolicyRule("d2", "deny", ("*",), "docs/locked/**", roles=("viewer",)),
    ]
    hierarchy = {"admin": ("editor",), "editor": ("viewer",)}
    eng = PolicyEngine(rules, role_hierarchy=hierarchy)
    p = Principal("u1", ("admin",))

    dec = eng.evaluate(p, "write", "docs/locked/plan.md")
    assert dec == Decision(False, ("d1", "d2"), "explicit_deny")

    dec_ok = eng.evaluate(p, "write", "docs/open/sub/spec.md")
    assert dec_ok == Decision(True, ("a1", "a2"), "explicit_allow")


def test_cycle_safe_role_hierarchy_expansion():
    eng = PolicyEngine(
        [PolicyRule("r1", "allow", ("read",), "items/*", roles=("c",))],
        role_hierarchy={"a": ("b",), "b": ("c",), "c": ("a",)},
    )
    assert eng.expand_roles(("a",)) == frozenset({"a", "b", "c"})
    assert eng.evaluate(Principal("u", ("a",)), "read", "items/42").allowed is True


def test_single_star_vs_double_star_and_question_glob():
    eng = PolicyEngine([
        PolicyRule("single", "allow", ("read",), "docs/*"),
        PolicyRule("deep", "allow", ("write",), "repo/**/src/?.py"),
    ])
    p = Principal("u", ())
    assert eng.evaluate(p, "read", "docs/readme.md").allowed is True
    assert eng.evaluate(p, "read", "docs/nested/readme.md").allowed is False
    assert eng.evaluate(p, "write", "repo/src/a.py").allowed is True
    assert eng.evaluate(p, "write", "repo/x/y/src/b.py").allowed is True
    assert eng.evaluate(p, "write", "repo/x/src/ab.py").allowed is False


def test_condition_fail_closed_for_allow_and_deny():
    def boom(_p, _ctx):
        raise RuntimeError("ctx lookup failed")

    eng_allow = PolicyEngine([
        PolicyRule("a_bad", "allow", ("read",), "res/*", condition=boom),
    ])
    d1 = eng_allow.evaluate(Principal("u", ()), "read", "res/1")
    assert d1 == Decision(False, (), "default_deny")

    eng_deny = PolicyEngine([
        PolicyRule("a_ok", "allow", ("read",), "res/*"),
        PolicyRule("d_bad", "deny", ("read",), "res/*", condition=boom),
    ])
    d2 = eng_deny.evaluate(Principal("u", ()), "read", "res/1")
    assert d2 == Decision(False, ("d_bad",), "deny_condition_error")


def test_default_deny_and_abac_context_condition():
    eng = PolicyEngine([
        PolicyRule(
            "owner_only",
            "allow",
            ("delete",),
            "project/*",
            condition=lambda p, ctx: p.attributes.get("dept") == ctx.get("owner_dept"),
        )
    ])
    p = Principal("u1", (), {"dept": "eng"})
    assert eng.evaluate(p, "delete", "project/1", {"owner_dept": "eng"}).allowed is True
    assert eng.evaluate(p, "delete", "project/1", {"owner_dept": "hr"}) == Decision(False, (), "default_deny")


def test_invalid_rule_effect_and_instance_isolation():
    with pytest.raises(ValueError):
        PolicyRule("bad", "grant", ("read",), "*")
    src_hier = {"a": ["b"]}
    eng = PolicyEngine([PolicyRule("r", "allow", ("read",), "*", roles=("b",))], src_hier)
    src_hier["a"].clear()
    assert eng.evaluate(Principal("u", ("a",)), "read", "x").allowed is True
'''

E1_18_STARTER = '''"""Legacy flat config loader with broken bool coercion and input mutation."""

from __future__ import annotations


def load_config(defaults: dict, overrides: dict) -> dict:
    # LEGACY DEFECT: mutates defaults, bool("false") is True, drops provenance, no validation
    defaults.update(overrides)
    if "debug" in defaults:
        defaults["debug"] = bool(defaults["debug"])
    return defaults
'''

E1_18_REFERENCE = '''"""Layered typed schema ConfigResolver with provenance and multi-error validation."""

from __future__ import annotations

import copy
import math
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Sequence

MISSING = object()
_COERCE_LAYERS = frozenset({"env", "cli"})
_SUPPORTED_TYPES = (str, int, float, bool, list)


class ConfigValidationError(ValueError):
    """Raised when resolved config fails schema or type validation."""

    def __init__(self, errors: Sequence[str]) -> None:
        self.errors = list(errors)
        super().__init__("; ".join(self.errors))


@dataclass(frozen=True)
class FieldSpec:
    name: str
    field_type: type
    required: bool = False
    default: Any = MISSING
    validator: Callable[[Any], bool] | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("FieldSpec.name must be non-empty")
        if self.field_type not in _SUPPORTED_TYPES:
            raise ValueError(f"unsupported field_type: {self.field_type!r}")


@dataclass(frozen=True)
class ResolvedConfig:
    values: dict[str, Any]
    provenance: dict[str, str]


def _coerce_string(raw: str, target_type: type, field_name: str) -> Any:
    if target_type is str:
        return raw
    if target_type is bool:
        low = raw.strip().lower()
        if low in ("true", "1", "yes", "on"):
            return True
        if low in ("false", "0", "no", "off"):
            return False
        raise ValueError(f"{field_name}: invalid boolean string {raw!r}")
    if target_type is int:
        s = raw.strip()
        if not s or (s[0] in "+-" and not s[1:].isdigit()) or (s[0] not in "+-" and not s.isdigit()):
            raise ValueError(f"{field_name}: invalid int string {raw!r}")
        return int(s)
    if target_type is float:
        try:
            val = float(raw.strip())
        except ValueError as exc:
            raise ValueError(f"{field_name}: invalid float string {raw!r}") from exc
        if not math.isfinite(val):
            raise ValueError(f"{field_name}: float must be finite, got {raw!r}")
        return val
    if target_type is list:
        stripped = raw.strip()
        if not stripped:
            return []
        return [part.strip() for part in stripped.split(",") if part.strip()]
    raise ValueError(f"{field_name}: unsupported coercion target {target_type!r}")


def _validate_typed_value(val: Any, target_type: type, field_name: str, layer_name: str) -> Any:
    if isinstance(val, str) and layer_name in _COERCE_LAYERS:
        return _coerce_string(val, target_type, field_name)
    if target_type is bool:
        if type(val) is not bool:
            raise ValueError(f"{field_name}: expected bool from layer {layer_name!r}, got {type(val).__name__}")
        return val
    if target_type is int:
        if type(val) is bool or not isinstance(val, int):
            raise ValueError(f"{field_name}: expected int from layer {layer_name!r}, got {type(val).__name__}")
        return val
    if target_type is float:
        if type(val) is bool or not isinstance(val, (int, float)):
            raise ValueError(f"{field_name}: expected float from layer {layer_name!r}, got {type(val).__name__}")
        f = float(val)
        if not math.isfinite(f):
            raise ValueError(f"{field_name}: float must be finite")
        return f
    if target_type is str:
        if not isinstance(val, str):
            raise ValueError(f"{field_name}: expected str from layer {layer_name!r}, got {type(val).__name__}")
        return val
    if target_type is list:
        if not isinstance(val, list):
            raise ValueError(f"{field_name}: expected list from layer {layer_name!r}, got {type(val).__name__}")
        return copy.deepcopy(val)
    raise ValueError(f"{field_name}: unsupported type {target_type!r}")


class ConfigResolver:
    def __init__(self, schema: Sequence[FieldSpec], *, strict: bool = True) -> None:
        self._specs: dict[str, FieldSpec] = {}
        for spec in schema:
            if spec.name in self._specs:
                raise ValueError(f"duplicate field in schema: {spec.name!r}")
            self._specs[spec.name] = spec
        self.strict = bool(strict)

    def resolve(self, layers: Sequence[tuple[str, Mapping[str, Any]]]) -> ResolvedConfig:
        raw_values: dict[str, tuple[Any, str]] = {}
        errors: list[str] = []

        for layer_name, mapping in layers:
            for key, val in mapping.items():
                if key not in self._specs:
                    if self.strict:
                        errors.append(f"unknown key {key!r} in layer {layer_name!r}")
                    continue
                raw_values[key] = (val, layer_name)

        resolved: dict[str, Any] = {}
        provenance: dict[str, str] = {}

        for name, spec in self._specs.items():
            if name in raw_values:
                raw_val, src_layer = raw_values[name]
                try:
                    coerced = _validate_typed_value(raw_val, spec.field_type, name, src_layer)
                except ValueError as exc:
                    errors.append(str(exc))
                    continue
                if spec.validator is not None:
                    try:
                        ok = bool(spec.validator(coerced))
                    except Exception as exc:
                        errors.append(f"{name}: validator raised {exc}")
                        continue
                    if not ok:
                        errors.append(f"{name}: failed custom validator")
                        continue
                resolved[name] = coerced
                provenance[name] = src_layer
            elif spec.default is not MISSING:
                resolved[name] = copy.deepcopy(spec.default)
                provenance[name] = "default"
            elif spec.required:
                errors.append(f"{name}: required field missing")

        if errors:
            raise ConfigValidationError(errors)

        return ResolvedConfig(values=resolved, provenance=provenance)
'''

E1_18_TESTS = '''import copy
import pytest
from solution import ConfigResolver, ConfigValidationError, FieldSpec, ResolvedConfig


def _sample_schema():
    return [
        FieldSpec("host", str, required=True),
        FieldSpec("port", int, default=8080, validator=lambda p: 1 <= p <= 65535),
        FieldSpec("debug", bool, default=False),
        FieldSpec("rate", float, default=1.0),
        FieldSpec("tags", list, default=[]),
    ]


def test_layered_precedence_env_cli_coercion_and_provenance():
    resolver = ConfigResolver(_sample_schema())
    file_layer = {"host": "db.internal", "port": 5432, "debug": True}
    env_layer = {"debug": "false", "rate": "2.5", "tags": "alpha, beta , gamma"}
    cli_layer = {"port": "9000"}
    snap = (copy.deepcopy(file_layer), copy.deepcopy(env_layer), copy.deepcopy(cli_layer))

    cfg = resolver.resolve([("file", file_layer), ("env", env_layer), ("cli", cli_layer)])
    assert isinstance(cfg, ResolvedConfig)
    assert cfg.values == {
        "host": "db.internal",
        "port": 9000,
        "debug": False,
        "rate": 2.5,
        "tags": ["alpha", "beta", "gamma"],
    }
    assert cfg.provenance == {
        "host": "file",
        "port": "cli",
        "debug": "env",
        "rate": "env",
        "tags": "env",
    }
    # Inputs never mutated
    assert (file_layer, env_layer, cli_layer) == snap


def test_rejects_bool_as_int_or_float_and_string_coercion_in_file_layer():
    resolver = ConfigResolver(_sample_schema())
    with pytest.raises(ConfigValidationError) as exc:
        resolver.resolve([("file", {"host": "a", "port": True, "rate": False, "debug": "false"})])
    assert len(exc.value.errors) == 3


def test_aggregates_all_validation_and_unknown_key_errors():
    resolver = ConfigResolver(_sample_schema(), strict=True)
    with pytest.raises(ConfigValidationError) as exc:
        resolver.resolve([
            ("file", {"extra_key": 1}),
            ("env", {"port": "99999", "debug": "maybe"}),
        ])
    # Expects 4 errors: extra_key, host missing, port validator, debug bad bool
    assert len(exc.value.errors) == 4


def test_non_strict_mode_ignores_unknown_keys_and_defaults_are_deep_copied():
    resolver = ConfigResolver(_sample_schema(), strict=False)
    c1 = resolver.resolve([("file", {"host": "h1", "ignored": 123})])
    c1.values["tags"].append("mutated")
    c2 = resolver.resolve([("file", {"host": "h2"})])
    assert c2.values["tags"] == []
    assert c2.provenance["tags"] == "default"
    assert c2.provenance["port"] == "default"


def test_empty_env_list_string_and_optional_field_omitted():
    schema = [
        FieldSpec("tags", list, default=["x"]),
        FieldSpec("note", str, required=False),
    ]
    cfg = ConfigResolver(schema).resolve([("env", {"tags": "  "})])
    assert cfg.values == {"tags": []}
    assert "note" not in cfg.values
    assert cfg.provenance == {"tags": "env"}


def test_duplicate_schema_field_or_unsupported_type_raises():
    with pytest.raises(ValueError):
        FieldSpec("x", dict)
    with pytest.raises(ValueError):
        ConfigResolver([FieldSpec("a", str), FieldSpec("a", int)])
'''


REFACTOR_TASKS: list[dict] = [
    {
        "task_id": "E1-13",
        "task_class": "refactor",
        "title": "Stateless Decimal PricingEngine Refactor",
        "prompt": (
            "Refactor the legacy global-state float invoice script in `solution.py` into a pure, "
            "stateless, `Decimal`-based `PricingEngine` while keeping a pure backward-compatible `process_invoice` wrapper.\n\n"
            "Contract:\n"
            "1. Frozen dataclasses:\n"
            "   - `LineItem(sku: str, unit_price: Decimal, quantity: int, tax_exempt: bool = False)` "
            "(validate non-empty `sku`, finite non-negative `Decimal` `unit_price`, non-negative `int` `quantity`).\n"
            "   - `CouponRule(code: str, kind: str, value: Decimal, min_subtotal: Decimal = Decimal('0.00'))` "
            "(`kind` in `{'percent', 'fixed'}`, percent in `[0, 100]`, finite non-negative `Decimal` values).\n"
            "   - `InvoiceTotals(subtotal: Decimal, discount: Decimal, taxable_amount: Decimal, tax: Decimal, total: Decimal)`.\n"
            "2. `PricingEngine(tax_rates: Mapping[str, Decimal], coupons: Mapping[str, CouponRule] | None = None)`:\n"
            "   - Defensively copy `tax_rates` and `coupons` so caller mutations never affect the engine.\n"
            "   - `.price(items: Sequence[LineItem], *, coupon_code: str | None = None, region: str) -> InvoiceTotals`:\n"
            "     * All monetary rounding uses `Decimal('0.01')` with `ROUND_HALF_UP`.\n"
            "     * Raise `ValueError` for unknown `region` or unknown `coupon_code`.\n"
            "     * Compute `subtotal` and `taxable_subtotal` (items where `not tax_exempt`), both quantized to 2dp.\n"
            "     * If `coupon_code` is given and `subtotal >= rule.min_subtotal`: `'percent'` -> `q(subtotal * value / 100)`; "
            "`'fixed'` -> `min(subtotal, q(value))`. Otherwise `discount = Decimal('0.00')`.\n"
            "     * Proportional taxable discount: if `subtotal == 0` or `taxable_subtotal == 0`, `taxable_amount = 0.00`; "
            "else `taxable_discount = q(discount * taxable_subtotal / subtotal)` and `taxable_amount = max(0.00, q(taxable_subtotal - taxable_discount))`.\n"
            "     * `tax = q(taxable_amount * tax_rates[region])`, `total = q(subtotal - discount + tax)`.\n"
            "3. Keep `process_invoice(items, coupon=None, region='US') -> dict[str, Decimal]` using default tax rates "
            "(`US: 0.08`, `EU: 0.20`, `UK: 0.20`, `OR: 0.00`) and coupons (`SAVE10: 10%`, `FLAT5: 5.00 min 20.00`), "
            "WITHOUT mutating caller input dicts or writing mutable global state.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "from decimal import Decimal\n"
            "eng = PricingEngine({'US': Decimal('0.10')})\n"
            "t = eng.price([LineItem('x', Decimal('10.00'), 2)], region='US')\n"
            "assert t.total == Decimal('22.00')\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_13_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_13_STARTER,
        "reference_solution": E1_13_REFERENCE,
        "sealed_test_code": E1_13_TESTS,
    },
    {
        "task_id": "E1-14",
        "task_class": "refactor",
        "title": "Iterative Safe Math Expression Engine Refactor",
        "prompt": (
            "Refactor the unsafe `eval()`-based evaluator in `solution.py` into a completely safe, "
            "iterative lexer + shunting-yard parser + RPN evaluator with ZERO calls to `eval`, `exec`, or `compile`.\n\n"
            "Contract:\n"
            "1. Export `ExpressionError(ValueError)`, `@dataclass(frozen=True) class Token(kind: str, value: str, arity: int = 0)`, "
            "`tokenize(expr: str) -> list[Token]`, `parse_to_rpn(tokens: Sequence[Token]) -> list[Token]`, "
            "and `evaluate(expr: str, variables: Mapping[str, float] | None = None) -> float`.\n"
            "2. Supported syntax:\n"
            "   - Numbers: integers, floats, scientific notation (`1e3`, `2.5e-2`).\n"
            "   - Identifiers looked up in `variables` (numeric only, not `bool`; missing raises `ExpressionError`).\n"
            "   - Operators with exact Python precedence & associativity: `+`, `-`, `*`, `/`, `//`, `%`, right-associative `**`, "
            "and prefix unary `+`, `-` (`-2 ** 2 == -4.0`, `2 ** -3 == 0.125`, `2 ** 3 ** 2 == 512.0`).\n"
            "   - Parentheses `(...)` and safe builtins `abs(x)`, `min(x, ...)`, `max(x, ...)`, `round(x[, ndigits])`.\n"
            "3. Strictly iterative (no recursion): must handle 2,000 chained additions, 1,500 nested parentheses, and 1,500 chained unary operators without `RecursionError`.\n"
            "4. Raise `ExpressionError` on invalid syntax, unknown variables/functions, bad arity, or `ZeroDivisionError`/`OverflowError`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert evaluate('2 ** 3 ** 2') == 512.0\n"
            "assert evaluate('-2 ** 2') == -4.0\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_14_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_14_STARTER,
        "reference_solution": E1_14_REFERENCE,
        "sealed_test_code": E1_14_TESTS,
    },
    {
        "task_id": "E1-15",
        "task_class": "refactor",
        "title": "Pure DAG Workflow Scheduler Refactor",
        "prompt": (
            "Refactor the legacy global-registry runner in `solution.py` into a pure, deterministic "
            "`WorkflowScheduler` with injectable clock/sleeper, DAG ordering, priority tie-breaking, and selective retries.\n\n"
            "Contract:\n"
            "1. Frozen dataclasses:\n"
            "   - `JobSpec(job_id: str, fn: Callable[[], Any], deps: tuple[str, ...] = (), priority: int = 0, "
            "max_retries: int = 0, retry_delay: float = 0.0, retry_on: tuple[type[BaseException], ...] = (Exception,))`.\n"
            "   - `JobResult(job_id: str, status: str, attempts: int, started_at: float | None, finished_at: float | None, "
            "value: Any = None, error: BaseException | None = None)` where `status` is `'succeeded'`, `'failed'`, or `'skipped'`.\n"
            "2. `WorkflowScheduler(clock: Callable[[], float], sleeper: Callable[[float], None])`:\n"
            "   - `.run(jobs: Sequence[JobSpec]) -> dict[str, JobResult]`:\n"
            "     * Validate unique `job_id`s, all referenced `deps` exist, and graph is acyclic — raising `ValueError` BEFORE executing ANY job.\n"
            "     * Always pick the next ready job (all deps completed) by highest `priority`, breaking ties by ascending `job_id`.\n"
            "     * If any dependency of a job is `'failed'` or `'skipped'`, mark the job `'skipped'` with `attempts=0`, `started_at=None`, `finished_at=None` WITHOUT calling `fn`.\n"
            "     * Otherwise record `started_at = clock()`, execute `fn()` up to `1 + max_retries` times. Retry ONLY when the raised exception is an instance of `retry_on` AND attempts remaining; call `sleeper(retry_delay)` (if `retry_delay > 0`) strictly between retries (never after final failure). Record `finished_at = clock()`.\n"
            "     * Zero shared mutable global state across scheduler instances or runs.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "t = [0.0]\n"
            "sched = WorkflowScheduler(clock=lambda: t[0], sleeper=lambda d: t.__setitem__(0, t[0] + d))\n"
            "res = sched.run([JobSpec('a', lambda: 1), JobSpec('b', lambda: 2, deps=('a',))])\n"
            "assert res['b'].status == 'succeeded' and res['b'].value == 2\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_15_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_15_STARTER,
        "reference_solution": E1_15_REFERENCE,
        "sealed_test_code": E1_15_TESTS,
    },
    {
        "task_id": "E1-16",
        "task_class": "refactor",
        "title": "Streaming Indexed Sliding-Window Metrics Refactor",
        "prompt": (
            "Refactor the legacy O(N^2) global-list aggregator in `solution.py` into an instance-isolated, "
            "indexed `SlidingWindowMetrics` engine.\n\n"
            "Contract:\n"
            "1. `@dataclass(frozen=True) class WindowSummary(count: int, error_count: int, error_rate: float, "
            "p50_ms: float | None, p95_ms: float | None, max_ms: float | None)`.\n"
            "2. `SlidingWindowMetrics(window_seconds: float)` (validate finite positive `window_seconds`):\n"
            "   - `.ingest(timestamp: float, service: str, latency_ms: float, is_error: bool = False) -> None`: "
            "Validate finite `timestamp`, non-empty `service`, finite non-negative `latency_ms`. Support out-of-order timestamps; "
            "ignore events older than the highest evicted cutoff (`evict(now)` cutoff = `now - window_seconds`).\n"
            "   - `.evict(now: float) -> int`: Remove all retained events with `timestamp < now - window_seconds` (updating the monotonic eviction horizon) and return the number of evicted events.\n"
            "   - `.query(now: float, service: str | None = None) -> WindowSummary`: Aggregate retained events with inclusive timestamp range `now - window_seconds <= ts <= now` (globally or for `service`). "
            "For empty matches return `WindowSummary(0, 0, 0.0, None, None, None)`. Percentiles `p50_ms` (`q=0.50`) and `p95_ms` (`q=0.95`) use linear interpolation at `pos = q * (n - 1)` on sorted latencies.\n"
            "3. Must scale cleanly: ingesting 20,000 events with periodic `evict` + `query` must finish well under 0.8s, with zero shared global state.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "m = SlidingWindowMetrics(10.0)\n"
            "m.ingest(10.0, 'api', 20.0)\n"
            "assert m.query(15.0, 'api').p50_ms == 20.0\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_16_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_16_STARTER,
        "reference_solution": E1_16_REFERENCE,
        "sealed_test_code": E1_16_TESTS,
    },
    {
        "task_id": "E1-17",
        "task_class": "refactor",
        "title": "Composable Explainable RBAC Policy Engine Refactor",
        "prompt": (
            "Refactor the legacy nested if-else access checker in `solution.py` into a composable, explainable "
            "`PolicyEngine` with explicit-deny precedence, cycle-safe role inheritance, and glob resource matching.\n\n"
            "Contract:\n"
            "1. Frozen dataclasses:\n"
            "   - `Principal(id: str, roles: tuple[str, ...], attributes: Mapping[str, Any] = field(default_factory=dict))`\n"
            "   - `PolicyRule(rule_id: str, effect: str, actions: tuple[str, ...], resource_pattern: str, roles: tuple[str, ...] = (), condition: Callable[[Principal, Mapping[str, Any]], bool] | None = None)` "
            "(validate non-empty `rule_id` and `effect in {'allow', 'deny'}`).\n"
            "   - `Decision(allowed: bool, matched_rule_ids: tuple[str, ...], reason: str)`.\n"
            "2. `PolicyEngine(rules: Sequence[PolicyRule], role_hierarchy: Mapping[str, Sequence[str]] | None = None)`:\n"
            "   - Defensively copy rules and hierarchy.\n"
            "   - `.expand_roles(roles: Sequence[str]) -> frozenset[str]`: Return transitive closure of roles (must safely handle cycles).\n"
            "   - `.evaluate(principal: Principal, action: str, resource: str, context: Mapping[str, Any] | None = None) -> Decision`:\n"
            "     * Rule matches `action` if `'*' in rule.actions` or `action in rule.actions`.\n"
            "     * Rule matches `roles` if `rule.roles` is empty OR intersects `expand_roles(principal.roles)`.\n"
            "     * Resource glob matching: `*` matches 0+ chars except `'/'`; `**` matches 0+ segments including `'/'` (`a/**/b` matches `a/b` and `a/x/y/b`); `?` matches 1 char except `'/'`.\n"
            "     * Optional `condition(principal, context)`: if it raises an exception, fail CLOSED — for `'allow'` treat as non-match; for `'deny'` treat as MATCHED deny and set decision `reason='deny_condition_error'`.\n"
            "     * Precedence: any matching `'deny'` overrides all `'allow'` rules (`allowed=False`, `matched_rule_ids` = all matching deny IDs in declaration order, `reason='explicit_deny'` or `'deny_condition_error'`). Else if any `'allow'` matches (`allowed=True`, `matched_rule_ids` = all matching allow IDs in declaration order, `reason='explicit_allow'`). Else `Decision(False, (), 'default_deny')`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "eng = PolicyEngine([PolicyRule('r1', 'allow', ('read',), 'docs/*', roles=('viewer',))])\n"
            "assert eng.evaluate(Principal('u', ('viewer',)), 'read', 'docs/a.md').allowed is True\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_17_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_17_STARTER,
        "reference_solution": E1_17_REFERENCE,
        "sealed_test_code": E1_17_TESTS,
    },
    {
        "task_id": "E1-18",
        "task_class": "refactor",
        "title": "Layered Schema Config Resolver Refactor",
        "prompt": (
            "Refactor the legacy mutable config loader in `solution.py` into a strict, non-mutating, "
            "layered `ConfigResolver` with source provenance and multi-error validation.\n\n"
            "Contract:\n"
            "1. Export `MISSING = object()`, `ConfigValidationError(ValueError)` (storing `.errors: list[str]`), "
            "`@dataclass(frozen=True) class FieldSpec(name: str, field_type: type, required: bool = False, default: Any = MISSING, validator: Callable[[Any], bool] | None = None)` "
            "(valid `field_type` in `{str, int, float, bool, list}`), and `@dataclass(frozen=True) class ResolvedConfig(values: dict[str, Any], provenance: dict[str, str])`.\n"
            "2. `ConfigResolver(schema: Sequence[FieldSpec], *, strict: bool = True)` (reject duplicate field names with `ValueError`):\n"
            "   - `.resolve(layers: Sequence[tuple[str, Mapping[str, Any]]]) -> ResolvedConfig`:\n"
            "     * Apply layers left-to-right (later layer overrides earlier) WITHOUT mutating any input mapping.\n"
            "     * If `strict=True`, record an error for every key not in schema (if `strict=False`, ignore unknown keys).\n"
            "     * String coercion applies ONLY to string values originating from layers named `'env'` or `'cli'`:\n"
            "       - `bool`: case-insensitive `'true'/'1'/'yes'/'on'` -> `True`, `'false'/'0'/'no'/'off'` -> `False`.\n"
            "       - `int`: strict signed base-10 integer string.\n"
            "       - `float`: finite float string.\n"
            "       - `list`: comma-separated trimmed non-empty strings (whitespace-only string -> `[]`).\n"
            "     * Outside `'env'`/`'cli'` string coercion, check strict runtime type: reject `bool` when `int` or `float` is expected, reject non-finite floats, and deep-copy lists/defaults.\n"
            "     * Run optional `validator(coerced)` if present; collect ALL errors (unknown keys, bad types, validator failures, missing required fields) and raise `ConfigValidationError(errors)` if non-empty.\n"
            "     * Record `provenance[name]` as the winning layer name (or `'default'` when `FieldSpec.default` is used). Optional fields with `default is MISSING` and not provided in any layer are omitted from `values` and `provenance`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "r = ConfigResolver([FieldSpec('debug', bool, default=False)])\n"
            "cfg = r.resolve([('env', {'debug': 'false'})])\n"
            "assert cfg.values == {'debug': False} and cfg.provenance == {'debug': 'env'}\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_18_STARTER}```\n\n"
            "Return the complete refactored `solution.py` Python module."
        ),
        "starter_code": E1_18_STARTER,
        "reference_solution": E1_18_REFERENCE,
        "sealed_test_code": E1_18_TESTS,
    },
]
