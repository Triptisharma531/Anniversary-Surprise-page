"""Generate a 1080x1920 (WhatsApp Status size) anniversary poster.

Usage:
    pip install pillow
    python poster_generator.py

Put your own photos in the images/ folder (or change PHOTO_1 / PHOTO_2 below).
The repository ships with dummy placeholder photos (images/photo1.png, photo2.png).
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
PHOTO_1 = "images/photo1.png"
PHOTO_2 = "images/photo2.png"
OUTPUT = "anniversary_poster.png"
SIGNATURE = "With love, Tripti Sharma"

GOLD, INK = (240, 201, 120), (255, 244, 234)

SERIF_BOLD = ["DejaVuSerif-Bold.ttf", "Georgia Bold.ttf", "georgiab.ttf", "Times New Roman Bold.ttf"]
SERIF_ITALIC = ["DejaVuSerif-Italic.ttf", "Georgia Italic.ttf", "georgiai.ttf", "Times New Roman Italic.ttf"]


def load_font(candidates, size):
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def background():
    img = Image.new("RGB", (W, H))
    px = img.load()
    c1, c2 = (78, 16, 42), (26, 5, 15)
    for y in range(H):
        for x in range(W):
            d = min(math.hypot((x - W / 2) / W, (y - H * 0.35) / H) / 0.8, 1)
            px[x, y] = tuple(int(c1[i] * (1 - d) + c2[i] * d) for i in range(3))
    img = img.convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    random.seed(4)
    heart_font = load_font(["DejaVuSans.ttf"], 40)
    for _ in range(30):
        f = load_font(["DejaVuSans.ttf"], random.randint(24, 58))
        od.text((random.randint(0, W - 60), random.randint(0, H - 60)), "♥", font=f,
                fill=(247, 182, 194, random.randint(28, 65)))
    return Image.alpha_composite(img, overlay), heart_font


def polaroid(path, width, angle):
    im = Image.open(path).convert("RGB")
    height = int(width * 1.28)
    target = width / height
    if im.width / im.height > target:
        nw = int(im.height * target)
        x = (im.width - nw) // 2
        im = im.crop((x, 0, x + nw, im.height))
    else:
        nh = int(im.width / target)
        y = int((im.height - nh) * 0.25)
        im = im.crop((0, y, im.width, y + nh))
    im = im.resize((width, height))
    pad = 16
    card = Image.new("RGBA", (width + 2 * pad, height + pad + 70), (255, 248, 239, 255))
    card.paste(im, (pad, pad))
    shadow = Image.new("RGBA", (card.width + 120, card.height + 120), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 170), (60, 70, 60 + card.width, 70 + card.height))
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    shadow.alpha_composite(card, (60, 60))
    return shadow.rotate(angle, expand=True, resample=Image.BICUBIC)


def main():
    bg, heart_font = background()
    d = ImageDraw.Draw(bg)

    def center(text, y, font, fill):
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)

    big = load_font(SERIF_BOLD, 104)
    center("Happy", 150, big, GOLD)
    center("Anniversary", 270, big, GOLD)
    center("Di & Jiju", 420, load_font(SERIF_ITALIC, 72), INK)
    d.line((430, 535, 650, 535), fill=GOLD, width=3)
    d.text((W / 2 - 22, 515), "♥", font=heart_font, fill=GOLD)

    a = polaroid(PHOTO_1, 440, 4)
    b = polaroid(PHOTO_2, 440, -4)
    bg.alpha_composite(a, (W // 2 - a.width + 90, 580))
    bg.alpha_composite(b, (W // 2 - 90, 630))
    d = ImageDraw.Draw(bg)

    small = load_font(SERIF_ITALIC, 44)
    lines = ["May your life always be filled", "with love, laughter and happiness.",
             "Wishing you a lifetime of togetherness."]
    for i, line in enumerate(lines):
        center(line, 1490 + i * 68, small, INK)
    d.line((470, 1740, 610, 1740), fill=GOLD, width=2)
    center(SIGNATURE, 1770, load_font(SERIF_ITALIC, 56), GOLD)

    bg.convert("RGB").save(OUTPUT)
    print("Saved", OUTPUT)


if __name__ == "__main__":
    main()
