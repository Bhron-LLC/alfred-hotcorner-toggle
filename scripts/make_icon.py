"""Draws workflow/icon.png: a screen whose top-right corner is "hot".

Run with: python3 scripts/make_icon.py   (needs Pillow)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

S = 1024  # drawn at 2x, saved at 512
OUT = Path(__file__).resolve().parent.parent / "workflow" / "icon.png"


def lerp(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def gradient(size, top_left, bottom_right):
    img = Image.new("RGBA", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = lerp(top_left, bottom_right, (x + y) / (2 * size - 2)) + (255,)
    return img


def mask(size, draw_fn):
    m = Image.new("L", (size, size), 0)
    draw_fn(ImageDraw.Draw(m))
    return m


icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))

# Tile: warm orange-to-rose gradient, inset like macOS icons, soft shadow.
inset, radius = 72, 210
tile = (inset, inset, S - inset, S - inset)
shadow = mask(S, lambda d: d.rounded_rectangle((inset, inset + 18, S - inset, S - inset + 18), radius, fill=110))
icon.paste((0, 0, 0, 255), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
icon.paste(gradient(S, (255, 168, 76), (226, 52, 96)), (0, 0), mask(S, lambda d: d.rounded_rectangle(tile, radius, fill=255)))

layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(layer)
white = (255, 255, 255)

# Screen outline.
sx0, sy0, sx1, sy1 = 180, 380, 720, 820
d.rounded_rectangle((sx0, sy0, sx1, sy1), 64, outline=white + (255,), width=52)

# Notification Center cards sliding in at the top right of the screen.
d.rounded_rectangle((400, 462, 636, 538), 30, fill=white + (255,))
d.rounded_rectangle((400, 560, 636, 636), 30, fill=white + (150,))
d.rounded_rectangle((400, 658, 636, 734), 30, fill=white + (80,))

# The hot corner: a dot on the top-right corner with pulse rings.
cx, cy = sx1 - 6, sy0 + 6
for r, alpha in ((196, 80), (128, 160)):
    d.arc((cx - r, cy - r, cx + r, cy + r), 268, 362, fill=white + (alpha,), width=32)
d.ellipse((cx - 52, cy - 52, cx + 52, cy + 52), fill=white + (255,))
d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(236, 84, 92, 255))

icon.alpha_composite(layer)
icon.resize((512, 512), Image.LANCZOS).save(OUT)
print(f"wrote {OUT}")
