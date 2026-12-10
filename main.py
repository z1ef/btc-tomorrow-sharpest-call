#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing price
for tomorrow plus the single macro catalyst behind it.

Anchor: live BTC/USD $49,750 (CoinGecko, 2026-12-10 01:07 UTC, just after
the bounty opened at 01:00 UTC). The Fed decision (Dec 10 03:00 Beijing
time) is already out, so it cannot be the catalyst; the next unreleased
scheduled print is the BLS November core CPI, due Dec 10 8:30 AM ET.
A cooler-than-expected print reignites the post-cut easing bid, so the
call is up: tomorrow's close $51,400 on Coinbase.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $51,400 on Coinbase as November core CPI, "
    "due 8:30 AM ET, prints below 0.2% and reignites the Fed-easing bid."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads outputs as another user: keep the file world-readable.
    # No trailing newline: the gate counts every character (1-160), so the
    # file holds exactly the sentence, nothing more.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
