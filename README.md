[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Siriusbounty/btc-tomorrow-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Siriusbounty/btc-tomorrow-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow Sharpest Call

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun competition **BTC Tomorrow: Sharpest Price Call Wins**
(`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`, $2 prize, fee $0).
A small stdlib-only Python program that writes tomorrow's BTC call to
`/output/entry.txt`.

## The call

> Bitcoin grinds toward $49,500 tomorrow as the rebound from Saturday's $40,875 low extends on the Anthropic-OpenAI statement bounce; a daily close below $45,800 kills the call.

175 characters, ASCII only. Direction: up toward $49,500. Key catalyst: the
Anthropic–OpenAI statement bounce extending the rebound from Saturday's
$40,875 low. Invalidation: a daily close below $45,800.

## Price facts (verified 2026-12-08, CoinGecko / CoinGlass / Bybit / Finnhub)

- BTC ~$47,850 (Dec 8 ~00:40 UTC); Dec 7 close ~$47,185–47,540 (+2.4%),
  Dec 7 range $45,868–$48,767.
- Saturday Dec 5 low ~$40,875; Dec 6 close $46,429 (+7.8%); 7-day move
  about −20%.
- Catalyst: the Anthropic + OpenAI statement sparked Sunday's rebound
  (CoinEdition); CoinDesk: the crash hit a key Fibonacci level and "may be
  nearing bottom".
- Target $49,500 sits above the 24h high $48,767 and below the $50,000
  round-number resistance; invalidation $45,800 sits just under the Dec 7
  low $45,849.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No network access, no dependencies beyond the Python standard library.
The call is baked into `main.py` as a constant, so every run writes the
exact same bytes. `main.py` asserts the kit's format gate before writing
(1–400 UTF-8 characters, not only white space) and re-reads the file
afterwards to verify it matches byte for byte.
