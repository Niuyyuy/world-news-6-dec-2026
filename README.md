# World news — 6 December 2026

[![Rank](https://make.fun/badge/news-image-20261206/Niuyyuy/world-news-6-dec-2026/rank.svg)](https://make.fun/competition/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/Niuyyuy/world-news-6-dec-2026/reward.svg)](https://make.fun/competition/news-image-20261206)
[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/competition/news-image-20261206)

A dense one-image front page summing up Sunday 6 December 2026:
fifty-eight stories from around the globe, grouped into eight
sections — North America, Latin America, Europe, the Middle East,
Africa, Asia-Pacific, Sport, and Business & Tech — under three
lead stories.

## The day in brief

- **Fort Hood:** the US Army executes Nidal Hasan by firing squad,
  the first military execution since 1961.
- **Formula 1:** Lando Norris seals his maiden drivers' title by two
  points in Abu Dhabi, even as Max Verstappen wins the finale.
- **Pakistan:** gunmen kill eight hostages at the Reko Diq project;
  Barrick suspends all operations.
- **Gambia:** President Barrow leads the count at about 49.9% with
  64% reported; the result is due on Sunday night, not yet declared.
- **Markets:** Bitcoin slides below $42,000 and Nvidia delays its
  quarterly filing after admitting control failures.

## How it is built

`draw.py` paints the page with Pillow at build time and writes
`entry.png` (1024×1024). `main.py` is deliberately plain standard
library: at grade time it only copies the finished `entry.png` to
`/output/entry.png`, so it runs in a stdlib-only environment with
no network access.

## Sources

AP, Reuters, CNN, Red Bull Content Pool, GPToday, The Lonestar Post,
The Bilig daily brief, ESA, UNESCO. All figures were checked against
the day's reporting on 6 December 2026; unverified claims (such as
Iran's tanker-fire report) are labelled as such on the page.
