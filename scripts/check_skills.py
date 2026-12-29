#!/usr/bin/env python3
"""Check the local skills: broken links, missing anchors, and entry pages over their size budget.

Usage: python3 skills/scripts/check_skills.py   (exit 1 on a broken link or an oversized entry page)
Entry pages load whole on every use, so detail belongs in references/. Remotion's official skills are not checked."""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".local", "naseem-local", "remotion-official", "fusion-manual", "template"}  # template links resolve once it is copied
COMPANIONS = {"resolve-bridge", "map-generator"}
NOT_SHARED = [ROOT / "remotion-official", ROOT / "davinci-resolve-fusion/references/resolve-api.txt"]
ENTRY_MAX, DESCRIPTION_MAX = 13_500, 600
LINK = re.compile(r"\]\(<([^>]+)>\)|\]\(([^)\s]+)\)")


def slug(text):
    text = re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", r"\1", text).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-companions", action="store_true", help="require the sibling repositories")
    args = parser.parse_args()
    missing_companions = {ROOT.parent / name for name in COMPANIONS if not (ROOT.parent / name).is_dir()}
    not_shared = [path for path in NOT_SHARED if not path.exists()]
    problems = []
    if args.require_companions:
        problems.extend(f"Missing companion checkout: {path.name}" for path in sorted(missing_companions))
    skipped = 0
    pages = [p for p in ROOT.rglob("*.md") if not SKIP & set(p.relative_to(ROOT).parts)]
    for page in pages:
        text = page.read_text(encoding="utf-8")
        for a, b in LINK.findall(re.sub(r"```.*?```", "", text, flags=re.S)):
            target = unquote(a or b)
            if re.match(r"[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            file = (page.parent / path).resolve() if path else page
            name = page.relative_to(ROOT)
            if not args.require_companions and any(file.is_relative_to(folder) for folder in missing_companions):
                skipped += 1
                continue
            if any(file.is_relative_to(path) for path in not_shared):
                continue
            if not file.exists():
                problems.append(f"{name}: broken link {target}")
            elif anchor and file.suffix == ".md":
                heads = {slug(h) for h in re.findall(r"^#+ (.+)$", file.read_text(encoding="utf-8"), re.M)}
                if slug(anchor) not in heads and slug(anchor.replace("-", " ")) not in heads:
                    problems.append(f"{name}: missing anchor {target}")
    entries = [page for page in pages if page.name == "SKILL.md" and page.parent.parent == ROOT]
    for entry in [ROOT / "JOBS.md", *sorted(entries)]:
        text = entry.read_text(encoding="utf-8")
        size, found = len(text.encode()), re.search(r"^description: *(.*)$", text, re.M)
        if size > ENTRY_MAX:
            problems.append(f"{entry.relative_to(ROOT)}: {size} bytes, budget {ENTRY_MAX}: move detail to references/")
        if found and len(found[1]) > DESCRIPTION_MAX:
            problems.append(f"{entry.relative_to(ROOT)}: description {len(found[1])} characters, budget {DESCRIPTION_MAX}")
    print("\n".join(sorted(problems)) or f"OK: {len(pages)} pages")
    if skipped:
        print(f"{skipped} links require optional companion repositories")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
