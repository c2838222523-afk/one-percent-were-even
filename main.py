"""One Percent, One Last Line — v2 (final).

v1: flat draft, the phone only begged to be plugged in. No stakes, no joke.
v2: equal revenge + looming consequence + concrete numbers + short landing.
    Ignored at 20, 10 and 5, the phone spends its last 1% texting your ex
    "we need to talk" and dies before the follow-up, leaving you to explain
    a message you never sent. Last beat stays two words: "We're even."
"""

import os

LINE = (
    "1% left, so I'm spending it texting your ex 'we need to talk' "
    "and dying before the follow-up. You ignored me at 20, 10 and 5. "
    "We're even."
)


def main() -> None:
    assert 1 <= len(LINE) < 160, f"line must be 1-159 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
