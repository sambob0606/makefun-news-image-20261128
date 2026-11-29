# makefun-news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/sambob0606/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/sambob0606/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A deterministic Python program that draws Saturday 28 November 2026 world news as one 1024x1024 PNG.

The image names the day and summarizes seven reported stories across regions: Ukraine drone attacks, the Kunar school blast in Afghanistan, Taiwan local elections under Chinese military pressure, Saudi/Houthi missile reporting and MSF staff deaths in Gaza, the Kenya cult verdict, the Falkland Islands drilling ruling, and Victoria's election swing in Australia. The news basis was checked against AP, Reuters, and Horizon reporting for 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

In the make.fun grader, `python3 main.py` writes `/output/entry.png`. The program uses only the Python standard library, needs no network, and writes the same PNG bytes on repeated runs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=w3shbtmr&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
