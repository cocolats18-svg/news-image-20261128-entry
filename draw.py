#!/usr/bin/env python3
"""Draw the news front page for Saturday 28 November 2026.

Fresh, from-scratch artwork: a broadsheet front page, 1024x1024.
Lead: the Kunar school blast. Seven more stories in a 4x2 grid,
plus a footer line. All facts verified against Reuters/AP/AFP/BBC
reporting of 28 November 2026. Writes entry.png next to this file.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (22, 22, 22)
RED = (164, 31, 36)
NAVY = (28, 61, 90)
GREY = (96, 90, 82)
RULE = (180, 172, 156)
CARD = (255, 252, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split():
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


def draw_wrapped(draw, x, y, text, fnt, width, fill, spacing=4, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def icon(draw, kind, cx, cy, s, col):
    """Tiny pictogram drawn from primitives, centred near (cx, cy)."""
    if kind == "drone":
        draw.ellipse([cx - s, cy - s // 3, cx - s // 3, cy + s // 3], outline=col, width=3)
        draw.ellipse([cx + s // 3, cy - s // 3, cx + s, cy + s // 3], outline=col, width=3)
        draw.rectangle([cx - s // 2, cy - s // 4, cx + s // 2, cy + s // 4], fill=col)
        draw.line([cx - s, cy, cx + s, cy], fill=col, width=3)
    elif kind == "missile":
        draw.polygon([(cx - s, cy + s // 3), (cx + s // 2, cy - s // 4),
                      (cx + s, cy), (cx + s // 2, cy + s // 4)], fill=col)
        draw.line([cx - s - s // 2, cy + s // 2, cx - s, cy + s // 3], fill=col, width=3)
    elif kind == "cross":
        draw.rectangle([cx - s // 4, cy - s, cx + s // 4, cy + s], fill=col)
        draw.rectangle([cx - s, cy - s // 4, cx + s, cy + s // 4], fill=col)
    elif kind == "ballot":
        draw.rectangle([cx - s, cy - s // 2, cx + s, cy + s], outline=col, width=3)
        draw.line([cx - s // 2, cy, cx - s // 6, cy + s // 2, cx + s // 2, cy - s // 2],
                  fill=col, width=4)
    elif kind == "sun":
        draw.ellipse([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2], fill=col)
        for a in range(0, 360, 45):
            import math
            x1 = cx + int(math.cos(math.radians(a)) * s * 0.7)
            y1 = cy + int(math.sin(math.radians(a)) * s * 0.7)
            x2 = cx + int(math.cos(math.radians(a)) * s)
            y2 = cy + int(math.sin(math.radians(a)) * s)
            draw.line([x1, y1, x2, y2], fill=col, width=3)
    elif kind == "storm":
        draw.ellipse([cx - s, cy - s // 3, cx - s // 4, cy + s // 3], fill=col)
        draw.ellipse([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 3], fill=col)
        draw.ellipse([cx, cy - s // 3, cx + s, cy + s // 3], fill=col)
        draw.line([cx - s // 3, cy + s // 2, cx - s // 6, cy + s], fill=col, width=4)
        draw.line([cx + s // 4, cy + s // 2, cx + s // 2, cy + s], fill=col, width=4)
    elif kind == "flag":
        draw.line([cx - s // 2, cy - s, cx - s // 2, cy + s], fill=col, width=4)
        draw.polygon([(cx - s // 2, cy - s), (cx + s, cy - s // 2),
                      (cx - s // 2, cy)], fill=col)
    elif kind == "bag":
        draw.rectangle([cx - s // 2, cy - s // 3, cx + s // 2, cy + s], outline=col, width=3)
        draw.arc([cx - s // 3, cy - s, cx + s // 3, cy], 180, 360, fill=col, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = font(SERIF_B, 62)
    d.text((W // 2, 18), "THE WORLD IN ONE DAY", font=title, fill=(250, 246, 236),
           anchor="ma")
    date_f = font(SANS_B, 34)
    d.text((W // 2, 92), "SATURDAY  •  28 NOVEMBER 2026", font=date_f,
           fill=(255, 214, 130), anchor="ma")
    d.line([32, 148, W - 32, 148], fill=RULE, width=2)

    # ---- lead story ----
    lead_y = 152
    kick = font(SANS_B, 22)
    d.text((32, lead_y), "LEAD STORY — KUNAR, AFGHANISTAN", font=kick, fill=RED)
    head = font(SERIF_B, 40)
    y = draw_wrapped(d, 32, lead_y + 32,
                     "School blast kills seven pupils; up to 99 hurt",
                     head, 560, INK, spacing=2, max_lines=3)
    body = font(SERIF, 22)
    y = draw_wrapped(d, 32, y + 10,
                     "An explosion at a depot of mining explosives beside a "
                     "middle school in Asadabad killed seven students and "
                     "injured up to 99 on Saturday morning. Officials blame "
                     "negligence at the depot.",
                     body, 560, INK, spacing=3, max_lines=4)
    src = font(SANS, 18)
    d.text((32, 420), "Sources: Reuters, AP — 28 Nov 2026", font=src, fill=GREY)

    # lead illustration: mountains, schoolhouse, blast burst
    ix, iy, iw, ih = 620, 156, 372, 280
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(226, 232, 238))
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
    # mountains
    d.polygon([(ix, iy + ih), (ix + 90, iy + 60), (ix + 180, iy + ih)], fill=(150, 165, 178))
    d.polygon([(ix + 120, iy + ih), (ix + 260, iy + 40), (ix + iw, iy + ih)], fill=(120, 138, 155))
    d.polygon([(ix + 235, iy + 55), (ix + 260, iy + 40), (ix + 285, iy + 55),
               (ix + 270, iy + 70), (ix + 250, iy + 70)], fill=(250, 250, 250))
    # schoolhouse
    sx, sy = ix + 60, iy + 178
    d.rectangle([sx, sy, sx + 150, sy + 62], fill=(214, 190, 150), outline=INK, width=2)
    d.polygon([(sx - 12, sy), (sx + 75, sy - 42), (sx + 162, sy)], fill=(164, 31, 36),
              outline=INK)
    d.rectangle([sx + 62, sy + 28, sx + 88, sy + 62], fill=(90, 60, 40))
    for wx in (sx + 18, sx + 108):
        d.rectangle([wx, sy + 12, wx + 24, sy + 34], fill=(190, 215, 230),
                    outline=INK, width=2)
    # blast burst above the school
    bx, by = ix + 262, iy + 78
    import math
    pts = []
    for i in range(16):
        ang = math.pi * 2 * i / 16
        r = 52 if i % 2 == 0 else 26
        pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 176, 32), outline=(164, 31, 36))
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(255, 214, 130))
    d.rectangle([ix, iy + ih - 30, ix + iw, iy + ih], fill=(28, 61, 90))
    d.text((ix + 12, iy + ih - 26), "ASADABAD, KUNAR", font=font(SANS_B, 17),
           fill=(255, 255, 255))

    d.line([32, 448, W - 32, 448], fill=RULE, width=2)

    # ---- story grid: 4 x 2 ----
    stories = [
        ("UKRAINE WAR", "Record drone night over Russia",
         "Moscow claims a record 1,246 drones downed overnight; "
         "Kyiv proposes a Black Sea ceasefire.", "drone"),
        ("RIYADH", "Houthi missile aimed at Riyadh shot down",
         "Saudi defences intercept a Houthi cruise missile — the "
         "third weapon type fired in 72 hours.", "missile"),
        ("GAZA", "Israeli strike kills two MSF staff",
         "Two MSF aid workers die outside a Gaza City clinic. "
         "MSF's staff killed in Gaza now 17.", "cross"),
        ("TAIWAN", "Taiwan votes as China sends warplanes",
         "Local elections in 22 cities and counties, plus a nuclear "
         "referendum, as China sends warplanes.", "ballot"),
        ("AUSTRALIA", "Landslide ends 12 years of Labor in Victoria",
         "The Coalition sweeps the state election. Jess Wilson, 36, "
         "becomes premier.", "sun"),
        ("UNITED STATES", "Thanksgiving storm leaves thousands dark",
         "Hundreds of thousands on the US East Coast are still "
         "without power after the holiday storm.", "storm"),
        ("SPAIN", "Spain votes Sunday; right leads polls",
         "Snap election: final polls put the conservative People's "
         "Party ahead of Sánchez's Socialists.", "flag"),
        ("BLACK FRIDAY", "US online spending hits record $13.1bn",
         "Black Friday online sales rise 11% to a new high, "
         "shoppers turning to AI to hunt deals.", "bag"),
    ]
    gx, gy = 32, 460
    cw, ch, gap = 228, 250, 16
    tag_f = font(SANS_B, 17)
    head_f = font(SANS_B, 22)
    sum_f = font(SANS, 15)
    for i, (tag, headline, summary, ic) in enumerate(stories):
        col, row = i % 4, i // 4
        x = gx + col * (cw + gap)
        y0 = gy + row * (ch + gap)
        d.rectangle([x, y0, x + cw, y0 + ch], fill=CARD, outline=RULE, width=1)
        d.rectangle([x, y0, x + cw, y0 + 5], fill=RED)
        icon(d, ic, x + cw - 30, y0 + 30, 18, NAVY)
        d.text((x + 12, y0 + 14), tag, font=tag_f, fill=RED)
        yy = draw_wrapped(d, x + 12, y0 + 52, headline, head_f, cw - 24, INK,
                          spacing=2, max_lines=3)
        draw_wrapped(d, x + 12, yy + 4, summary, sum_f, cw - 24, (52, 52, 52),
                     spacing=2, max_lines=5)

    # ---- footer ----
    d.line([32, 984, W - 32, 984], fill=RULE, width=2)
    foot = font(SANS, 16)
    d.text((32, 992),
           "ALSO: Myanmar air strike on a village school kills at least 30, "
           "opposition says — Reuters.",
           font=foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
