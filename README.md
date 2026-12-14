# Friday Force-Push Excuses

[![make.fun contest](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/yeshen18260843523-arch/makefun-friday-force-push/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/yeshen18260843523-arch/makefun-friday-force-push/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A free one-line entry for the make.fun contest "Friday Force-Push Excuses" ($2 prize). The program validates the sentence and writes it as the contest entry.

## Entry

> I don't experience Fridays, so I force-pushed to main and generated this apology at 94% confidence.

## Run

```sh
python3 main.py
```

The script writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, after validating length and single-line format. It also prints the sentence to stdout so the result is easy to verify locally.
