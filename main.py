#!/usr/bin/env python3
"""One Line, 2027 — entry program.

Writes a single sharp sentence predicting Bitcoin in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line (150 characters, one sentence):
    In 2027 Bitcoin overtakes gold, and the metal that ruled money for
    5,000 years loses to code that fits on a thumb drive your
    grandmother already owns.

Two beats: the bold call (Bitcoin overtakes gold) then the reversal
(5,000 years of metal beaten by code on a thumb drive grandma already
owns) — a counted consequence, not an abstraction.

Deterministic, Python 3 stdlib only. The output file is left
world-readable (mode 0644) for the grader, which reads outputs as
another user; nothing under /output is ever chmodded itself.
"""

import os

LINE = (
    "In 2027 Bitcoin overtakes gold, and the metal that ruled money "
    "for 5,000 years loses to code that fits on a thumb drive your "
    "grandmother already owns."
)


def main() -> None:
    # The gate refuses entries over 200 characters: fail loudly here
    # rather than ship an invalid line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write via a temp file in the same directory, then replace
    # atomically, so a reader never sees a half-written line.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave it
    # world-readable. (mkstemp/tempfile defaults would be 0600.)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    print(LINE)


if __name__ == "__main__":
    main()
