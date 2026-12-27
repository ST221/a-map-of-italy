"""One Polite Rule for the Office Microwave: the sauce has been explained to a client.

The sign asks for a wipe. It blames nobody; it only passes on a kind question.
"""

import os
from pathlib import Path

RULE = (
    "Kindly wipe your sauce off the microwave walls. We told a client it was a map of "
    "Italy, and now they'd love to know which part is yours."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(RULE, encoding="utf-8")
