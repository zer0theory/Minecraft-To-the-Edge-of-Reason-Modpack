#!/usr/bin/env python3
"""Generate the To the Edge of Reason title-screen resource pack."""

from __future__ import annotations

import math
import random
import shutil
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "overrides" / "resourcepacks"
TMP = ROOT / "tools" / ".resourcepack_build"
ZIP = OUT / "to-the-edge-of-reason-start.zip"

SIZE = 1024
FACES = 6


def lerp(a: int, b: int, t: float) -> int:
    return int(round(a + (b - a) * t))


def blend(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return tuple(lerp(c1[i], c2[i], t) for i in range(3))


def sky_color(t: float) -> tuple[int, int, int]:
    # t = 0 at top, 1 at horizon
    if t < 0.55:
        return blend((8, 10, 32), (40, 28, 74), t / 0.55)
    if t < 0.82:
        return blend((40, 28, 74), (146, 64, 92), (t - 0.55) / 0.27)
    return blend((146, 64, 92), (255, 138, 84), (t - 0.82) / 0.18)


def horizon_height(global_x: float) -> float:
    # Periodic over the full 6-face strip so the panorama tiles line up.
    period = SIZE * FACES
    a = math.sin(2 * math.pi * 3 * global_x / period + 0.4)
    b = math.sin(2 * math.pi * 7 * global_x / period + 1.7)
    c = math.sin(2 * math.pi * 13 * global_x / period + 2.9)
    d = math.sin(2 * math.pi * 29 * global_x / period + 0.9)
    return 715 + 22 * a + 11 * b + 5 * c + 2 * d


def mountain_height(global_x: float, layer: int) -> float:
    period = SIZE * FACES
    if layer == 0:
        base = 690
        a = math.sin(2 * math.pi * 2 * global_x / period + 0.2)
        b = math.sin(2 * math.pi * 5 * global_x / period + 2.1)
        c = math.sin(2 * math.pi * 11 * global_x / period + 1.3)
        return base - 70 * abs(a) - 35 * abs(b) - 14 * abs(c)
    base = 760
    a = math.sin(2 * math.pi * 1 * global_x / period + 2.4)
    b = math.sin(2 * math.pi * 4 * global_x / period + 0.3)
    c = math.sin(2 * math.pi * 9 * global_x / period + 1.9)
    return base - 45 * abs(a) - 22 * abs(b) - 9 * abs(c)


def draw_face(face: int) -> Image.Image:
    img = Image.new("RGB", (SIZE, SIZE), (8, 10, 32))
    px = img.load()
    for y in range(SIZE):
        t = y / (SIZE - 1)
        base = sky_color(t)
        for x in range(SIZE):
            # subtle horizontal banding for a stylised sky
            band = int(3 * math.sin((y + face * 40) * 0.06))
            px[x, y] = tuple(max(0, min(255, base[i] + band)) for i in range(3))

    rng = random.Random(1000 + face)
    draw = ImageDraw.Draw(img, "RGBA")

    # stars in the upper sky
    for _ in range(220):
        x = rng.randrange(SIZE)
        y = rng.randrange(0, int(SIZE * 0.55))
        r = rng.choice([1, 1, 1, 2])
        alpha = rng.randrange(90, 230)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=(235, 245, 255, alpha))

    # a few larger glints
    for _ in range(10):
        x = rng.randrange(SIZE)
        y = rng.randrange(0, int(SIZE * 0.40))
        draw.line((x - 4, y, x + 4, y), fill=(255, 255, 255, 150), width=1)
        draw.line((x, y - 4, x, y + 4), fill=(255, 255, 255, 150), width=1)

    # sun / moon disc near the horizon on one face
    if face in (1, 4):
        cx = 512 + (face - 2) * 120
        cy = 600
        for radius, alpha in ((96, 30), (72, 45), (50, 70), (32, 150)):
            draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
                         fill=(255, 220, 160, alpha))
        draw.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), fill=(255, 244, 214, 255))

    # far mountains, blocky silhouette
    pts = []
    for x in range(0, SIZE + 8, 8):
        gx = face * SIZE + x
        pts.append((x, mountain_height(gx, 0)))
    pts += [(SIZE, SIZE), (0, SIZE)]
    draw.polygon(pts, fill=(22, 20, 44, 255))

    # near mountains
    pts = []
    for x in range(0, SIZE + 8, 8):
        gx = face * SIZE + x
        pts.append((x, mountain_height(gx, 1)))
    pts += [(SIZE, SIZE), (0, SIZE)]
    draw.polygon(pts, fill=(12, 14, 30, 255))

    # glowing world-border horizon
    line_y = int(horizon_height(face * SIZE + SIZE / 2))
    glow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for offset, alpha, width in ((0, 255, 3), (4, 120, 7), (10, 60, 14), (20, 24, 26)):
        gd.line((0, line_y + offset, SIZE, line_y + offset),
                fill=(90, 235, 255, alpha), width=width)
    glow = glow.filter(ImageFilter.GaussianBlur(3))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    draw = ImageDraw.Draw(img, "RGBA")

    # floating blocks near the horizon
    for _ in range(14):
        x = rng.randrange(-20, SIZE + 20)
        y = rng.randrange(560, 780)
        s = rng.randrange(8, 26)
        shade = rng.randrange(40, 100)
        draw.rectangle((x, y, x + s, y + s), fill=(shade, shade + 8, shade + 24, 255))
        draw.rectangle((x, y, x + s, y + 3), fill=(shade + 45, shade + 50, shade + 70, 255))

    # foreground ground with a subtle grid of blocks
    for y in range(int(mountain_height(face * SIZE + SIZE / 2, 1)), SIZE, 26):
        for x in range(-13, SIZE + 13, 26):
            jog = (y // 26) % 2 * 13
            shade = 10 + ((x + y) // 26) % 4 * 3
            draw.rectangle((x + jog, y, x + jog + 25, y + 25),
                           fill=(shade, shade + 3, shade + 10, 255))

    return img


def make_logo() -> Image.Image:
    width, height = 1024, 256
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))

    main_text = "EDGE OF REASON"
    small_text = "To the"
    font_path = "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"

    # Main title: large, placed HIGH in the PNG so "Java Edition" (drawn by MC below
    # the logo) does not cover the lettering. Keep generous top/bottom padding.
    main_size = 126
    main_font = ImageFont.truetype(font_path, main_size)
    box = ImageDraw.Draw(img).textbbox((0, 0), main_text, font=main_font)
    tw, th = box[2] - box[0], box[3] - box[1]
    max_w = width - 120
    if tw > max_w:
        main_size = max(72, int(main_size * (max_w / tw)))
        main_font = ImageFont.truetype(font_path, main_size)
        box = ImageDraw.Draw(img).textbbox((0, 0), main_text, font=main_font)
        tw, th = box[2] - box[0], box[3] - box[1]
    main_x = (width - tw) // 2 - box[0]
    # Anchor main text in upper-middle, leaving clear space at bottom for "Java Edition".
    main_y = 88 - box[1]

    # "To the" is smaller and slightly askew, overlapping the top-left of the main title.
    small_size = max(48, int(main_size * 0.36))
    small_font = ImageFont.truetype(font_path, small_size)
    sbox = ImageDraw.Draw(img).textbbox((0, 0), small_text, font=small_font)
    sw, sh = sbox[2] - sbox[0], sbox[3] - sbox[1]
    small_x = main_x + 26
    small_y = 18 - sbox[1]

    def render_text_block(text: str, font: ImageFont.FreeTypeFont, x: int, y: int, rotate: float = 0.0) -> Image.Image:
        layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        for blur, alpha, _offset in ((18, 110, 0), (10, 150, 0), (4, 200, 0)):
            glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            gd = ImageDraw.Draw(glow)
            gd.text((x, y), text, font=font, fill=(80, 230, 255, alpha),
                    stroke_width=2, stroke_fill=(80, 230, 255, alpha))
            glow = glow.filter(ImageFilter.GaussianBlur(blur))
            layer = Image.alpha_composite(layer, glow)

        mask = Image.new("L", (width, height), 0)
        md = ImageDraw.Draw(mask)
        md.text((x, y), text, font=font, fill=255)
        grad = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gp = grad.load()
        for yy in range(height):
            t = yy / max(1, height - 1)
            col = blend((255, 228, 150), (90, 235, 255), t)
            for xx in range(width):
                gp[xx, yy] = (*col, 255)
        face = Image.composite(grad, Image.new("RGBA", (width, height), (0, 0, 0, 0)), mask)
        layer = Image.alpha_composite(layer, face)

        outline = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        od = ImageDraw.Draw(outline)
        od.text((x, y), text, font=font, fill=(0, 0, 0, 0),
                stroke_width=3, stroke_fill=(12, 14, 30, 220))
        layer = Image.alpha_composite(layer, outline)

        if rotate:
            # Rotate around the text block's center so placement stays predictable.
            bbox = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textbbox((x, y), text, font=font)
            cx = (bbox[0] + bbox[2]) / 2
            cy = (bbox[1] + bbox[3]) / 2
            layer = layer.rotate(rotate, resample=Image.BICUBIC, expand=False, center=(cx, cy))
        return layer

    # Draw main first, then smaller "To the" on top so it stays visible.
    main_layer = render_text_block(main_text, main_font, main_x, main_y, rotate=0)
    small_layer = render_text_block(small_text, small_font, small_x, small_y, rotate=12)
    img = Image.alpha_composite(img, main_layer)
    img = Image.alpha_composite(img, small_layer)

    return img


def main() -> None:
    if TMP.exists():
        shutil.rmtree(TMP)
    assets = TMP / "assets" / "minecraft"
    (assets / "textures" / "gui" / "title" / "background").mkdir(parents=True)
    (assets / "texts").mkdir(parents=True)

    for face in range(FACES):
        draw_face(face).save(
            assets / "textures" / "gui" / "title" / "background" / ("panorama_%d.png" % face),
            optimize=True,
        )

    make_logo().save(assets / "textures" / "gui" / "title" / "minecraft.png", optimize=True)

    splashes = [
        "Now with 100% more border!",
        "Mind the edge!",
        "The world has an edge. Go find it.",
        "Water wheels to airships!",
        "Automate everything. Then automate the automation.",
        "Certus quartz is not a snack.",
        "Have you tried turning the border off and on again?",
        "To the Edge of Reason, and beyond!",
        "Bring a bed. Trust us.",
        "Also try Create!",
    ]
    (assets / "texts" / "splashes.txt").write_text("\n".join(splashes) + "\n", encoding="utf-8")

    mcmeta = (
        "{\n"
        '  "pack": {\n'
        '    "pack_format": 34,\n'
        '    "description": "To the Edge of Reason start screen"\n'
        "  }\n"
        "}\n"
    )
    (TMP / "pack.mcmeta").write_text(mcmeta, encoding="utf-8")

    OUT.mkdir(parents=True, exist_ok=True)
    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        zf.write(TMP / "pack.mcmeta", "pack.mcmeta")
        for path in sorted(TMP.rglob("*")):
            if path.is_file() and path.name != "pack.mcmeta":
                zf.write(path, path.relative_to(TMP).as_posix())

    print("wrote", ZIP, ZIP.stat().st_size, "bytes")
    print("panorama tiles:", FACES)


if __name__ == "__main__":
    main()
