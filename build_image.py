"""Render the news-image-20261128 front page (1024x1024 PNG).

Run locally with:  python3 build_image.py
Writes entry.png next to this file. Pillow is used at build time only;
the shipped entrypoint (main.py) is stdlib-only and just copies the
rendered file. No network, no clock, no randomness at render time, so
re-runs are byte-identical.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
EDGE = 34          # page margin
FRAME = 12         # outer frame inset

PAPER = (250, 246, 238)
INK = (22, 25, 32)
NAVY = (16, 32, 58)
NAVY_SOFT = (30, 60, 98)
RED = (178, 30, 42)
GOLD = (198, 152, 58)
GREY = (92, 94, 98)
FAINT = (188, 182, 168)
WHITE = (255, 255, 255)
DUSK = (232, 178, 120)
HILL = (88, 74, 66)
HILL_FAR = (122, 106, 94)
GROUND = (74, 92, 58)
FLAME = (255, 138, 38)
FLAME_CORE = (255, 212, 92)
EMBER = (214, 64, 28)
SMOKE = (84, 82, 88)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(draw, text, fnt, width):
    """Greedy word wrap; every returned line fits inside `width`."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        elif current:
            out.append(current)
            current = word
        else:
            out.append(word)
            current = ""
    if current:
        out.append(current)
    return out


def block(draw, x, y, text, fnt, width, fill=INK, gap=None):
    """Draw wrapped text; return the y just below the last line."""
    gap = gap if gap is not None else int(fnt.size * 1.3)
    for line in wrap_text(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += gap
    return y


def centred(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE_W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def lead_art():
    """Lead illustration, drawn on its own panel.

    Late afternoon in the Kunar valley: ridges behind a white
    middle school, a small depot shed beside it, and a blast
    bursting from the shed with smoke rising over the roofline.
    Everything is clipped to the panel, so nothing spills out.
    """
    pw, ph = 500, 352
    panel = Image.new("RGB", (pw, ph), DUSK)
    d = ImageDraw.Draw(panel)

    # Dusk sky in three bands, pale at the horizon.
    d.rectangle([0, 0, pw, 120], fill=(226, 148, 96))
    d.rectangle([0, 120, pw, 200], fill=DUSK)
    d.rectangle([0, 200, pw, 252], fill=(238, 196, 138))

    # Sun low over the far ridge.
    d.ellipse([388, 128, 448, 188], fill=(255, 226, 150))
    d.ellipse([404, 144, 432, 172], fill=(255, 240, 190))

    # Far ridge, then the nearer ridge.
    d.polygon([(0, 252), (90, 168), (180, 238), (268, 150),
               (360, 236), (440, 178), (pw, 240), (pw, 252)],
              fill=HILL_FAR)
    d.polygon([(0, 252), (70, 208), (150, 246), (250, 200),
               (330, 248), (420, 206), (pw, 246), (pw, 252)],
              fill=HILL)

    # Valley floor.
    d.rectangle([0, 252, pw, ph], fill=GROUND)
    d.rectangle([0, 252, pw, 258], fill=(96, 116, 72))

    # The middle school: white walls, green roof, six windows,
    # a door, and a small flag on a pole.
    sx, sy = 250, 252
    d.polygon([(sx, sy - 66), (sx + 34, sy - 92), (sx + 176, sy - 92),
               (sx + 210, sy - 66)], fill=(38, 96, 58))
    d.rectangle([sx, sy - 66, sx + 210, sy], fill=(244, 240, 228))
    d.rectangle([sx, sy - 66, sx + 210, sy - 58], fill=(214, 206, 188))
    for wx in (sx + 18, sx + 58, sx + 98, sx + 138, sx + 172):
        d.rectangle([wx, sy - 48, wx + 22, sy - 18],
                    fill=(52, 78, 108))
    d.rectangle([sx + 92, sy - 30, sx + 118, sy], fill=(96, 60, 32))
    d.line([sx + 196, sy - 92, sx + 196, sy - 132], fill=INK, width=3)
    d.polygon([(sx + 196, sy - 132), (sx + 228, sy - 124),
               (sx + 196, sy - 116)], fill=RED)

    # The depot shed beside the school, half-hidden by the blast.
    dx0, dy0 = 84, 252
    d.rectangle([dx0, dy0 - 52, dx0 + 108, dy0], fill=(150, 116, 78))
    d.polygon([(dx0 - 8, dy0 - 52), (dx0 + 54, dy0 - 82),
               (dx0 + 116, dy0 - 52)], fill=(110, 78, 52))
    d.rectangle([dx0 + 40, dy0 - 28, dx0 + 68, dy0], fill=(70, 48, 32))

    # Blast bursting from the shed: jagged spikes, then hot core.
    bx, by = 138, 196
    spikes = [(-78, -18), (74, -44), (-58, 40), (70, 44), (-6, -84),
              (-86, 10), (84, 6), (-30, -76), (34, 74), (-70, -52),
              (58, -66)]
    for sxp, syp in spikes:
        d.polygon([(bx, by), (bx + sxp, by + syp),
                   (bx + sxp // 4, by + syp // 4)], fill=FLAME)
    for radius, colour in [(46, EMBER), (32, FLAME), (18, FLAME_CORE)]:
        d.ellipse([bx - radius, by - radius, bx + radius, by + radius],
                  fill=colour)
    # Sparks thrown clear of the burst.
    for px, py, pr in [(52, 128, 4), (216, 118, 3), (238, 168, 4),
                       (66, 224, 3), (196, 232, 3), (30, 168, 3)]:
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=FLAME_CORE)

    # Smoke plume curling up from the blast, clear of the school.
    for cx, cy, cr in [(150, 128, 26), (128, 92, 32), (156, 58, 30),
                       (132, 26, 24)]:
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=SMOKE)

    # Scattered debris on the valley floor.
    for px, py in [(40, 292), (96, 312), (210, 300), (300, 316),
                   (420, 296), (470, 322)]:
        d.rectangle([px, py, px + 12, py + 5], fill=(52, 44, 38))

    d.rectangle([0, 0, pw - 1, ph - 1], outline=INK, width=3)
    return panel


def card(draw, x, y, w, h, tag, colour, headline, body):
    """One secondary-story card; all text wrapped inside the card."""
    draw.rectangle([x, y, x + w, y + h], outline=FAINT, width=1)
    draw.line([x, y, x + w, y], fill=colour, width=4)
    tx, ty = x + 14, y + 12
    draw.text((tx, ty), tag, font=load(SANS_BOLD, 14), fill=colour)
    ty += 22
    head = load(SERIF_BOLD, 17)
    for line in wrap_text(draw, headline, head, w - 28)[:2]:
        draw.text((tx, ty), line, font=head, fill=INK)
        ty += 21
    ty += 3
    body_f = load(SANS, 13)
    for line in wrap_text(draw, body, body_f, w - 28)[:3]:
        draw.text((tx, ty), line, font=body_f, fill=(54, 58, 66))
        ty += 16


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(page)

    d.rectangle([FRAME, FRAME, PAGE_W - FRAME - 1, PAGE_H - FRAME - 1],
                outline=INK, width=2)

    # ---- Masthead --------------------------------------------------
    centred(d, 24, "THE WORLD", load(SERIF_BOLD, 66))
    centred(d, 102, "SATURDAY, 28 NOVEMBER 2026", load(SANS_BOLD, 20))
    centred(d, 130, "THE DAY'S WORLD NEWS  —  IN ONE PICTURE",
            load(SANS, 14), fill=GREY)
    d.line([EDGE, 154, PAGE_W - EDGE, 154], fill=INK, width=2)
    d.line([EDGE, 158, PAGE_W - EDGE, 158], fill=INK, width=1)

    # ---- Lead story ------------------------------------------------
    lead_y = 172
    page.paste(lead_art(), (EDGE, lead_y))
    caption = ("The blast burst from a depot shed beside the middle "
               "school in Asadabad, Kunar province.")
    block(d, EDGE, lead_y + 352 + 8, caption, load(SANS, 12),
          500, fill=GREY, gap=16)

    rx = 562
    rw = PAGE_W - EDGE - rx
    y = lead_y + 2
    d.text((rx, y), "KUNAR, AFGHANISTAN", font=load(SANS_BOLD, 15),
           fill=RED)
    y += 28
    head = load(SERIF_BOLD, 40)
    for line in ["BLAST BESIDE", "SCHOOL KILLS", "SEVEN PUPILS"]:
        d.text((rx, y), line, font=head, fill=INK)
        y += 48
    y += 6
    y = block(d, rx, y, "Up to 99 hurt as depot blast hits a middle "
              "school in Asadabad", load(SERIF_BOLD, 19), rw,
              fill=NAVY, gap=24)
    y += 6
    y = block(d, rx, y, "An explosion at a mining-explosives depot "
              "beside a middle school in Asadabad killed seven "
              "students and injured as many as 99, in the day's "
              "deadliest single incident.", load(SANS, 15), rw, gap=20)
    y += 8
    d.line([rx, y, PAGE_W - EDGE, y], fill=FAINT, width=1)
    y += 8
    block(d, rx, y, "Reuters and Al Jazeera reported the blast on "
          "Saturday; the wounded were taken to hospitals in Kunar "
          "province.", load(SANS, 13), rw, fill=GREY, gap=17)

    # ---- The rest of the day ---------------------------------------
    sec_y = 596
    d.line([EDGE, sec_y, 384, sec_y], fill=INK, width=1)
    d.line([640, sec_y, PAGE_W - EDGE, sec_y], fill=INK, width=1)
    centred(d, sec_y - 11, "THE REST OF THE DAY", load(SANS_BOLD, 16))

    stories = [
        ("UKRAINE", RED,
         "Russia claims record 1,246 drones downed",
         "Moscow said it shot down 1,246 Ukrainian drones overnight; "
         "Kyiv offered a Black Sea ceasefire."),
        ("TAIWAN", NAVY_SOFT,
         "Taiwan votes as China sends 33 warplanes",
         "Local elections in 22 cities and counties, plus a nuclear "
         "referendum, as Beijing flew 33 warplanes near the island."),
        ("VICTORIA", NAVY_SOFT,
         "Landslide ends 12 years of Labor in Victoria",
         "Conservatives swept to power in Australia's Victoria; Jess "
         "Wilson becomes the state's first female premier."),
        ("GAZA", RED,
         "Israeli strike kills two MSF staff in Gaza",
         "Two M\u00e9decins Sans Fronti\u00e8res staff were killed "
         "outside a Gaza City clinic, the aid group said."),
        ("RIYADH", (150, 110, 20),
         "Saudi defences down Houthi missile",
         "Saudi air defences intercepted a Houthi cruise missile aimed "
         "at the capital, Riyadh, officials said."),
        ("NEW YORK", NAVY_SOFT,
         "Macy's 100th parade marches at last",
         "The centenary parade marched on Saturday after its first-ever "
         "weather postponement \u2014 a day late."),
    ]
    cw, ch, gap = 304, 128, 22
    for i, (tag, colour, headline, body) in enumerate(stories):
        cx = EDGE + (i % 3) * (cw + gap)
        cy = 620 + (i // 3) * (ch + 10)
        card(d, cx, cy, cw, ch, tag, colour, headline, body)

    # ---- Ticker -----------------------------------------------------
    ty = 900
    d.rectangle([EDGE, ty, PAGE_W - EDGE, ty + 64], fill=NAVY)
    d.text((EDGE + 18, ty + 8), "ALSO TODAY",
           font=load(SANS_BOLD, 14), fill=GOLD)
    tick = load(SANS, 14)
    d.text((EDGE + 18, ty + 28),
           "Germany passes record \u20ac556bn budget  \u2022  Spain votes "
           "Sunday, right leads polls",
           font=tick, fill=WHITE)
    d.text((EDGE + 18, ty + 46),
           "Kenya cult leader guilty over 123 deaths  \u2022  Peru "
           "helicopter crash kills eight",
           font=tick, fill=(202, 212, 226))

    # ---- Credit line -------------------------------------------------
    centred(d, 976, "Sources: Reuters, Al Jazeera, BBC and the "
            "28 November wires.", load(SANS, 12), fill=GREY)

    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
