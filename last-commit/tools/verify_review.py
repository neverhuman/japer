"""Check packaged reader navigation, editable chapters and proof text."""
from html.parser import HTMLParser
import io
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'v4-review'
BOOK = OUT / 'The-Last-Commit'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.alts = []

    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            self.alts.append(dict(attrs).get('alt', '').strip())
        for name, value in attrs:
            if name == 'id':
                assert value not in self.ids, value
                self.ids.add(value)
            if name in ('href', 'src') and value and not value.startswith('data:'):
                self.links.append(value)


def navigation(pages, files):
    count = 0
    for page, parser in pages.items():
        for href in parser.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(url.path))) if url.path else page
            assert dest in files, (page, href)
            if url.fragment:
                assert unquote(url.fragment) in pages[dest].ids, (page, href)
            count += 1
    print(count, 'internal links and resources')


def clean(text):
    leaks = re.findall(r'\[(?:VERIFY|AUTHOR|COUNSEL|TK|TODO)\b[^\]]*\]', text)
    assert not leaks, len(leaks)


def word(data):
    with ZipFile(data) as z:
        assert z.testzip() is None
        clean(''.join(ET.fromstring(z.read('word/document.xml')).itertext()))


def manuscript():
    import json
    import yaml
    source = (ROOT / 'build/v4.md').read_text()
    for kind, count in [('Figure', 109), ('Table', 91)]:
        labels = re.findall(r'^(?:!\[|Table: )' + kind + r' ([PABCDE0-9]+-\d+)\.', source, re.M)
        assert len(labels) == len(set(labels)) == count
        missing = set(re.findall(kind + r' ([PABCDE0-9]+-\d+)', source)) - set(labels)
        assert not missing, missing
    appendices = re.findall(r'^# Appendix ([A-Z]):', source, re.M)
    assert appendices == list('ABCDE')
    assert not set(re.findall(r'\bAppendix ([A-Z])\b', source)) - set(appendices)
    sections = [x.replace('-', '.') for x in re.findall(r'\{#sec-(\d+(?:-\d+)+)', source)]
    assert len(set(sections)) == len(sections)
    missing = set(re.findall(r'\bSection (\d+\.\d+(?:\.\d+)?)\b', source)) - set(sections)
    assert not missing, missing
    for language, listing in re.findall(r'^```(json|yaml|sh)\n(.*?)^```', source, re.M | re.S):
        if language == 'sh':
            subprocess.run(['sh', '-n'], input=listing, text=True, check=True)
        else:
            (json.loads if language == 'json' else yaml.safe_load)(listing)
    print(len(sections), 'section anchors, numbered references and listings checked')
    return set(re.findall(r'\{#(sec-\d+(?:-\d+)+|fig-[A-Z0-9]+-\d+)', source))


def verify():
    targets = manuscript()
    subprocess.run(['sha256sum', '-c', 'SHA256SUMS'], cwd=OUT, check=True)
    html = Links()
    html.feed(BOOK.with_suffix('.html').read_text())
    assert len(html.alts) == 109 and all(html.alts)
    assert targets <= html.ids, targets - html.ids
    navigation({'index.html': html}, {'index.html'})
    with ZipFile(BOOK.with_suffix('.epub')) as z:
        assert z.testzip() is None
        pages = {}
        for name in z.namelist():
            if name.endswith('.xhtml'):
                data = z.read(name)
                clean(''.join(ET.fromstring(data).itertext()))
                pages[name] = Links()
                pages[name].feed(data.decode())
        ids = set().union(*(parser.ids for parser in pages.values()))
        assert targets <= ids, targets - ids
        assert sorted(html.alts) == sorted(alt for page in pages.values() for alt in page.alts)
        navigation(pages, z.namelist())
    word(BOOK.with_suffix('.docx'))
    with ZipFile(OUT / 'Chapters.zip') as z:
        assert sorted(name[:4] for name in z.namelist()) == [f'ch{i:02}' for i in range(1, 22)]
        for name in z.namelist():
            word(io.BytesIO(z.read(name)))
    for pdf in OUT.glob('*.pdf'):
        text = subprocess.check_output(['pdftotext', pdf, '-'], text=True)
        clean(text)
        if pdf.name != 'Cover.pdf':
            assert '30–100B' in '\f'.join(text.split('\f')[:18]), pdf.name
            assert '30--100B' not in text, pdf.name
            assert any('rel-w17-warning-v1' in page and 'observation_status' in page
                       for page in text.split('\f')), pdf.name
            for term in ['my advice', 'run the numbers', '30–100b']:
                assert term in text.lower(), (pdf.name, term)
        print(pdf.name, text.count('\f'), 'pages')


if __name__ == '__main__':
    verify()
