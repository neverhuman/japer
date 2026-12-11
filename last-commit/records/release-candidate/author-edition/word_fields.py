"""Translate manuscript definitions and index terms into native Word fields."""
import re
from xml.sax.saxutils import quoteattr


def nodes(value):
    if isinstance(value, list):
        for item in value:
            yield from nodes(item)
    elif isinstance(value, dict):
        if "t" in value:
            yield value
        yield from nodes(value.get("c", []))


def definition_fields(value):
    """Mirror the book's definition macro: italic word plus an index entry."""
    if isinstance(value, dict):
        definition_fields(value.get("c"))
    elif isinstance(value, list):
        for i in range(len(value) - 1, 0, -1):
            mark, term = value[i], value[i - 1]
            if (isinstance(mark, dict) and mark.get("t") == "Str" and mark["c"].startswith("{.def}")
                    and isinstance(term, dict) and term.get("t") == "Emph"):
                name = "".join(n["c"] if n["t"] == "Str" else " " for n in nodes(term["c"])
                               if n["t"] in {"Str", "Space", "SoftBreak"})
                remainder = mark["c"][len("{.def}"):]
                # Reuse index_field's escaping, exactly as for a manuscript index comment.
                entry = {"t": "RawInline", "c": ["html", "<!-- index: " + name + " -->"]}
                value[i:i+1] = [entry] + ([{"t": "Str", "c": remainder}] if remainder else [])
        for child in value:
            definition_fields(child)


def index_field(node):
    """Translate the print index markup into editable Word fields."""
    if node["t"] not in {"RawBlock", "RawInline"}:
        return
    fmt, text = node["c"]
    terms = []
    if fmt == "html":
        tag = re.fullmatch(r"<!--\s*index:\s*(.*?)\s*-->", text, re.I | re.S)
        if tag:
            terms = [s.strip() for s in tag[1].split(";") if s.strip()]
    elif fmt in {"latex", "tex"}:
        if text.strip() == r"\printindex":
            field = '<w:fldSimple w:instr=" INDEX " w:dirty="true"><w:r><w:t>Update the index field in Word after pagination.</w:t></w:r></w:fldSimple>'
            node["c"] = ["openxml", "<w:p><w:r><w:t>Index</w:t></w:r></w:p><w:p>" + field + "</w:p>"]
            return
        terms = re.findall(r"\\index\{([^}]+)\}", text)
    if terms:
        fields = []
        for term in terms:
            value = term.replace('"', r'\"')
            instruction = quoteattr(' XE "' + value + '" ')
            fields.append("<w:fldSimple w:instr=" + instruction + "/>")
        xml = "".join(fields)
        node["c"] = ["openxml", "<w:p>" + xml + "</w:p>" if node["t"] == "RawBlock" else xml]
