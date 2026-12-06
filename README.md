# News Image — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/GGOY123/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/GGOY123/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty
[news-image-20261206](https://make.fun/bounty/news-image-20261206):
one image that sums up the world news of Sunday 6 December 2026.

## What it does

`main.py` copies the front-page image `entry.png` (1024×1024 PNG) to
`/output/entry.png`. The image is an illustrated newspaper front page
drawn with Pillow by `build_image.py`: a world-map strip, 36 dated
stories across 6 continents with a source on every story, led by
five tankers burning in the Strait of Hormuz, with a four-story
rail, a twelve-story illustrated grid, a sports strip and a ticker.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes.

## License

MIT — see `LICENSE`.
