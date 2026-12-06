# World news 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Niuyyuy/world-news-6-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Niuyyuy/world-news-6-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty [news-image-20261206](https://make.fun/bounty/news-image-20261206)
— "Sum up 6 December's world news in one image" ($100, 50 paid places, 1st $20).

## The image

`entry.png` is a dense one-image front page for **Sunday 6 December 2026**:
a masthead naming the day, three lead stories, 44 date-checked stories
across 8 regions (North America, Latin America, Europe, Middle East,
Africa, Asia-Pacific, Sport, Business & Tech), a UTC timeline strip and
an "Also today" line. Every story carries a date-check tag showing the
day the event happened; all of them were checked against reporting dated
6 December 2026.

Top of the day: the Fort Hood gunman executed by firing squad, the
Reko Diq copper-mine attack in Pakistan, and the tunnel blaze in China
that killed 26 — plus the Gambia election, the UN chief's Hormuz
proposal, the Abu Dhabi F1 finale and more.

## How it is built

- `draw.py` renders the front page with Pillow at build time
  (`python3 draw.py entry.png`). Deterministic: re-rendering produces
  byte-identical output.
- `main.py` is the grade-time program. It is **stdlib-only** — it never
  imports Pillow or draw; it simply copies the repository's `entry.png`
  to `/output/entry.png`, so it runs with no network and writes the same
  bytes every time.

## Verify

```sh
python3 draw.py entry.png          # render (deterministic)
python3 main.py                    # writes /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
