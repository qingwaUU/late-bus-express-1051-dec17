#!/usr/bin/env python3
"""Long-Distance Relationship With My Car.

Validates the one-line entry, writes it (plus a trailing newline) to
entry.txt in the output directory, and prints it.  Standard library
only, deterministic, no network or randomness.
"""

import os
import sys
from pathlib import Path


# The entry itself.  Keep the wording and punctuation exactly as written;
# note the em dash after "late".
LINE = (
    "Sorry I'm late — I parked on Level 3, came back on Level 5, "
    "and spent twenty minutes in a long-distance relationship with my car."
)

MAX_LENGTH = 140


def validate(line: str) -> None:
    """Raise SystemExit unless ``line`` is a valid one-liner.

    Checks run before any file is written, so a bad entry never
    leaves a partial entry.txt behind.
    """
    if not line.strip():
        raise SystemExit("error: entry must not be empty or whitespace only")
    if len(line) > MAX_LENGTH:
        raise SystemExit(
            f"error: entry is {len(line)} characters, "
            f"over the {MAX_LENGTH}-character limit"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("error: entry must be a single line")


def resolve_output_dir() -> Path:
    """Preferred output dir: $MAKEFUN_OUTPUT_DIR if set, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_entry(line: str) -> Path:
    """Write ``line`` + newline to entry.txt; return the path written.

    Creates the preferred directory if needed; on OSError (e.g. /output
    not writable locally) falls back to ./output relative to the cwd.
    """
    candidates = [resolve_output_dir(), Path("output")]
    last_error: OSError | None = None

    for directory in candidates:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError as exc:  # fall through to the local fallback
            last_error = exc
            continue

    raise SystemExit(f"error: could not write entry.txt: {last_error}")


def main() -> int:
    validate(LINE)
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
