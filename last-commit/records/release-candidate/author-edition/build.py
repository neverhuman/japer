"""Assemble, verify and package the editable author edition."""

from concurrent.futures import ThreadPoolExecutor
import sys
import subprocess

from assemble import BASE, BOOK, HERE, OUT, assemble
import reading
import word
from handoff import publish


def main():
    assemble()
    subprocess.run([sys.executable, HERE / "check_chapters.py"], check=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        pdf = pool.submit(reading.build)
        documents = pool.submit(word.build, OUT, BASE, BOOK)
        documents.result()
        pdf.result()
    publish()


if __name__ == "__main__":
    main()
