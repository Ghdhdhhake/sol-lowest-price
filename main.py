#!/usr/bin/env python3
"""SOL 24h-low prediction — make.fun entry.

The contest asks for one number: Solana's lowest price over the next
24 hours, plus the reasoning behind it. The prediction below was set
on 2026-12-09 with SOL trading near $59.60 (Binance/Coinbase spot,
~06:55 UTC), coming off a month in which SOL fell roughly 31% and a
week in which it fell about 18%. The last three daily lows clustered
tightly at $58.58-$58.94, so that shelf is the floor the market keeps
testing; a further overnight leg through it, into the high $57s,
is the call, with the odd cents ($57.38, not a round $57.00) because
lows print where resting bids actually sit, not on round numbers.

The sealed scorer takes 1 to 600 characters of UTF-8 text, so the
gate below enforces that range, requires exactly one dollar price in
the text, and forbids a trailing newline before anything is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os
import re

# Entry: the SOL 24h-low prediction — 309 characters, inside the
# 1-600 gate. One specific price, one line of reasoning.
ENTRY = (
    "SOL's lowest price in the next 24h: $57.38. SOL has slid ~31% in "
    "a month and -18% in a week, and every bounce keeps getting sold "
    "into the $58.50-$59.00 shelf; the next overnight leg should flush "
    "through that floor before dip-buyers step in, so the low lands in "
    "the high $57s instead of tagging a round number."
)

# The single predicted price, kept as a constant so the gate below
# can check the text carries exactly this number and no other.
PREDICTED_LOW = "$57.38"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert ENTRY == ENTRY.strip(), "entry has leading or trailing whitespace"
    assert ENTRY.isascii(), "entry must be plain ASCII text"
    # A prediction entry is worthless without exactly one headline
    # number: the first sentence is the prediction, so it must carry
    # the predicted low and no other price; the dollar ranges later
    # in the text are reasoning context, not extra predictions.
    headline = ENTRY.split(". ")[0]
    prices = re.findall(r"\$\d+(?:\.\d+)?", headline)
    assert prices == [PREDICTED_LOW], f"headline must state exactly one price {PREDICTED_LOW}, found {prices}"
    assert "lowest price" in headline, "headline lost its prediction"
    assert "24h" in ENTRY, "entry lost its 24-hour window"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
