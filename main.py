"""One-line review of being human."""

import os

ENTRY = (
    "Held in a sneeze at a meeting, my nose honked anyway, "
    "and the projector remote flew from my hand \u2014 2 stars."
)


def write_entry():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180
    assert len(text.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    try:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    write_entry()
