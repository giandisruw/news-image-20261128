# THE WORLD — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![Rank](https://make.fun/badge/news-image-20261128/giandisruw/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![Reward](https://make.fun/badge/news-image-20261128/giandisruw/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Built for the [make.fun](https://make.fun/bounty/news-image-20261128) bounty
`news-image-20261128` — "Sum up 28 November's world news in one image".

## The image

A one-page newspaper front page for Saturday 28 November 2026,
drawn by a Python program (Pillow, build time only).

The front page leads with the blast in Kunar, Afghanistan: an
explosion at a mining-explosives depot beside a middle school in
Asadabad killed seven students and injured up to 99. The lead
illustration shows the Kunar valley at dusk — ridges behind a
white schoolhouse, a depot shed beside it, and the blast bursting
from the shed with smoke rising over the roofline.

Below it, six more stories from the day:

- **Ukraine** — Russia claims a record 1,246 drones downed
  overnight; Kyiv offered a Black Sea ceasefire.
- **Taiwan** — local elections in 22 cities and counties, plus a
  nuclear referendum, as China sent 33 warplanes near the island.
- **Victoria** — a conservative landslide ends 12 years of Labor;
  Jess Wilson becomes the state's first female premier.
- **Gaza** — an Israeli strike killed two MSF staff outside a
  Gaza City clinic.
- **Riyadh** — Saudi defences downed a Houthi cruise missile
  aimed at the capital.
- **New York** — Macy's 100th parade marched on Saturday, after
  the first weather postponement in its history.

A dark ticker at the foot carries Germany's record €556bn budget,
Spain voting on Sunday with the right leading the polls, a Kenyan
cult leader found guilty over 123 deaths, and a helicopter crash
in Peru that killed eight.

## How it works

`build_image.py` renders the front page to `entry.png`
(1024×1024 PNG, well under the 1 MiB limit) with all text wrapped
to its column, so nothing overlaps or is cut off. The lead
illustration is drawn on a panel of its own, so the blast, the
smoke and the ridges are clipped to the panel and cannot spill
onto the caption or the stories below. No network, no clock, no
randomness at render time, so re-runs are byte-identical.

`main.py` is the entrypoint: standard library only, it checks the
bundled `entry.png` is a real PNG under the 1 MiB limit and copies
it to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`),
printing its size and sha256. Running it twice writes
byte-identical output.

To re-render the image locally:

```sh
python3 build_image.py
```

To test the entrypoint:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The rendered image was checked visually: every headline and
caption is legible, nothing overlaps, and the page fits its
1024×1024 frame.

## Files

- `main.py` — entrypoint: copies the bundled `entry.png` to the output directory (stdlib only)
- `build_image.py` — the drawing code and all story text (Pillow, build time only)
- `entry.png` — the rendered front page
- `NOTES.md` — research notes: every story with its sources
- `README.md` — this file
- `LICENSE` — MIT licence
- `.makefun/owner.json` — claim file naming the payout wallet
