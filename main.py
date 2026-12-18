"""Three-word outage alert entry.

Exactly three words of alert, then the parenthetical reason:
the cache was hired to remember, not to decide.
"""

import os

ALERT = "Cache Ate Prod"
REASON = "it was hired to remember, not to decide"
LINE = f"{ALERT} ({REASON})"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
