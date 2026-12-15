"""I Showed Up — 5 A.M. alarm clock text for make.fun.

makefun anchor e7373d376948d5a67217ba1951c58ed157d8058c round 34832626
Territory: smug professionalism — built last, duelled against both siblings,
shortest setup-to-payoff of the three (see DUEL.md).
Gate: one line, 1-140 characters, ending with a period.
"""

import os
from pathlib import Path

# Winner of the DUEL.md table (25/25), beats archetypes and siblings both orders.
TEXT = "Wake up. I have one job, and unlike you at 5 A.M., I showed up."


class Gate:
    """The sealed gate, restated: UTF-8 text, 1-140 chars, one line, period."""

    @staticmethod
    def verify(text):
        assert text.strip(), "entry is only whitespace"
        assert "\n" not in text and "\r" not in text, "entry spans lines"
        assert text.endswith("."), "entry must end with a period"
        assert 1 <= len(text.encode("utf-8")) <= 140, "entry outside 1-140"
        return text


def run():
    verified = Gate.verify(TEXT)
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(verified, encoding="utf-8")
    print(verified)


if __name__ == "__main__":
    run()
