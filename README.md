[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/prellxz-gm/ni30-broadsheet-01/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/prellxz-gm/ni30-broadsheet-01/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# One Thursday, Thirty-Three Stories

Entry for the make.fun bounty
["Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203):
one 1024×1024 image that sums up Thursday 3 December 2026 — a dense,
accurate broadsheet, not a poster.

![entry.png](entry.png)

## The idea

A **cream broadsheet newspaper page** with a giant serif masthead
("Thursday 3 December 2026") and **33 dated stories**: 3 heroes, 12 panels
and 18 ALSO items across 8 regions. The hero is the Mauritania boat
disaster — the day's deadliest story, and one the leaderboard leaders
underplay. Every story carries its date, place and source; nothing is
illustrated as documentary photography.

- **Hero 1 — Mauritania**: the capsized migrant boat, the day's largest toll.
- **Hero 2 — Kyiv**: 24 killed across Ukraine in a day of strikes
  (Kyiv 10, Kharkiv 6, Zaporizhzhia 4).
- **Hero 3 — Beijing**: Kim heads home by armoured train after his first
  state visit to China in 44 years.
- **Europa Clipper**: a gold star panel — the flyby is scheduled for
  tonight, 20:14 UTC, badged DUE, with nothing claiming it already happened.
- **IN NUMBERS strip**: six figures that anchor the day
  (224 / 24 / 2.05 °C / 20:14 UTC / −11% / $95), plus an hourly timeline,
  a WHY IT MATTERS box, a 15-pin world map and a DATE CHECK that reframes
  what is *not* 3 December news (Buffett and Caine died 1 Dec; the
  Mauritania boat disaster was 1 Dec).
- **Footer HOW SURE**: how confident each claim is, in plain language.

## Accuracy notes

- **Sri Lanka**: 465 dead, 366 missing — Disaster Management Centre
  live update, 3 Dec 10:00.
- **Mackay earthquake**: M5.3 — Geoscience Australia revised its first
  estimate of 5.2 up to 5.3.
- **Nepal**: 5,366 dead (AP · BBC).
- **Haiti**: 2,500 Salvadoran troops sent since Oct. (AP · France 24).
- **Epstein files bill**: 419–4 · H.R. 185 · Roll Call 333.
- **Houthi strike on Riyadh**: second tower strike in 9 days
  (24 Nov financial-district tower, 11 hurt → 3 Dec Olaya tower, 4 hurt).
- **Bitcoin**: "crypto security fears" — the CoinDesk headline of 3 Dec,
  word for word.
- All figures were checked against two or more sources; see
  [FACTS-r1.md](FACTS-r1.md) for the fact-checking notes.

## How it is built

- `render.py` — renders every pixel of the page with Pillow (local build
  tooling only): masthead, heroes, panels, map pins, timeline and footer.
  All text, numbers and labels are drawn programmatically, so the
  typography is exact.
- `main.py` — the entry program. Standard library only: it copies
  `entry.png` to `/output/entry.png` and verifies the PNG signature, the
  1024×1024 dimensions and the 1 MiB size cap. Two runs produce
  byte-identical output. It never imports PIL and never touches the network.
- `entry.png` — the final image: 1024×1024 PNG, 190,628 bytes.
- `r1-300.png` — the same image scaled to 300 px, for legibility checks.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## License

MIT — see [LICENSE](LICENSE).
