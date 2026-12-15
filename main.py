#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe.

The whole trick is separation of concerns. Everything that must stay
identical across generations -- one original character's face, the
illustration style, and the lighting -- is frozen into a single LOCK
block that is pasted verbatim into every prompt. Everything that may
change lives in clearly marked fill-in slots (scene, action, wardrobe,
framing), so a new picture is made by editing slots only, never by
rewriting the character from memory, which is where likeness drift
usually starts.

The formula also carries its own quality control: a negative prompt
that names the common failure modes, seed/reference guidance that keeps
the generator anchored, and a short checklist a reader can run over any
generated image to catch likeness drift, light mismatch, and palette
creep before accepting it. Three worked scenes show the same character,
Sari, holding her face, style, and light while the world around her
changes completely.

Running this script writes the formula, exactly as composed below, to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``) with a single
trailing newline, and prints it to stdout. Pure standard library.
"""

import os
from pathlib import Path

# --- The frozen identity: face + style + light, never paraphrased. ---
LOCK = (
    'LOCK (verbatim; edit = drift): "Sari, 34, warm-brown '
    "skin, black bob + blunt fringe, straight brows, almond dark "
    "eyes, left-cheek mole, soft jaw; flat gouache, paper grain, ink "
    "contours, teal-mustard-rust palette; golden key from left, "
    'warm highlight, soft shadow, teal shade"'
)

# --- The reusable template: only the bracketed slots ever change. ---
TEMPLATE = "USE: [LOCK] in [SCENE], [ACTION], wearing [WARDROBE], [FRAMING]"

# --- Proof the lock holds: one face, three unrelated scenes. ---
SCENES = (
    "1 [LOCK] dawn market, lifting basket, indigo kebaya, "
    "medium shot.\n"
    "2 [LOCK] rainy tram stop, red umbrella, mustard raincoat, "
    "close-up.\n"
    "3 [LOCK] pottery studio, shaping clay vase, rust apron, 3/4 shot."
)

# --- Guardrails: what to forbid, and how to anchor the generator. ---
GUARDRAILS = (
    "NEGATIVE: different person, face morph, extra fingers, neon, "
    "harsh flash, blue daylight, text, watermark.\n"
    "SEED/REF: fix seed/model/aspect; same front + 3/4 face ref, high "
    "weight; 1 slot change/run; reroll after 2 face fails."
)

# --- The acceptance test: reject the image if any line fails. ---
CHECKLIST = (
    "CHECK (no = reject): face bob/fringe/brows/mole/age same? "
    "gouache grain + ink, teal/mustard/rust only? warm left key, soft "
    "shadow, teal shade? no new hue >10%? hands ok, no text?"
)

FORMULA = "\n".join(
    [
        "ONE FORMULA, SAME FACE: LOCK / SLOT / CHECK",
        LOCK,
        TEMPLATE,
        SCENES,
        GUARDRAILS,
        CHECKLIST,
    ]
)


def main() -> None:
    """Write the formula to $OUTPUT_DIR/entry.txt and print it."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")
    print(FORMULA)


if __name__ == "__main__":
    main()
