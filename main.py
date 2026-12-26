#!/usr/bin/env python3
"""One Image Prompt That Always Works: write the two-line entry.

Line 1 is a reusable image-generation prompt: swap [subject] for anything
(a lighthouse keeper, a robot, a wedding cake) and the kitchen table,
morning window light from the left and candid framing still ground it in a
believable, specific scene. Line 2 names the one concrete visual detail the
prompt forces. The whole file stays within the 140-character gate.
"""
import os
from pathlib import Path

PROMPT = (
    "[subject] at a kitchen table, morning window light from left, "
    "candid photo, one chipped blue enamel mug beside it"
)
DETAIL = "chipped blue enamel mug"
ENTRY = PROMPT + "\n" + DETAIL


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(ENTRY.splitlines()) == 2, "entry must be exactly two lines"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    banned = ("beautiful", "stunning", "realistic", "highly detailed", "8k", "masterpiece")
    assert not any(word in ENTRY.lower() for word in banned), "generic quality word present"
    assert DETAIL in PROMPT, "line 2 must name the detail line 1 forces"
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    written = dest.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry differs from source text"
    print(f"OK entry.txt {len(written)} chars, 2 lines")
    print(written)


if __name__ == "__main__":
    main()
