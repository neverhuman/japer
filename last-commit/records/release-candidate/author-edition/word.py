"""Build the editable master and each independently cited manuscript section."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from word_fields import definition_fields, index_field, nodes
from word_media import embed_fallbacks, render_fallbacks
from word_portability import portable_properties
from word_verify import verify, write_report


def invoke(arguments, data):
    result = subprocess.run(arguments, input=data, capture_output=True)
    if result.returncode or result.stderr.strip():
        raise RuntimeError(result.stderr.decode(errors="replace") or "Pandoc failed")
    return result.stdout


def section_name(header):
    _, (identifier, _, _), title = header["c"]
    chapter = re.fullmatch(r"ch-(\d+)", identifier)
    if chapter:
        return f"chapter-{int(chapter[1]):02}"
    words = [node["c"] for node in nodes(title) if node["t"] == "Str"]
    return re.sub(r"[^a-z0-9]+", "-", " ".join(words).lower()).strip("-")


def prepare(out, source_bytes):
    ast = json.loads(invoke(["pandoc", "--from=markdown+smart", "--to=json"], source_bytes))
    definition_fields(ast["blocks"])
    sections = {}
    current = None
    for block in ast["blocks"]:
        if block["t"] == "Header" and block["c"][0] == 1:
            current = section_name(block)
            if current in sections:
                raise ValueError(f"duplicate manuscript section: {current}")
            sections[current] = []
            match = re.fullmatch(r"chapter-(\d+)", current)
            if match:
                block["c"][2][0:0] = [
                    {"t": "Str", "c": f"Chapter {int(match[1])}."}, {"t": "Space"}
                ]
        if current is None:
            raise ValueError("the joined manuscript must start with a section heading")
        sections[current].append(block)
    expected_chapters = {f"chapter-{n:02}" for n in range(1, 22)}
    if {k for k in sections if k.startswith("chapter-")} != expected_chapters:
        raise ValueError("expected Chapters 1–21")
    # Preserve the supplied long descriptions verbatim, including punctuation and identifiers.
    descriptions = dict(re.findall(r'\]\(([^\s)]+)\)\{[^\n}]*?\balt="([^"\n]+)"', source_bytes.decode()))
    figures = set()
    for node in nodes(ast["blocks"]):
        index_field(node)
        if node["t"] != "Image":
            continue
        _, _, target = node["c"]
        image = (out / "manuscript" / target[0]).resolve()
        if not image.is_file() or not image.is_relative_to((out / "figures").resolve()):
            raise ValueError(f"missing edition figure: {target[0]}")
        alt = descriptions.get(target[0], "").strip()
        if not alt:
            raise ValueError(f"missing alternative text: {target[0]}")
        # Pandoc keeps a Figure's printed caption separately from the image description.
        node["c"][1] = [{"t": "Str", "c": alt}]
        target[0] = str(image)
        figures.add(image)
    return ast, sections, figures


def build(out: Path, base: Path, book: Path):
    out, base, book = (Path(p).resolve() for p in (out, base, book))
    source = out / "author-edition.md"
    source_bytes = source.read_bytes()
    source_digest = sha256(source_bytes).hexdigest()
    ast, sections, figures = prepare(out, source_bytes)
    csl, = (book / "build-src/csl").glob("*.csl")
    common = [
        "pandoc", "--from=json", "--to=docx", "--citeproc", "--csl", str(csl),
        "--bibliography", str(base / "union-bibliography.yaml"),
        "--metadata", "suppress-bibliography=true", "--metadata", "lang=en-US",
        "--resource-path", f"{out / 'manuscript'}:{out}",
    ]
    folder = out / "chapter-files"
    folder.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=out, prefix=".word-") as stage:
        staging = Path(stage)
        pngs = render_fallbacks(figures, staging)

        def write(item):
            name, blocks, master = item
            args = common.copy()
            if master:
                args += ["--toc", "--toc-depth=1", "--metadata", "title=The Last Commit",
                         "--metadata", "author=Jepson Taylor", "--metadata",
                         "subtitle=Agentic Engineering from the First Agent to the Autonomous Fleet"]
            filename = name + ".docx"
            document = dict(ast, blocks=blocks)
            invoke(args + ["--output", str(staging / filename)], json.dumps(document).encode())
            embed_fallbacks(staging / filename, pngs)
            portable_properties(staging / filename)
            refs = verify(staging / filename, blocks)
            return filename, refs
        master_name = "The Last Commit"
        # Each section goes through citeproc independently so its first citation is complete.
        jobs = [(master_name, ast["blocks"], True)]
        jobs.extend((name, blocks, False) for name, blocks in sections.items())
        with ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(write, jobs))
        for filename, _ in results:
            destination = out if filename == master_name + ".docx" else folder
            (staging / filename).replace(destination / filename)
    return write_report(out, source_digest, results[0][1], len(sections))
