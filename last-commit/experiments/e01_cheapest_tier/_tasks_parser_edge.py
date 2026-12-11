"""Parser edge-case task class (E1-07 .. E1-12) for the E-1 sealed benchmark suite."""

from __future__ import annotations

E1_07_STARTER = '''"""Strict RFC 4180 CSV parser with exact line/column diagnostics."""

from __future__ import annotations


class CSVParseError(ValueError):
    """Raised on malformed CSV syntax or strict column count mismatch."""

    def __init__(self, message: str, line: int, column: int) -> None:
        self.line = line
        self.column = column
        super().__init__(f"line {line}, col {column}: {message}")


def parse_csv_records(
    text: str,
    *,
    delimiter: str = ",",
    strict_columns: bool = False,
) -> list[list[str]]:
    """Parse RFC 4180 CSV text into a list of records."""
    # Stub: naive split fails on quotes, escapes, embedded newlines, BOM, and diagnostics
    if not text:
        return []
    return [line.split(delimiter) for line in text.splitlines()]
'''

E1_07_REFERENCE = '''"""Strict RFC 4180 CSV parser with exact line/column diagnostics."""

from __future__ import annotations


class CSVParseError(ValueError):
    """Raised on malformed CSV syntax or strict column count mismatch."""

    def __init__(self, message: str, line: int, column: int) -> None:
        self.line = line
        self.column = column
        super().__init__(f"line {line}, col {column}: {message}")


def parse_csv_records(
    text: str,
    *,
    delimiter: str = ",",
    strict_columns: bool = False,
) -> list[list[str]]:
    """Parse RFC 4180 CSV text into a list of records."""
    if not isinstance(delimiter, str) or len(delimiter) != 1 or delimiter in ('"', "\\r", "\\n"):
        raise ValueError("delimiter must be a single character other than quote or newline")
    if text.startswith("\\ufeff"):
        text = text[1:]
    if not text:
        return []

    records: list[list[str]] = []
    record_lines: list[int] = []
    n = len(text)
    i = 0
    line = 1
    col = 1

    while i < n:
        row_start_line = line
        row: list[str] = []

        while True:
            if i < n and text[i] == '"':
                open_line, open_col = line, col
                i += 1
                col += 1
                buf: list[str] = []
                closed = False
                while i < n:
                    ch = text[i]
                    if ch == '"':
                        if i + 1 < n and text[i + 1] == '"':
                            buf.append('"')
                            i += 2
                            col += 2
                        else:
                            i += 1
                            col += 1
                            closed = True
                            break
                    elif ch == "\\r":
                        if i + 1 < n and text[i + 1] == "\\n":
                            buf.append("\\r\\n")
                            i += 2
                        else:
                            buf.append("\\r")
                            i += 1
                        line += 1
                        col = 1
                    elif ch == "\\n":
                        buf.append("\\n")
                        i += 1
                        line += 1
                        col = 1
                    else:
                        buf.append(ch)
                        i += 1
                        col += 1

                if not closed:
                    raise CSVParseError("unterminated quoted field", open_line, open_col)
                row.append("".join(buf))

                if i == n:
                    break
                nxt = text[i]
                if nxt == delimiter:
                    i += 1
                    col += 1
                    if i == n:
                        row.append("")
                        break
                    continue
                if nxt == "\\r":
                    i += 2 if (i + 1 < n and text[i + 1] == "\\n") else 1
                    line += 1
                    col = 1
                    break
                if nxt == "\\n":
                    i += 1
                    line += 1
                    col = 1
                    break
                raise CSVParseError(f"unexpected character {nxt!r} after closing quote", line, col)
            else:
                buf = []
                while i < n:
                    ch = text[i]
                    if ch == '"':
                        raise CSVParseError("unexpected quote inside unquoted field", line, col)
                    if ch == delimiter or ch == "\\r" or ch == "\\n":
                        break
                    buf.append(ch)
                    i += 1
                    col += 1
                row.append("".join(buf))

                if i == n:
                    break
                nxt = text[i]
                if nxt == delimiter:
                    i += 1
                    col += 1
                    if i == n:
                        row.append("")
                        break
                    continue
                if nxt == "\\r":
                    i += 2 if (i + 1 < n and text[i + 1] == "\\n") else 1
                    line += 1
                    col = 1
                    break
                if nxt == "\\n":
                    i += 1
                    line += 1
                    col = 1
                    break

        records.append(row)
        record_lines.append(row_start_line)

    if strict_columns and len(records) > 1:
        expected = len(records[0])
        for rec, rline in zip(records[1:], record_lines[1:]):
            if len(rec) != expected:
                raise CSVParseError(
                    f"expected {expected} columns, got {len(rec)}",
                    rline,
                    1,
                )

    return records
'''

E1_07_TESTS = '''import pytest
from solution import CSVParseError, parse_csv_records


def test_quoted_escapes_delimiters_and_embedded_newlines():
    raw = 'id,note,tag\\r\\n1,"hello, ""world""\\nline2",ok\\r\\n2,"a\\r\\nb\\rc",""\\r\\n'
    rows = parse_csv_records(raw)
    assert rows == [
        ["id", "note", "tag"],
        ["1", 'hello, "world"\\nline2', "ok"],
        ["2", "a\\r\\nb\\rc", ""],
    ]


def test_bom_trailing_comma_and_empty_fields():
    raw = "\\ufeffa,b,\\n,x,\\n"
    assert parse_csv_records(raw) == [["a", "b", ""], ["", "x", ""]]
    assert parse_csv_records("a,b,") == [["a", "b", ""]]
    assert parse_csv_records("") == []


def test_preserves_spaces_in_unquoted_fields_and_custom_delimiter():
    assert parse_csv_records(" a ; b ; c\\n 1 ; 2 ; 3", delimiter=";") == [
        [" a ", " b ", " c"],
        [" 1 ", " 2 ", " 3"],
    ]


def test_unterminated_quote_reports_opening_position():
    raw = 'a,b\\n1,"unterminated\\nstill inside'
    with pytest.raises(CSVParseError) as exc:
        parse_csv_records(raw)
    assert exc.value.line == 2
    assert exc.value.column == 3


def test_trailing_junk_after_closing_quote_reports_exact_position():
    raw = 'a,b\\n"ok"x,2'
    with pytest.raises(CSVParseError) as exc:
        parse_csv_records(raw)
    assert exc.value.line == 2
    assert exc.value.column == 5


def test_quote_inside_unquoted_field_rejected():
    raw = 'a,b\\nfoo,b"ar'
    with pytest.raises(CSVParseError) as exc:
        parse_csv_records(raw)
    assert exc.value.line == 2
    assert exc.value.column == 6
    # Space before opening quote makes field unquoted -> quote is illegal
    with pytest.raises(CSVParseError) as exc2:
        parse_csv_records('a, "b"')
    assert exc2.value.line == 1
    assert exc2.value.column == 4


def test_strict_columns_reports_offending_physical_line():
    raw = 'c1,c2\\n"multi\\nline",ok\\nonly_one\\n'
    with pytest.raises(CSVParseError) as exc:
        parse_csv_records(raw, strict_columns=True)
    # Row 0 is line 1, Row 1 spans lines 2-3, Row 2 starts on line 4
    assert exc.value.line == 4
    assert exc.value.column == 1


def test_blank_unquoted_line_yields_single_empty_field():
    raw = "a,b\\n\\nc,d\\n"
    assert parse_csv_records(raw) == [["a", "b"], [""], ["c", "d"]]
    with pytest.raises(CSVParseError) as exc:
        parse_csv_records(raw, strict_columns=True)
    assert exc.value.line == 2
'''

E1_08_STARTER = '''"""Streaming incremental JSONL chunk parser with bounded line memory."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class JSONLRecord:
    line_no: int
    value: Any | None
    error: str | None = None


class StreamingJSONLParser:
    def __init__(self, max_line_bytes: int = 65536, allow_comments: bool = False) -> None:
        self.max_line_bytes = max_line_bytes
        self.allow_comments = allow_comments
        self._buf = ""
        self._line_no = 0

    def feed(self, chunk: bytes) -> list[JSONLRecord]:
        # Stub: breaks on split UTF-8 codepoints, ignores max_line_bytes, crashes on bad JSON
        self._buf += chunk.decode("utf-8")
        out: list[JSONLRecord] = []
        while "\\n" in self._buf:
            line, self._buf = self._buf.split("\\n", 1)
            self._line_no += 1
            if line.strip():
                out.append(JSONLRecord(self._line_no, json.loads(line)))
        return out

    def finish(self) -> list[JSONLRecord]:
        return []
'''

E1_08_REFERENCE = '''"""Streaming incremental JSONL chunk parser with bounded line memory."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class JSONLRecord:
    line_no: int
    value: Any | None
    error: str | None = None


class StreamingJSONLParser:
    def __init__(self, max_line_bytes: int = 65536, allow_comments: bool = False) -> None:
        if isinstance(max_line_bytes, bool) or not isinstance(max_line_bytes, int) or max_line_bytes <= 0:
            raise ValueError("max_line_bytes must be a positive integer")
        self.max_line_bytes = max_line_bytes
        self.allow_comments = bool(allow_comments)
        self._buf = bytearray()
        self._line_no = 0
        self._discarding = False
        self._finished = False

    def _emit_line(self, raw: bytes) -> JSONLRecord | None:
        self._line_no += 1
        if self._line_no == 1 and raw.startswith(b"\\xef\\xbb\\xbf"):
            raw = raw[3:]
        if raw.endswith(b"\\r"):
            raw = raw[:-1]
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            return JSONLRecord(self._line_no, None, f"utf-8 decode error: {exc.reason}")

        stripped = text.strip()
        if not stripped:
            return None
        if self.allow_comments and stripped.startswith("#"):
            return None
        try:
            val = json.loads(text)
        except json.JSONDecodeError as exc:
            return JSONLRecord(self._line_no, None, f"json decode error: {exc.msg}")
        return JSONLRecord(self._line_no, val, None)

    def _consume_segment(self, seg: bytes, terminated: bool, out: list[JSONLRecord]) -> None:
        if self._discarding:
            if terminated:
                self._line_no += 1
                self._discarding = False
                out.append(JSONLRecord(self._line_no, None, "line exceeds max_line_bytes"))
            return

        # Strip optional trailing CR only for size measurement if terminated; keep raw check strict
        if len(self._buf) + len(seg) > self.max_line_bytes:
            # Check edge case: exact max_line_bytes + single trailing \\r before \\n
            candidate = bytes(self._buf) + seg
            effective = candidate[:-1] if (terminated and candidate.endswith(b"\\r")) else candidate
            if self._line_no == 0 and effective.startswith(b"\\xef\\xbb\\xbf"):
                effective = effective[3:]
            if len(effective) > self.max_line_bytes:
                self._buf.clear()
                if terminated:
                    self._line_no += 1
                    out.append(JSONLRecord(self._line_no, None, "line exceeds max_line_bytes"))
                else:
                    self._discarding = True
                return
            self._buf.clear()
            rec = self._emit_line(candidate)
            if rec is not None:
                out.append(rec)
            return

        self._buf.extend(seg)
        if terminated:
            raw = bytes(self._buf)
            self._buf.clear()
            rec = self._emit_line(raw)
            if rec is not None:
                out.append(rec)

    def feed(self, chunk: bytes) -> list[JSONLRecord]:
        if self._finished:
            raise RuntimeError("parser is already finished")
        if not isinstance(chunk, (bytes, bytearray, memoryview)):
            raise TypeError("chunk must be bytes-like")
        data = bytes(chunk)
        if not data:
            return []

        out: list[JSONLRecord] = []
        start = 0
        n = len(data)
        while start < n:
            nl = data.find(b"\\n", start)
            if nl == -1:
                self._consume_segment(data[start:], terminated=False, out=out)
                break
            self._consume_segment(data[start:nl], terminated=True, out=out)
            start = nl + 1
        return out

    def finish(self) -> list[JSONLRecord]:
        if self._finished:
            return []
        self._finished = True
        out: list[JSONLRecord] = []
        if self._discarding:
            self._line_no += 1
            self._discarding = False
            out.append(JSONLRecord(self._line_no, None, "line exceeds max_line_bytes"))
        elif self._buf:
            raw = bytes(self._buf)
            self._buf.clear()
            rec = self._emit_line(raw)
            if rec is not None:
                out.append(rec)
        return out
'''

E1_08_TESTS = '''import pytest
from solution import JSONLRecord, StreamingJSONLParser


def test_multibyte_utf8_split_one_byte_at_a_time():
    payload = '{"msg": "café 🚀 日本語"}\\n{"ok": true}'.encode("utf-8")
    p = StreamingJSONLParser()
    records = []
    for idx in range(len(payload)):
        records.extend(p.feed(payload[idx : idx + 1]))
    # Second line has no trailing newline yet -> must NOT be emitted until finish()
    assert len(records) == 1
    assert records[0] == JSONLRecord(1, {"msg": "café 🚀 日本語"}, None)
    tail = p.finish()
    assert tail == [JSONLRecord(2, {"ok": True}, None)]
    assert p.finish() == []


def test_bom_split_across_chunks_and_crlf():
    raw = b"\\xef\\xbb\\xbf" + b'{"a":1}\\r\\n\\r\\n{"b":2}\\r\\n'
    p = StreamingJSONLParser()
    recs = p.feed(raw[:2]) + p.feed(raw[2:]) + p.finish()
    assert recs == [
        JSONLRecord(1, {"a": 1}, None),
        JSONLRecord(3, {"b": 2}, None),
    ]


def test_malformed_json_and_invalid_utf8_recover_cleanly():
    raw = b'{"ok":1}\\n{bad json}\\n' + b"\\xff\\xfe\\n" + b'{"ok":4}\\n'
    p = StreamingJSONLParser()
    recs = p.feed(raw) + p.finish()
    assert len(recs) == 4
    assert recs[0] == JSONLRecord(1, {"ok": 1}, None)
    assert recs[1].line_no == 2 and recs[1].value is None and recs[1].error is not None
    assert recs[2].line_no == 3 and recs[2].value is None and recs[2].error is not None
    assert recs[3] == JSONLRecord(4, {"ok": 4}, None)


def test_oversized_line_discarded_and_stream_recovers():
    p = StreamingJSONLParser(max_line_bytes=20)
    recs = []
    recs.extend(p.feed(b'{"a":1}\\n'))
    # Feed a 100-byte line in small chunks without buffering > 20 bytes
    recs.extend(p.feed(b'{"big":"' + b"x" * 30))
    recs.extend(p.feed(b"y" * 50 + b'"}\\n'))
    recs.extend(p.feed(b'{"after":3}\\n'))
    recs.extend(p.finish())
    assert recs[0] == JSONLRecord(1, {"a": 1}, None)
    assert recs[1].line_no == 2 and recs[1].value is None and recs[1].error is not None
    assert recs[2] == JSONLRecord(3, {"after": 3}, None)


def test_oversized_final_line_without_newline_reported_on_finish():
    p = StreamingJSONLParser(max_line_bytes=10)
    assert p.feed(b'{"toolong": 123456}') == []
    tail = p.finish()
    assert len(tail) == 1
    assert tail[0].line_no == 1 and tail[0].value is None and tail[0].error is not None


def test_allow_comments_preserves_physical_line_numbers():
    raw = b'# header comment\\n  # indented comment\\n{"x": 1}\\n\\n{"y": 2}\\n'
    p = StreamingJSONLParser(allow_comments=True)
    recs = p.feed(raw) + p.finish()
    assert recs == [
        JSONLRecord(3, {"x": 1}, None),
        JSONLRecord(5, {"y": 2}, None),
    ]
    # With allow_comments=False, '#' line is a JSON error
    p2 = StreamingJSONLParser(allow_comments=False)
    recs2 = p2.feed(b'# not json\\n{"x": 1}\\n') + p2.finish()
    assert recs2[0].line_no == 1 and recs2[0].error is not None
    assert recs2[1] == JSONLRecord(2, {"x": 1}, None)


def test_feed_after_finish_raises_and_bad_max_bytes_raises():
    with pytest.raises(ValueError):
        StreamingJSONLParser(max_line_bytes=0)
    p = StreamingJSONLParser()
    p.finish()
    with pytest.raises(RuntimeError):
        p.feed(b'{"a":1}\\n')
'''

E1_09_STARTER = '''"""SemVer 2.0.0 parser, precedence comparator, sorter, and range matcher."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class SemVer:
    major: int
    minor: int
    patch: int
    prerelease: tuple[str, ...] = ()
    build: tuple[str, ...] = ()


def parse_semver(version: str) -> SemVer:
    raise NotImplementedError


def compare_semver(a: str, b: str) -> int:
    raise NotImplementedError


def sort_semvers(versions: Sequence[str]) -> list[str]:
    raise NotImplementedError


def satisfies(version: str, expr: str) -> bool:
    raise NotImplementedError
'''

E1_09_REFERENCE = '''"""SemVer 2.0.0 parser, precedence comparator, sorter, and range matcher."""

from __future__ import annotations

import functools
import re
from dataclasses import dataclass
from typing import Sequence

_SEMVER_RE = re.compile(
    r"^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)"
    r"(?:-([0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?"
    r"(?:\\+([0-9A-Za-z-]+(?:\\.[0-9A-Za-z-]+)*))?$"
)
_COMP_RE = re.compile(r"^(>=|<=|!=|>|<|=|\\^|~)?(.+)$")


@dataclass(frozen=True)
class SemVer:
    major: int
    minor: int
    patch: int
    prerelease: tuple[str, ...] = ()
    build: tuple[str, ...] = ()


def parse_semver(version: str) -> SemVer:
    if not isinstance(version, str):
        raise ValueError("version must be a string")
    m = _SEMVER_RE.match(version)
    if not m:
        raise ValueError(f"Invalid SemVer 2.0.0 string: {version!r}")
    major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
    pre_str, build_str = m.group(4), m.group(5)
    prerelease: tuple[str, ...] = ()
    if pre_str is not None:
        parts = pre_str.split(".")
        for ident in parts:
            if ident.isdigit() and len(ident) > 1 and ident[0] == "0":
                raise ValueError(f"Numeric pre-release identifier has leading zero: {ident!r}")
        prerelease = tuple(parts)
    build = tuple(build_str.split(".")) if build_str is not None else ()
    return SemVer(major, minor, patch, prerelease, build)


def _cmp_parsed(va: SemVer, vb: SemVer) -> int:
    core_a = (va.major, va.minor, va.patch)
    core_b = (vb.major, vb.minor, vb.patch)
    if core_a != core_b:
        return -1 if core_a < core_b else 1
    if not va.prerelease and not vb.prerelease:
        return 0
    if not va.prerelease:
        return 1
    if not vb.prerelease:
        return -1
    for ia, ib in zip(va.prerelease, vb.prerelease):
        if ia == ib:
            continue
        da, db = ia.isdigit(), ib.isdigit()
        if da and db:
            na, nb = int(ia), int(ib)
            return -1 if na < nb else 1
        if da != db:
            return -1 if da else 1
        return -1 if ia < ib else 1
    if len(va.prerelease) != len(vb.prerelease):
        return -1 if len(va.prerelease) < len(vb.prerelease) else 1
    return 0


def compare_semver(a: str, b: str) -> int:
    return _cmp_parsed(parse_semver(a), parse_semver(b))


def sort_semvers(versions: Sequence[str]) -> list[str]:
    parsed = [(parse_semver(v), idx, v) for idx, v in enumerate(versions)]

    def _cmp_item(x: tuple[SemVer, int, str], y: tuple[SemVer, int, str]) -> int:
        c = _cmp_parsed(x[0], y[0])
        if c != 0:
            return c
        return -1 if x[1] < y[1] else (1 if x[1] > y[1] else 0)

    parsed.sort(key=functools.cmp_to_key(_cmp_item))
    return [v for _, _, v in parsed]


def _expand_comparator(token: str) -> tuple[list[tuple[str, SemVer]], SemVer]:
    m = _COMP_RE.match(token)
    if not m:
        raise ValueError(f"Invalid comparator: {token!r}")
    op = m.group(1) or "="
    target = parse_semver(m.group(2))
    if op in ("=", "!=", ">", ">=", "<", "<="):
        return [(op, target)], target
    if op == "~":
        upper = SemVer(target.major, target.minor + 1, 0)
        return [(">=", target), ("<", upper)], target
    if op == "^":
        if target.major > 0:
            upper = SemVer(target.major + 1, 0, 0)
        elif target.minor > 0:
            upper = SemVer(0, target.minor + 1, 0)
        else:
            upper = SemVer(0, 0, target.patch + 1)
        return [(">=", target), ("<", upper)], target
    raise ValueError(f"Unsupported operator: {op!r}")


def _eval_op(op: str, cand: SemVer, target: SemVer) -> bool:
    c = _cmp_parsed(cand, target)
    if op == "=":
        return c == 0
    if op == "!=":
        return c != 0
    if op == ">":
        return c > 0
    if op == ">=":
        return c >= 0
    if op == "<":
        return c < 0
    if op == "<=":
        return c <= 0
    raise ValueError(f"Unknown op: {op!r}")


def satisfies(version: str, expr: str) -> bool:
    cand = parse_semver(version)
    if not isinstance(expr, str) or not expr.strip():
        raise ValueError("Range expression must be non-empty")

    clauses = expr.split("||")
    for raw_clause in clauses:
        tokens = raw_clause.strip().split()
        if not tokens:
            raise ValueError(f"Empty comparator clause in range: {expr!r}")
        checks: list[tuple[str, SemVer]] = []
        clause_targets: list[SemVer] = []
        for tok in tokens:
            expanded, orig_target = _expand_comparator(tok)
            checks.extend(expanded)
            clause_targets.append(orig_target)

        if all(_eval_op(op, cand, tgt) for op, tgt in checks):
            if not cand.prerelease:
                return True
            cand_core = (cand.major, cand.minor, cand.patch)
            if any(
                tgt.prerelease and (tgt.major, tgt.minor, tgt.patch) == cand_core
                for tgt in clause_targets
            ):
                return True
    return False
'''

E1_09_TESTS = '''import pytest
from solution import SemVer, compare_semver, parse_semver, satisfies, sort_semvers


def test_parse_valid_and_build_leading_zeros_allowed():
    v = parse_semver("1.2.3-01a.0.beta-2+001.exp.sha-5114f85")
    assert v == SemVer(1, 2, 3, ("01a", "0", "beta-2"), ("001", "exp", "sha-5114f85"))


def test_rejects_invalid_leading_zeros_and_malformed_versions():
    for bad in (
        "01.2.3",
        "1.02.3",
        "1.2.03",
        "1.2",
        "v1.2.3",
        "1.2.3-01",
        "1.2.3-alpha.00",
        "1.2.3-",
        "1.2.3+",
        "1.2.3-alpha..1",
        "1.2.3+build..1",
    ):
        with pytest.raises(ValueError):
            parse_semver(bad)


def test_semver_spec_section_11_precedence_order():
    expected = [
        "1.0.0-1",
        "1.0.0-2",
        "1.0.0-10",
        "1.0.0-alpha",
        "1.0.0-alpha.1",
        "1.0.0-alpha.beta",
        "1.0.0-beta",
        "1.0.0-beta.2",
        "1.0.0-beta.11",
        "1.0.0-rc.1",
        "1.0.0",
    ]
    shuffled = list(reversed(expected))
    assert sort_semvers(shuffled) == expected


def test_build_metadata_ignored_in_precedence_and_stable_sort():
    assert compare_semver("1.0.0+20130313144700", "1.0.0+exp.sha.5114f85") == 0
    items = ["1.0.0+zeta", "1.0.0+alpha", "1.0.0-rc.1+z", "1.0.0-rc.1+a"]
    assert sort_semvers(items) == ["1.0.0-rc.1+z", "1.0.0-rc.1+a", "1.0.0+zeta", "1.0.0+alpha"]


def test_caret_and_tilde_ranges_including_zero_major_and_zero_minor():
    assert satisfies("1.9.9", "^1.2.3") is True
    assert satisfies("2.0.0", "^1.2.3") is False
    assert satisfies("0.2.9", "^0.2.3") is True
    assert satisfies("0.3.0", "^0.2.3") is False
    assert satisfies("0.0.3", "^0.0.3") is True
    assert satisfies("0.0.4", "^0.0.3") is False
    assert satisfies("1.2.9", "~1.2.3") is True
    assert satisfies("1.3.0", "~1.2.3") is False


def test_or_and_compound_ranges_with_not_equal():
    expr = ">=1.0.0 <2.0.0 !=1.5.0 || ^3.2.0"
    assert satisfies("1.4.9", expr) is True
    assert satisfies("1.5.0", expr) is False
    assert satisfies("2.0.0", expr) is False
    assert satisfies("3.9.1", expr) is True
    assert satisfies("4.0.0", expr) is False


def test_prerelease_exclusion_and_same_tuple_opt_in():
    # Pre-release does NOT match a range without a pre-release on the same [M,m,p] tuple
    assert satisfies("1.2.4-alpha.1", ">=1.2.3 <2.0.0") is False
    assert satisfies("2.0.0-alpha.1", "^1.2.3") is False
    # Pre-release DOES match when comparator specifies pre-release on the same [M,m,p]
    assert satisfies("1.2.3-beta.2", ">=1.2.3-alpha.1 <2.0.0") is True
    assert satisfies("1.2.4-alpha.1", ">=1.2.3-alpha.1 <2.0.0") is False
'''

E1_10_STARTER = '''"""RFC-compliant HTTP Cache-Control and Forwarded header parsers."""

from __future__ import annotations

from typing import Sequence


class HeaderParseError(ValueError):
    """Raised when an HTTP Cache-Control or Forwarded header is malformed."""


def parse_cache_control(header_values: Sequence[str]) -> dict[str, str | int | bool]:
    raise NotImplementedError


def parse_forwarded(header_values: Sequence[str]) -> list[dict[str, str]]:
    raise NotImplementedError
'''

E1_10_REFERENCE = '''"""RFC-compliant HTTP Cache-Control and Forwarded header parsers."""

from __future__ import annotations

import re
from typing import Sequence

_TOKEN_RE = re.compile(r"^[!#$%&'*+\\-.^_`|~0-9A-Za-z]+$")
_NONNEG_INT_RE = re.compile(r"^[0-9]+$")
_REQUIRED_INT_DIRECTIVES = frozenset({
    "max-age",
    "s-maxage",
    "min-fresh",
    "stale-while-revalidate",
    "stale-if-error",
})


class HeaderParseError(ValueError):
    """Raised when an HTTP Cache-Control or Forwarded header is malformed."""


def _split_respecting_quotes(text: str, sep: str) -> list[str]:
    parts: list[str] = []
    buf: list[str] = []
    in_quotes = False
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if in_quotes:
            if ch == "\\\\":
                if i + 1 >= n:
                    raise HeaderParseError("dangling backslash inside quoted string")
                buf.append(ch)
                buf.append(text[i + 1])
                i += 2
                continue
            if ch == '"':
                in_quotes = False
            buf.append(ch)
            i += 1
        else:
            if ch == '"':
                in_quotes = True
                buf.append(ch)
                i += 1
            elif ch == sep:
                parts.append("".join(buf))
                buf.clear()
                i += 1
            else:
                buf.append(ch)
                i += 1
    if in_quotes:
        raise HeaderParseError("unterminated quoted string")
    parts.append("".join(buf))
    return parts


def _parse_value(raw: str) -> str:
    if not raw:
        raise HeaderParseError("empty directive/parameter value")
    if raw[0] == '"':
        if len(raw) < 2 or raw[-1] != '"':
            raise HeaderParseError("unterminated or trailing characters after quoted string")
        out: list[str] = []
        i = 1
        end = len(raw) - 1
        while i < end:
            ch = raw[i]
            if ch == "\\\\":
                if i + 1 >= end:
                    raise HeaderParseError("invalid escape at end of quoted string")
                nxt = raw[i + 1]
                if not (nxt == "\\t" or 0x20 <= ord(nxt) <= 0x7E):
                    raise HeaderParseError(f"invalid escaped character: {nxt!r}")
                out.append(nxt)
                i += 2
            elif ch == '"':
                raise HeaderParseError("unescaped quote inside quoted string")
            else:
                out.append(ch)
                i += 1
        return "".join(out)
    if not _TOKEN_RE.match(raw):
        raise HeaderParseError(f"invalid unquoted token value: {raw!r}")
    return raw


def parse_cache_control(header_values: Sequence[str]) -> dict[str, str | int | bool]:
    result: dict[str, str | int | bool] = {}
    for header in header_values:
        for raw_item in _split_respecting_quotes(header, ","):
            item = raw_item.strip(" \\t")
            if not item:
                continue
            if "=" in item:
                eq_idx = item.index("=")
                name = item[:eq_idx]
                raw_val = item[eq_idx + 1 :]
                if not _TOKEN_RE.match(name):
                    raise HeaderParseError(f"invalid directive name: {name!r}")
                key = name.lower()
                val = _parse_value(raw_val)
                if key in _REQUIRED_INT_DIRECTIVES or key == "max-stale":
                    if not _NONNEG_INT_RE.match(val):
                        raise HeaderParseError(f"directive {key!r} requires a non-negative integer, got {val!r}")
                    result[key] = int(val)
                else:
                    result[key] = val
            else:
                if not _TOKEN_RE.match(item):
                    raise HeaderParseError(f"invalid directive token: {item!r}")
                key = item.lower()
                if key in _REQUIRED_INT_DIRECTIVES:
                    raise HeaderParseError(f"directive {key!r} requires an integer value")
                result[key] = True
    return result


def parse_forwarded(header_values: Sequence[str]) -> list[dict[str, str]]:
    elements: list[dict[str, str]] = []
    for header in header_values:
        for raw_elem in _split_respecting_quotes(header, ","):
            elem_str = raw_elem.strip(" \\t")
            if not elem_str:
                continue
            pairs = _split_respecting_quotes(elem_str, ";")
            parsed_elem: dict[str, str] = {}
            for raw_pair in pairs:
                pair = raw_pair.strip(" \\t")
                if not pair:
                    raise HeaderParseError("empty parameter in Forwarded element")
                if "=" not in pair:
                    raise HeaderParseError(f"Forwarded parameter missing '=': {pair!r}")
                eq_idx = pair.index("=")
                name = pair[:eq_idx]
                raw_val = pair[eq_idx + 1 :]
                if not _TOKEN_RE.match(name):
                    raise HeaderParseError(f"invalid Forwarded parameter name: {name!r}")
                key = name.lower()
                if key in parsed_elem:
                    raise HeaderParseError(f"duplicate Forwarded parameter {key!r} in element")
                parsed_elem[key] = _parse_value(raw_val)
            elements.append(parsed_elem)
    return elements
'''

E1_10_TESTS = r'''import pytest
from solution import HeaderParseError, parse_cache_control, parse_forwarded


def test_cache_control_multiple_headers_and_quoted_commas():
    headers = [
        r'Public, Max-Age=3600, no-cache="Set-Cookie, \"X-Auth\""',
        ', , s-maxage="120", max-stale, stale-while-revalidate=30',
    ]
    parsed = parse_cache_control(headers)
    assert parsed == {
        "public": True,
        "max-age": 3600,
        "no-cache": 'Set-Cookie, "X-Auth"',
        "s-maxage": 120,
        "max-stale": True,
        "stale-while-revalidate": 30,
    }


def test_cache_control_override_and_max_stale_int():
    parsed = parse_cache_control(["max-age=60, max-stale=15", "max-age=0"])
    assert parsed == {"max-age": 0, "max-stale": 15}


def test_cache_control_rejects_bad_numeric_spaces_and_unterminated():
    for bad in (
        ["max-age"],
        ["max-age=-5"],
        ["max-age=abc"],
        ["max-age = 10"],
        ['no-cache="unterminated'],
        ['private="foo"bar'],
        ["no-store="],
    ):
        with pytest.raises(HeaderParseError):
            parse_cache_control(bad)


def test_forwarded_ipv6_quoted_semicolons_and_multiple_elements():
    headers = [
        'For="[2001:db8:cafe::17]:4711";Proto=https;By="_secret,node;1"',
        'for=192.0.2.43, for=198.51.100.17;host="example.com:8443"',
    ]
    assert parse_forwarded(headers) == [
        {"for": "[2001:db8:cafe::17]:4711", "proto": "https", "by": "_secret,node;1"},
        {"for": "192.0.2.43"},
        {"for": "198.51.100.17", "host": "example.com:8443"},
    ]


def test_forwarded_escapes_and_empty_list_elements():
    headers = [r' , for="a\\b\"c";proto=http , ']
    assert parse_forwarded(headers) == [{"for": 'a\\b"c', "proto": "http"}]


def test_forwarded_rejects_duplicate_param_and_malformed_syntax():
    for bad in (
        ["for=1.2.3.4;FOR=5.6.7.8"],
        ["for=1.2.3.4;"],
        ["proto"],
        ["for = 1.2.3.4"],
        ['for="unterminated'],
    ):
        with pytest.raises(HeaderParseError):
            parse_forwarded(bad)
'''

E1_11_STARTER = '''"""POSIX-style shell tokenizer with quoting, escapes, comments, and $VAR expansion."""

from __future__ import annotations

from typing import Mapping


class ShellParseError(ValueError):
    """Raised on invalid shell quoting, escapes, or variable syntax."""


def parse_shell_command(line: str, env: Mapping[str, str] | None = None) -> list[str]:
    """Tokenize a shell command line into argument strings."""
    # Stub: naive split ignores quotes, escapes, comments, and expansion
    return line.split()
'''

E1_11_REFERENCE = '''"""POSIX-style shell tokenizer with quoting, escapes, comments, and $VAR expansion."""

from __future__ import annotations

import re
from typing import Mapping

_VAR_NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_DQUOTE_ESCAPABLES = frozenset({'"', "\\\\", "$", "`"})


class ShellParseError(ValueError):
    """Raised on invalid shell quoting, escapes, or variable syntax."""


def _expand_var(line: str, start: int, env: Mapping[str, str]) -> tuple[str, int]:
    """Expand $VAR, ${VAR}, ${VAR:-default}, or ${VAR-default} starting at index of '$'."""
    n = len(line)
    if start + 1 >= n:
        return "$", start + 1
    nxt = line[start + 1]
    if nxt == "{":
        close = line.find("}", start + 2)
        if close == -1:
            raise ShellParseError("unterminated variable expansion '${'")
        body = line[start + 2 : close]
        if not body:
            raise ShellParseError("empty variable name in '${}'")
        if ":-" in body:
            name, default = body.split(":-", 1)
            if not _VAR_NAME_RE.match(name):
                raise ShellParseError(f"invalid variable name: {name!r}")
            val = env.get(name, "")
            return (val if val != "" else default), close + 1
        if "-" in body:
            name, default = body.split("-", 1)
            if not _VAR_NAME_RE.match(name):
                raise ShellParseError(f"invalid variable name: {name!r}")
            return (env[name] if name in env else default), close + 1
        if not _VAR_NAME_RE.match(body):
            raise ShellParseError(f"invalid variable name: {body!r}")
        return env.get(body, ""), close + 1

    if nxt.isalpha() or nxt == "_":
        j = start + 2
        while j < n and (line[j].isalnum() or line[j] == "_"):
            j += 1
        name = line[start + 1 : j]
        return env.get(name, ""), j

    return "$", start + 1


def parse_shell_command(line: str, env: Mapping[str, str] | None = None) -> list[str]:
    """Tokenize a shell command line into argument strings."""
    env_map: Mapping[str, str] = {} if env is None else env
    tokens: list[str] = []
    cur: list[str] = []
    has_token = False
    i = 0
    n = len(line)

    while i < n:
        ch = line[i]
        if ch in (" ", "\\t", "\\n", "\\r"):
            if has_token:
                tokens.append("".join(cur))
                cur.clear()
                has_token = False
            i += 1
            continue

        if ch == "#" and not has_token:
            # Comment until end of line
            nl = line.find("\\n", i)
            if nl == -1:
                break
            i = nl + 1
            continue

        if ch == "'":
            has_token = True
            i += 1
            close = line.find("'", i)
            if close == -1:
                raise ShellParseError("unterminated single-quoted string")
            cur.append(line[i:close])
            i = close + 1
            continue

        if ch == '"':
            has_token = True
            i += 1
            closed = False
            while i < n:
                dc = line[i]
                if dc == '"':
                    i += 1
                    closed = True
                    break
                if dc == "\\\\":
                    if i + 1 >= n:
                        raise ShellParseError("unterminated escape inside double quotes")
                    esc = line[i + 1]
                    if esc == "\\n":
                        i += 2
                    elif esc in _DQUOTE_ESCAPABLES:
                        cur.append(esc)
                        i += 2
                    else:
                        cur.append("\\\\")
                        cur.append(esc)
                        i += 2
                    continue
                if dc == "$":
                    val, i = _expand_var(line, i, env_map)
                    cur.append(val)
                    continue
                cur.append(dc)
                i += 1
            if not closed:
                raise ShellParseError("unterminated double-quoted string")
            continue

        if ch == "\\\\":
            if i + 1 >= n:
                raise ShellParseError("trailing backslash at end of input")
            nxt = line[i + 1]
            if nxt == "\\n":
                # Line continuation outside quotes disappears cleanly
                i += 2
            else:
                has_token = True
                cur.append(nxt)
                i += 2
            continue

        if ch == "$":
            has_token = True
            val, i = _expand_var(line, i, env_map)
            cur.append(val)
            continue

        has_token = True
        cur.append(ch)
        i += 1

    if has_token:
        tokens.append("".join(cur))
    return tokens
'''

E1_11_TESTS = r'''import pytest
from solution import ShellParseError, parse_shell_command


def test_single_and_double_quote_concatenation_and_empty_tokens():
    line = """cmd "" '' foo"bar"'$NO_EXPAND' end"""
    assert parse_shell_command(line, {"NO_EXPAND": "oops"}) == [
        "cmd",
        "",
        "",
        "foobar$NO_EXPAND",
        "end",
    ]


def test_double_quote_selective_backslash_escaping():
    # Inside double quotes, only \" \\ \$ \` and \<newline> are special; \a and \t stay literal
    line = 'echo "a\\"b \\\\ \\$HOME \\a \\t"'
    assert parse_shell_command(line, {"HOME": "/srv"}) == ["echo", 'a"b \\ $HOME \\a \\t']


def test_variable_expansion_with_colon_dash_vs_dash_defaults():
    env = {"SET": "val", "EMPTY": ""}
    line = '"$SET" "${SET}_x" "${EMPTY:-fallback}" "${EMPTY-fallback}" "${MISSING-def}" "$"'
    assert parse_shell_command(line, env) == ["val", "val_x", "fallback", "", "def", "$"]


def test_comments_only_at_token_start_and_escaped_hash():
    line = "run foo#bar \\#notcomment # real comment\nnext_cmd arg"
    assert parse_shell_command(line) == ["run", "foo#bar", "#notcomment", "next_cmd", "arg"]


def test_line_continuation_unquoted_and_double_quoted():
    line = 'echo hel\\\nlo "wor\\\nld"'
    assert parse_shell_command(line) == ["echo", "hello", "world"]


def test_unquoted_var_expansion_does_not_word_split():
    env = {"MSG": "two words"}
    assert parse_shell_command("printf $MSG", env) == ["printf", "two words"]


def test_syntax_errors_raise_shell_parse_error():
    for bad in (
        "echo 'unclosed",
        'echo "unclosed',
        "echo trailing\\",
        "echo ${UNCLOSED",
        "echo ${}",
        "echo ${123BAD}",
    ):
        with pytest.raises(ShellParseError):
            parse_shell_command(bad)
'''

E1_12_STARTER = '''"""Structured logfmt key=value parser with typed coercion and duplicate policies."""

from __future__ import annotations

from typing import Any


class LogfmtParseError(ValueError):
    """Raised when a logfmt line is syntactically invalid or violates duplicate_policy='error'."""


def parse_logfmt(
    line: str,
    *,
    duplicate_policy: str = "last",
    coerce: bool = False,
) -> dict[str, Any]:
    """Parse a single logfmt record line into a dictionary."""
    # Stub: naive whitespace/equals split fails on quotes, escapes, flags, coercion, duplicates
    out: dict[str, Any] = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            out[k] = v
        else:
            out[tok] = True
    return out
'''

E1_12_REFERENCE = '''"""Structured logfmt key=value parser with typed coercion and duplicate policies."""

from __future__ import annotations

import math
import re
from typing import Any

_VALID_POLICIES = frozenset({"last", "first", "list", "error"})
_INT_RE = re.compile(r"^[+-]?[0-9]+$")
_FLOAT_RE = re.compile(
    r"^[+-]?(?:[0-9]+\\.[0-9]*|\\.[0-9]+|[0-9]+[eE][+-]?[0-9]+|[0-9]+\\.[0-9]*[eE][+-]?[0-9]+)$"
)
_HEX4_RE = re.compile(r"^[0-9a-fA-F]{4}$")


class LogfmtParseError(ValueError):
    """Raised when a logfmt line is syntactically invalid or violates duplicate_policy='error'."""


def _coerce_unquoted(raw: str) -> Any:
    if raw == "true":
        return True
    if raw == "false":
        return False
    if raw == "null":
        return None
    if _INT_RE.match(raw):
        return int(raw)
    if _FLOAT_RE.match(raw):
        val = float(raw)
        if math.isfinite(val):
            return val
    return raw


def _is_valid_key_char(ch: str) -> bool:
    code = ord(ch)
    return code > 0x20 and code != 0x7F and ch not in ("=", '"')


def _is_valid_unquoted_val_char(ch: str) -> bool:
    code = ord(ch)
    return code > 0x20 and code != 0x7F and ch not in ("=", '"')


def parse_logfmt(
    line: str,
    *,
    duplicate_policy: str = "last",
    coerce: bool = False,
) -> dict[str, Any]:
    """Parse a single logfmt record line into a dictionary."""
    if duplicate_policy not in _VALID_POLICIES:
        raise ValueError(f"Unsupported duplicate_policy: {duplicate_policy!r}")

    result: dict[str, Any] = {}
    dup_promoted: set[str] = set()
    i = 0
    n = len(line)

    while i < n:
        while i < n and line[i] in (" ", "\\t"):
            i += 1
        if i >= n:
            break

        # Parse key
        key_start = i
        while i < n and line[i] not in (" ", "\\t", "="):
            if not _is_valid_key_char(line[i]):
                raise LogfmtParseError(f"invalid character {line[i]!r} in key at index {i}")
            i += 1
        key = line[key_start:i]
        if not key:
            raise LogfmtParseError(f"missing key before '=' at index {i}")

        val: Any
        if i >= n or line[i] in (" ", "\\t"):
            val = True
        else:
            # Consume '='
            i += 1
            if i >= n or line[i] in (" ", "\\t"):
                val = ""
            elif line[i] == '"':
                i += 1
                buf: list[str] = []
                closed = False
                while i < n:
                    ch = line[i]
                    if ch == '"':
                        i += 1
                        closed = True
                        break
                    if ch == "\\\\":
                        if i + 1 >= n:
                            raise LogfmtParseError("unterminated escape sequence in quoted value")
                        esc = line[i + 1]
                        if esc == '"':
                            buf.append('"')
                            i += 2
                        elif esc == "\\\\":
                            buf.append("\\\\")
                            i += 2
                        elif esc == "n":
                            buf.append("\\n")
                            i += 2
                        elif esc == "t":
                            buf.append("\\t")
                            i += 2
                        elif esc == "r":
                            buf.append("\\r")
                            i += 2
                        elif esc == "u":
                            hex_part = line[i + 2 : i + 6]
                            if len(hex_part) != 4 or not _HEX4_RE.match(hex_part):
                                raise LogfmtParseError(f"invalid unicode escape \\\\u{hex_part!r}")
                            buf.append(chr(int(hex_part, 16)))
                            i += 6
                        else:
                            raise LogfmtParseError(f"invalid escape sequence \\\\{esc}")
                    else:
                        buf.append(ch)
                        i += 1
                if not closed:
                    raise LogfmtParseError(f"unterminated quoted value for key {key!r}")
                if i < n and line[i] not in (" ", "\\t"):
                    raise LogfmtParseError(f"unexpected character {line[i]!r} after closing quote")
                val = "".join(buf)  # Quoted values NEVER coerce
            else:
                val_start = i
                while i < n and line[i] not in (" ", "\\t"):
                    if not _is_valid_unquoted_val_char(line[i]):
                        raise LogfmtParseError(
                            f"invalid character {line[i]!r} in unquoted value for key {key!r}"
                        )
                    i += 1
                raw_val = line[val_start:i]
                val = _coerce_unquoted(raw_val) if coerce else raw_val

        if key in result:
            if duplicate_policy == "last":
                result[key] = val
            elif duplicate_policy == "first":
                pass
            elif duplicate_policy == "list":
                if key not in dup_promoted:
                    result[key] = [result[key], val]
                    dup_promoted.add(key)
                else:
                    result[key].append(val)
            elif duplicate_policy == "error":
                raise LogfmtParseError(f"duplicate key: {key!r}")
        else:
            result[key] = val

    return result
'''

E1_12_TESTS = r'''import pytest
from solution import LogfmtParseError, parse_logfmt


def test_flags_empty_values_and_quoted_escapes():
    line = 'level=info\tdebug empty= qempty="" msg="hi \\"there\\"\\nline2\\t\\u0041=B"'
    assert parse_logfmt(line) == {
        "level": "info",
        "debug": True,
        "empty": "",
        "qempty": "",
        "msg": 'hi "there"\nline2\tA=B',
    }


def test_coercion_applies_only_to_unquoted_values():
    line = 'flag ok=true bad=false none=null n=-42 f=3.5e-1 qn="42" qb="true" qnone="null" nanv=nan'
    parsed = parse_logfmt(line, coerce=True)
    assert parsed == {
        "flag": True,
        "ok": True,
        "bad": False,
        "none": None,
        "n": -42,
        "f": 0.35,
        "qn": "42",
        "qb": "true",
        "qnone": "null",
        "nanv": "nan",
    }
    assert type(parsed["n"]) is int
    assert type(parsed["ok"]) is bool
    assert type(parsed["qn"]) is str


def test_duplicate_policies_last_first_list_error():
    line = "a=1 b=2 a=3 a=4"
    assert parse_logfmt(line, duplicate_policy="last") == {"a": "4", "b": "2"}
    assert parse_logfmt(line, duplicate_policy="first") == {"a": "1", "b": "2"}
    assert parse_logfmt(line, duplicate_policy="list") == {"a": ["1", "3", "4"], "b": "2"}
    with pytest.raises(LogfmtParseError):
        parse_logfmt(line, duplicate_policy="error")


def test_invalid_duplicate_policy_raises_value_error():
    with pytest.raises(ValueError):
        parse_logfmt("a=1", duplicate_policy="merge")


def test_rejects_malformed_keys_quotes_escapes_and_trailing_junk():
    for bad in (
        "=value",
        'a="unterminated',
        'a="ok"junk',
        'a="bad\\xescape"',
        'a="bad\\u12G4"',
        'a=foo"bar',
        "a=foo=bar",
        'bad"key=1',
    ):
        with pytest.raises(LogfmtParseError):
            parse_logfmt(bad)


def test_empty_and_whitespace_only_lines():
    assert parse_logfmt("") == {}
    assert parse_logfmt("   \t  ") == {}
'''


PARSER_EDGE_TASKS: list[dict] = [
    {
        "task_id": "E1-07",
        "task_class": "parser_edge",
        "title": "Strict RFC 4180 CSV Parser with Escapes & Line Diagnostics",
        "prompt": (
            "Implement a strict RFC 4180 CSV parser in `solution.py` with exact 1-based line/column diagnostics.\n\n"
            "Contract:\n"
            "1. `CSVParseError(ValueError)` stores `.line` and `.column` (both 1-based integers).\n"
            "2. `parse_csv_records(text: str, *, delimiter: str = ',', strict_columns: bool = False) -> list[list[str]]`:\n"
            "   - Validate `delimiter` is a single character other than `'\"'`, `'\\r'`, or `'\\n'` (raise `ValueError` otherwise).\n"
            "   - Strip a single leading UTF-8 BOM (`'\\ufeff'`) if present before counting lines/columns.\n"
            "   - Return `[]` for empty input (after BOM removal).\n"
            "   - Record terminators: `'\\r\\n'`, `'\\n'`, or `'\\r'`. A trailing record terminator at EOF does NOT create an extra empty row.\n"
            "   - A blank unquoted line between records yields a 1-field row `['']`.\n"
            "   - Trailing delimiter at end of a row (e.g. `'a,b,'` or `'a,b,\\n'`) produces a trailing empty field `['a', 'b', '']`.\n"
            "   - Quoted fields begin with `'\"'` immediately at field start (leading whitespace before `'\"'` makes the field unquoted and triggers `CSVParseError` on `'\"'`). Inside quotes, `'\"\"'` unescapes to `'\"'`, and embedded delimiters / `'\\r\\n'` / `'\\n'` / `'\\r'` are preserved verbatim while advancing the physical 1-based line counter.\n"
            "   - After a closing quote, the next character MUST be `delimiter`, `'\\r'`, `'\\n'`, or EOF; otherwise raise `CSVParseError` at that character's 1-based `(line, column)`.\n"
            "   - An unterminated quoted field raises `CSVParseError` at the 1-based `(line, column)` of its opening quote.\n"
            "   - Unquoted fields preserve surrounding spaces and MUST NOT contain `'\"'` (raise `CSVParseError` at `'\"'`'s `(line, column)`).\n"
            "   - When `strict_columns=True`, every record after record 0 must have the same column count as record 0; otherwise raise `CSVParseError` with the offending record's starting physical 1-based `line` and `column=1`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert parse_csv_records('a,b\\n1,\"x,y\"\\n') == [['a', 'b'], ['1', 'x,y']]\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_07_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_07_STARTER,
        "reference_solution": E1_07_REFERENCE,
        "sealed_test_code": E1_07_TESTS,
    },
    {
        "task_id": "E1-08",
        "task_class": "parser_edge",
        "title": "Streaming Incremental JSONL Chunk Parser",
        "prompt": (
            "Implement `StreamingJSONLParser` in `solution.py` to parse arbitrary byte chunks of JSON Lines (JSONL).\n\n"
            "Contract:\n"
            "1. `@dataclass(frozen=True) class JSONLRecord(line_no: int, value: Any | None, error: str | None = None)`.\n"
            "2. `StreamingJSONLParser(max_line_bytes: int = 65536, allow_comments: bool = False)`:\n"
            "   - Validate `max_line_bytes` is a positive `int` (not `bool`), else `ValueError`.\n"
            "3. `feed(chunk: bytes) -> list[JSONLRecord]`:\n"
            "   - Raise `RuntimeError` if called after `finish()`.\n"
            "   - Must handle arbitrary chunk boundaries, including multi-byte UTF-8 codepoints and UTF-8 BOM (`b'\\xef\\xbb\\xbf'` at line 1) split across chunks.\n"
            "   - Only emit records once a line is terminated by `b'\\n'` (`\\r\\n` and `\\n` supported); an unterminated trailing line stays buffered until `finish()`.\n"
            "   - Maintain accurate 1-based physical `line_no` across blank/whitespace-only lines (skipped) and comment lines (`allow_comments=True` skips lines whose first non-whitespace char is `'#'`).\n"
            "   - Malformed UTF-8 or malformed JSON on a line emits `JSONLRecord(line_no, None, error=<non-empty str>)` and continues cleanly on subsequent lines.\n"
            "   - Memory safety: if a line exceeds `max_line_bytes` (excluding line terminator and line-1 BOM), stop buffering that line immediately, discard bytes until its `\\n` (or EOF on `finish()`), emit `JSONLRecord(line_no, None, error=...)`, and resume cleanly on the next line.\n"
            "4. `finish() -> list[JSONLRecord]`: Flush any final unterminated line (or pending oversized-line error). Calling `finish()` again returns `[]`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "p = StreamingJSONLParser()\n"
            "assert p.feed(b'{\"a\": 1}\\n{\"b\":') == [JSONLRecord(1, {'a': 1}, None)]\n"
            "assert p.feed(b' 2}') == []\n"
            "assert p.finish() == [JSONLRecord(2, {'b': 2}, None)]\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_08_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_08_STARTER,
        "reference_solution": E1_08_REFERENCE,
        "sealed_test_code": E1_08_TESTS,
    },
    {
        "task_id": "E1-09",
        "task_class": "parser_edge",
        "title": "SemVer 2.0.0 Parser, Pre-Release Sorting & Range Matcher",
        "prompt": (
            "Implement strict SemVer 2.0.0 parsing, comparison, sorting, and range matching in `solution.py`.\n\n"
            "Contract:\n"
            "1. `@dataclass(frozen=True) class SemVer(major: int, minor: int, patch: int, prerelease: tuple[str, ...] = (), build: tuple[str, ...] = ())`.\n"
            "2. `parse_semver(version: str) -> SemVer`: Strict SemVer 2.0.0 grammar:\n"
            "   - No `'v'` prefix; exact `MAJOR.MINOR.PATCH` with no leading zeros on numeric components (`0` allowed, `01` rejected).\n"
            "   - Optional `-prerelease` dot-separated `[0-9A-Za-z-]+` identifiers; purely numeric pre-release identifiers MUST NOT have leading zeros (`1.0.0-01` rejected, `1.0.0-0` and `1.0.0-01a` allowed).\n"
            "   - Optional `+build` dot-separated `[0-9A-Za-z-]+` identifiers (leading zeros ALLOWED).\n"
            "   - Raise `ValueError` on any invalid string.\n"
            "3. `compare_semver(a: str, b: str) -> int`: Return `-1`, `0`, or `1` per SemVer 2.0.0 §11:\n"
            "   - Compare `(major, minor, patch)`; a release version has higher precedence than a pre-release (`1.0.0-rc.1 < 1.0.0`).\n"
            "   - Compare pre-release identifiers left-to-right: two numeric identifiers compare numerically; two non-numeric compare ASCII lexically; numeric ALWAYS has lower precedence than non-numeric; shorter prefix has lower precedence.\n"
            "   - Ignore `+build` metadata for precedence.\n"
            "4. `sort_semvers(versions: Sequence[str]) -> list[str]`: Return ascending precedence order, stably preserving original relative order for equal-precedence versions (e.g., differing only in build metadata).\n"
            "5. `satisfies(version: str, expr: str) -> bool`:\n"
            "   - `expr` is `||`-separated OR clauses; each OR clause is whitespace-separated AND comparators.\n"
            "   - Supported comparators: `=`, `!=`, `>`, `>=`, `<`, `<=`, bare version (same as `=`), `~X.Y.Z` (`>=X.Y.Z <X.(Y+1).0`), and `^X.Y.Z` (`>=X.Y.Z <(X+1).0.0` if `X>0`; `<0.(Y+1).0` if `X==0,Y>0`; `<0.0.(Z+1)` if `X==0,Y==0`).\n"
            "   - Pre-release exclusion rule: if candidate `version` has a pre-release tag, it matches an AND-clause ONLY if all comparators in that clause pass AND at least one comparator in that clause has a pre-release tag on the exact same `(major, minor, patch)` tuple.\n"
            "   - Raise `ValueError` on empty/malformed range expressions.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert compare_semver('1.0.0-beta.2', '1.0.0-beta.11') == -1\n"
            "assert satisfies('1.5.0', '^1.2.3') is True\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_09_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_09_STARTER,
        "reference_solution": E1_09_REFERENCE,
        "sealed_test_code": E1_09_TESTS,
    },
    {
        "task_id": "E1-10",
        "task_class": "parser_edge",
        "title": "HTTP Cache-Control & Forwarded Header Parser",
        "prompt": (
            "Implement RFC-compliant `parse_cache_control` and `parse_forwarded` in `solution.py`.\n\n"
            "Contract:\n"
            "1. Raise `HeaderParseError(ValueError)` on any syntax error.\n"
            "2. Quoted strings support RFC 9110 `quoted-pair` (`\\<char>` unescaping printable ASCII/HTAB). Commas and semicolons inside quotes do NOT split directives/elements. Unterminated quotes, dangling backslashes, or trailing chars after a closing quote raise `HeaderParseError`. No whitespace is allowed around `=`.\n"
            "3. `parse_cache_control(header_values: Sequence[str]) -> dict[str, str | int | bool]`:\n"
            "   - Parse comma-separated directives across all strings in `header_values`, skipping empty comma items.\n"
            "   - Lowercase directive names (valid HTTP tokens). Bare directives without `=` map to `True`.\n"
            "   - `max-age`, `s-maxage`, `min-fresh`, `stale-while-revalidate`, `stale-if-error` REQUIRE a non-negative integer value (unquoted or quoted digits) and are stored as `int`.\n"
            "   - `max-stale` maps to `True` if bare, or non-negative `int` if given a value.\n"
            "   - Duplicate directives across or within headers: later value overrides earlier.\n"
            "4. `parse_forwarded(header_values: Sequence[str]) -> list[dict[str, str]]`:\n"
            "   - Parse comma-separated RFC 7239 forwarded-elements across all `header_values` (skipping empty comma items).\n"
            "   - Each element is `;`-separated `param=value` pairs (empty `;` segments or missing `=` raise `HeaderParseError`).\n"
            "   - Lowercase parameter names; duplicate parameter name (case-insensitive) within the SAME element raises `HeaderParseError`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert parse_cache_control(['public, max-age=60']) == {'public': True, 'max-age': 60}\n"
            "assert parse_forwarded(['for=192.0.2.1;proto=https']) == [{'for': '192.0.2.1', 'proto': 'https'}]\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_10_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_10_STARTER,
        "reference_solution": E1_10_REFERENCE,
        "sealed_test_code": E1_10_TESTS,
    },
    {
        "task_id": "E1-11",
        "task_class": "parser_edge",
        "title": "POSIX-Style Shell Tokenizer with Quoting & Expansion",
        "prompt": (
            "Implement `parse_shell_command(line: str, env: Mapping[str, str] | None = None) -> list[str]` in `solution.py`.\n\n"
            "Contract:\n"
            "1. Whitespace (`' '`, `'\\t'`, `'\\n'`, `'\\r'`) separates tokens when unquoted.\n"
            "2. Adjacent unquoted/quoted segments concatenate into a single token (`foo\"bar\"'baz'` -> `'foobarbaz'`). Explicit empty quotes `\"\"` or `''` emit an empty-string token `''`.\n"
            "3. Comments: an unquoted `'#'` at the very start of a token starts a comment through the next `'\\n'` (or EOF). Mid-token `'#'` (e.g. `foo#bar`) or escaped `\\#` is literal.\n"
            "4. Single quotes `'...'`: completely literal (no escapes, no `$VAR` expansion). Unterminated -> `ShellParseError`.\n"
            "5. Double quotes `\"...\"`: expands `$VAR`, `${VAR}`, `${VAR:-default}` (uses default when unset OR empty `''`), and `${VAR-default}` (uses default ONLY when unset). Backslash escapes ONLY `'\"'`, `'\\\\'`, `'$'`, `` '`' ``, and `'\\n'` (line continuation, removed); backslash before any other char preserves BOTH `'\\\\'` and the char. Unterminated -> `ShellParseError`.\n"
            "6. Unquoted backslash: `\\<newline>` is removed as line continuation; `\\<char>` yields literal `<char>`; trailing lone `\\` at EOF raises `ShellParseError`.\n"
            "7. Unquoted `$VAR` / `${...}` expands using the same rules WITHOUT word-splitting on spaces inside the expanded value. Bare `$` not starting a valid identifier or `{` stays literal `'$'`. Unterminated `${` or invalid variable name in `${...}` raises `ShellParseError`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert parse_shell_command('echo \"$USER\" \\'$USER\\'', {'USER': 'ada'}) == ['echo', 'ada', '$USER']\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_11_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_11_STARTER,
        "reference_solution": E1_11_REFERENCE,
        "sealed_test_code": E1_11_TESTS,
    },
    {
        "task_id": "E1-12",
        "task_class": "parser_edge",
        "title": "Structured Logfmt Parser with Typed Coercion & Duplicate Policies",
        "prompt": (
            "Implement `parse_logfmt(line: str, *, duplicate_policy: str = 'last', coerce: bool = False) -> dict[str, Any]` in `solution.py`.\n\n"
            "Contract:\n"
            "1. Pairs are separated by spaces (`' '`) or tabs (`'\\t'`). Empty/whitespace-only lines return `{}`.\n"
            "2. Keys consist of printable non-whitespace ASCII/Unicode chars excluding `'='`, `'\"'`, and control chars (`ord <= 0x20` or `0x7f`). Empty key (`=val`) or invalid key char raises `LogfmtParseError`.\n"
            "3. Value forms:\n"
            "   - Bare key with no `'='`: boolean flag `True`.\n"
            "   - `key=` followed by whitespace or EOF: `''`.\n"
            "   - `key=\"...\"`: quoted string supporting escapes `\\\"`, `\\\\`, `\\n`, `\\t`, `\\r`, and `\\uXXXX` (4 hex digits). Any other escape, unterminated quote, or non-whitespace trailing characters immediately after the closing quote raises `LogfmtParseError`.\n"
            "   - `key=unquoted`: printable non-whitespace chars excluding `'\"'`, `'='`, and control chars (otherwise raise `LogfmtParseError`).\n"
            "4. `coerce=True` applies ONLY to unquoted non-flag values (quoted values ALWAYS remain `str`; bare flags stay `True`):\n"
            "   - `'true'` -> `True`, `'false'` -> `False`, `'null'` -> `None`\n"
            "   - strict signed integer (`^[+-]?[0-9]+$`) -> `int`\n"
            "   - strict finite decimal/scientific float -> `float` (non-finite tokens like `'nan'`/`'inf'` remain `str`)\n"
            "5. `duplicate_policy` must be one of `'last'`, `'first'`, `'list'` (promotes keys seen 2+ times to a `list` in encounter order while keeping singletons scalar), or `'error'` (raises `LogfmtParseError`). Unknown policy raises `ValueError`.\n\n"
            "Visible sanity example:\n"
            "```python\n"
            "assert parse_logfmt('level=info retries=3 debug msg=\"ok\"', coerce=True) == {\n"
            "    'level': 'info', 'retries': 3, 'debug': True, 'msg': 'ok'\n"
            "}\n"
            "```\n\n"
            f"Starter `solution.py`:\n```python\n{E1_12_STARTER}```\n\n"
            "Return the complete `solution.py` Python module."
        ),
        "starter_code": E1_12_STARTER,
        "reference_solution": E1_12_REFERENCE,
        "sealed_test_code": E1_12_TESTS,
    },
]
