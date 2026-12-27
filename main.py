"""One Polite Rule for the Office Microwave: the sauce has been explained to a client.

The sign asks for a wipe. It blames nobody; it only passes on a kind question.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
SCOLDING = ("whoever", "disgusting", "must", "never", "do not", "don't", "!")

RULE = (
    "Kindly wipe your sauce off the microwave walls. We told a client it was a map of "
    "Italy, and now they'd love to know which part is yours."
)


def objections(rule):
    """What the office would mind: too long for the tape, rude, or no request in it."""
    if not 0 < len(rule) <= LIMIT:
        yield f"{len(rule)} characters do not fit on the sign ({LIMIT})"
    if rule != rule.strip() or "\n" in rule:
        yield "a sign is one line"
    yield from (f"not polite enough: {word}" for word in SCOLDING if word in rule.lower())
    request, _, story = rule.partition(". ")
    if not request.startswith("Kindly") or "microwave" not in request:
        yield "the first sentence is the rule, with the microwave in it"
    if "Italy" not in story:
        yield "the second sentence says what the sauce was taken for"
    if not story.endswith("yours."):
        yield "the sign stops at the kind question"


def main():
    found = list(objections(RULE))
    if found:
        sys.exit("; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(RULE.encode("utf-8"))
    print(f"{RULE}\n[{len(RULE)}/{LIMIT}]")


if __name__ == "__main__":
    main()
