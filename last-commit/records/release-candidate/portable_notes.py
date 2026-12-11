"""Bundle worked reader notes and resolve their editing-checkout citations."""
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
EDITORIAL = ROOT / "records/release-candidate/editorial"
SUPPORT = (
    "docs/04-format.md", "records/gap-lines.md",
    "records/ch01-07-reader-development-codex.md", "records/wave3-reader-development-codex.md",
    "records/ch15-21-reader-development-codex.md", "records/full-edition-review/edition.md",
    "records/experiments/README.md", "records/experiments/forge-consumer.md",
    "records/experiments/forge-consumer.json",
)
REPORTS = (
    "reader-review.md", "reader-group-1.md", "reader-group-2.md", "reader-group-3.md",
    "reader-group-4.md", "source-review.md", "closing-review.md",
)
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")


def add_notes(package):
    files = {ROOT / name: name for name in SUPPORT}
    for name in (*REPORTS, "chapters/README.md", "chapters/ch18/edits.json"):
        files[EDITORIAL / name] = f"editorial/{name}"
    for source, destination in files.items():
        if source.suffix != ".md":
            package.write(source, destination)
            continue

        def relocate(match):
            label, href = match.groups()
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                return match[0]
            path = (source.parent / unquote(url.path)).resolve()
            if path.is_dir() and (path / "README.md").is_file():
                path = path / "README.md"
            if not path.is_relative_to(ROOT) or not path.exists():
                raise ValueError(f"Unresolved editing source in {source.name}: {href}")
            if path in files:
                target = posixpath.relpath(files[path], posixpath.dirname(destination))
                fragment = "#" + url.fragment if url.fragment else ""
                return f"[{label}]({target}{fragment})"
            return f"{label} (`{path.relative_to(ROOT).as_posix()}` in the editing checkout)"

        package.writestr(destination, LINK.sub(relocate, source.read_text()))


def verify_links(package):
    """Require each local link in the delivered Markdown to resolve inside the ZIP."""
    members = set(package.namelist())
    count = 0
    for name in members:
        if not name.endswith(".md"):
            continue
        for _, href in LINK.findall(package.read(name).decode()):
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
            if target not in members and posixpath.join(target, "README.md") not in members:
                raise ValueError(f"Broken packet link in {name}: {href}")
            count += 1
    return count
