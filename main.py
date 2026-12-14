"""A reusable product-photo prompt formula plus one filled example.

Design notes, slot by slot, so a seller only ever swaps the brackets:
- PRODUCT carries material, colour and the one detail that sells it.
- SURFACE + BACKGROUND separate the table from the seamless backdrop.
- LIGHTING names direction and softness, not just "good light".
- ANGLE and LENS are photographic decisions, locked with defaults.
- STYLE plus the negative list stop hands, props and fake logos.
- Framing (square, 80% of frame) matches marketplace thumbnails.
The example resolves every slot for one small, shootable product.
"""

import os
from pathlib import Path

FORMULA = (
    "Formula: Studio photo of [PRODUCT: material, color, key detail], centered on "
    "[SURFACE], seamless [BACKGROUND] backdrop, [LIGHTING: large softbox upper-left, "
    "gentle rim light], [ANGLE: 45-degree three-quarter], [LENS: 85mm, f/8], "
    "[STYLE: clean premium e-commerce], crisp detail, true colors, soft shadow, "
    "no hands, props, clutter, watermark, distorted logo; square crop, product fills 80% of frame."
)

EXAMPLE = (
    "Example: Studio photo of a matte sage ceramic mug, speckled glaze, centered on "
    "pale oak, seamless warm-white backdrop, large softbox upper-left, gentle rim "
    "light, 45-degree three-quarter, 85mm, f/8, clean premium e-commerce, crisp glaze "
    "detail, true colors, soft shadow, no hands, props, clutter, watermark; square "
    "crop, mug fills 80% of frame."
)

MAX_CHARS = 780
MAX_WORDS = 120  # the brief says "under 120 words", so stay below it


def build_entry() -> str:
    return FORMULA + "\n" + EXAMPLE


def check(text: str) -> None:
    words = len(text.split())
    assert len(text) <= MAX_CHARS, f"{len(text)} chars over {MAX_CHARS}"
    assert words < MAX_WORDS, f"{words} words, must be under {MAX_WORDS}"
    for slot in ("[PRODUCT", "[SURFACE]", "[BACKGROUND]", "[LIGHTING", "[ANGLE", "[LENS", "[STYLE"):
        assert slot in FORMULA, f"missing slot {slot}"


def main() -> None:
    text = build_entry()
    check(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
