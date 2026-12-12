"""Package the versioned reader from the paperback build and the chapter atoms."""
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

from build_book import ROOT, BUILD, build_html, pandoc_common
from manuscript_lib import split_front_matter

from edition import BOOK_NAME as BOOK, EDITION, EXPORTS, OUT

SOURCE = BUILD / 'release.md'


def word(source, destination):
    command = pandoc_common('release', 'reader') + ['--to=docx', '-o', str(destination), str(source)]
    subprocess.run(command, check=True)
    with zipfile.ZipFile(destination) as z:
        assert z.testzip() is None
        assert b'[VERIFY]' not in z.read('word/document.xml')


def companion():
    paths = ['VERSION', 'companion', 'experiments', 'docs/23-editions.md',
             'audit-v5/campaign.py', 'audit-v5/rehearsal.py', 'audit-v5/results.txt',
             'audit-v5/traffic.csv', 'audit-v5/receipts.txt']
    tracked = subprocess.check_output(['git', 'ls-files', '-z', '--', *paths], cwd=ROOT)
    with zipfile.ZipFile(OUT / f'{EDITION}-Companion.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for name in tracked.decode().split('\0'):
            if name:
                archive.write(ROOT / name, name)


def digital():
    companion()
    report = build_html('release', SOURCE, 'reader')
    if report['pandoc_warnings']:
        raise ValueError(report['pandoc_warnings'])
    shutil.copyfile(BUILD / 'release.html', OUT / f'{BOOK}.html')
    word(SOURCE, OUT / f'{BOOK}.docx')
    with zipfile.ZipFile(OUT / f'{EDITION}-Chapters.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for number in range(1, 22):
            src, = (ROOT / 'manuscript').glob(f'ch{number:02}-*.md')
            _, text = split_front_matter(src.read_text())
            chapter = BUILD / (src.stem + '.md')
            chapter.write_text(text + f'\n\n*The Last Commit · {EDITION} · Author review*\n')
            doc = chapter.with_suffix('.docx')
            word(chapter, doc)
            archive.write(doc, doc.name)


def print_editions():
    proof = BUILD / f'{EDITION}-kdp' / 'paperback-interior-proof.pdf'
    out = subprocess.check_output(['pdfinfo', proof], text=True)
    pages = int(re.search(r'Pages:\s+(\d+)', out)[1])
    for log in (BUILD / 'release.log', proof.with_name('paperback-proof.log')):
        if re.search(r'^Overfull |Float too large|Missing character:', log.read_text(), re.M):
            raise ValueError(log)
    cover = ROOT / 'cover'
    subprocess.run([sys.executable, 'tools/build_cover.py', '--pages', str(pages), '--panels'], check=True)
    shutil.copyfile(proof, OUT / f'{EDITION}-Paperback.pdf')
    shutil.copyfile(cover / f'kdp-7x10-{pages}pp-white-cover.pdf', OUT / f'{EDITION}-Cover.pdf')
    subprocess.run([sys.executable, 'tools/build_full_pdf.py', '--front', cover / 'front-7x10.pdf',
                    '--interior', BUILD / 'release.pdf', '--back', cover / 'back-7x10.pdf',
                    '--output', OUT / f'{BOOK}.pdf'], check=True)
    subprocess.run([sys.executable, 'tools/build_epub.py', '--markdown', SOURCE,
                    '--cover', cover / 'ebook-front-1600x2560.png', '--output', OUT / f'{BOOK}.epub'], check=True)


if __name__ == '__main__':
    os.chdir(ROOT)
    OUT.mkdir(exist_ok=True)
    if '--print-only' not in sys.argv:
        digital()
    if '--digital-only' not in sys.argv:
        print_editions()
        files = sorted(p for p in OUT.iterdir() if p.suffix in {'.pdf','.epub','.docx','.html','.zip'})
        if {p.name for p in files} != EXPORTS:
            raise ValueError(files)
        (OUT / 'SHA256SUMS').write_text(''.join(
            hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n' for p in files))
