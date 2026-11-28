"""Draw the news-image-20261128 front page (1024x1024 PNG).

Run locally with:  python3 build_image.py
Writes entry.png next to this file. Uses Pillow only at build time;
the shipped entrypoint (main.py) is stdlib-only and just copies it.
No network, no clock, no randomness at render time (the dust and
bird positions use a fixed seed, so re-runs are byte-identical).
"""

import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

PAPER = (248, 244, 236)
INK = (20, 24, 31)
NAVY = (14, 28, 52)
NAVY_LIGHT = (28, 58, 96)
RED = (179, 32, 44)
GOLD = (200, 155, 60)
GREY = (90, 92, 96)
RULE = (20, 24, 31)
WHITE = (255, 255, 255)
SKY_TOP = (52, 66, 92)
SKY_MID = (122, 128, 142)
SKY_LOW = (214, 178, 132)
MOUNTAIN = (58, 62, 78)
MOUNTAIN_FAR = (84, 88, 104)
DUST = (176, 160, 138)
DUST_DARK = (128, 114, 96)
SCHOOL = (232, 226, 212)
SCHOOL_DARK = (196, 188, 168)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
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


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def draw_kunar_panel():
    """Lead illustration on its own panel so nothing can spill out.

    Saturday morning in the Kunar valley: a pale dawn sky over
    mountain ridges, a small schoolhouse with its flag, and a
    column of dust and smoke rising beside it where the depot
    exploded. Sombre, no graphic detail.
    """
    pw, ph = 506, 372
    panel = Image.new("RGB", (pw, ph), SKY_TOP)
    d = ImageDraw.Draw(panel)
    rng = random.Random(28)

    # Dawn sky: three bands, dark above, pale gold at the horizon.
    for y in range(0, 130):
        t = y / 130
        col = tuple(int(SKY_TOP[i] + (SKY_MID[i] - SKY_TOP[i]) * t)
                    for i in range(3))
        d.line([0, y, pw, y], fill=col)
    for y in range(130, 210):
        t = (y - 130) / 80
        col = tuple(int(SKY_MID[i] + (SKY_LOW[i] - SKY_MID[i]) * t)
                    for i in range(3))
        d.line([0, y, pw, y], fill=col)
    d.rectangle([0, 210, pw, ph], fill=(168, 140, 108))

    # Faint morning sun, low on the right.
    d.ellipse([pw - 118, 118, pw - 62, 174], fill=(232, 196, 140))
    d.ellipse([pw - 108, 128, pw - 72, 164], fill=(240, 214, 168))

    # Birds, small and far away.
    for bx, by in [(60, 46), (96, 34), (150, 58), (196, 40)]:
        d.arc([bx - 9, by - 6, bx, by + 6], 200, 340, fill=(40, 44, 58),
              width=2)
        d.arc([bx, by - 6, bx + 9, by + 6], 200, 340, fill=(40, 44, 58),
              width=2)

    # Far mountain ridge.
    d.polygon([(0, 210), (70, 138), (150, 196), (230, 142), (310, 200),
               (390, 150), (470, 196), (pw, 168), (pw, 210)],
              fill=MOUNTAIN_FAR)
    # Near ridge, darker, valley floor below.
    d.polygon([(0, 210), (90, 178), (180, 206), (280, 176), (380, 204),
               (pw, 182), (pw, 210)], fill=MOUNTAIN)
    d.rectangle([0, 210, pw, ph], fill=(146, 122, 94))

    # A dirt road winding up to the school.
    d.polygon([(0, ph), (150, 296), (210, 372), (0, 372)],
              fill=(120, 100, 78))
    d.polygon([(0, ph), (150, 296), (168, 296), (60, ph)],
              fill=(96, 80, 62))

    # The schoolhouse: white walls, flat roof, dark windows, flag.
    sx, sy = 250, 246
    d.rectangle([sx, sy, sx + 190, sy + 96], fill=SCHOOL)
    d.rectangle([sx, sy, sx + 190, sy + 12], fill=SCHOOL_DARK)
    d.rectangle([sx + 14, sy + 30, sx + 52, sy + 62], fill=(46, 54, 68))
    d.rectangle([sx + 74, sy + 30, sx + 112, sy + 62], fill=(46, 54, 68))
    d.rectangle([sx + 134, sy + 30, sx + 172, sy + 62], fill=(46, 54, 68))
    d.rectangle([sx + 84, sy + 66, sx + 108, sy + 96], fill=(70, 60, 48))
    # Flag pole and small flag above the roof.
    d.rectangle([sx + 160, sy - 52, sx + 163, sy], fill=(40, 40, 40))
    d.polygon([(sx + 163, sy - 52), (sx + 196, sy - 42),
               (sx + 163, sy - 32)], fill=RED)

    # A low wall beside the school, broken where the blast hit.
    d.rectangle([sx - 96, sy + 58, sx - 8, sy + 96], fill=(170, 158, 136))
    d.polygon([(sx - 96, sy + 58), (sx - 76, sy + 58), (sx - 86, sy + 78),
               (sx - 96, sy + 78)], fill=(150, 138, 116))
    # Scattered rubble at the wall's foot.
    for rx, ry, rr in [(sx - 88, sy + 100, 5), (sx - 66, sy + 104, 4),
                       (sx - 44, sy + 100, 6), (sx - 24, sy + 106, 4)]:
        d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr],
                  fill=(120, 110, 92))

    # Dust and smoke column rising from the depot, left of the school:
    # overlapping puffs in a narrow, drifting column.
    for i, (cx, cy, cr, col) in enumerate([
            (176, 238, 20, DUST_DARK), (168, 214, 24, DUST),
            (180, 190, 22, DUST_DARK), (170, 166, 26, DUST),
            (182, 142, 22, DUST), (172, 118, 24, DUST_DARK),
            (182, 94, 20, DUST), (172, 72, 18, DUST_DARK),
            (180, 52, 15, DUST)]):
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=col)
    # A few drifting dust motes, fixed positions.
    for mx, my in [(120, 150), (226, 120), (120, 96), (238, 176),
                   (96, 210), (250, 84)]:
        r = rng.choice([2, 3])
        d.ellipse([mx - r, my - r, mx + r, my + r], fill=DUST)

    # Panel frame.
    d.rectangle([0, 0, pw - 1, ph - 1], outline=INK, width=3)
    return panel


def story_card(draw, x, y, w, h, tag, tag_colour, headline, body):
    """One small news card; text is wrapped to the card, never over it."""
    draw.rectangle([x, y, x + w, y + h], outline=(190, 184, 170), width=1)
    draw.line([x, y, x + w, y], fill=tag_colour, width=4)
    tx, ty = x + 14, y + 12
    tag_f = font(SANS_B, 14)
    draw.text((tx, ty), tag, font=tag_f, fill=tag_colour)
    ty += 22
    head_f = font(SERIF_B, 18)
    for line in wrap(draw, headline, head_f, w - 28)[:2]:
        draw.text((tx, ty), line, font=head_f, fill=INK)
        ty += 22
    ty += 2
    body_f = font(SANS, 14)
    for line in wrap(draw, body, body_f, w - 28)[:3]:
        draw.text((tx, ty), line, font=body_f, fill=(52, 56, 64))
        ty += 17


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    # ---- Masthead -------------------------------------------------
    centre(d, 26, "THE WORLD", font(SERIF_B, 70))
    centre(d, 104, "SATURDAY, 28 NOVEMBER 2026", font(SANS_B, 21))
    centre(d, 132, "THE DAY'S WORLD NEWS  —  IN ONE PICTURE",
           font(SANS, 15), fill=GREY)
    d.line([MARGIN, 158, W - MARGIN, 158], fill=RULE, width=2)
    d.line([MARGIN, 162, W - MARGIN, 162], fill=RULE, width=1)

    # ---- Lead story ----------------------------------------------
    lead_y = 176
    panel = draw_kunar_panel()
    img.paste(panel, (MARGIN, lead_y))
    # Caption under the art, inside the lead column.
    cap_f = font(SANS, 13)
    caption = ("Dust rises beside a school in Asadabad, Kunar, after "
               "a depot blast on Saturday morning.")
    para(d, MARGIN, lead_y + 372 + 8, caption, cap_f, 506,
         fill=GREY, leading=17)

    rx = 566
    rw = W - MARGIN - rx  # 422
    y = lead_y + 2
    d.text((rx, y), "KUNAR  •  AFGHANISTAN", font=font(SANS_B, 16),
           fill=RED)
    y += 30
    head_f = font(SERIF_B, 44)
    for line in ["BLAST BESIDE", "A SCHOOL"]:
        d.text((rx, y), line, font=head_f, fill=INK)
        y += 52
    y += 4
    d.text((rx, y), "Seven students killed in Kunar blast",
           font=font(SERIF_B, 20), fill=NAVY)
    y += 32
    body = ("An explosion at a depot storing mining explosives beside "
            "a middle school in Asadabad, Kunar, killed seven students "
            "on Saturday morning and injured up to 99 people. Officials "
            "blame negligence at the depot; the toll may rise.")
    y = para(d, rx, y, body, font(SANS, 15), rw, leading=20)
    y += 6
    d.line([rx, y, W - MARGIN, y], fill=(190, 184, 170), width=1)
    y += 8
    crew = ("The blast struck at about 10 a.m. local time in the "
            "Andarsir area; the injured were taken to hospitals in "
            "Kunar and Nangarhar.")
    para(d, rx, y, crew, font(SANS, 13), rw, fill=GREY, leading=18)

    # ---- The rest of the day --------------------------------------
    sec_y = 596
    d.line([MARGIN, sec_y, 380, sec_y], fill=RULE, width=1)
    d.line([644, sec_y, W - MARGIN, sec_y], fill=RULE, width=1)
    centre(d, sec_y - 11, "THE REST OF THE DAY", font(SANS_B, 16))

    cards = [
        ("UKRAINE", RED,
         "Russia claims record 1,246 drones downed",
         "Moscow says it downed 1,246 Ukrainian drones overnight; "
         "Kyiv offered a Black Sea ceasefire."),
        ("TAIWAN", NAVY_LIGHT,
         "Taiwan votes as China sends warplanes",
         "Taiwan held local elections in 22 cities and counties, with "
         "a nuclear vote, as China sent 33 warplanes."),
        ("VICTORIA", NAVY_LIGHT,
         "Labor loses Victoria after 12 years",
         "Australia's conservatives won a landslide in Victoria; Jess "
         "Wilson becomes the first female premier."),
        ("GAZA", RED,
         "Israeli strike kills two MSF staff in Gaza",
         "Two Médecins Sans Frontières staff were killed outside a "
         "clinic in Gaza City late on Friday, MSF said."),
        ("RIYADH", NAVY_LIGHT,
         "Saudi air defences down Houthi missile",
         "Saudi defences downed a Houthi cruise missile aimed at "
         "Riyadh — the third weapon type fired in 72 hours."),
        ("NEW YORK", (150, 110, 20),
         "Macy's 100th parade finally steps off",
         "After the first weather postponement in its history, the "
         "100th Macy's parade marched in New York on Saturday."),
    ]
    cw = 304
    ch = 132
    gap = 20
    gx, gy = MARGIN, 622
    for i, (tag, colour, headline, body) in enumerate(cards):
        cx = gx + (i % 3) * (cw + gap)
        cy = gy + (i // 3) * (ch + 10)
        story_card(d, cx, cy, cw, ch, tag, colour, headline, body)

    # ---- Ticker ----------------------------------------------------
    ty = 908  # band top; grid row 2 ends at 896
    d.rectangle([MARGIN, ty, W - MARGIN, ty + 66], fill=NAVY)
    d.text((MARGIN + 18, ty + 8), "ALSO TODAY",
           font=font(SANS_B, 15), fill=GOLD)
    tick_f = font(SANS, 15)
    d.text((MARGIN + 18, ty + 30),
           "Germany passes record €556bn budget  •  Spain votes Sunday, "
           "right leads polls",
           font=tick_f, fill=WHITE)
    d.text((MARGIN + 18, ty + 48),
           "Kenya cult leader guilty over 123 deaths  •  Peru helicopter "
           "crash kills eight",
           font=tick_f, fill=(200, 210, 225))

    # ---- Credit line ------------------------------------------------
    centre(d, 982, "Sources: Reuters, AP, MSF and the "
           "28 November morning editions.",
           font(SANS, 12), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
