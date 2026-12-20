#!/usr/bin/env python3
"""Convert a photograph into plain-text ASCII art.

Example:
    python generate.py assets/me.jpg
    python generate.py assets/me.jpg --width 140 --output assets/portrait.txt
    python generate.py assets/me.jpg --crop 0.15 0.05 0.85 0.90

Crop coordinates are normalized fractions: left, top, right, bottom.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from PIL import Image, ImageEnhance, ImageOps

# Ordered from least ink to most ink. On a dark background, bright parts
# of the photograph become denser characters and dark parts become spaces.
CHAR_RAMP = " .:-=+*#%@"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a photograph into a text-based ASCII portrait."
    )
    parser.add_argument("image", type=Path, help="Input photograph")
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("assets/portrait.txt"),
        help="Output text file (default: assets/portrait.txt)",
    )
    parser.add_argument(
        "-w", "--width",
        type=int,
        default=120,
        help="Output width in characters (default: 120)",
    )
    parser.add_argument(
        "--contrast",
        type=float,
        default=1.15,
        help="Contrast multiplier; 1.0 leaves contrast unchanged (default: 1.15)",
    )
    parser.add_argument(
        "--brightness",
        type=float,
        default=1.0,
        help="Brightness multiplier; 1.0 leaves brightness unchanged (default: 1.0)",
    )
    parser.add_argument(
        "--crop",
        nargs=4,
        type=float,
        metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"),
        help=(
            "Optional crop rectangle as fractions from 0 to 1. "
            "Example: --crop 0.15 0.05 0.85 0.90"
        ),
    )
    parser.add_argument(
        "--char-aspect",
        type=float,
        default=0.50,
        help="Character-cell height correction (default: 0.50)",
    )
    parser.add_argument(
        "--invert",
        action="store_true",
        help="Invert the brightness mapping if the portrait looks like a negative",
    )
    return parser.parse_args()


def apply_normalized_crop(image: Image.Image, crop: list[float] | None) -> Image.Image:
    if crop is None:
        return image

    left, top, right, bottom = crop
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError(
            "Crop values must satisfy 0 <= left < right <= 1 "
            "and 0 <= top < bottom <= 1."
        )

    image_width, image_height = image.size
    box = (
        round(left * image_width),
        round(top * image_height),
        round(right * image_width),
        round(bottom * image_height),
    )
    return image.crop(box)


def convert_to_ascii(
    image_path: Path,
    output_path: Path,
    width: int = 120,
    contrast: float = 1.15,
    brightness: float = 1.0,
    crop: list[float] | None = None,
    char_aspect: float = 0.50,
    invert: bool = False,
) -> tuple[int, int]:
    if width < 20:
        raise ValueError("Width must be at least 20 characters.")
    if contrast <= 0 or brightness <= 0 or char_aspect <= 0:
        raise ValueError("Contrast, brightness and char-aspect must be positive.")

    with Image.open(image_path) as source:
        # Respect phone-camera orientation stored in EXIF metadata.
        image = ImageOps.exif_transpose(source).convert("L")

    image = apply_normalized_crop(image, crop)

    # Gently stretch tonal range, then make small user-adjustable corrections.
    image = ImageOps.autocontrast(image, cutoff=0.5)
    image = ImageEnhance.Contrast(image).enhance(contrast)
    image = ImageEnhance.Brightness(image).enhance(brightness)

    # Terminal characters are taller than they are wide, so use fewer rows
    # than pixels would suggest to keep the portrait's proportions natural.
    height = max(1, round(width * image.height / image.width * char_aspect))
    image = image.resize((width, height), Image.Resampling.LANCZOS)

    pixels = list(image.getdata())
    max_index = len(CHAR_RAMP) - 1
    lines: list[str] = []

    for row_start in range(0, len(pixels), width):
        row = pixels[row_start : row_start + width]
        characters = []
        for pixel in row:
            index = round(pixel * max_index / 255)
            if invert:
                index = max_index - index
            characters.append(CHAR_RAMP[index])
        lines.append("".join(characters))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return width, height


def main() -> int:
    args = parse_args()

    try:
        width, height = convert_to_ascii(
            image_path=args.image,
            output_path=args.output,
            width=args.width,
            contrast=args.contrast,
            brightness=args.brightness,
            crop=args.crop,
            char_aspect=args.char_aspect,
            invert=args.invert,
        )
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"ASCII portrait saved to: {args.output}")
    print(f"Output dimensions: {width} columns × {height} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
