"""Draw the Wisp Open golf card for silver-wren-74 (1024x1024).

Round played locally with the official Wisp Open kit (try.py, 40 random
inputs per hole): hole 1 sum = 148 bytes, hole 2 fizz = 362 bytes,
hole 3 letters = 291 bytes. Total 801 bytes, 3 holes solved.
Bytes are strokes: fewer is better.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
GREEN = (16, 52, 36)
GREEN2 = (22, 72, 48)
CREAM = (250, 244, 224)
INK = (24, 38, 30)
PURPLE = (91, 43, 255)
GOLD = (232, 178, 58)
MUTED = (96, 110, 98)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(d, cx, y, text, f, fill, spacing=0):
    if spacing:
        widths = [d.textlength(ch, font=f) for ch in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = cx - total / 2
        for ch, w in zip(text, widths):
            d.text((x, y), ch, font=f, fill=fill)
            x += w + spacing
        return
    w = d.textlength(text, font=f)
    d.text((cx - w / 2, y), text, font=f, fill=fill)


img = Image.new("RGB", (W, H), GREEN)
d = ImageDraw.Draw(img)

# fairway mowing stripes
for i in range(8):
    if i % 2 == 0:
        d.rectangle([i * 128, 0, (i + 1) * 128, H], fill=GREEN2)

# cream scorecard
d.rounded_rectangle([56, 48, 968, 976], radius=36, fill=CREAM)
d.rounded_rectangle([56, 48, 968, 976], radius=36, outline=GOLD, width=4)
d.rounded_rectangle([76, 68, 948, 956], radius=28, outline=(205, 190, 150), width=2)

# header
centered(d, 512, 104, "THE WISP OPEN", font(SANS, 34), PURPLE, spacing=10)
centered(d, 512, 148, "Golf Card", font(SERIF, 96), INK)
centered(d, 512, 262, "golfer", font(SANS_R, 28), MUTED, spacing=6)
centered(d, 512, 296, "silver-wren-74", font(SANS, 58), INK)

# divider with flag and a little wisp watching the round
d.line([150, 400, 442, 400], fill=GOLD, width=3)
d.line([582, 400, 874, 400], fill=GOLD, width=3)
d.line([512, 368, 512, 428], fill=INK, width=5)
d.polygon([(512, 368), (564, 381), (512, 396)], fill=PURPLE)
d.ellipse([490, 422, 534, 438], fill=INK)
# wisp: purple ghost with a wavy hem, top-right of the card
wx, wy = 852, 118
d.pieslice([wx - 34, wy - 34, wx + 34, wy + 34], 180, 360, fill=PURPLE)
d.rectangle([wx - 34, wy, wx + 34, wy + 40], fill=PURPLE)
for i in range(4):
    d.polygon([(wx - 34 + i * 17, wy + 40), (wx - 17 + i * 17, wy + 40),
               (wx - 25 + i * 17, wy + 58)], fill=PURPLE)
d.ellipse([wx - 18, wy - 6, wx - 6, wy + 10], fill=CREAM)
d.ellipse([wx + 6, wy - 6, wx + 18, wy + 10], fill=CREAM)
# dotted ball trail curving toward the flag
for t in range(9):
    bx = 150 + t * 38
    by = 428 - int(46 * (1 - (t / 8 - 0.5) ** 2 * 4) * 0.6) - t * 2
    r = 4 + t // 3
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=(190, 170, 120))

HOLES = [
    ("1", "sum", "Add what you can", "148"),
    ("2", "fizz", "Fizz by the rules", "362"),
    ("3", "letters", "Letter count", "291"),
]
y = 452
for num, name, sub, byt in HOLES:
    d.ellipse([128, y, 208, y + 80], fill=GREEN)
    centered(d, 168, y + 14, num, font(SANS, 48), CREAM)
    d.text((240, y + 2), name, font=font(SERIF, 52), fill=INK)
    d.text((242, y + 62), sub, font=font(SANS_R, 27), fill=MUTED)
    bw = d.textlength(byt, font=font(SANS, 72))
    d.text((820 - bw, y - 2), byt, font=font(SANS, 72), fill=PURPLE)
    d.text((832, y + 34), "bytes", font=font(SANS_R, 28), fill=MUTED)
    y += 118
    if num != "3":
        d.line([128, y - 18, 896, y - 18], fill=(222, 210, 180), width=2)

# total band
d.rounded_rectangle([128, 800, 896, 896], radius=24, fill=PURPLE)
d.text((160, 828), "TOTAL", font=font(SANS, 38), fill=CREAM)
centered(d, 500, 814, "801 bytes", font(SANS, 62), (255, 255, 255))
d.text((700, 820), "3 holes", font=font(SANS, 32), fill=(255, 255, 255))
d.text((700, 856), "solved", font=font(SANS_R, 28), fill=(220, 210, 255))
centered(d, 512, 916, "bytes are strokes — fewer is better",
         font(SANS_R, 27), MUTED)

img.save("entry.png")
print("entry.png written")
