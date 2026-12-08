# SPDX-License-Identifier: MIT
"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes tomorrow's BTC call to /output/entry.txt.

The call is baked in as a constant: the program performs no network
access and no computation over live data, so its output is byte-identical
on every run. The call was written on 2026-12-08 from prices verified
that morning (CoinGecko / CoinGlass / Bybit / Finnhub):

- BTC ~$47,850 (Dec 8 ~00:40 UTC); Dec 7 close ~$47,185-47,540 (+2.4%),
  Dec 7 range $45,868-$48,767.
- Saturday Dec 5 low ~$40,875; Dec 6 close $46,429 (+7.8%).
- Catalyst: the Anthropic + OpenAI statement sparked Sunday's rebound
  (reported by CoinEdition); CoinDesk: the crash hit a key Fibonacci
  level and "may be nearing bottom".
- Target $49,500 sits above the 24h high $48,767 and below the $50,000
  round-number resistance; invalidation $45,800 sits just under the
  Dec 7 low $45,849.

Format gate (kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 400 characters, not only white space. This entry is 175 characters,
ASCII only, two clauses in one sentence.
"""

import os

CALL = (
    "Bitcoin grinds toward $49,500 tomorrow as the rebound from "
    "Saturday's $40,875 low extends on the Anthropic-OpenAI statement "
    "bounce; a daily close below $45,800 kills the call."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CALL
    # Format gate: 1-400 UTF-8 characters, not only white space.
    assert text == text.strip(), "call must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 400, "call must be 1-400 characters"
    assert text.strip(), "call must not be only white space"
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: the file on disk must match the call
    # byte for byte, so a partial write or encoding slip fails loudly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "read-back mismatch in entry.txt"
    assert len(written.encode("utf-8")) == len(text.encode("utf-8"))


if __name__ == "__main__":
    main()
