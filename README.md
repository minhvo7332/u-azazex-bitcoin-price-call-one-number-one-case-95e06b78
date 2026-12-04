# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/minhvo7332/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/minhvo7332/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![entry](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/minhvo7332/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/entry.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

One definite Bitcoin price call for **21:00 WIB (14:00 UTC) on 5 December 2026**,
entered in the [make.fun bounty](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
"Bitcoin Price Call: One Number, One Case" ($2, winner takes all).

## The call

> BTC **$51,900** at 21:00 WIB 5 Dec. After the 3 Dec flush to $50,903
> (-14% intraday, RSI 17.4, $2.6B liquidations on the NSA quantum warning),
> the oversold bounce stalls under $53-54k resistance with $60k lost;
> sellers retest $51k, $50k holds into 5 Dec.

One number, no range, no hedge. The reasoning names the drivers (NSA
quantum warning, $2.6B liquidations), the levels ($50,903 flush low,
$53-54k resistance, $60k lost support, $50k floor) and the path from the
evidence to the price: an extremely oversold bounce that fails under
resistance and drifts back toward, but holds above, $50k.

## How to run

```sh
python3 main.py
```

Writes the forecast to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
mode 0644. Deterministic: byte-identical on every run, no network, no clock,
no randomness. A built-in self-check enforces the gate (1-280 characters,
not only whitespace, one definite call price for the stated hour).

## Files

- `main.py` — the program that writes the forecast.
- `LICENSE` — MIT.
