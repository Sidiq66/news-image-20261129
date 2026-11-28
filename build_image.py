#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Five verified stories (see NEWS_BRIEF_29NOV.md): Spain votes, Afghan school
blast, Taiwan votes, LA quake, Davis Cup final. Flat vector-style drawing
with PIL + DejaVu only — no photographs, no downloaded assets, no network.
Run: python3 build_image.py  -> writes entry.png beside this file.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
NAVY = (27, 42, 74)
CREAM = (247, 242, 231)
RED = (178, 34, 34)
GOLD = (212, 160, 40)
INK = (30, 30, 30)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
SKY = (174, 205, 225)
GREEN = (46, 125, 60)

FONT_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def ballot_box(draw, x, y, s):
    """A ballot box with a Spanish red/yellow stripe and a ballot slip."""
    # box body: red with a yellow band
    draw.rectangle([x, y + int(0.35 * s), x + s, y + s], fill=RED, outline=NAVY, width=3)
    draw.rectangle([x, y + int(0.55 * s), x + s, y + int(0.75 * s)], fill=GOLD)
    # slot + ballot slip sticking out
    draw.rectangle([x + int(0.3 * s), y + int(0.28 * s), x + int(0.7 * s), y + int(0.36 * s)], fill=NAVY)
    draw.polygon(
        [(x + int(0.35 * s), y + int(0.30 * s)), (x + int(0.65 * s), y + int(0.30 * s)),
         (x + int(0.60 * s), y - int(0.05 * s)), (x + int(0.40 * s), y - int(0.05 * s))],
        fill=WHITE, outline=NAVY)
    # check mark on the slip
    draw.line([(x + int(0.44 * s), y), (x + int(0.50 * s), y + int(0.08 * s)),
               (x + int(0.62 * s), y - int(0.10 * s))], fill=GREEN, width=5)


def school_scene(draw, x, y, s):
    """Mountains behind a small schoolhouse."""
    draw.polygon([(x, y + s), (x + int(0.35 * s), y + int(0.25 * s)),
                  (x + int(0.7 * s), y + s)], fill=(120, 130, 140))
    draw.polygon([(x + int(0.45 * s), y + s), (x + int(0.8 * s), y + int(0.35 * s)),
                  (x + s, y + s)], fill=(90, 100, 112))
    # schoolhouse
    bx, by, bw, bh = x + int(0.18 * s), y + int(0.55 * s), int(0.64 * s), int(0.45 * s)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(196, 164, 120), outline=NAVY, width=3)
    draw.polygon([(bx - 8, by), (bx + bw // 2, by - int(0.22 * s)),
                  (bx + bw + 8, by)], fill=RED)
    draw.rectangle([bx + bw // 2 - 12, by + bh - 34, bx + bw // 2 + 12, by + bh],
                   fill=NAVY)
    for wx in (bx + 12, bx + bw - 30):
        draw.rectangle([wx, by + 12, wx + 18, by + 30], fill=SKY, outline=NAVY, width=2)


def taiwan_scene(draw, x, y, s):
    """Skyline with a small ballot box and a sun."""
    draw.ellipse([x + int(0.68 * s), y + int(0.05 * s), x + int(0.95 * s), y + int(0.32 * s)],
                 fill=GOLD)
    heights = [0.55, 0.75, 0.45, 0.85, 0.6]
    bw = s // 5
    for i, h in enumerate(heights):
        bx = x + i * bw
        draw.rectangle([bx + 4, y + s - int(h * s), bx + bw - 4, y + s],
                       fill=NAVY if i % 2 else (70, 90, 120))
        for wy in range(y + s - int(h * s) + 10, y + s - 8, 18):
            draw.rectangle([bx + 10, wy, bx + 18, wy + 8], fill=GOLD)
    # small ballot box in front
    ballot_box(draw, x + int(0.30 * s), y + int(0.72 * s), int(0.26 * s))


def quake_scene(draw, x, y, s):
    """Cracked ground, tilted buildings, seismograph zigzag."""
    gy = y + int(0.62 * s)
    draw.rectangle([x, y + int(0.62 * s), x + s, y + s], fill=(150, 120, 90))
    # two buildings leaning apart
    draw.polygon([(x + int(0.08 * s), gy), (x + int(0.10 * s), y + int(0.15 * s)),
                  (x + int(0.38 * s), y + int(0.22 * s)), (x + int(0.36 * s), gy)],
                 fill=(90, 100, 112))
    draw.polygon([(x + int(0.58 * s), gy), (x + int(0.62 * s), y + int(0.28 * s)),
                  (x + int(0.92 * s), y + int(0.18 * s)), (x + int(0.90 * s), gy)],
                 fill=(70, 80, 95))
    # zigzag crack down the middle
    pts = [(x + int(0.48 * s), y + int(0.10 * s)), (x + int(0.52 * s), y + int(0.30 * s)),
           (x + int(0.46 * s), y + int(0.50 * s)), (x + int(0.54 * s), gy),
           (x + int(0.48 * s), y + int(0.80 * s)), (x + int(0.52 * s), y + s)]
    draw.line(pts, fill=NAVY, width=5, joint="curve")
    # seismograph line across the sky
    draw.line([(x + 6, y + int(0.12 * s)), (x + int(0.3 * s), y + int(0.12 * s)),
               (x + int(0.38 * s), y + int(0.02 * s)), (x + int(0.44 * s), y + int(0.22 * s)),
               (x + int(0.52 * s), y + int(0.06 * s)), (x + int(0.62 * s), y + int(0.12 * s)),
               (x + s - 6, y + int(0.12 * s))], fill=RED, width=4, joint="curve")


def tennis_scene(draw, x, y, s):
    """A tennis ball with a racket behind it."""
    # racket: oval head + handle
    draw.ellipse([x + int(0.08 * s), y + int(0.05 * s), x + int(0.55 * s), y + int(0.62 * s)],
                 outline=NAVY, width=6)
    draw.line([(x + int(0.55 * s), y + int(0.40 * s)), (x + int(0.30 * s), y + int(0.60 * s)),
               (x + int(0.62 * s), y + int(0.62 * s)), (x + int(0.88 * s), y + int(0.98 * s))],
              fill=NAVY, width=4)
    for t in range(3):
        yy = y + int((0.18 + 0.12 * t) * s)
        draw.line([(x + int(0.12 * s), yy), (x + int(0.50 * s), yy)], fill=GREY, width=2)
    # ball
    cx, cy, r = x + int(0.68 * s), y + int(0.68 * s), int(0.28 * s)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(196, 220, 60), outline=NAVY, width=3)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340, fill=WHITE, width=5)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=20, end=160, fill=WHITE, width=5)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, 1010, 1010], outline=NAVY, width=3)

    # --- masthead ---
    d.rectangle([28, 28, 996, 112], fill=NAVY)
    d.text((512, 70), "THE WORLD IN ONE DAY", font=font(FONT_SERIF_B, 44),
           fill=CREAM, anchor="mm")
    d.text((512, 152), "SUNDAY, 29 NOVEMBER 2026", font=font(FONT_SERIF_B, 42),
           fill=NAVY, anchor="mm")
    d.line([(28, 182), (996, 182)], fill=NAVY, width=3)
    d.line([(28, 188), (996, 188)], fill=NAVY, width=1)

    # --- lead story: Spain votes ---
    d.rectangle([28, 202, 996, 496], fill=WHITE, outline=NAVY, width=2)
    ballot_box(d, 62, 268, 190)
    d.text((400, 226), "EUROPE  ·  ELECTION", font=font(FONT_SANS_B, 24), fill=RED)
    d.text((400, 262), "SPAIN VOTES", font=font(FONT_SANS_B, 64), fill=NAVY)
    d.text((400, 336), "Snap election: 38.7m decide",
           font=font(FONT_SANS_B, 30), fill=INK)
    cap = wrap(d, "Polls open 9am-8pm. The centre-right PP leads; far-right Vox could "
                  "enter government for the first time since Franco.",
               font(FONT_SANS, 25), 570)
    text_block(d, 400, 384, cap, font(FONT_SANS, 25), INK, 32)

    # --- four panels, 2 x 2 ---
    panels = [
        ("ASIA  ·  TRAGEDY", "BLAST AT AFGHAN SCHOOL",
         "10 killed, 110 hurt in the Kunar school blast.",
         school_scene, (28, 512, 476, 224)),
        ("ASIA  ·  ELECTION", "TAIWAN VOTES",
         "Opposition holds Taipei and New Taipei in local elections.",
         taiwan_scene, (520, 512, 476, 224)),
        ("AMERICAS  ·  DISASTER", "QUAKE SHAKES LA",
         "5.0 off Manhattan Beach; felt across LA, no major damage.",
         quake_scene, (28, 748, 476, 224)),
        ("SPORT  ·  TENNIS", "ALCARAZ TO THE FINAL",
         "Davis Cup: Spain beat Britain 2-0 to reach the final.",
         tennis_scene, (520, 748, 476, 224)),
    ]
    for kicker, head, cap_text, scene, (px, py, pw, ph) in panels:
        d.rectangle([px, py, px + pw, py + ph], fill=WHITE, outline=NAVY, width=2)
        scene(d, px + 18, py + 46, 150)
        tx = px + 186
        d.text((tx, py + 16), kicker, font=font(FONT_SANS_B, 19), fill=RED)
        head_lines = wrap(d, head, font(FONT_SANS_B, 30), pw - 204)
        y = text_block(d, tx, py + 44, head_lines, font(FONT_SANS_B, 30), NAVY, 34)
        cap_lines = wrap(d, cap_text, font(FONT_SANS, 21), pw - 204)
        text_block(d, tx, y + 8, cap_lines, font(FONT_SANS, 21), INK, 26)

    # --- footer ---
    d.text((512, 990), "Five stories from around the world  ·  AP, AFP, Reuters, Al Jazeera, USGS, The Hindu",
           font=font(FONT_SANS, 15), fill=GREY, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
