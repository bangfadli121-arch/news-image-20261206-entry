#!/usr/bin/env python3
"""Build the front page for THE WORLD TODAY — 6 December 2026.

Renders a deterministic 1024x1024 newspaper front page with Pillow.
No network, no clock, no randomness: the same input always yields the
same PNG bytes (fixed metadata, fixed palette, fixed drawing order).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 239, 221)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GREY = (90, 84, 72)
LIGHT_RULE = (180, 170, 148)
CARD_BG = (250, 245, 232)
GOLD = (176, 141, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    """Draw wrapped paragraph, return y after last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, y, x0=36, x1=988, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_flag(draw, x, y, w, h):
    """Small procedural US flag: 13 stripes + blue canton with dots."""
    stripe = h / 13.0
    for i in range(13):
        c = (178, 34, 52) if i % 2 == 0 else (245, 245, 240)
        draw.rectangle([x, y + i * stripe, x + w, y + (i + 1) * stripe], fill=c)
    cw, ch = w * 0.4, stripe * 7
    draw.rectangle([x, y, x + cw, y + ch], fill=(31, 58, 95))
    for r in range(5):
        for col in range(6):
            sx = x + 6 + col * (cw - 10) / 5
            sy = y + 5 + r * (ch - 8) / 4
            draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(245, 245, 240))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)


def draw_lead_art(draw, x, y, w, h):
    """Procedural dusk scene: sky bands, sun, base gate and flag."""
    # Sky bands, dusk gradient by hand.
    bands = [(214, 164, 110), (196, 128, 92), (150, 92, 96), (96, 74, 96)]
    bh = h / len(bands)
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * bh, x + w, y + (i + 1) * bh], fill=c)
    # Low sun.
    cx, cy, r = x + w * 0.62, y + h * 0.34, 34
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 110))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 170, 80), width=2)
    # Distant hills.
    draw.polygon([(x, y + h * 0.72), (x + w * 0.35, y + h * 0.58),
                  (x + w * 0.7, y + h * 0.72), (x + w, y + h * 0.62),
                  (x + w, y + h), (x, y + h)], fill=(58, 52, 66))
    # Ground.
    draw.rectangle([x, y + h * 0.78, x + w, y + h], fill=(44, 40, 50))
    # Gate posts + fence.
    draw.rectangle([x + 18, y + h * 0.60, x + 30, y + h * 0.98], fill=(24, 22, 28))
    draw.rectangle([x + w - 30, y + h * 0.60, x + w - 18, y + h * 0.98], fill=(24, 22, 28))
    for i in range(9):
        fx = x + 34 + i * ((w - 68) / 8)
        draw.line([(fx, y + h * 0.66), (fx, y + h * 0.86)], fill=(24, 22, 28), width=2)
    draw.rectangle([x + 18, y + h * 0.60, x + w - 18, y + h * 0.66], fill=(24, 22, 28))
    # Flag pole + flag.
    draw.rectangle([x + w - 52, y + h * 0.30, x + w - 48, y + h * 0.98], fill=(24, 22, 28))
    draw_flag(draw, x + w - 48, y + h * 0.30, 40, 24)
    # Caption bar.
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(24, 22, 28))
    draw.text((x + 8, y + h - 21), "FORT HOOD, TEXAS — 5 DECEMBER 2026",
              font=SANS_B(11), fill=(245, 245, 240))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


ICONS = {
    "mine": "pick",
    "fire": "flame",
    "spy": "eye",
    "podium": "podium",
    "gavel": "gavel",
    "chart": "chart",
}


def draw_icon(draw, x, y, kind, color):
    """Tiny procedural glyph inside a 56x56 box."""
    if kind == "flame":
        draw.polygon([(x + 28, y + 6), (x + 46, y + 30), (x + 40, y + 48),
                      (x + 16, y + 48), (x + 10, y + 30)], fill=color)
        draw.ellipse([x + 20, y + 30, x + 36, y + 46], fill=PAPER)
    elif kind == "pick":
        # Pickaxe: curved double head + handle.
        draw.polygon([(x + 6, y + 30), (x + 18, y + 12), (x + 28, y + 18),
                      (x + 20, y + 30)], fill=color)
        draw.polygon([(x + 50, y + 30), (x + 38, y + 12), (x + 28, y + 18),
                      (x + 36, y + 30)], fill=color)
        draw.line([(x + 28, y + 16), (x + 28, y + 50)], fill=color, width=5)
    elif kind == "eye":
        draw.ellipse([x + 6, y + 18, x + 50, y + 38], outline=color, width=3)
        draw.ellipse([x + 21, y + 21, x + 35, y + 35], fill=color)
    elif kind == "podium":
        draw.rectangle([x + 20, y + 10, x + 36, y + 50], fill=color)
        draw.rectangle([x + 8, y + 26, x + 18, y + 50], fill=color)
        draw.rectangle([x + 38, y + 32, x + 48, y + 50], fill=color)
    elif kind == "gavel":
        # Gavel: diagonal head, handle down to a sound block.
        draw.line([(x + 8, y + 12), (x + 38, y + 24)], fill=color, width=11)
        draw.line([(x + 23, y + 18), (x + 42, y + 46)], fill=color, width=5)
        draw.rectangle([x + 34, y + 44, x + 50, y + 50], fill=color)
    elif kind == "chart":
        draw.line([(x + 8, y + 48), (x + 48, y + 48)], fill=color, width=3)
        for bx, bh in ((12, 14), (24, 26), (36, 38)):
            draw.rectangle([x + bx, y + 48 - bh, x + bx + 8, y + 48], fill=color)


def card(draw, x, y, w, h, kicker, headline, summary, icon, accent):
    draw.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=LIGHT_RULE, width=1)
    draw.rectangle([x, y, x + 5, y + h], fill=accent)
    draw_icon(draw, x + 16, y + 14, icon, accent)
    tx = x + 84
    draw.text((tx, y + 10), kicker, font=SANS_B(12), fill=accent)
    yy = para(draw, (tx, y + 28), headline, SANS_B(16), w - 100, 20)
    para(draw, (tx, yy + 2), summary, SANS(12), w - 100, 15, color=(58, 54, 46))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer double border.
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=2)
    d.rectangle([20, 20, W - 20, H - 20], outline=LIGHT_RULE, width=1)

    # ---- Masthead ----
    title = "THE WORLD TODAY"
    tf = SERIF_B(64)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 30), title, font=tf, fill=INK)
    rule(d, 108, 36, 988, 3)
    d.text((36, 118), "SUNDAY, 6 DECEMBER 2026", font=SANS_B(15), fill=INK)
    mid = "ONE PAGE  •  THE WORLD'S NEWS"
    mw = d.textlength(mid, font=SANS_B(15))
    d.text(((W - mw) / 2, 118), mid, font=SANS_B(15), fill=GREY)
    right = "PRICE: FREE"
    d.text((988 - d.textlength(right, font=SANS_B(15)), 118), right,
           font=SANS_B(15), fill=INK)
    rule(d, 142, 36, 988, 1, color=LIGHT_RULE)

    # ---- Lead story ----
    d.text((36, 156), "FORT HOOD, TEXAS  —  FIRST U.S. MILITARY FIRING SQUAD SINCE WWII",
           font=SANS_B(14), fill=RED)
    head = "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD"
    hf = SERIF_B(38)
    hy = 178
    for line in wrap(d, head, hf, 952):
        d.text((36, hy), line, font=hf, fill=INK)
        hy += 44
    deck = ("Nidal Hasan, 56, the former Army major who killed 13 people in the 2009 "
            "Fort Hood shooting, was put to death by a 14-soldier firing squad on "
            "Saturday — the first U.S. military execution since 1961.")
    hy = para(d, (36, hy + 4), deck, SERIF(18), 952, 23, color=(48, 44, 36))

    # Lead body (left) + art (right).
    body_y = hy + 12
    body = ("The Army said Hasan was pronounced dead at 1:17 p.m. local time, minutes "
            "after the volley. Four soldiers fired live rounds and nine fired blanks. "
            "The U.S. Supreme Court had rejected his final emergency appeal less than "
            "an hour earlier. Fifty-five survivors and victims' relatives witnessed "
            "the execution at the same Texas base where the attack took place.")
    art_x, art_w = 668, 320
    body_w = art_x - 36 - 24
    para(d, (36, body_y), body, SANS(14), body_w, 19)
    draw_lead_art(d, art_x, body_y, art_w, 150)
    lead_bottom = body_y + 150

    rule(d, lead_bottom + 14, 36, 988, 2)
    d.text((36, lead_bottom + 24), "THE WORLD IN BRIEF",
           font=SERIF_B(20), fill=NAVY)
    d.text((988 - d.textlength("6 DECEMBER 2026", font=SANS_B(13)),
            lead_bottom + 28), "6 DECEMBER 2026", font=SANS_B(13), fill=GREY)

    # ---- Story cards ----
    stories = [
        ("PAKISTAN", "Eight hostages killed in mine attack",
         "Militants stormed Barrick's Reko Diq mine; eight hostages were "
         "executed, including one Australian and two South Africans.",
         "pick", RED),
        ("CHINA", "Tunnel fire kills 26 in Fujian",
         "A truck caught fire inside a tunnel on the Shenyang-Haikou "
         "expressway in Fuding. State media put the death toll at 26.",
         "flame", RED),
        ("UKRAINE", "MI6: 600,000 Russian troops killed",
         "Britain's spy chief told the Doha Forum over 600,000 Russian "
         "soldiers have been killed since the invasion began.",
         "eye", NAVY),
        ("WASHINGTON", "Waltz named press secretary",
         "President Trump picked UN ambassador Mike Waltz as White House "
         "press secretary, starting 1 January.", "podium", NAVY),
        ("WASHINGTON", "Bolton jailed for six months",
         "Former national security adviser John Bolton was sentenced to six "
         "months for mishandling classified material.", "gavel", NAVY),
        ("ECONOMY", "U.S. sheds 6,000 jobs in November",
         "The U.S. economy unexpectedly lost 6,000 jobs in November, a weak "
         "reading as Washington debates rates.",
         "chart", GOLD),
    ]
    gx, gy = 36, lead_bottom + 58
    cw, ch, gap = 468, 108, 10
    for i, (kick, headl, summ, icon, accent) in enumerate(stories):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + 12)
        card(d, cx, cy, cw, ch, kick, headl, summ, icon, accent)
    cards_bottom = gy + 3 * ch + 2 * 12

    # ---- Also strip ----
    rule(d, cards_bottom + 12, 36, 988, 1, color=LIGHT_RULE)
    d.text((36, cards_bottom + 22), "ALSO IN THE NEWS",
           font=SANS_B(13), fill=RED)
    also = [
        "Saudi-led coalition strikes Houthis after threats to Riyadh.",
        "Cuba condemns leaflet drop over Havana as airspace violation.",
        "Christine Lagarde elected chair of the World Economic Forum.",
    ]
    ay = cards_bottom + 44
    col_w = (988 - 36 - 2 * 20) / 3
    for i, item in enumerate(also):
        ax = 36 + i * (col_w + 20)
        para(d, (ax, ay), item, SANS(12), col_w, 16, color=(58, 54, 46))

    # ---- Footer (single line, pinned above the inner border) ----
    fy = H - 44
    rule(d, fy, 36, 988, 1, color=LIGHT_RULE)
    foot = ("Sources: AP, CNN, WSJ, U.S. Army, BBC News, Reuters, CCTV  •  "
            "Rendered deterministically with Python + Pillow.")
    d.text((36, fy + 9), foot, font=SANS(11), fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    build()
