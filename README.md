# 25 November 2026 — The World in One Day

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/roseszy/news-25-november/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/roseszy/news-25-november/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

Entry for the make.fun bounty **"Sum up 25 November's world news in one
image"** (news-image-20261125) — see the bounty page at
https://make.fun/bounty/news-image-20261125.

## The image

`entry.png` (1024×1024, PNG) is a hand-drawn infographic — every pixel and
every glyph was drawn programmatically with PIL (`draw.py` in this repo),
so there is no garbled text and no copied artwork. It names the day
prominently — **25 NOVEMBER 2026** — and sums it up in six panels, one per
story, across regions and fields:

| Panel | Story (as first reported 25 Nov 2026) |
|---|---|
| SPACE | Shenzhou-24 docks at Tiangong; Pakistan's Muhammad Zeeshan Ali becomes the first foreign astronaut on China's space station |
| TRADE | US proposes new tariffs of 20–40% on 14 major economies |
| CONFLICT | Houthi attack strikes a tower in Riyadh's financial district, wounding 11 |
| TECH | Huawei convicted in a US criminal trial over its Iran business |
| DISASTER | Fuel tanker overturns and catches fire on Cairo's ring road; at least 30 killed |
| MARKETS | Wall Street slides — S&P 500 −2.2%, Nasdaq −3.2% — on AI and tariff fears |

## Sources (all stories verified as 25 November 2026 events)

- Reuters (via BusinessWorld): Shenzhou-24 docking with first foreign astronaut; Huawei conviction; tariff probe findings
- Daily Summary Of, World News 25 November 2026 (dailysummaryof.com/world/2026-11-25): first-reported timestamps for the Cairo fire (18:55 UTC), Riyadh tower strike (09:13 UTC), Bangladesh wage rise, Sudan drone attacks
- Daily News Brief, World News November 25, 2026 (YouTube, Reuters-sourced): tariffs, Hormuz claims, Wall Street slide
- 10 Things Global News, 25th November 2026
- Standard Topic, World Story Archive (November 2026)

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to the
output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`). It runs twice
with no network and both runs write byte-identical output.
