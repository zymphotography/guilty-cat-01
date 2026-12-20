# Guilty Cat

[![make.fun · u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/zymphotography/guilty-cat-01/rank.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/zymphotography/guilty-cat-01/reward.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

A wordless gag in one picture: the orange tabby sits bolt upright
beside the freshly toppled coffee mug, one paw raised in a theatrical
"wasn't me", pupils slid as far from the spill as they will go, a
crooked halo slipping off one ear — while its other paw is brown with
coffee and a paw-print trail leads out of the puddle. No text appears
anywhere in the image.

The whole scene is drawn programmatically with Pillow primitives:
bold flat shapes, thick outlines, and big readable silhouettes that
survive thumbnail size. The output is deterministic.

## Run

```bash
python3 main.py
```

Writes `/output/entry.png` (1400×1000), falling back to `./entry.png`
if `/output` is not writable. Requires Pillow.
