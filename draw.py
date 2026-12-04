#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Front-page layout: masthead with the date, one big lead panel
(Gonzalez returns to Venezuela), then eight supporting panels for the
day's other major stories. Everything is drawn with PIL shapes/text.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (248, 243, 230)
NAVY = (27, 42, 74)
RED = (176, 42, 42)
INK = (30, 30, 30)
GREY = (90, 86, 76)
WHITE = (255, 255, 255)
GOLD = (201, 162, 39)
BLUE = (43, 108, 196)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill, leading=None):
    lh = leading or int(f.size * 1.25)
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 8], fill=NAVY)
d.text((W // 2, 26), "FRIDAY  \u2022  4 DECEMBER 2026", font=font(SANS_B, 34),
       fill=RED, anchor="ma")
d.text((W // 2, 66), "THE WORLD IN ONE IMAGE", font=font(SERIF_B, 58),
       fill=NAVY, anchor="ma")
d.text((W // 2, 128), "The day's biggest stories, drawn on one page",
       font=font(SERIF, 20), fill=GREY, anchor="ma")
d.rectangle([24, 158, W - 24, 162], fill=INK)
d.rectangle([24, 166, W - 24, 168], fill=INK)

# ---------- lead panel: Gonzalez returns to Venezuela ----------
LX, LY, LW, LH = 24, 180, 976, 300
d.rectangle([LX, LY, LX + LW, LY + LH], fill=WHITE, outline=NAVY, width=3)
# sky + runway scene on the left half
SX, SY, SW, SH = LX + 14, LY + 14, 430, LH - 28
d.rectangle([SX, SY, SX + SW, SY + SH], fill=(178, 214, 235))
d.ellipse([SX + 300, SY + 18, SX + 352, SY + 70], fill=(255, 214, 90))  # sun
d.polygon([(SX + 20, SY + 150), (SX + 90, SY + 120), (SX + 160, SY + 150)],
          fill=WHITE)  # cloud
d.polygon([(SX + 240, SY + 90), (SX + 300, SY + 70), (SX + 350, SY + 90)],
          fill=WHITE)
# plane: fuselage, wing, tail, windows
d.ellipse([SX + 55, SY + 165, SX + 375, SY + 215], fill=(240, 240, 240),
          outline=NAVY, width=2)
d.polygon([(SX + 330, SY + 168), (SX + 385, SY + 118), (SX + 398, SY + 118),
           (SX + 360, SY + 168)], fill=(200, 30, 30))
d.polygon([(SX + 150, SY + 212), (SX + 250, SY + 250), (SX + 290, SY + 250),
           (SX + 220, SY + 212)], fill=(180, 180, 190))
for wx in range(SX + 95, SX + 320, 32):
    d.ellipse([wx, SY + 182, wx + 12, SY + 194], fill=NAVY)
# runway
d.rectangle([SX, SY + SH - 26, SX + SW, SY + SH], fill=(70, 70, 70))
for rx in range(SX + 12, SX + SW - 10, 46):
    d.rectangle([rx, SY + SH - 14, rx + 26, SY + SH - 10], fill=(255, 255, 255))
# Venezuelan flag stripes along the bottom of the scene
d.rectangle([SX, SY + SH - 52, SX + SW, SY + SH - 44], fill=(252, 203, 0))
d.rectangle([SX, SY + SH - 44, SX + SW, SY + SH - 36], fill=(0, 47, 135))
d.rectangle([SX, SY + SH - 36, SX + SW, SY + SH - 26], fill=(207, 20, 43))
# crowd: small heads along the runway edge
for cx in range(SX + 18, SX + SW - 14, 30):
    d.ellipse([cx, SY + SH - 78, cx + 18, SY + SH - 60], fill=(222, 184, 135))
    d.rectangle([cx + 2, SY + SH - 60, cx + 16, SY + SH - 52], fill=NAVY)
# lead text on the right half
TX = LX + 470
d.rectangle([TX, LY + 16, TX + 118, LY + 44], fill=RED)
d.text((TX + 59, LY + 30), "LEAD STORY", font=font(SANS_B, 17),
       fill=WHITE, anchor="mm")
y = LY + 58
y = text_block(d, TX, y, wrap(d, "GONZ\u00c1LEZ RETURNS", font(SERIF_B, 40), 500),
               font(SERIF_B, 40), NAVY)
y = text_block(d, TX, y, wrap(d, "TO VENEZUELA", font(SERIF_B, 40), 500),
               font(SERIF_B, 40), NAVY)
y += 6
y = text_block(d, TX, y,
               wrap(d, "Opposition leader lands in Caracas after two "
                       "years in exile, greeted by Machado and crowds "
                       "chanting \u201celections now\u201d.",
                    font(SANS, 21), 500), font(SANS, 21), INK, leading=27)
y += 10
y = text_block(d, TX, y,
               wrap(d, "Interim president Rodr\u00edguez pledges all "
                       "political prisoners free by year's end.",
                    font(SANS, 18), 500), font(SANS, 18), GREY, leading=24)

# ---------- supporting panels: 4 x 2 grid ----------
PANELS = [
    ("IRAN / HORMUZ", (176, 42, 42), "ship",
     "IRAN TAKES BLOCKADE TO THE UN",
     "Tehran urges the Security Council to lift the US naval blockade; "
     "drones hit a US radar in Bahrain."),
    ("NVIDIA / SENATE", (23, 120, 80), "chip",
     "HUANG ADMITS CHIPS REACHED CHINA",
     "Nvidia CEO testifies to the US Senate on smuggled AI chips."),
    ("BERLIN / KYIV", (27, 42, 74), "building",
     "BERLIN SUMMONS RUSSIAN ENVOY",
     "Germany pledges more IRIS-T missiles after a drone strike hits its "
     "Kyiv embassy; mall hit, 4 killed."),
    ("SERBIA", (120, 80, 160), "ballot",
     "RULING PARTY BOYCOTTS VOTE",
     "Vu\u010di\u0107's party skips the 27 Dec election; student-backed "
     "Sai\u010di\u0107 now favourite."),
    ("LEAKED CALL", (150, 100, 20), "phone",
     "LAVROV: MACRON TAPE IS REAL",
     "Russia vouches for the leaked Macron\u2013Burnham call; London and "
     "Paris deny it."),
    ("EU ASYLUM", (43, 108, 196), "stars",
     "EU CUTS ASYLUM PLEDGE",
     "States agree 30,000 relocations or \u20ac600m for 2027, below the "
     "plan."),
    ("OIL", (60, 60, 60), "barrel",
     "OIL SLIDES AS US OUTPUT HITS RECORD",
     "Brent down 2.5% to $92.94; WTI down 3% to $84.36."),
    ("KIM\u2013XI / TRUMP\u2013XI", (176, 120, 20), "flags",
     "KIM ENDS CHINA VISIT; TRUMP\u2013XI NEXT",
     "Kim wraps up his Beijing trip; Trump and Xi to meet at the G20, "
     "14\u201315 Dec."),
]


def draw_icon(d, kind, x, y, s, col):
    if kind == "ship":
        d.polygon([(x, y + s * 0.45), (x + s, y + s * 0.45),
                   (x + s * 0.82, y + s * 0.85), (x + s * 0.18, y + s * 0.85)],
                  fill=col)
        d.rectangle([x + s * 0.42, y, x + s * 0.58, y + s * 0.45], fill=col)
        d.line([(x, y + s * 0.95), (x + s, y + s * 0.95)], fill=col, width=3)
    elif kind == "chip":
        d.rectangle([x, y, x + s, y + s], fill=col)
        d.rectangle([x + s * 0.25, y + s * 0.25, x + s * 0.75, y + s * 0.75],
                    fill=WHITE)
        for i in range(3):
            d.line([(x + s * (0.2 + i * 0.3), y - 6),
                    (x + s * (0.2 + i * 0.3), y)], fill=col, width=3)
            d.line([(x + s * (0.2 + i * 0.3), y + s),
                    (x + s * (0.2 + i * 0.3), y + s + 6)], fill=col, width=3)
    elif kind == "building":
        d.rectangle([x + s * 0.15, y + s * 0.25, x + s * 0.85, y + s],
                    fill=col)
        d.polygon([(x + s * 0.1, y + s * 0.25), (x + s * 0.5, y),
                   (x + s * 0.9, y + s * 0.25)], fill=col)
        for wy in (0.45, 0.65):
            for wx in (0.3, 0.5, 0.7):
                d.rectangle([x + s * wx - 4, y + s * wy - 4,
                             x + s * wx + 4, y + s * wy + 4], fill=WHITE)
    elif kind == "ballot":
        d.rectangle([x, y + s * 0.3, x + s, y + s * 0.95], fill=col)
        d.rectangle([x + s * 0.35, y + s * 0.3, x + s * 0.65, y + s * 0.45],
                    fill=WHITE)
        d.rectangle([x + s * 0.42, y, x + s * 0.58, y + s * 0.32],
                    fill=WHITE, outline=col, width=2)
    elif kind == "phone":
        d.rounded_rectangle([x + s * 0.25, y, x + s * 0.75, y + s], radius=8,
                            fill=col)
        d.rectangle([x + s * 0.32, y + s * 0.12, x + s * 0.68, y + s * 0.78],
                    fill=WHITE)
        d.ellipse([x + s * 0.44, y + s * 0.85, x + s * 0.56, y + s * 0.95],
                  fill=WHITE)
    elif kind == "stars":
        for k in range(8):
            import math
            a = math.pi * k / 4 - math.pi / 2
            cx, cy = x + s / 2 + math.cos(a) * s * 0.38, \
                y + s / 2 + math.sin(a) * s * 0.38
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD)
        d.ellipse([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                  fill=col)
    elif kind == "barrel":
        d.rectangle([x + s * 0.1, y + s * 0.1, x + s * 0.9, y + s * 0.95],
                    fill=col)
        d.rectangle([x + s * 0.1, y + s * 0.3, x + s * 0.9, y + s * 0.38],
                    fill=(40, 40, 40))
        d.rectangle([x + s * 0.1, y + s * 0.68, x + s * 0.9, y + s * 0.76],
                    fill=(40, 40, 40))
        d.polygon([(x + s * 0.55, y + s * 0.5), (x + s * 0.95, y + s * 0.5),
                   (x + s * 0.75, y + s * 0.95)], fill=RED)
    elif kind == "flags":
        d.rectangle([x, y, x + s * 0.45, y + s * 0.6], fill=(207, 20, 43))
        d.rectangle([x + s * 0.5, y + s * 0.35, x + s * 0.95,
                     y + s * 0.95], fill=(43, 108, 196))
        d.line([(x + s * 0.22, y), (x + s * 0.22, y + s)], fill=INK, width=3)
        d.line([(x + s * 0.72, y + s * 0.35),
                (x + s * 0.72, y + s)], fill=INK, width=3)


GX, GY = 24, 496
PW, PH, GAP = 238, 238, 8
for i, (tag, col, icon, head, sub) in enumerate(PANELS):
    px = GX + (i % 4) * (PW + GAP)
    py = GY + (i // 4) * (PH + GAP)
    d.rectangle([px, py, px + PW, py + PH], fill=WHITE, outline=(200, 192, 172),
                width=2)
    d.rectangle([px, py, px + PW, py + 6], fill=col)
    draw_icon(d, icon, px + 14, py + 20, 40, col)
    d.text((px + 64, py + 24), tag, font=font(SANS_B, 15), fill=col)
    d.text((px + 64, py + 44), "4 DEC 2026", font=font(SANS_B, 13), fill=GREY)
    hy = py + 74
    hy = text_block(d, px + 14, hy,
                    wrap(d, head, font(SANS_B, 19), PW - 28),
                    font(SANS_B, 19), INK, leading=23)
    text_block(d, px + 14, hy + 6,
               wrap(d, sub, font(SANS, 15), PW - 28),
               font(SANS, 15), (70, 66, 58), leading=19)

# ---------- footer ----------
d.text((W // 2, 992), "Sources: AP, BBC, El Pa\u00eds, NYT  \u2022  Friday 4 December 2026",
       font=font(SANS, 15), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/entries/news-image-20261204/entry.png",
         optimize=True)
print("saved")
