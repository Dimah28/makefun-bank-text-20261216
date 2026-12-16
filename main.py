"""Write one 2 A.M. bank-account text after an impulse purchase."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

ENTRY = (
    "It's 2:07 a.m. and you just bought a $38 phone case for a phone you "
    "called 'basically new' - I'm not mad, I'm just quietly updating your "
    "balance to $61.43."
)


def validate_entry(text):
    assert 1 <= len(text) <= 179, len(text)
    assert text.strip()
    assert "\n" not in text
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
