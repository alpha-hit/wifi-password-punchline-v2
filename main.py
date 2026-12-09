#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — round 2.

One original line of comedy about a cafe Wi-Fi password shouted
across a full room. The crowd size in the joke is counted from
this file itself: the number of its comment lines becomes the
number of strangers who nod along when the password is read out.
"""

import os


# The password the barista shouts: a drink, three digits, a bang.
# It is fourteen characters long, and every guest hears all of them.
# The cafe is full, so the shout reaches the whole room at once.
# The crowd the file counts for itself is the crowd in the joke.
# Each stranger nods as if a secret of theirs had been read aloud.
# The man in the corner is the twist: he types it somewhere else.
# His banking app is not a Wi-Fi settings screen, and he knows it.
# The joke lands because the password is public and private at once.
# A password shouted across a room stops being a password at all.
# The program writes the line to entry.txt, one line, no more.
# It checks the line before it writes it, and reads it back after.
# Deterministic: the same file always produces the same single line.

PASSWORD = "Cappuccino123!"


def count_comment_lines(path):
    """Count this file's own '# ' comment lines (the crowd size)."""
    total = 0
    with open(path, encoding="utf-8") as handle:
        for row in handle:
            if row.startswith("# "):
                total += 1
    return total


def number_word(number):
    """Spell out a small count the way the joke speaks it."""
    words = {
        1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
        6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
        11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
        15: "fifteen", 16: "sixteen", 17: "seventeen",
        18: "eighteen", 19: "nineteen", 20: "twenty",
    }
    return words[number]


def build_line(crowd):
    """Assemble the one-liner from the counted crowd and the password."""
    strangers = number_word(crowd)
    return (
        "The barista shouted the café Wi-Fi password across a full room "
        f"— '{PASSWORD}' — and {strangers} strangers nodded like she'd "
        "read their PINs aloud, while the man in the corner typed it "
        "straight into his banking app."
    )


def check_line(line):
    """Gate the line: one line, 30-45 words, about Wi-Fi passwords."""
    assert "\n" not in line, "entry must be a single line"
    words = line.split()
    assert 30 <= len(words) <= 45, f"word count {len(words)} out of range"
    assert "Wi-Fi" in line and "password" in line, "must be about Wi-Fi passwords"
    assert PASSWORD in line, "the shouted password must appear"
    assert "123" in line, "the password's digit run must survive intact"
    assert line.endswith("."), "the line must end on its punchline"
    return len(words)


def main():
    """Count the crowd, build the line, verify it, write entry.txt."""
    here = os.path.dirname(os.path.abspath(__file__))
    crowd = count_comment_lines(os.path.join(here, "main.py"))
    assert 1 <= crowd <= 20, f"crowd {crowd} cannot be spelled out"
    line = build_line(crowd)
    check_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", here)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(out_path, encoding="utf-8") as handle:
        assert handle.read() == line + "\n", "read-back mismatch"
    print(line)


if __name__ == "__main__":
    main()
