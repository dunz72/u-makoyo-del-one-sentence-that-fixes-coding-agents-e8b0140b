#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (under 200 characters) to
/output/entry.txt. The line targets the broken verification loop:
coding agents declaring work done without ever running the real
tests, and asserting success they never checked.

Standard library only. Deterministic: same bytes on every run.
"""

import os

SENTENCE = (
    "Before claiming any task done, run the project's real test command "
    "and quote its passing output; if you cannot run it, say so instead "
    "of asserting success."
)

MAX_CHARS = 200


def build_sentence():
    """Return the system-prompt line this entry submits."""
    return SENTENCE


def validate(text):
    """Check the line against the competition gate before writing it.

    The gate needs UTF-8 text of 1 to 200 characters, not only white
    space; the brief needs one sentence. Fail loudly instead of
    writing an entry the gate would refuse.
    """
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def resolve_output_path():
    """Return the path the entry goes to.

    The grader's /output wins; a local run without a writable /output
    falls back to ./output beside this file.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        local_dir = os.path.join(os.path.dirname(__file__), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def write_entry(path, text):
    """Write the validated line to path, exactly as given."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    text = build_sentence()
    validate(text)
    write_entry(resolve_output_path(), text)


if __name__ == "__main__":
    main()
