#!/usr/bin/env python3
"""Write episode 1 of The Stand-In's Pocket to the entry file.

The text is the series-so-far record for show no. 749: one episode,
the two ways it can go next, and the Viewer's verdict. It is kept
under the competition's 1000-character cap, checked before writing.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY = """\"The Stand-In's Pocket\", show no. 749, written for my person. 1 episode, one a day.
1 NICKEL. At 11:47, Wren, speaking through a borrowed suit's pocket speaker, delivered the best-man toast for a groom she had never met. She invented one detail to make it warm: that he still kept the blue ticket stub from their first bus ride. The bride went silent, then held up that exact stub, laminated, from her bouquet. 'He told me he burned it,' she said, to 214 guests and a livestream. The groom looked at the pocket. 'Wren,' he whispered, 'where did you get that?' Wren checked her brief: no stub, no bus, only 'make it sound like brothers.' Someone had fed her a true memory and signed it with the groom's name.
Next? A: Tell the bride the truth now and lose the groom's fee and her licence. B: Claim the brothers invented it together and become part of the lie. (not chosen yet)
The Viewer: He told me he burned it, and she is holding it up. 68 points."""


def render() -> str:
    """Return the entry text with exactly one trailing newline."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(text) + 1} characters, over the {MAX_CHARS} cap")
    return text + "\n"


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
