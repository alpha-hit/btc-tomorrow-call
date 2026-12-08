#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

make.fun entry for competition
u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.

Prints exactly ONE line: a point forecast for the BTC/USD close on
Dec 9, 2026, with a range and compact reasons. The call is computed in
code from levels researched on Dec 8, 2026 (~01:50 UTC), not written
as prose: Fibonacci retracement levels of the Dec 3-5 crash, plus a
dampened-momentum drift from the last two daily closes.

Research (Dec 8, 2026, ~01:50 UTC; sources: Finnhub/Binance, CoinGlass,
Bybit/CoinGecko):
  * BTC ~$47,800, up ~3% over 24h, 24h range $45,850-$48,750.
  * Dec 5 flush low $40,833 (quantum-scare sell-off, since walked back);
    Dec 5 close $43,079, Dec 6 close $46,429, Dec 7 close $47,185.
  * Crash swing: Dec 3 high $59,640 down to the Dec 5 low $40,833.
  * Dec 7 low $45,868 is the near-term support; $50,000 is the round
    number lost on Friday and the bullish trigger.
  * The Fed decision lands Dec 9 -- expect a volatility spike, so the
    call caps upside at the 0.50 Fib rather than chasing the 0.618.

Model:
  * fib382 / fib50 of the crash swing = the band BTC is pressing into.
  * Two-day bounce momentum = (Dec 7 close - Dec 5 close) / Dec 5 close.
    The bounce is cooling day by day (Dec 6 +7.8%, Dec 7 +1.6%), which
    is why only a quarter of it persists into tomorrow.
  * Only a quarter of that momentum persists into tomorrow (bounce
    fatigue + pre-Fed caution), giving the expected drift.
  * Point = current price x (1 + drift), rounded to the nearest $50.
  * Range = [fib382 floored to $100, fib50 rounded to $100].

Stdlib only. Deterministic: same inputs, same line, every run.
"""

# --- researched market snapshot, Dec 8 2026 ~01:50 UTC (USD) -----------
CURRENT_PRICE = 47_800.0      # BTC spot, ~$47,800 across venues
CLOSE_DEC5 = 43_078.71        # Dec 5 close (flush day)
CLOSE_DEC6 = 46_428.74        # Dec 6 close
CLOSE_DEC7 = 47_185.30        # Dec 7 close
SWING_HIGH = 59_639.82        # Dec 3 high, start of the crash
SWING_LOW = 40_832.87         # Dec 5 flush low
LOW_DEC7 = 45_867.57          # Dec 7 low, near-term support
TARGET_DATE = "Dec 9, 2026"

# --- model ---------------------------------------------------------------
PERSISTENCE = 0.25            # share of the 2-day bounce that carries over


def round_to(value, step):
    return round(value / step) * step


def fib_level(ratio):
    """Retracement of the Dec 3-5 crash swing, measured up from the low."""
    return SWING_LOW + ratio * (SWING_HIGH - SWING_LOW)


def build_call():
    fib382 = fib_level(0.382)
    fib50 = fib_level(0.5)
    momentum = (CLOSE_DEC7 - CLOSE_DEC5) / CLOSE_DEC5
    gain_dec6 = (CLOSE_DEC6 - CLOSE_DEC5) / CLOSE_DEC5 * 100
    gain_dec7 = (CLOSE_DEC7 - CLOSE_DEC6) / CLOSE_DEC6 * 100
    drift = momentum * PERSISTENCE
    point = round_to(CURRENT_PRICE * (1 + drift), 50)
    low = int(fib382 // 100 * 100)
    high = int(round_to(fib50, 100))
    return {
        "point": int(point),
        "low": low,
        "high": high,
        "fib382": int(round(fib382)),
        "fib50": int(round(fib50)),
        "momentum_pct": momentum * 100,
        "drift_pct": drift * 100,
        "gain_dec6": gain_dec6,
        "gain_dec7": gain_dec7,
    }


def main():
    call = build_call()
    line = (
        f"BTC tomorrow ({TARGET_DATE}): ${call['point']:,} "
        f"(range ${call['low']:,}-${call['high']:,}) -- "
        f"+{call['momentum_pct']:.1f}% two-day bounce off the "
        f"${int(SWING_LOW):,} flush low is cooling "
        f"(+{call['gain_dec6']:.1f}% then +{call['gain_dec7']:.1f}%) as it "
        f"presses the 0.382 Fib at ${call['fib382']:,}; Fed decision lands {TARGET_DATE}, so upside "
        f"is capped at the 0.50 Fib ${call['fib50']:,}, with the Dec 7 low "
        f"${int(LOW_DEC7):,} as the floor if it rejects."
    )
    print(line)


if __name__ == "__main__":
    main()
