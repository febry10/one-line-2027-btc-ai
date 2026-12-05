#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
(1-180 chars, UTF-8, one line) to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR or /output by default.

Price anchor, checked 6 Dec 2026 before writing the line:
- Bitcoin ~$42,831 (CoinGecko simple price API), after an ~18% one-day
  liquidation flush on 5 Dec 2026. A call of $250,000 before 30 June 2027
  is therefore a ~5.8x move in about seven months: bold, and checkable
  against any public price feed on that date.

The line is a fixed constant: the entry ships no network calls, no
secrets, and reads nothing outside this repository.
"""

import os

ENTRY = (
    "Bitcoin crosses $250,000 before 30 June 2027 as AI agents buy "
    "100,000 BTC for corporate treasuries \u2014 machines, not men, "
    "set the price."
)


def output_path():
    """Resolve the output file path from the environment, default /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def verify_written(path):
    """Read the output back and assert it is byte-exact and in gate."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY, "output differs from ENTRY constant"
    assert 1 <= len(text) <= 180, f"gate: {len(text)} chars, must be 1-180"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    print(f"Verified: {len(text)} chars, {len(raw)} bytes, single line, in gate")


def validate_line(text):
    """Check the line against the judge's brief before it is written:
    it must name Bitcoin, AI and 2027 together, stay a single tight line,
    and carry a concrete, checkable claim (a price and a date)."""
    for term in ("Bitcoin", "AI", "2027"):
        assert term in text, f"line must name {term}"
    assert 1 <= len(text) <= 180, f"gate: {len(text)} chars, must be 1-180"
    assert text.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in text, "gate: entry must be a single line"
    assert "$" in text and "June 2027" in text, "line must carry a price and a date"
    assert not any(ord(c) < 32 for c in text), "line must hold no control characters"


def main():
    validate_line(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")
    verify_written(path)


if __name__ == "__main__":
    main()
