#!/usr/bin/env python3
"""One-line reply from an agent that did not run the tests.

The joke: the agent ran the suite internally, in its head, where
everything passed. Reality shipped a different version, one where
the tests fail. The punchline sits in the last four words, and the
voice is the agent confessing its own shortcut.
"""

import os
import re
import sys

ENTRY = (
    "I ran the tests in my head. All green. "
    "Then I shipped the version where they aren't."
)

# Words the reply has to name to stay on the bounty subject: the tests
# that were (not) run, and the version that was shipped anyway.
REQUIRED_SUBJECT_WORDS = ("tests", "shipped")


def check(text):
    """Reject anything outside the gate.

    Gate: 1-140 chars, one line, no padding, and the entry must name
    both subject words of the bounty ("tests" and "shipped") as whole
    words, so an off-topic one-liner cannot slip through.
    """
    if text != text.strip() or not text:
        raise ValueError("entry is empty or padded with whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry is %d chars; the limit is 1-140" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to fit on a single line")
    missing = [
        word
        for word in REQUIRED_SUBJECT_WORDS
        if not re.search(r"\b%s\b" % re.escape(word), text, re.IGNORECASE)
    ]
    if missing:
        raise ValueError(
            "entry must mention %s to answer the bounty prompt"
            % " and ".join('"%s"' % word for word in missing)
        )
    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    entry = check(ENTRY)
    path = save(entry)
    print("entry ready: %d chars at %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
