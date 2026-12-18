#!/usr/bin/env python3
"""Solidarity From the Other Half -- a one-line excuse for being late.

The excuse is built in two beats. The first beat is entirely
legitimate: a dentist really has numbed half of the narrator's face.
That is a verifiable, boss-safe fact -- the drooping cheek, the
slurred greeting, the coffee that escapes from one corner of the
mouth all testify to it. Nobody has to take the narrator's word for
anything; the evidence is worn on the face that finally arrives.

The second beat is where the joke lives. The un-numbed half of the
face, presented with the prospect of attending work by itself, is
said to have refused. Half a face declining to come in alone is
personification with a labour-relations flavour: solidarity. One
half cannot feel anything, so the other half will not perform
normality on its own. The final word, "alone", carries the sting --
it reframes a routine dental side effect as a small act of loyalty,
and it implies the whole unseen negotiation that took place in the
mirror that morning.

That structure is what the brief asks for: ridiculous and believable
at the same time. The numbness is real; only the refusal is invented,
and it is invented in a direction anyone who has left a dentist with
half a face asleep will recognise. It can also be said out loud to a
manager exactly as written. It blames nobody in the room, confesses
to no oversleeping, and involves no catastrophe that would need a
follow-up question. The narrator even sounds faintly noble, which is
more than most late arrivals manage.

Equally deliberate is what the line avoids. The crowded excuse
families -- alarms that never rang, GPS routes gone rogue, cats on
keyboards, buses sailing past stops, lifts stuck between floors,
geese with territorial claims -- are all left alone. A dentist's
chair is quieter territory, and half a face is a fresher comic
instrument than another vehicle that failed to stop.

Formally, the entry obeys the brief: a single line of at most 140
characters, written as an excuse a person could give a boss. The
validation below enforces those limits so the text cannot drift out
of spec.

Running this module writes the entry, followed by a newline, to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output, with a local
output/ fallback if that directory is unwritable), and prints the
entry. It uses only the Python standard library, is deterministic,
and is safe to run repeatedly: each run rewrites the same one line,
which is all an excuse needs.
"""

import os

# The entry itself: a legitimate numbness, then solidarity.
ENTRY = (
    "Sorry I'm late: my dentist numbed half my face, and the other "
    "half refused to come to work alone."
)

MAX_CHARS = 140
MIN_CHARS = 1


def validate(entry):
    """Check that the entry satisfies the one-line excuse brief.

    The entry must be non-empty, at most 140 characters, and
    contained on a single line with no surrounding whitespace.
    Returns the entry unchanged when every check passes; raises
    AssertionError with a clear message when any check fails.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert MIN_CHARS <= len(entry) <= MAX_CHARS, (
        "entry must be between %d and %d characters, got %d"
        % (MIN_CHARS, MAX_CHARS, len(entry))
    )
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    # The excuse must open as an apology a boss could actually hear,
    # and it must end on the sting, not trail off after it.
    assert entry.startswith("Sorry I'm late:"), "entry must open as an apology"
    assert entry.endswith("alone."), "entry must end on the sting"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a local
    output/ directory under the current working directory.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    directory = output_dir()
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
