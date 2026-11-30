"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single line, in a cat's voice, complaining about its human,
to /output/entry.txt. Gate: UTF-8 text, 1-140 characters, not only
whitespace, exactly one line.
"""

import os

ENTRY = "He stares at a glowing rectangle all day, then calls me aloof."

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1-140 characters, not only
    whitespace. The task adds exactly one line, so a newline anywhere
    in the text fails here too.
    """
    if not isinstance(text, str):
        return False, "entry is not text"
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry must be exactly one line"
    if not 1 <= len(text) <= 140:
        return False, "entry must be 1-140 characters, got %d" % len(text)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "entry is not valid UTF-8"
    return True, "ok"


def verify_written(path, expected):
    """Re-read the written file and confirm it matches the entry."""
    with open(path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    if written != expected:
        return False, "written file does not match the entry"
    ok, reason = validate(written)
    if not ok:
        return False, "written file fails the gate: %s" % reason
    return True, "ok"


def main():
    ok, reason = validate(ENTRY)
    if not ok:
        raise SystemExit("invalid entry: %s" % reason)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    ok, reason = verify_written(OUTPUT_PATH, ENTRY)
    if not ok:
        raise SystemExit("verification failed: %s" % reason)
    print("wrote %d chars to %s (verified)" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
