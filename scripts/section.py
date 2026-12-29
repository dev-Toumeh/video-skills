#!/usr/bin/env python3
"""Read one section of a long page instead of the whole page.

  python3 skills/scripts/section.py PAGE              list its headings with sizes
  python3 skills/scripts/section.py PAGE "WORDS"      print every section whose heading contains WORDS"""
import re
import sys
from pathlib import Path


def sections(text):
    """(level, title, body) per heading; a body runs to the next heading of the same or a higher level."""
    plain = re.sub(r"```.*?```", lambda m: re.sub(r"[^\n]", " ", m[0]), text, flags=re.S)
    heads = [(len(m[1]), m[2].strip(), m.start()) for m in re.finditer(r"(?m)^(#{1,6}) (.+)$", plain)]
    for i, (level, title, start) in enumerate(heads):
        end = next((s for lv, _, s in heads[i + 1:] if lv <= level), len(text))
        yield level, title, start, end, text[start:end].rstrip()


def main(argv):
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    page = Path(argv[1])
    if not page.exists():
        page = Path(__file__).resolve().parents[1] / argv[1]
    rows = list(sections(page.read_text(encoding="utf-8")))
    if len(argv) == 2:
        for level, title, _, _, body in rows:
            print(f"{'  ' * (level - 1)}{title}  ({len(body)})")
        return 0
    shown_to, found = -1, False
    for level, title, start, end, body in rows:
        if argv[2].lower() in title.lower() and start >= shown_to:
            print(body + "\n")
            shown_to, found = end, True
    if not found:
        sys.exit(f"no heading contains {argv[2]!r}; headings: " + "; ".join(r[1] for r in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
