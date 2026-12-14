# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/bigmaster959-new/product-photo-prompt-2/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/bigmaster959-new/product-photo-prompt-2/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in prompt formula for product photos. Six slots lock every
photography decision — PRODUCT, BACKGROUND, ANGLE, LENS, LIGHTING, STYLE —
plus fixed negatives (no text, no watermark, no hands, no extra props).
For a new product, swap one or two words per slot and paste the filled line
straight into an image tool. A concrete filled example (wireless earbuds
case) is included so sellers can copy the pattern immediately.

## Entry text

```text
FORMULA: [PRODUCT] centered on [BACKGROUND], [ANGLE], [LENS], [LIGHTING], [STYLE]; sharp focus, true color, soft shadow, no text, no watermark, no hands, no extra props.
PRODUCT: exact item + material + color, label facing camera
BACKGROUND: surface + backdrop color
ANGLE: front eye-level / 45-degree / top-down flat lay
LENS: 85mm f/8 close-up / 50mm f/5.6
LIGHTING: soft window light from left / studio softbox, no harsh glare
STYLE: clean e-commerce / minimal lifestyle
EXAMPLE: matte black wireless earbuds case, lid closed, centered on light gray stone with gray backdrop, 45-degree view, 85mm f/8 close-up, soft window light from left, clean e-commerce style; sharp focus, true color, soft shadow, no text, no watermark, no hands, no extra props.
```

753 characters, 117 words (limits: 780 characters, under 120 words).

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt`, validates length, word count,
all six slots, locked negatives, and the filled example, then reads the file
back and prints the character and word counts.

## License

MIT — see [LICENSE](LICENSE).
