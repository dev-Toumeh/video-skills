#!/usr/bin/env python3
"""check_layout.py: find messy node layout in an exported Fusion comp (read-only).

Usage: python3 check_layout.py <export.comp> [--prefix S1Fa_] [--far 1100]
Get the file with the bridge: fusion_export(item=<clip>, name=<anything>) -> {path}.

Reports:
  stacked  two nodes (in the same group or at top level) overlapping at all
  stray    a node far from every node it is connected to (default: more than 3 node widths)
  hidden   a wire from outside a group straight into a node inside it (not through a group input):
           invisible while the group is closed, so the group and the source look unconnected
  covered  an opened group's frame lying over another node or group
  group    a group whose opened view (GroupInfo Offset/Size/Scale) misses some of its own nodes,
           so it opens on an empty or partial area
Units are Fusion flow units: one node is about 110 wide and 33 high.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "resolve-bridge" / "bridge"))
from layout import parse, check, match_brace


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    prefix = argv[argv.index("--prefix")+1] if "--prefix" in argv else ""
    far = float(argv[argv.index("--far")+1]) if "--far" in argv else 330
    comp = parse(Path(argv[0]).read_text(encoding="utf-8", errors="replace"))
    issues = check(comp, prefix, far)
    print(f"{sum('pos' in t for t in comp.values())} placed nodes, {sum('group' in t for t in comp.values())} groups checked")
    print("\n".join(issues) if issues else "layout OK")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
