"""Express, Past My Stop -- a one-line excuse for being late to work.

The joke is built on a small, clean piece of wordplay wrapped around a
relatable transit mechanism. The word "express" does double duty: it is
the label on the bus, and it is also a verb meaning to convey or to send
something swiftly onward. The driver, in this telling, took that label
personally -- as a personal instruction rather than a service category --
and therefore "expressed" the passengers straight past the narrator's
stop. The mechanism is instantly legible to anyone who has ever ridden
public transport: a bus that does not stop where you need it to stop,
forcing you to ride on, get off late, and double back. That shared
experience is what makes the line land without any setup or explanation.

It is also deliberately sayable to a boss. The excuse blames nobody in
the room, involves no embarrassing bodily detail, no implausible
catastrophe, and no confession of oversleeping or carelessness. The
narrator did everything right -- boarded the correct bus, presumably on
time -- and was undone only by an over-committed driver and a pun. The
closing word, "twice", is the button on the joke: once would be bad
luck, but twice turns misfortune into farce, and it implies a whole
unseen second act (the return trip overshooting in the other direction)
without spending any of the one line's budget on describing it.

Equally deliberate is what the line avoids. It steers clear of the
saturated excuse families that crowd this genre: there is no smart-lock
face-recognition failure at the front door, no one trapped in a lift
between floors, and no dental emergency involving teeth. Those
scenarios are funny, but they are heavily worked territory; a fresh
entry gains more from a familiar setting handled with a new verbal
twist than from another variation on a well-worn predicament. A bus,
a driver, and one over-literal reading of the word "express" are
enough.

This module is pure standard library. Running it validates the entry
(single line, within the length limit) and writes it, followed by a
newline, to /output/entry.txt, echoing it to stdout as well.
"""

import os

ENTRY = (
    "Sorry I'm late: my bus driver took 'express' personally "
    "and expressed us past my stop, twice."
)

MAX_LENGTH = 140
MIN_LENGTH = 1
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry):
    """Assert that the entry obeys the one-line contest rules.

    The entry must be non-empty, no longer than 140 characters, and
    contained on a single line (no newline or carriage-return
    characters anywhere in the text).
    """
    assert isinstance(entry, str), "entry must be a string"
    assert MIN_LENGTH <= len(entry) <= MAX_LENGTH, (
        "entry must be between %d and %d characters, got %d"
        % (MIN_LENGTH, MAX_LENGTH, len(entry))
    )
    assert "\n" not in entry, "entry must be a single line (found newline)"
    assert "\r" not in entry, "entry must be a single line (found CR)"
    return entry


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
