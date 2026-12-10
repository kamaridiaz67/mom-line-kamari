"""Your Mom's Most Repeated Line — entry for @kamari-diaz.

Writes one original line, the sentence this mom repeats most often,
a single line under 200 characters, to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "IBU TANYA KAMU DI MANA, KOK CUMA DIBACA DOANG, CENTANGNYA BIRU!"
)


def main() -> None:
    # Gate: exactly one line, 1-200 chars (bounty cap is at most 200).
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: what was written must be exactly the line, no
    # trailing newline added, so the gate sees the same 63 characters.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt must hold exactly the line"
    print(LINE)


if __name__ == "__main__":
    main()
