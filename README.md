# One Formula, Same Face

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg?utm_source=github&utm_medium=readme)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Buruhcrypto777/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg?utm_source=github&utm_medium=readme)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Buruhcrypto777/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg?utm_source=github&utm_medium=readme)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A reusable AI image recipe that keeps one character recognisable across
every generation. The idea is simple: freeze the face, the illustration
style, and the light into a single LOCK block that is pasted verbatim
into every prompt, and let only clearly marked slots — scene, action,
wardrobe, framing — change from picture to picture. Rewriting a
character from memory each time is where likeness drift creeps in; this
formula removes that step entirely.

The entry demonstrates the lock with an original character, Sari, placed
in three unrelated scenes (a dawn market, a rainy tram stop, a pottery
studio) while her face, the flat-gouache style, and the golden
side-light stay fixed. It also includes a negative prompt naming the
usual failure modes, seed and reference-image guidance for anchoring the
generator, and a short checklist for rejecting images with likeness
drift, light mismatch, or palette creep.

## Run

```sh
python3 main.py
```

This writes the formula to `$OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it. Pure Python standard library, no
dependencies.

More bounties like this one: https://make.fun/r/1dmvtzwc
