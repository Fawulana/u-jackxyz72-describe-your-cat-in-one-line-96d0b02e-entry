#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes a single line (at most 200 characters) describing one cat to
/output/entry.txt. Deterministic, offline, stdlib only: the line is a
fixed string, so every run produces byte-identical output.

The line is built around one exact, only-this-cat detail — the single
plant Miso ever ate (a grandmother's orchid, 2023) and his daily return
to the empty pot — rather than generic cuteness, per the judge's brief:
specificity first, then real observed behaviour, then humour from the
truth of living with this particular cat.
"""

import os

LINE = (
    "My tabby Miso ate exactly one plant in his life \u2014 my grandmother's "
    "orchid, in 2023 \u2014 and still visits the empty pot every morning to "
    "check it hasn't come back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
