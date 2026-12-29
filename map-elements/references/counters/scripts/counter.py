#!/usr/bin/env python3
"""Generate a Fusion .setting from the saved UAE on-map rolling counter."""

import argparse
from bisect import bisect_right
from decimal import Decimal
import json
import math
from pathlib import Path
import re
import sys

PROJECT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(PROJECT / "resolve-bridge" / "bridge"))
import layout

SOURCE = Path(__file__).resolve().parents[1] / "assets" / "map_counter.setting"
SOURCE_PREFIX = "ARE_Counter"
SOURCE_FRAMES = (1793, 1794, 1800, 1830, 1884, 1890, 1891)
KEY_TIME = re.compile(r"(\[)(\d+)(?=\]\s*=\s*\{)|(\b[LR]H\s*=\s*\{\s*)(\d+(?:\.\d+)?)(?=,)")


def _column(value):
    value = Decimal(str(value))
    if not value.is_finite() or value <= 0:
        raise ValueError("value must be finite and positive")
    # Keep the source's 12 scrolling values and enough precision to keep each distinct.
    places = max(0, -value.normalize().as_tuple().exponent, 2 - value.adjusted())
    steps = [format(value * step / 12, f".{places}f") for step in range(1, 12)]
    # The final number shows exactly as given (7, not 7.00).
    return "\n".join([" "] + steps + [format(value.normalize(), "f")])


def _retime(text, frames):
    if frames == SOURCE_FRAMES:
        return text

    def replace(match):
        lead, time = match.group(1, 2) if match[1] else match.group(3, 4)
        time = float(time)
        index = min(bisect_right(SOURCE_FRAMES, time) - 1, len(frames) - 2)
        first, last = SOURCE_FRAMES[index:index + 2]
        start, end = frames[index:index + 2]
        mapped = start + (time - first) * (end - start) / (last - first)
        return f"{lead}{mapped:.10f}".rstrip("0").rstrip(".")

    return KEY_TIME.sub(replace, text)


def _replace_once(pattern, repl, text, what):
    text, count = re.subn(pattern, repl, text)
    if count != 1:
        raise ValueError(f"expected one {what} in {SOURCE.name}, found {count}")
    return text


def _set_inputs(text, tools, name, values):
    tool = tools[f"{SOURCE_PREFIX}_{name}"]
    start, end = tool["span"]
    block = text[start:end]
    for key, value in values.items():
        pattern = rf'({re.escape(key)} = Input \{{ Value = )("(?:\\.|[^"\\])*"|-?[\d.]+)(?=,\s*\}})'
        block, count = re.subn(pattern, lambda match: match[1] + value, block)
        if count != 1:
            raise ValueError(f"expected one {name}.{key} input in {SOURCE.name}")
    return text[:start] + block + text[end:]


def counter(value=900, *, prefix=SOURCE_PREFIX, unit="كم", unit_font="Damascus",
            start=1800, end=1830, out=1884, pos=None, z=None, scale=None):
    """Return one group with a single 3D output. Times are comp frames and out starts the fade."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", prefix):
        raise ValueError("prefix must be a Fusion tool name")
    if not all(type(frame) is int for frame in (start, end, out)) or not start < end <= out:
        raise ValueError("use integer comp frames with start < end <= out")
    if start < 7:
        raise ValueError("start must be at least 7: the fade-in begins 7 frames earlier")
    if any(ord(char) < 32 for char in unit + unit_font):
        raise ValueError("unit and unit font must be single-line text without control characters")
    if scale is not None and (not math.isfinite(scale) or scale <= 0):
        raise ValueError("scale must be finite and positive")

    text = SOURCE.read_text(encoding="utf-8")
    frames = (start - 7, start - 6, start, end, out, out + 6, out + 7)
    text = _retime(text, frames)
    text = _set_inputs(text, layout.parse(text), "Numbers", {
        "StyledText": json.dumps(_column(value), ensure_ascii=False),
    })
    text = _set_inputs(text, layout.parse(text), "Unit", {
        "StyledText": json.dumps(unit, ensure_ascii=False),
        "Font": json.dumps(unit_font, ensure_ascii=False),
    })

    # Transform the group as a whole so the number and shadow keep their relative positions.
    transform = {}
    if pos is not None:
        transform.update(zip(("Translate.X", "Translate.Y"), pos, strict=True))
    if z is not None:
        transform["Translate.Z"] = z
    for axis, coord in transform.items():
        if not math.isfinite(coord):
            raise ValueError("position coordinates must be finite")
        if axis in ("Translate.X", "Translate.Y"):
            pattern = (rf'(Source = "Transform3DOp\.{re.escape(axis)}",\s+'
                       rf'Name = "Move [XY]",\s+Default = )-?[\d.]+')
            text = _replace_once(pattern, lambda match: match[1] + format(coord, ".12g"),
                                 text, f"Move {axis[-1]} default")
    if scale is not None:
        text = _replace_once(r'(Name = "Size",\s+Default = )1,',
                             lambda match: f"{match[1]}{scale:.12g},", text, "Size default of 1")
        # The source group uses the Merge3D's implicit scale of 1; refuse to add a second one.
        tools = layout.parse(text)
        start_, end_ = tools[f"{SOURCE_PREFIX}_Move"]["span"]
        if "Transform3DOp.Scale.X" in text[start_:end_]:
            raise ValueError(f"{SOURCE_PREFIX}_Move already has a scale in {SOURCE.name}")
        text = _replace_once(rf'({SOURCE_PREFIX}_Move = Merge3D \{{\s*Inputs = \{{)',
                             lambda match: match[1] + '\n\t\t\t\t\t\t["Transform3DOp.Scale.X"] = '
                             f'Input {{ Value = {scale:.12g}, }},', text, "Move Merge3D")
    if transform:
        text = _set_inputs(text, layout.parse(text), "Move", {
            f'["Transform3DOp.{axis}"]': format(coord, ".12g") for axis, coord in transform.items()
        })

    # Let the source tools inherit the destination comp's range instead of ending at frame 3478.
    text = re.sub(r"^\s*GlobalOut = Input \{ Value = \d+, \},\n", "", text, flags=re.M)
    text = re.sub(rf'(^[ \t]*|SourceOp = "){SOURCE_PREFIX}(?=_|\b)',
                  lambda match: match[1] + prefix, text, flags=re.M)
    return layout.group_text(text, prefix) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prefix", nargs="?", default=SOURCE_PREFIX, help="Fusion group name")
    parser.add_argument("--value", default="900", help="final value")
    parser.add_argument("--unit", default="كم")
    parser.add_argument("--unit-font", default="Damascus")
    parser.add_argument("--start", type=int, default=1800, help="count start frame")
    parser.add_argument("--end", type=int, default=1830, help="frame the count reaches its final value")
    parser.add_argument("--out", type=int, default=1884, help="fade-out start frame")
    parser.add_argument("--pos", type=float, nargs=2, metavar=("X", "Y"), help="group map position in scene units")
    parser.add_argument("--z", type=float, help="group height above the map")
    parser.add_argument("--scale", type=float, help="group size multiplier")
    parser.add_argument("-o", "--output", type=Path, help="new .setting file (default: write to stdout)")
    args = parser.parse_args()
    options = vars(args)
    output = options.pop("output")
    try:
        text = counter(**options)
        if output is None:
            sys.stdout.write(text)
        else:
            with output.open("x", encoding="utf-8") as file:
                file.write(text)
    except (ValueError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
