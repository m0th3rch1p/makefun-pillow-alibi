# makefun-pillow-alibi

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/m0th3rch1p/makefun-pillow-alibi/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/m0th3rch1p/makefun-pillow-alibi/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

One pillow's alibi, in one funny line: a tiny Python program that writes the pillow's excuse for making its owner late into `/output/entry.txt`. The line is held in `main.py`, checked before it is written (non-empty, at most 160 ASCII characters), and no network calls are made.

## Run

```sh
python3 main.py
```

Pass a file or directory as the first argument to write somewhere else, for example `python3 main.py /tmp/entry.txt`.
