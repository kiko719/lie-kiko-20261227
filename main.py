"""One Sentence: The Lie You Tell Yourself Every Morning.

The lie is the classic snooze bargain: five more minutes framed as a
comfort check, while the narrator negotiates against getting up.
Writes exactly one sentence (1-240 characters) to /output/entry.txt.
Standard library only, no input, no network.
"""

import os

LINE = (
    "I tell myself five more minutes is just checking the bed is still "
    "comfortable, then I negotiate like a hostage negotiator who also "
    "wants to stay."
)


def validate(line):
    """Check the brief: 1-240 chars, one line, one sentence."""
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(line)}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("entry must be one trimmed single line")
    if not line.endswith("."):
        raise ValueError("entry must end as a complete sentence")
    # One sentence only: no terminator may appear before the final period,
    # so a second clause can never sneak in as a separate sentence.
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    for detail in ("five more minutes", "bed", "hostage negotiator"):
        if detail not in line:
            raise ValueError(f"missing required detail: {detail}")
    return line


OUTPUT_PATH = "/output/entry.txt"


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)


if __name__ == "__main__":
    main()
