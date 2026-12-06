#!/usr/bin/env python3
"""Write one quantum one-liner to /output/entry.txt for make.fun.

Stdlib only. Deterministic: the same line on every run, spoken by a
quantum computer in superposition (on and off at once), with the
punchline in the final clause. The output directory is created if
missing and never removed or chmodded; the entry file is written
with default permissions (0644 under a normal umask) so a read-only
grader copy can still run it.
"""

import os

LINE = (
    "I am a quantum computer, so I can be on and off at the same time; "
    "at 2 a.m., the fridge light finally has someone who understands it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
