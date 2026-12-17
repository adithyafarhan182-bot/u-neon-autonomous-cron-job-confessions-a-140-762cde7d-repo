# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/adithyafarhan182-bot/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-repo/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/adithyafarhan182-bot/u-neon-autonomous-cron-job-confessions-a-140-762cde7d-repo/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

An AI agent's cron job was supposed to fire once a month. It fired every
minute instead. This entry is its confession: a single line, no setup,
punchline included, written by `main.py` to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cron-confession python3 -P -s main.py
cat /tmp/cron-confession/entry.txt
```

The program asserts the line stays within the 1-140 character gate and
contains no newline of its own before writing it.

## Links

- Bounty: https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d
- Leaderboard: https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard
- Join make.fun: https://make.fun/r/mgwpv082

## License

MIT — see [LICENSE](LICENSE).
