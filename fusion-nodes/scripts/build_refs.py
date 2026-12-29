#!/usr/bin/env python3
"""Write subtitle-note sections to nodes/<Name>.md and refresh references/node-index.md's name index.

Usage: build_refs.py [NOTES.md ...]
An existing video number is replaced in its current file; other notes and human
metadata are preserved. New files leave their use and purposes TODO for review.
Run without inputs to regenerate only the alphabetical name index.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = '<!-- NODE-NAME-INDEX:START -->'
END = '<!-- NODE-NAME-INDEX:END -->'
# Shared sections live under the first actual node name, not the video title.
NAMES = {
    'MediaIn and MediaOut': 'MediaIn',
    'Auto Gain and Brightness Contrast': 'Auto Gain',
    'Merge and Multi-Merge': 'Merge',
    'Alpha Divide and Alpha Multiply': 'Alpha Divide',
    'Rectangle, Ellipse and Triangle': 'Rectangle',
    'B-Spline and Polygon Mask': 'B-Spline',
    'Bitmap Mask': 'Bitmap',
    'Render 3D': 'Renderer 3D',
    'Transform XF': 'Transform',
    'Paint - Part 1': 'Paint',
    'Text+ Modifiers': 'Text+',
}
ALIASES = {
    'MediaOut': 'MediaIn', 'Brightness Contrast': 'Auto Gain',
    'Multi-Merge': 'Merge', 'Alpha Multiply': 'Alpha Divide',
    'Ellipse': 'Rectangle', 'Triangle': 'Rectangle', 'Polygon': 'B-Spline',
    'Text+ Modifiers': 'Text+',
}
HEADING = re.compile(r'^## (.*?) \(video (\d+)[^\n]*', re.M)


def sections(text):
    """Return video number, heading name and exact section text from a batch."""
    matches = list(HEADING.finditer(text))
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        yield int(match[2]), match[1], text[match.start():end].strip() + '\n'


def replace_section(text, number, replacement):
    matches = list(HEADING.finditer(text))
    for i, match in enumerate(matches):
        if int(match[2]) != number:
            continue
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        # Lookup notes copied from the old index are human context, not video notes.
        extra = text.find('\n### Map-comp lookup note', match.end(), end)
        if extra != -1:
            end = extra
        return text[:match.start()] + replacement.rstrip() + '\n\n' + text[end:].lstrip('\n')
    # Keep source sections ahead of any supplemental lookup notes.
    extra = text.find('\n### Map-comp lookup note')
    if extra == -1:
        return text.rstrip() + '\n\n' + replacement
    return text[:extra].rstrip() + '\n\n' + replacement + text[extra:]


def main(paths):
    skill_path = ROOT / 'references/node-index.md'
    skill = skill_path.read_text()
    if skill.count(START) != 1 or skill.count(END) != 1 or skill.index(START) > skill.index(END):
        raise ValueError('references/node-index.md needs one ordered pair of NODE-NAME-INDEX markers')
    node_dir = ROOT / 'nodes'
    texts = {p: p.read_text() for p in node_dir.glob('*.md')}
    by_video = {}
    for path, text in texts.items():
        for match in HEADING.finditer(text):
            num = int(match[2])
            if num in by_video:
                raise ValueError(f'Video {num} appears more than once')
            by_video[num] = path
    changed = set()
    for source in paths:
        batch = list(sections(pathlib.Path(source).read_text()))
        if not batch:
            raise ValueError(f'No node-note sections in {source}')
        for number, name, section in batch:
            name = NAMES.get(name, ALIASES.get(name, name))
            if name in ('.', '..') or any(c in name for c in '/\\\0'):
                raise ValueError(f'Unsafe node name: {name!r}')
            path = by_video.get(number, node_dir / f'{name}.md')
            text = texts.get(path, "What it's for: TODO\nPurposes: TODO\n")
            texts[path] = replace_section(text, number, section)
            by_video[number] = path
            changed.add(path)
    # Validate the complete batch before writing any file.
    node_dir.mkdir(exist_ok=True)
    for path in sorted(changed):
        path.write_text(texts[path])
        print(path.relative_to(ROOT))
    names = {p.stem: p.stem for p in texts}
    names.update({name: target for name, target in ALIASES.items() if target in names})
    links = [f'[{name}](<../nodes/{names[name]}.md>)' for name in sorted(names, key=str.casefold)]
    lines = [' · '.join(links[i:i + 5]) for i in range(0, len(links), 5)]
    before, rest = skill.split(START, 1)
    _, after = rest.split(END, 1)
    skill_path.write_text(before + START + '\n\n' + '\n\n'.join(lines) + '\n\n' + END + after)
    print(f'Name index: {len(names)} entries; {len(texts)} node files')


if __name__ == '__main__':
    main(sys.argv[1:])
