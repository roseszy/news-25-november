#!/usr/bin/env python3
"""Draw entry.png: a one-day world-news infographic for 25 November 2026.

Layout: 1024x1024. Dark navy header naming the day, then a 2x3 grid of
white story panels. Each panel has a simple drawn icon, a field kicker,
a short bold headline and one short factual subline. All six stories were
first reported on Wednesday 25 November 2026 and verified against Reuters
and other reputable sources (see README.md). No text is AI-generated
imagery: every glyph is rendered by PIL with DejaVu Sans, so nothing is
garbled.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (14, 22, 38)          # dark navy
GOLD = (232, 184, 75)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
INK = (20, 24, 31)
SUB = (74, 85, 104)
FOOT = (138, 148, 166)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tint(hexcol, f=0.13):
    """Light tint of a colour for icon backgrounds."""
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return (int(r + (255 - r) * (1 - f)), int(g + (255 - g) * (1 - f)),
            int(b + (255 - b) * (1 - f)))


def accent_rgb(hexcol):
    return tuple(int(hexcol[i:i + 2], 16) for i in (1, 3, 5))


# ---------------------------------------------------------------- icons
def icon_rocket(d, cx, cy, col):
    # stars
    for sx, sy, r in [(cx - 52, cy - 58, 2), (cx + 48, cy - 44, 2),
                      (cx + 56, cy + 52, 3), (cx - 48, cy + 60, 2)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=col)
    # orbit ring
    d.arc([cx - 62, cy - 34, cx + 62, cy + 34], 200, 340, fill=col, width=3)
    # body
    d.rounded_rectangle([cx - 16, cy - 52, cx + 16, cy + 28], radius=14, fill=col)
    # nose
    d.polygon([(cx - 16, cy - 50), (cx + 16, cy - 50), (cx, cy - 78)], fill=col)
    # window
    d.ellipse([cx - 8, cy - 30, cx + 8, cy - 14], fill=WHITE,
              outline=(14, 22, 38), width=2)
    # fins
    d.polygon([(cx - 16, cy + 12), (cx - 34, cy + 40), (cx - 16, cy + 28)],
              fill=col)
    d.polygon([(cx + 16, cy + 12), (cx + 34, cy + 40), (cx + 16, cy + 28)],
              fill=col)
    # flame
    d.polygon([(cx - 9, cy + 28), (cx + 9, cy + 28), (cx, cy + 56)], fill=(234, 88, 12))


def icon_ship(d, cx, cy, col):
    # containers
    d.rectangle([cx - 44, cy - 42, cx - 16, cy - 16], fill=col)
    d.rectangle([cx - 12, cy - 42, cx + 16, cy - 16], fill=(14, 22, 38))
    d.rectangle([cx + 20, cy - 42, cx + 48, cy - 16], fill=col)
    d.rectangle([cx - 30, cy - 68, cx - 2, cy - 42], fill=(14, 22, 38))
    d.rectangle([cx + 2, cy - 68, cx + 30, cy - 42], fill=col)
    # hull
    d.polygon([(cx - 58, cy - 16), (cx + 58, cy - 16), (cx + 44, cy + 22),
               (cx - 44, cy + 22)], fill=col)
    # waves
    for wy in (cy + 36, cy + 50):
        d.arc([cx - 56, wy - 8, cx - 20, wy + 8], 0, 180, fill=col, width=4)
        d.arc([cx - 12, wy - 8, cx + 24, wy + 8], 0, 180, fill=col, width=4)
        d.arc([cx + 28, wy - 8, cx + 58, wy + 8], 0, 180, fill=col, width=4)


def icon_tower(d, cx, cy, col):
    # burst at top
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        x2, y2 = cx + 26 * math.cos(a), cy - 66 + 26 * math.sin(a)
        d.line([cx, cy - 66, x2, y2], fill=(234, 88, 12), width=4)
    d.ellipse([cx - 7, cy - 73, cx + 7, cy - 59], fill=(234, 88, 12))
    # building
    d.rectangle([cx - 26, cy - 52, cx + 26, cy + 62], fill=col)
    d.rectangle([cx - 4, cy - 70, cx + 4, cy - 52], fill=col)
    # windows
    for wy in range(cy - 40, cy + 56, 18):
        for wx in (cx - 17, cx - 2):
            d.rectangle([wx, wy, wx + 9, wy + 9], fill=WHITE)


def icon_chip(d, cx, cy, col):
    # pins
    for i in range(3):
        off = -28 + i * 28
        d.rectangle([cx + off - 4, cy - 56, cx + off + 4, cy - 42], fill=col)
        d.rectangle([cx + off - 4, cy + 42, cx + off + 4, cy + 56], fill=col)
        d.rectangle([cx - 56, cy + off - 4, cx - 42, cy + off + 4], fill=col)
        d.rectangle([cx + 42, cy + off - 4, cx + 56, cy + off + 4], fill=col)
    # body
    d.rounded_rectangle([cx - 42, cy - 42, cx + 42, cy + 42], radius=8, fill=col)
    d.rounded_rectangle([cx - 24, cy - 24, cx + 24, cy + 24], radius=4,
                        outline=WHITE, width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=WHITE)


def icon_tanker(d, cx, cy, col):
    # flame above tank
    d.polygon([(cx - 26, cy - 30), (cx - 12, cy - 62), (cx - 2, cy - 38),
               (cx + 10, cy - 68), (cx + 22, cy - 30)], fill=(234, 88, 12))
    # tank (capsule)
    d.rounded_rectangle([cx - 52, cy - 28, cx + 8, cy + 22], radius=22, fill=col)
    # cab
    d.polygon([(cx + 12, cy - 12), (cx + 40, cy - 12), (cx + 52, cy + 22),
               (cx + 12, cy + 22)], fill=(14, 22, 38))
    d.rectangle([cx + 18, cy - 8, cx + 34, cy + 4], fill=(147, 197, 253))
    # wheels
    for wx in (cx - 34, cx - 6, cx + 36):
        d.ellipse([wx - 11, cy + 20, wx + 11, cy + 42], fill=(14, 22, 38))
        d.ellipse([wx - 4, cy + 27, wx + 4, cy + 35], fill=WHITE)


def icon_chart(d, cx, cy, col):
    # axes
    d.line([cx - 56, cy + 52, cx + 56, cy + 52], fill=(14, 22, 38), width=4)
    d.line([cx - 56, cy + 52, cx - 56, cy - 56], fill=(14, 22, 38), width=4)
    # falling line with arrow
    pts = [(cx - 48, cy - 44), (cx - 20, cy - 20), (cx + 4, cy - 30),
           (cx + 30, cy + 6), (cx + 50, cy + 34)]
    d.line(pts, fill=(220, 38, 38), width=6, joint="curve")
    d.polygon([(cx + 50, cy + 34), (cx + 34, cy + 26), (cx + 40, cy + 46)],
              fill=(220, 38, 38))


ICONS = {
    "rocket": icon_rocket,
    "ship": icon_ship,
    "tower": icon_tower,
    "chip": icon_chip,
    "tanker": icon_tanker,
    "chart": icon_chart,
}

# (icon, accent, kicker, headline, subline)
STORIES = [
    ("rocket", "#2563EB", "SPACE",
     "Shenzhou-24 docks",
     "First foreign astronaut on China's station"),
    ("ship", "#D97706", "TRADE",
     "US plans new tariffs",
     "20\u201340% on 14 economies"),
    ("tower", "#DC2626", "CONFLICT",
     "Riyadh tower struck",
     "Houthi attack wounds 11 in Riyadh"),
    ("chip", "#7C3AED", "TECH",
     "Huawei convicted",
     "US jury finds firm guilty over Iran business"),
    ("tanker", "#EA580C", "DISASTER",
     "Cairo tanker fire kills 30",
     "Fuel truck overturns; 27 vehicles burn"),
    ("chart", "#059669", "MARKETS",
     "Wall Street slides",
     "S&P \u22122.2%, Nasdaq \u22123.2% on AI, tariff fears"),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header ----
    f_kicker = font(BOLD, 26)
    f_date = font(BOLD, 74)
    f_sub = font(REG, 26)
    d.text((48, 30), "T H E   W O R L D   I N   O N E   D A Y", font=f_kicker,
           fill=GOLD)
    d.text((46, 62), "25 NOVEMBER 2026", font=f_date, fill=WHITE)
    d.text((48, 142), "Wednesday  \u00b7  Six stories that defined the day",
           font=f_sub, fill=(203, 213, 225))
    # globe mark, top right
    gx, gy, gr = 940, 92, 46
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=4)
    d.ellipse([gx - gr // 2, gy - gr, gx + gr // 2, gy + gr], outline=GOLD,
              width=3)
    d.line([gx - gr, gy, gx + gr, gy], fill=GOLD, width=3)
    d.arc([gx - gr, gy - gr // 2, gx + gr, gy + gr // 2], 0, 180, fill=GOLD,
          width=3)
    d.line([(48, 196), (976, 196)], fill=GOLD, width=4)

    # ---- story grid ----
    margin, gap = 24, 16
    top, bottom = 216, 976
    pw = (W - 2 * margin - gap) // 2
    ph = (bottom - top - 2 * gap) // 3
    f_ck = font(BOLD, 20)
    f_hl = font(BOLD, 32)
    f_sb = font(REG, 23)

    for i, (icon, acc, kicker, head, sub) in enumerate(STORIES):
        col_i, row_i = i % 2, i // 2
        x0 = margin + col_i * (pw + gap)
        y0 = top + row_i * (ph + gap)
        rgb = accent_rgb(acc)
        # panel
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=14, fill=PANEL)
        d.rounded_rectangle([x0, y0, x0 + pw, y0 + 10], radius=5, fill=rgb)
        d.rounded_rectangle([x0, y0 + 5, x0 + pw, y0 + 10], fill=rgb)
        # icon zone
        ix0, ix1 = x0, x0 + 150
        d.rounded_rectangle([ix0 + 10, y0 + 20, ix1 - 6, y0 + ph - 20],
                            radius=12, fill=tint(acc))
        ICONS[icon](d, (ix0 + ix1) // 2, y0 + ph // 2 + 6, rgb)
        # text
        tx = x0 + 168
        tw = x0 + pw - 16 - tx
        d.text((tx, y0 + 26), kicker, font=f_ck, fill=rgb)
        lines = wrap(d, head, f_hl, tw)
        y = y0 + 58
        for ln in lines[:2]:
            d.text((tx, y), ln, font=f_hl, fill=INK)
            y += 40
        slines = wrap(d, sub, f_sb, tw)
        y = y0 + 58 + 2 * 40 + 8
        for ln in slines[:2]:
            d.text((tx, y), ln, font=f_sb, fill=SUB)
            y += 30

    # ---- footer ----
    f_ft = font(REG, 18)
    foot = ("All six stories first reported on 25 November 2026  \u00b7  "
            "Sources: Reuters, AP")
    fw = d.textlength(foot, font=f_ft)
    d.text(((W - fw) / 2, 990), foot, font=f_ft, fill=FOOT)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
