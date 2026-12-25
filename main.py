#!/usr/bin/env python3
"""Write one witty text: an empty desk mug begging for a 3 PM refill."""

# Draft notes
# 1. It must read like a text, not a slogan: lowercase, needy, 3 PM.
# 2. "u up?" is the classic late-night opener; at 3 PM it is desperate.
# 3. The mug signs itself early ("— your mug, 3pm") or the joke floats.
# 4. "empty since lunch" gives emptiness a duration, not just a state.
# 5. A generic coffee request loses pairs; the plea needs a threat.
# 6. Best threat: the tea bag in the drawer winked at me — specific.
# 7. The wink is visual, office-clean and faintly scandalous at once.
# 8. A smug water bottle was funny but carried no consequence.
# 9. A coffee stain filing for custody made the mug sound like a lawyer.
# 10. Threatening to CC people drifted toward email, away from refill.
# 11. Eye contact with the water cooler was cute but slower to land.
# 12. "terrible decision" lets the reader finish it: settling for tea.
# 13. Ending on "decision" keeps one beat; no rival second punchline.
# 14. No decaf joke stacked on top; it would blunt the tea bag's wink.
# 15. Keep "3pm" literal so the afternoon timing is never in doubt.
# 16. Clean over a coworker's shoulder, tight inside the 159 gate.
# 17. Final shape: opener, identity, time, emptiness, wink, plea.

import os
import sys

ENTRY = (
    "u up? — your mug, 3pm, empty since lunch. the tea bag in your "
    "drawer just winked at me. refill me before I make a terrible "
    "decision."
)

MAX_CHARS = 159


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-159 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
