# The World in One Page — Saturday, 5 December 2026: Kim Ends China Visit, Kyiv Hit, Bitcoin Below $50,000 — 40 stories, 10 regions, 2 illustrations

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/xiaoli-fff/news-image-20261205-v2/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/xiaoli-fff/news-image-20261205-v2/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**40 stories · 10 regions · world map + numbered pins · UTC timeline · trust legend · illustrated**

One newspaper front page summing up Saturday, 5 December 2026 — forty real,
dated stories from ten regions, drawn as a single 1024×1024 image. This is
v2: rebuilt after the full day ended, so it covers the afternoon and evening
UTC events v1 (built on the morning of 5 December) could not have known, and
corrects v1's Kyiv casualty figure.

## What is on the page

- **Lead story:** Kim Jong Un ends his first state visit to China in 44
  years after talks with Xi Jinping, with a richer drawn illustration strip
  (red sun with rays, clouds, birds, two-tier gate with lanterns and flags,
  four-car armoured train with smoke) and three fact chips.
- **Second picture:** the World Chess Championship Game 9 draw — Gukesh
  goes all-in with the Modern Defence (1...g6), Sindarov misses the win in
  time trouble, draw in 41 moves, and the challenger still leads 5.5–3.5 —
  drawn as a larger chess board in a mid-game position.
- **World map:** a schematic map with 10 numbered red pins marking the
  day's key locations — Beijing, Kyiv, Fujairah, New Delhi, Fort Hood,
  Montevideo, Banjul, Wairarapa, Geneva and Hong Kong — with a key naming
  each place and what happened there.
- **UTC timeline:** the whole day, 00:00–24:00 UTC, with ten event ticks
  from Lula's Mercosur warning at 00:09 to Brentford holding Manchester
  City at 21:50.
- **40 dated stories:** four per region (Middle East, Europe, Asia, India,
  USA, Latin America, Africa, Oceania, Tech, Sport). Every story shows its
  date (5 Dec 2026) and UTC time, a small pictogram, and a trust mark:
  ● confirmed by 2+ wires, ◐ one source, ○ unconfirmed claim.
- **Footer:** the trust-mark legend and the wire sources used.

## Run it

```sh
python3 main.py            # writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
python3 draw_frontpage.py  # re-render entry.png from scratch (deterministic)
```

`main.py` only copies the image baked into this repo; it needs no network
and produces identical bytes on every run. `draw_frontpage.py` renders the
page with Pillow from the hardcoded story list — no network, no clock reads.
