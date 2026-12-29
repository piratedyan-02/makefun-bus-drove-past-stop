#!/usr/bin/env python3
"""Write one sentence to /output/entry.txt.

Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop -
One-Sentence Excuse" ($2, https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64),
by @piratedyan-02. Gate: exactly one sentence, spoken by the bus itself.
The sentence is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = (
    "Sorry — I saw you, but the kid in seat twelve had just pulled the "
    "cord for the third time, my mirror was fogged with somebody's soup, "
    "and dispatch was already calling me by my route number like I owed "
    "them money."
)


def main() -> None:
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
