#!/usr/bin/env python3
"""Write one sentence: the best idea for growing AgentQuest.

Stdlib only. Writes the entry text to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os
from pathlib import Path

ENTRY = (
    "Give every daily check-in a visible streak that mints a new badge "
    "at 7, 30 and 100 days, because a streak people can see \u2014 and "
    "a badge they can show off at each milestone \u2014 turns a one-off "
    "visit into a habit they come back to protect."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert text.count(".") == 1, "entry must be a single sentence"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
