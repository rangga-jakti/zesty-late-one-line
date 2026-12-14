#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse is a quiet exit ruined by a bag with timing. The bag does
not just open, it unzips its entire personality, and the inventory
that spills out (23 receipts, two chargers, and a mint from March)
proves the personality was real and the cleanup took a while.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I tried to leave quietly, and my bag unzipped "
    "its entire personality: 23 receipts, two chargers, and a mint "
    "from March."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, "the gate allows 1 to 160 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # One sentence: a single closing period, colons carry the beats.
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    assert line.startswith("Sorry I'm late:"), "it must read as an excuse"
    assert "leave quietly" in line, "the believable setup"
    assert "unzipped its entire personality" in line, "the twist"
    # The inventory is the evidence: a counted spill, ending on the
    # oldest, smallest, most embarrassing item.
    assert "23 receipts" in line, "the counted spill"
    assert "two chargers" in line, "the escalation"
    assert line.endswith("a mint from March."), "the payoff lands last"
    assert len(line) == 135, "the tightened final length, no drift"
    # Freshness guard: the brief bans the dog and traffic cliches, and
    # this excuse must stay a bag story, spoken in one breath.
    lowered = line.lower()
    assert "traffic" not in lowered and "dog" not in lowered
    assert 20 <= len(line.split()) <= 30, "one breath, spoken aloud"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
