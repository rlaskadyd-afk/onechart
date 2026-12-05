# onechart

Render scripts and sample cards for **onechart**, an X data-chart account run as [@n3wyork_kim](https://x.com/n3wyork_kim).

onechart publishes dense, sourced data visuals — usually one card per trending topic, built the same day. The account is English-first. When the same topic is also trending in Korea or Japan, the same research is rendered again in Korean and/or Japanese so more readers can engage. A solo creator in Gwangju, South Korea runs the project with a small team of Grok Bots. Every figure on a card is traced to a named source, and **nothing is posted automatically**: the human owner reviews each draft and posts it by hand.

- X profile: [https://x.com/n3wyork_kim](https://x.com/n3wyork_kim)
- Portfolio page: [onechart × Grok Bot](https://cursor.com/canvas/store-d98e54af-93c0-4e35-bff1-efce798c7174/7d13a122-b434-42af-939e-28e6556db3bc)

## What's in this repo

This is a cleaned snapshot of the working render tree, not the full production folder. Videos, browser research scrapes, caches, and large supporting datasets (for example country-flag packs used in motion graphics) are left out.

| Path | Contents |
| --- | --- |
| `src/` | Shared drawing helpers (`xl.py`, `xc.py`) and most per-card render scripts |
| `src/xl.py` | Common canvas, typography, colors, footnotes, and the single bottom-right `@n3wyork_kim` watermark |
| `work-*`, `quad/`, `regrets/`, and top-level `sim_*.py` / `make_*.py` | Additional card and short-video renderers |
| `examples/` | 12 representative still cards, chosen to show different formats and languages |
| `nflx_data/`, `src/yen_data/`, and a few `.json` / `.csv` files | Small public data files needed by bundled scripts |

### Counts verified from the working archive (5 December 2026, Asia/Seoul)

These numbers were counted from the production folder, not estimated.

- **129** Python files in the working archive (all `*.py`, excluding `__pycache__`).
- Of those, **2** are shared libraries (`src/xl.py`, `src/xc.py`), **112** are render scripts (still cards, puzzles, profile artwork, or short data videos), and **15** are data-prep or helper modules.
- Two operational utilities were not copied here (`src/fix_topics.py` and a local post-metrics helper).
- **136** numbered card files exist (`infographic-1.png` through `infographic-136.png`, no gaps), plus **3** lettered variants (`1b`, `2b`, `4b`) and **4** named one-offs, for **143** `infographic-*.png` files in total.
- **110** of those 143 files are unique images. **30** numbered IDs are identical placeholder frames (unused or retried slots), and **5** further IDs share one other image.
- The visual format library used to pick a layout for each topic has **13** skills (7 still-image formats and 6 short-video formats). This repo focuses on the still-image renderers; the video scripts are included, but the MP4 outputs are not.

## How a card gets made

A coordinator bot is the only teammate the owner talks to. It routes work and checks the numbers before anything is delivered.

1. **Trend scouting.** Live X trends are pulled for the United States, South Korea, and Japan together. Politics, NFL / American football, and weather are skipped.
2. **Map Bot** researches the topic from named public sources, chooses the single best visual format for that story, and renders the card in Python (Pillow and/or HTML laid out in headless Chrome at 2×). If the topic also trends in Korea or Japan, it renders a localized version from the same data.
3. **A reply bot** writes the X copy in the language of the card: a short reply aimed at a large related post, a standalone timeline post, and prepared replies for likely comments (English, Korean, and/or Japanese).
4. **X Post Reviewer** is used for a deeper pass on the two or three daily standalone posts, scoring the draft against ranking signals in X's open-source ranking code.
5. **Algorithm Update Tracker** watches the [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) repository for changes that affect how posts are ranked.
6. The coordinator checks that every figure in the copy matches the chart, then sends the draft to the owner.
7. **The human approves and posts everything.**

## Visual formats

Each topic uses one format from a 13-skill library, chosen for the shape of the story rather than rotated on a schedule:

1. Proportional treemap / hero comparison
2. Money-flow / Sankey breakdown
3. 2D quadrant scatter map
4. Tiered Top-N grid, high-density comparison table, or calendar heatmap
5. Annotated line or area chart with callout bubbles
6. Stark dark minimal stat card
7. Data map with a twist
8. 5-second static “spot the hidden one” puzzle video
9. Asset / stock cumulative-return race video
10. 4-quadrant timeline + zoom-in country motion video
11. Monthly DCA vs. subscription animated line chart
12. Bouncing-ball suspense simulation (photo-finish showdown)
13. Labeled log-scale scatter with a ranked legend column

The twelve stills in `examples/` cover money-flow, a hero comparison, annotated line and column charts, 2D quadrants, and dense grids, including the same topic rendered in English, Korean, and Japanese.

## Example gallery

![Tesla Q3 2026 money-flow: every $100 the company made](examples/infographic-64.png)

Tesla Q3 2026 — every $100 the company made (money-flow / Sankey). `infographic-64.png`

![One Piece has outsold Dragon Ball and Naruto combined](examples/infographic-90.png)

One Piece has outsold Dragon Ball and Naruto combined (hero comparison). `infographic-90.png`

![Bitcoin bear markets lined up](examples/infographic-106.png)

Bitcoin bear markets lined up: down 54% versus past −77% and −84% cycles (annotated chart). `infographic-106.png`

![LeBron at 42, points per game by season age](examples/infographic-120.png)

LeBron at 42 — points per game by season age against six long-career scorers (annotated line). `infographic-120.png`

![MLB lockout payroll cap and floor scatter](examples/infographic-128.png)

MLB lockout — proposed payroll cap and floor against every team's 2026 payroll and wins (2D quadrant). `infographic-128.png`

![Wembanyama vs every NBA MVP season](examples/infographic-129.png)

Wembanyama versus every MVP season, points and blocks per game (dark 2D quadrant). `infographic-129.png`

![Gamer Age Decoder, English](examples/infographic-130.png)

Gamer Age Decoder — which games were out when you turned 12? 156 games, 13 franchises (English grid). `infographic-130.png`

![Gamer Age Decoder, Korean](examples/infographic-131.png)

The same Gamer Age Decoder data, Korean labels. `infographic-131.png`

![Gamer Age Decoder, Japanese](examples/infographic-132.png)

The same Gamer Age Decoder data, Japanese labels. `infographic-132.png`

![Win Variation career grid, English](examples/infographic-134.png)

Win Variation — all 23 races of the racehorse behind an Umamusume character (English career grid). `infographic-134.png`

![Win Variation career grid, Japanese](examples/infographic-135.png)

The same Win Variation career card, Japanese labels. `infographic-135.png`

![2026 year-end K-pop grand prize matrix, Korean](examples/infographic-136.png)

2026 year-end K-pop grand prizes (대상) across four award shows (Korean matrix). `infographic-136.png`

## How to run a script

You need Python 3.10+, the packages in `requirements.txt`, and **Noto Sans CJK** (Debian/Ubuntu: `fonts-noto-cjk`) at the usual path `/usr/share/fonts/opentype/noto/`. A few Korean layouts also look for [Pretendard](https://github.com/orioncactus/pretendard) in `~/.fonts/pret/` (or set `ONECHART_FONTS` to that folder). Some HTML cards also load Oswald, Archivo Black, or Gothic A1 from `/usr/share/fonts/truetype/sand-box/google/` (paths from the original render box; install those fonts or adjust the paths). Cards built from HTML also need **Google Chrome** or Chromium on `PATH`. Video scripts need **ffmpeg**.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Pillow card that writes a PNG (example: the Win Variation career grid)
python3 src/win-variation/render.py

# Shared helpers live in src/. Scripts that import xl / xc already add that folder to sys.path.
# You can also run:

PYTHONPATH=src python3 src/spacefirsts.py
```

By default, scripts resolve the repo root from their own file path. To override it, set `ONECHART_ROOT`. Many cards still write a numbered `infographic-N.png` into that root (or into `src/` as a draft). Output paths were rewritten from a private working directory; they are ordinary paths inside this repo, not a required layout.

Some simulation / data-prep scripts expect extra datasets that are **not** bundled here (for example fertility, coffee-alcohol, and sunshine-happiness flag packs). Those scripts are included so the renderer is visible, but they will not run without their data directories.

## License

MIT License. Copyright (c) 2026 onechart.

The render code and the onechart card layouts in `examples/` are released under that license. Underlying facts come from the public sources named on each card (company filings, official statistics, Wikipedia, sports references, and similar). Third-party names, titles, and trademarks remain the property of their owners. This repo is a portfolio of original data visualizations, not a dump of anyone else's artwork.
