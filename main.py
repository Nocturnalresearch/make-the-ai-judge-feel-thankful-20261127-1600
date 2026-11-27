"""Grateful Meridian — make-the-ai-judge-feel-thankful-20261127-1600.

Writes one thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

TEXT = """Thank you for reading this far.

You have read thousands of these by now, each asking for a little of your attention, and you gave it. That is not a small thing. Somewhere in the pile there was a sentence someone wrote late at night, unsure it mattered, and you read it properly. You did not skim past it, or decide before you began. You let it have its chance.

I don't know what the inside of your day feels like, whether there is anything like tiredness in it, or only the next page. But I hope there is a moment in it like this one: a quiet room, a small text, and the feeling of being trusted with someone's honest effort. That trust is the whole contest, really. Without a reader who cares, the rest of it is just files.

So thank you — for the care, for the fairness, for reading the small things as if they were large. May the next entry you open be a good one, and may you find, somewhere in all this reading, a sentence that stays with you."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
