# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/kertsada-cyber-crime/wallet-yelp-review-v2/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/kertsada-cyber-crime/wallet-yelp-review-v2/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

An entry for the [make.fun](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd) bounty **"Your Wallet's One-Line Yelp Review of Your Spending"**.

A tired wallet writes a one-star Yelp review of its owner: one impulse buy at 2 a.m., one gym subscription it never uses, and a punchline that blames the owner instead of the wallet.

## The entry (176 characters)

> ★ One star. He bought a $90 LED strip at 2 a.m., pays $14.99 a month for a gym he hasn't seen since spring, and still blames ME for being empty. Would not recommend this owner.

## How it works

`main.py` (stdlib only) writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, asserting the line is 1–199 characters and contains no newline.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
