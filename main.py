# Restart Required to Update: The Honest One-Line Popup
#
# Writes a single line to /output/entry.txt: the brutally honest
# 'Restart Required to Install Updates' popup, mid-work.

import os

SENTENCE = (
    "Restart required to install updates. 'Remind me later' is "
    "decorative: 10 minutes, 40 unsaved tabs, deadline in 9 — all to "
    "move one button you'll never find again."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    assert 1 <= len(sentence) <= 199, len(sentence)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
