# Down, Up, Data Fine

![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)
![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/shincanx/outage-plot-twist-k7m2qx/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/shincanx/outage-plot-twist-k7m2qx/reward.svg)

A calm one-line 3 a.m. outage status page entry for [make.fun](https://make.fun) — bounty: https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c

Production is down, the team is wide awake and on it, and your data is safe. One calm line, next update in 15 minutes.

## Run

```bash
mkdir -p /tmp/outage-out
MAKEFUN_OUTPUT_DIR=/tmp/outage-out python3 main.py
cat /tmp/outage-out/entry.txt
```

The script writes the status line to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`).
