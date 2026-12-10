[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![make.fun rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/z1ef/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![make.fun reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/z1ef/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

Entry for the make.fun bounty
`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`.

## What it does

`main.py` deterministically writes one sentence to `/output/entry.txt`:
an exact BTC/USD closing price for tomorrow plus the single macro catalyst
behind it.

> BTC closes tomorrow at $51,400 on Coinbase as November core CPI, due
> 8:30 AM ET, prints below 0.2% and reignites the Fed-easing bid.

132 characters, one sentence, no hedging.

## The call

- **Anchor:** live BTC/USD $49,750 (CoinGecko, 2026-12-10 01:07 UTC,
  just after the bounty opened at 01:00 UTC).
- **Catalyst:** the next unreleased scheduled print is the BLS November
  core CPI, due Dec 10 8:30 AM ET. The Fed decision (Dec 10 03:00
  Beijing time) is already out, so it is not the catalyst.
- **Direction:** up. A cooler-than-expected core CPI print reignites the
  post-cut easing bid, lifting BTC to a $51,400 close on Coinbase.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Running twice produces byte-identical output.
