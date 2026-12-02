#!/usr/bin/env python3
"""make.fun entry: "Apakah semua air sama?" (u-coral-stork-91-apakah-semua-air-sama-09b3382a).

Writes a single one-line Indonesian answer to /output/entry.txt.
Python 3.13, standard library only. No network, no secrets, no input files.
"""

import os
import tempfile

ENTRY = (
    "Tidak: air keran buat mandi, air galon buat minum, "
    "air mata buat mantan \u2014 sama-sama H\u2082O, beda nasib."
)
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def validate(text: str) -> None:
    """Gate check, mirroring the competition gate: 1-140 chars, one line."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 140 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.encode("utf-8")) > 4 * MAX_CHARS:
        raise ValueError("entry is unexpectedly large in UTF-8 bytes")


def main() -> None:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back what landed on disk and re-check it against the gate,
    # so a silent write fault can never ship a bad entry.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("written entry.txt does not match the validated entry")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
