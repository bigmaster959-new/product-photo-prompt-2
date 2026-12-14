#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt. Swap one or two words per slot for a new product.
"""

from pathlib import Path

ENTRY = """FORMULA: [PRODUCT] centered on [BACKGROUND], [ANGLE], [LENS], [LIGHTING], [STYLE]; sharp focus, true color, soft shadow, no text, no watermark, no hands, no extra props.
PRODUCT: exact item + material + color, label facing camera
BACKGROUND: surface + backdrop color
ANGLE: front eye-level / 45-degree / top-down flat lay
LENS: 85mm f/8 close-up / 50mm f/5.6
LIGHTING: soft window light from left / studio softbox, no harsh glare
STYLE: clean e-commerce / minimal lifestyle
EXAMPLE: matte black wireless earbuds case, lid closed, centered on light gray stone with gray backdrop, 45-degree view, 85mm f/8 close-up, soft window light from left, clean e-commerce style; sharp focus, true color, soft shadow, no text, no watermark, no hands, no extra props."""

SLOTS = ["PRODUCT", "BACKGROUND", "ANGLE", "LENS", "LIGHTING", "STYLE"]


def validate(text: str) -> tuple[int, int]:
    chars = len(text)
    words = len(text.split())
    assert 1 <= chars <= 780, f"chars out of range: {chars}"
    assert words < 120, f"too many words: {words}"
    for slot in SLOTS:
        assert f"[{slot}]" in text, f"missing slot {slot}"
        assert f"{slot}:" in text, f"missing slot guide {slot}"
    assert "EXAMPLE:" in text, "missing filled example"
    for negative in ("no text", "no watermark", "no hands", "no extra props"):
        assert text.count(negative) >= 2, f"negative not locked: {negative}"
    example = text.split("EXAMPLE:", 1)[1]
    for token in ("85mm", "45-degree", "soft window light", "backdrop"):
        assert token in example, f"example missing decision: {token}"
    text.encode("utf-8")
    return chars, words


def main() -> None:
    chars, words = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    assert back == ENTRY, "read-back mismatch"
    validate(back)
    print(f"wrote {out}: {chars} chars, {words} words")


if __name__ == "__main__":
    main()
