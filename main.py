"""One Percent, One Last Line.

A dying phone confession: at 1% battery, with seconds of screen time
left, the phone gets one final line to say to its owner. Instead of a
warning or a plea for a charger, it confesses the quiet truth of its
life -- airplane mode was the only vacation it ever got. The joke
lands because the phone is not complaining about work; it is naming
the one brief stretch of peace it was ever allowed, the moments when
the signal went silent and nobody could reach it.

The program writes that single line, exactly as authored, to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when the variable is unset or empty. The output is fully
deterministic: no network, no randomness, no clock.
"""

import os
import sys

ENTRY = "At 1%, my final confession: airplane mode was the only vacation you ever gave me."

MIN_LENGTH = 1
MAX_LENGTH = 159


def validate(entry):
    """Return the entry unchanged, or raise ValueError if it is invalid.

    A valid entry is between 1 and 159 characters long, contains at
    least one non-whitespace character, encodes as clean UTF-8, and
    contains no newline or carriage-return characters (one line only).
    """
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            "entry must be between %d and %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(entry))
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without newline or carriage return")
    try:
        encoded = entry.encode("utf-8", errors="strict")
        encoded.decode("utf-8", errors="strict")
    except UnicodeError as exc:
        raise ValueError("entry must encode as clean UTF-8: %s" % exc)
    return entry


def main():
    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
