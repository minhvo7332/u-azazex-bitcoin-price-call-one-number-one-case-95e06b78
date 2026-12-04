"""Bitcoin Price Call: one number, one case.

Call: BTC $51,900 at 21:00 WIB 5 Dec 2026.

Research basis: the 3 Dec flush to $50,903 (-14% intraday, RSI 17.4,
$2.6B liquidations on the NSA quantum warning) left BTC extremely
oversold; the bounce stalls under $53-54k resistance with $60k support
broken and now resistance; sellers retest $51k and the $50k floor holds
into 5 Dec.
"""

import os
import sys

ENTRY = (
    "BTC $51,900 at 21:00 WIB 5 Dec. After the 3 Dec flush to $50,903 "
    "(-14% intraday, RSI 17.4, $2.6B liquidations on the NSA quantum "
    "warning), the oversold bounce stalls under $53-54k resistance with "
    "$60k lost; sellers retest $51k, $50k holds into 5 Dec."
)

HEDGES = ("between", "range of", "maybe", "could be", "or $")


def main() -> int:
    text = ENTRY

    if not 1 <= len(text) <= 280:
        print("error: entry length out of range", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if not text.startswith("BTC $51,900 at 21:00 WIB 5 Dec."):
        print("error: entry does not start with the required call", file=sys.stderr)
        return 1
    for hedge in HEDGES:
        if hedge in text:
            print(f"error: entry contains hedge {hedge!r}", file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="\n") as fh:
        written = fh.read()
    if written != text + "\n" or not 1 <= len(written) <= 281:
        print("error: read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text) + 1} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
