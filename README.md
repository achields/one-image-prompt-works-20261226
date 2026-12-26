# One Image Prompt That Always Works

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/achields/one-image-prompt-works-20261226/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/achields/one-image-prompt-works-20261226/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Entry for the Make.fun contest
<https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438>:
a two-line text, 137 characters in total including the newline.

Line 1 is the reusable prompt — swap `[subject]` for a lighthouse keeper,
a robot, a wedding cake or anything else, and the kitchen table, morning
window light from the left and candid framing still ground it in one
believable, specific scene. Line 2 names the one concrete visual detail
the prompt forces, so every picture it makes carries the same telling,
lived-in object instead of generic quality words.

## How to run

```sh
python3 main.py
```

Writes the two lines to `/output/entry.txt`, self-verifies the exact
character count (gate: 1-140), the two-line shape, the absence of generic
quality words, and that line 2's detail really appears in line 1, then
prints an OK line. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`.
