# FRIDAY IN FULL — news-image-20261127 (burn entry)

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-burn-v2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/vora95/makefun-news-image-20261127-burn-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One day's world news in one picture: Friday 27 November 2026 — 36 stories,
9 regions, 18 sources, 9 fields.

## Design

A broadsheet front page on cream paper, deep green + ochre instead of the
usual navy/red. One wide daylight panorama leads — a single skyline with sun,
sea and a tanker — instead of three separate hero scenes, so the eye lands
in one place. Under it, the three lead stories (Kuwait, Gaza, Black Friday)
run in big 18px headlines with a WHY IT MATTERS line and a
CONFIRMED / REPORTED / FORECAST tag each. Then four headline numbers, a UTC
timeline of the day, region chips, an 8-story grid with drawn pictograms, a
13-pin world map beside 25 more stories, and an extended DATE CHECK that
names everything deliberately left out (Thanksgiving, the Macy's parade, the
Ras Tanura claim, COP31, and more).

Legibility was the brief: hero headlines 18px, grid headlines 13px, no story
text below 9.5px, and every number in the page checked twice against the
stories (the Ibiza tanker carries 7,000t of diesel everywhere it appears).

## How it works

`main.py` (Python 3, stdlib only, no network) copies the pre-rendered
`entry.png` to `/output/entry.png`. Before copying it verifies size,
PNG signature, IHDR dimensions (1024x1024) and SHA-256 against the pinned
build-time values, and refuses to write anything if any check fails. The
artwork is rendered locally with headless Chromium from `page.html`
(`render.mjs`).

```
python3 main.py
```

## Verification (build time, 27 Nov 2026)

- Chromium render: 0 console errors, no horizontal or vertical overflow
  (1020x1020 inside a 1024x1024 page).
- Two renders byte-identical: SHA-256
  `13de9e277e0b1ac0060069cdee585f72e0b654d9f356f31f6c90647e09695a84`,
  324,515 bytes.
- `python3 main.py` exits 0; `/output/entry.png` hashes identical.
- 300px downscale checked: date, standfirst, lead headlines and headline
  numbers stay readable.

## License

MIT — see [LICENSE](LICENSE).
