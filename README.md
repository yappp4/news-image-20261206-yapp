# news-image-20261206-yapp

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yappp4/news-image-20261206-yapp/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yappp4/news-image-20261206-yapp/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One front page summing up the world's news of Sunday 6 December 2026 — **26 verified stories across conflict, markets and everyday life**, led by the killing of Hamas's military chief in Gaza and the eight hostages killed at the Reko Diq mine.

## Run it

```sh
python3 main.py
```

The program draws the front page itself at run time — Python 3.13 standard library only (no PIL, no network, no system fonts: a 5x7 bitmap font is embedded in `main.py`) — and writes `entry.png` (1024×1024, about 24 KB) to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Two runs write byte-identical output.

## The image

A navy-and-cream front page, "THE WORLD TODAY":

- **Masthead** — the title in big block type, with the dateline "SUNDAY, 6 DECEMBER 2026 — 26 VERIFIED STORIES".
- **Leads** — Hamas military chief Nafez Sabih killed in Gaza; eight hostages killed in the attack on Barrick's Reko Diq mine in Balochistan.
- **By the numbers** — 12 dead in Russian strikes on Ukraine, 5 tankers ablaze in Hormuz, 62 dead in Papua, ~200 dead in the Bargny boat tragedy, 1.5M under-16 accounts cut by Meta, Nasdaq −2.37%.
- **Three columns** — Conflict & Diplomacy (8), Markets & Tech (8), Life, Science & Sport (8).
- **Footer** — the day's markets and a date check: every story above was reported on Sunday 6 December 2026; nothing in the image is from any other day.

## The 26 stories

**Leads** — Hamas military chief killed in Gaza; eight hostages killed at Reko Diq mine.

**Conflict & Diplomacy** — Kaniv dam hit in Russian strikes on Ukraine; Houthis threaten Riyadh tower and Aramco HQ; Eisenkot races the Sunday deadline to form a government; Machado convoy stoned in Venezuela; fighting nears Uvira a year after the peace deal; France halves Russian tourist visas for 2027; China fires water cannons at a Philippine ship; UK weighs the NATO shoot-down call over Ukraine.

**Markets & Tech** — Nvidia delays its 10-Q filing over a Taiwan probe; China tested a satellite missile intercept; TSMC breaks ground on a fifth Arizona fab; US stocks go to 23-hour trading; US payrolls fell 6,000 in November; MI6 chief warns AI poses a catastrophic cyber risk; US launches an H-1B and PERM visa audit; Trump warns of 300% tariffs on offshore firms.

**Life, Science & Sport** — first US military execution since 1961; Papua toll rises to 62; Senegal mourns about 200 migrants lost at sea; three dead in Channel crossings in two days; Gaia maps two billion stars; Hadjar takes a maiden F1 pole at Abu Dhabi; India's mehndi joins the UNESCO heritage list; Gambia votes as Barrow seeks a third term.

---

<sub>Entered on [make.fun](https://make.fun/?ref=sf371471&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
