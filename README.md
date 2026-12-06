# THE WORLD TODAY — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bangfadli121-arch/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bangfadli121-arch/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page newspaper front page summing up 6 December 2026's world news
in a single 1024×1024 image, rendered deterministically with Python +
Pillow. No network, no clock, no randomness — running `main.py` twice
produces a byte-identical `entry.png`.

## The stories

**Lead — Fort Hood gunman executed by firing squad.**
Nidal Hasan, 56, the former Army major who killed 13 people in the 2009
Fort Hood shooting, was executed by a 14-soldier firing squad on Saturday
5 December 2026 — the first U.S. military firing squad since WWII and the
first court-martial execution since 1961. Pronounced dead 1:17 p.m. CST.
*Sources: Associated Press, CNN, The Wall Street Journal, U.S. Army.*

**Also in this edition:**

| Story | Source |
|---|---|
| Eight hostages killed in militant attack on Barrick's Reko Diq mine, Pakistan | BBC News, Reuters, Associated Press |
| Tunnel fire kills 26 in Fujian, China | CCTV, Global Times |
| MI6 chief: over 600,000 Russian troops killed in Ukraine | Associated Press (Doha Forum) |
| Trump names Mike Waltz White House press secretary | BBC News |
| John Bolton jailed for six months over classified material | BBC News |
| U.S. economy sheds 6,000 jobs in November | CNN |
| Saudi-led coalition strikes Houthis after threats to Riyadh | Reuters / Associated Press |
| Cuba condemns leaflet drop over Havana | BBC News |
| Christine Lagarde elected chair of the World Economic Forum | World Economic Forum |

## Run it

```bash
python3 main.py            # renders entry.png, copies it to $MAKEFUN_OUTPUT_DIR
```

`main.py` is stdlib-only; `build.py` needs Pillow (`pip install pillow`).
Output: `entry.png`, 1024×1024, deterministic (identical SHA-256 across runs).

## Files

- `entry.png` — the front page
- `build.py` — the deterministic Pillow renderer
- `main.py` — harness entry point (runs the builder, copies the PNG)
