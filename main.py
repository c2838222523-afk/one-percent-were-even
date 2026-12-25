"""One Percent, One Last Line — v1.

v1: flat first draft. The phone just begs to be plugged in; no revenge,
no consequence, no punchline landing. Kept as the baseline to beat in v2.
"""

import os

LINE = "I am at 1 percent battery and about to turn off, so please plug me in soon before I die."


def main() -> None:
    assert 1 <= len(LINE) < 160, f"line must be 1-159 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
