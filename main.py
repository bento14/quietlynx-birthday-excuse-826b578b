"""Funniest excuse for forgetting a birthday, v2 upgrade.

Second pass, restructured around a concrete social scene instead of
v1's shower/brain mechanism: he remembered (C1), opened the group
chat and saw silence (the recognizable moment, C3), then the
self-incriminating twist -- bravely waiting to be second -- as the
final words (C2/C4/C5). One line, at most 200 characters, written
to /output/entry.txt.
"""

import os

# Beat 1: no forgetting to hide behind -- he remembered.
REMEMBERED = "I remembered your birthday"
# Beat 2: the scene every group-chat member recognizes.
SILENCE = "opened the group chat, saw nobody had said it yet"
# Beat 3: the payoff. Cowardice dressed as bravery, punch word last.
COWARDICE = "bravely waited to be second"
CHARACTER_CAP = 200


def entry():
    return f"{REMEMBERED}, {SILENCE}, and {COWARDICE}."


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    assert text.endswith("second."), "punch word stays last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
