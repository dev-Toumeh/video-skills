#!/usr/bin/env python3
"""Make a new element's test environment from the standard 3D one: same map scene and camera move, no test elements.

    1. fusion_export(item="Fusion Composition", timeline="3D Test", name="3d_test_base")
    2. python3 new_env.py <export.comp> <out.comp> [prefix ...]     # prefixes of test elements to drop (default E_ X_)
    3. In skill-tests: new timeline "<Element>" + Fusion Composition, item:ImportFusionComp(out.comp) (see SKILL.md)

Keeps every other tool (map planes, camera and its key splines, scene, renderer); unhooks the dropped ones from
Map_3D_Scene and from 2D merges.
"""
import re
import sys

TOOL = re.compile(r'^\t\t(\w+) = (\w+) \{', re.M)


def blocks(text):
    """Top-level tools of a .comp: (name, start, end) by brace matching from each 'name = Kind {' at depth 2."""
    out = []
    for m in TOOL.finditer(text):
        i = text.index('{', m.end() - 1); d = 0
        for k in range(i, len(text)):
            d += {'{': 1, '}': -1}.get(text[k], 0)
            if d == 0:
                break
        end = k + 1
        if text[end:end + 1] == ',':
            end += 1
        out.append((m.group(1), m.start(), end))
    return out


def strip(text, prefixes):
    drop = [b for b in blocks(text) if b[0].startswith(tuple(prefixes))]
    names = {b[0] for b in drop}
    for name, a, b in sorted(drop, key=lambda x: -x[1]):
        text = text[:a] + text[b:]
    # unhook inputs that pointed at a dropped tool
    pre = '|'.join(map(re.escape, prefixes))
    text = re.sub(r'\n\t+[\w\[\]".]+ = Input \{\s*SourceOp = "(?:' + pre + r')\w*",\s*Source = "\w+",\s*\},?', '', text)
    # the 2D chain to MediaOut may have run through a dropped merge: feed MediaOut from the map renderer again
    mo = [b for b in blocks(text) if b[0] == 'MediaOut1']
    if mo and 'SourceOp' not in text[mo[0][1]:mo[0][2]]:
        a = text.index('Inputs = {', mo[0][1]) + len('Inputs = {')
        text = text[:a] + '\n\t\t\t\tInput = Input { SourceOp = "Map_3D_Renderer", Source = "Output", },' + text[a:]
    return text, sorted(names)


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    prefixes = sys.argv[3:] or ['E_', 'X_']
    text, dropped = strip(open(src, encoding='utf-8').read(), prefixes)
    left = [n for n in re.findall(r'SourceOp = "(\w+)"', text) if n.startswith(tuple(prefixes))]
    open(dst, 'w', encoding='utf-8').write(text)
    print('dropped', len(dropped), 'tools; dangling links left:', sorted(set(left)) or 'none')
