"""Funniest one-line excuse your cat gave for knocking it over.

Gate: one English line, 1..280 characters, written to
/output/entry.txt. Eight candidates were drafted in the cat's own
unapologetic voice, steering clear of the gravity-test and
testing-physics cliches the brief itself names. The winner flips
the blame onto the owner: a cat, a shelf, and optimism, bought in
that order. The list builds like a legal argument and the last
word is the punchline, so the line lands on first read and stays
quotable. The runner-up helped an edge-staring object "make a
decision" -- clean, but it lets the owner off the hook, and a cat
never does that. Revision pass kept the wording untouched: at
well under the 280-char gate, any extra clause would only explain
a joke that already lands on its final word.
"""

import os
import sys

ENTRY = (
    "Technically, you knocked it over — you bought a cat, a shelf, "
    "and optimism, in that order."
)
MAX_CHARS = 280


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on exactly one line")
    if text != text.strip():
        raise SystemExit("entry must not carry stray whitespace")
    return text


def write_entry(text):
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise SystemExit("no writable output folder found")


def main(argv=None):
    line = validate(ENTRY)
    path = write_entry(line)
    print(f"wrote {path}: {len(line)} of {MAX_CHARS} chars")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
