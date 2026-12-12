#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes exactly one line (117 characters, no trailing newline) to
/output/entry.txt. The line works because it is the cat is not just sitting on the shirt, she makes eye contact and formally renews her lease for twenty minutes, which turns a stock excuse into a small negotiation the human clearly lost.

Stdlib only. The line is a module constant so the gate below can
validate it before anything is written.
"""

import os

LINE = "Sorry I'm late: my cat sat on my clean shirt, looked me in the eye, and renewed her lease for another twenty minutes."
MAX_CHARS = 200
# Draft note: "renewed her lease" turns a cat on a shirt into a
# formal negotiation the human has already lost.


def _validate(line: str) -> None:
    """Fail fast unless the line meets the competition gate.

    Checked here in-process and again by the sealed scorer on
    /output/entry.txt, so a bad line fails loudly instead of
    being submitted doomed.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be exactly one line")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
