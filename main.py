"""Bitcoin Closing Price on 7 December entry program.

Writes one exact price call for the Binance BTC/USDT daily
close on 7 December 2026, plus one sentence of reasoning.

Market read at build time (5 December, 22:24 UTC): Coinbase
spot 43602.51, Kraken last 43568.50 with a 24-hour VWAP of
43866.67, a 24-hour low of 40702.60 and a 24-hour high of
48253.60, CoinGecko 43599 and down 9.30 percent on the day.
Saturday's flush rejected the high yet held the low, price
sits just under the 24-hour VWAP, and thin Sunday books plus
Monday short covering point to a reclaim of that VWAP, held
into Monday's close, which puts the call just above the level
rather than at a round number.
"""

import os
import sys


def build_call():
    price = "Binance BTC/USDT closes 7 December at $43,931, "
    level = "reclaiming the 24-hour VWAP at $43,867 and holding it into the close "
    flow = "as thin Sunday books and Monday short covering "
    pattern = "unwind Saturday's flush, which rejected the day's high yet held its low."
    return price + level + flow + pattern


def main():
    call = build_call()
    if len(call) > 240:
        print("call exceeds the 240 character gate", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(call)
    print("wrote " + path + " (" + str(len(call)) + " characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
