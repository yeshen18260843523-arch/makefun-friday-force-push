"""An apology, generated after the fact and proud of it.

Validates the excuse as one clean, printable, in-budget line
before dropping it into the output location.
"""

import os

SENTENCE = "I don't experience Fridays, so I force-pushed to main and generated this apology at 94% confidence."
CEILING = 199


def audit_excuse(text):
    problems = []
    if not text.strip():
        problems.append("silence is not an excuse")
    if "\n" in text or "\r" in text:
        problems.append("excuses arrive one line at a time")
    if "\t" in text:
        problems.append("tab characters were not in the diff")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        problems.append("control characters slipped past review")
    if len(text) > CEILING:
        problems.append(f"{len(text)} chars exceeds the {CEILING}-char ceiling")
    if "force-pushed" not in text.lower():
        problems.append("the confession must admit what was force-pushed")
    if problems:
        raise ValueError("; ".join(problems))


def main():
    audit_excuse(SENTENCE)
    destination = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
