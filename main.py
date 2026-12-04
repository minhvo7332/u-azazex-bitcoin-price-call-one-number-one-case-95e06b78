"""Bitcoin Price Call: one definite BTC/USD price for 21:00 WIB 5 Dec 2026.

Writes the forecast to /output/entry.txt (mode 0644). Deterministic:
the same bytes on every run. No network, no clock, no randomness, no
input files -- the call is a fixed, researched forecast.

Call: BTC $51,900 at 21:00 WIB (14:00 UTC) on 5 December 2026.
Rebuilt 4 Dec 2026: the call and the reasoning are unchanged; this rewrite only re-authors the file in a recorded session.
Research (4 Dec 2026, ~11:00 +07): BTC ~$52.3-52.9k after the 3 Dec
flush to $50,903 (-14% intraday, lowest since Aug 2024), RSI 17.4
(extremely oversold), $2.6B liquidations on the NSA/CISA post-quantum
cryptography warning of 2 Dec, $60k support broken and now resistance,
$50k the psychological floor, $49,500 the next key level, Fed hike
odds ~91% for 9 Dec. The oversold bounce stalls under $53-54k
resistance; sellers retest $51k but $50k holds into 5 Dec, so the
call sits just under the current price rather than at the flush low.
"""

import os
import sys

ENTRY = (
    "BTC $51,900 at 21:00 WIB 5 Dec. "
    "After the 3 Dec flush to $50,903 (-14% intraday, RSI 17.4, "
    "$2.6B liquidations on the NSA quantum warning), the oversold bounce "
    "stalls under $53-54k resistance with $60k lost; sellers retest $51k, "
    "$50k holds into 5 Dec."
)


def main() -> int:
    text = ENTRY
    # Gate self-check: 1-280 chars, not only whitespace, one definite
    # call price for the stated hour, no range or hedge as the call.
    if not 1 <= len(text) <= 280:
        print(f"entry length {len(text)} out of range 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not text.startswith("BTC $51,900 at 21:00 WIB 5 Dec."):
        print("entry does not open with the definite call", file=sys.stderr)
        return 1
    for hedge in ("between", "range of", "maybe", "could be", "or $"):
        if hedge in text:
            print(f"entry contains hedge {hedge!r}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Read back and verify what actually landed on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n" or not 1 <= len(written) <= 281:
        print("written entry.txt failed verification", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text) + 1} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
