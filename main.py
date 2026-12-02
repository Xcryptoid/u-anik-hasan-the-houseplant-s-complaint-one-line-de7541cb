"""Houseplant complaint: one line, written to /output/entry.txt.

The entry is the text a houseplant sends its owner after a week
without water. It is kept inside the competition gate: UTF-8 text,
1 to 140 characters, at most 20 words, a single line, no set-up.
"""

import os

# Why this line, in the plant's voice:
# A thirsty plant sheds its lowest leaf first, so eating it is the
# plant spending its own body to stay alive one more day. The second
# sentence turns the owner's broken promise into a taste: the neglect
# itself is what the plant is forced to swallow. Dry, deadpan, and
# the accusation lands on the last word.

LINE = "I ate my lowest leaf this morning. It tasted like your promises."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if len(text.split()) > 20:
        raise ValueError("entry must be at most 20 words, got %d" % len(text.split()))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
