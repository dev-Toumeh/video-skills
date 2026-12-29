#!/usr/bin/env python3
"""Check a Fusion map element's node, canvas, blur, and render budgets."""

import argparse
from collections import deque
from datetime import date
import math
from pathlib import Path
import re
import sys

# 2026-12-01: 131 + 146 nodes cost 0.70 s/frame (0.04 s without the lines).
# Full-size Gaussian shadows accounted for 80% of the cost. The rebuild
# used 16 + 19 nodes and 35 Mpx of Text+ canvases across both lines at 0.13 s/frame.
DEFAULT_BUDGET_MPX = 24
MAX_BLUR_MPX = 2
DEFAULT_BUDGET_S = 0.05

TESTING_DIR = Path(__file__).resolve().parents[1]
LOG_PATH = TESTING_DIR / "references" / "performance-log.md"
ROOT = TESTING_DIR.parents[3]
sys.path.insert(0, str(ROOT / "resolve-bridge" / "bridge"))
import layout

# images redrawn every frame count against the budget; masks change only while they animate (a draw-on), then
# Fusion reuses them, so they are listed but not counted (Claude, 2026-12-01: counting them failed the light lines)
CANVAS_TOOLS = {"TextPlus", "Background", "FastNoise", "BetterResize"}
MASK_TOOLS = {"PolylineMask", "BSplineMask", "EllipseMask", "RectangleMask"}
REPEATS = 2           # each render is timed twice, the faster one counts (other work on the Mac only slows it)
BLUR_TOOLS = {"Blur", "Glow", "SoftGlow", "Defocus", "DirectionalBlur"}
NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
DIMENSION = re.compile(
    r'(?:\["(Width|Height)"\]|\b(Width|Height))\s*=\s*Input\s*\{\s*'
    rf'Value\s*=\s*(?:Number\s*\{{\s*Value\s*=\s*)?({NUMBER})\s*(?=[,}}])|"(?:[^"\\]|\\.)*"',
    re.DOTALL,
)
LOG_HEADER = (
    "| date | clip | group | nodes | Mpx | s/frame added | result |\n"
    "|---|---|---|---|---|---|---|\n"
)

RENDER_LUA = """local a = ctx.args
local ok, err = pcall(function() return comp:Render({Start=a.first, End=a.last, Wait=true, Quiet=true}) end)
local k=0 while comp:GetAttrs().COMPB_Locked and k<20 do comp:Unlock() k=k+1 end
if not ok or not err then error("render failed for frames " .. a.first .. "-" .. a.last .. ": " .. tostring(err)) end
return {locked = comp:GetAttrs().COMPB_Locked}"""

PASS_LUA = """local t = comp:FindTool(ctx.args.name)
if not t then error("missing group " .. ctx.args.name) end
t:SetAttrs({TOOLB_PassThrough = ctx.args.off})
return {off = t:GetAttrs().TOOLB_PassThrough}"""


def canvas_mpx(comp_text, tool):
    start, end = tool["span"]
    dimensions = {
        bare or quoted: float(value)
        for quoted, bare, value in DIMENSION.findall(comp_text, start, end)
        if value
    }
    width, height = dimensions.get("Width", 0), dimensions.get("Height", 0)
    if width > 0 and height > 0:
        return width * height / 1_000_000
    return 0


def upstream_canvas(name, comp, canvases):
    """Find the nearest sized source across the parsed inputs."""
    pending = deque([name])
    visited = {name}
    while pending:
        for _, source in comp[pending.popleft()]["inputs"]:
            if source in visited or source not in comp:
                continue
            if canvases[source]:
                return canvases[source]
            visited.add(source)
            pending.append(source)
    return 0


def check(passed, message):
    print(f"{'PASS' if passed else 'FAIL'} {message}", flush=True)
    return passed


def offline_checks(comp_text, budget_mpx, groups=None):
    comp = layout.parse(comp_text)
    for tool in comp.values():
        if tool["type"] == "GroupOperator":
            tool.setdefault("group", {})
    group_sizes = layout.group_sizes(comp)
    roots = {name: [] for name in group_sizes if comp[name]["parent"] is None}
    for name, tool in comp.items():
        parent = tool["parent"]
        while parent is not None and comp[parent]["parent"] is not None:
            parent = comp[parent]["parent"]
        if parent in roots:
            roots[parent].append(name)

    groups = list(roots) if groups is None else groups
    if not groups:
        raise ValueError("no top-level groups found")
    missing = [name for name in groups if name not in roots]
    if missing:
        raise ValueError("top-level groups not found: " + ", ".join(missing))

    # Group spans include their children and must not borrow a child's dimensions.
    canvases = {
        name: 0 if name in group_sizes else canvas_mpx(comp_text, tool)
        for name, tool in comp.items()
    }
    results = {}
    for group in groups:
        members = roots[group]
        nodes = group_sizes[group]
        mpx = sum(canvases[name] for name in members if comp[name]["type"] in CANVAS_TOOLS)
        country = layout.is_country_group(group, comp)
        nodes_ok = check(nodes <= layout.MAX_GROUP_NODES or country,
                         f"group {group} has {nodes} nodes (max {layout.MAX_GROUP_NODES}"
                         + (", country stack: allowed)" if country else ")"))
        masks = sum(canvases[name] for name in members if comp[name]["type"] in MASK_TOOLS)
        canvas_ok = check(mpx <= budget_mpx,
                          f"group {group} has {mpx:.2f} Mpx of images redrawn every frame (max {budget_mpx:g} Mpx; "
                          f"masks {masks:.2f} Mpx, not counted)")
        blurs = [(name, upstream_canvas(name, comp, canvases))
                 for name in members if comp[name]["type"] in BLUR_TOOLS]
        if not blurs:
            check(True, f"group {group} has 0 blur nodes (max {MAX_BLUR_MPX:g} Mpx per blur)")
        blur_ok = True
        for name, size in blurs:
            if not size:
                message = f"group {group}, {name}: no upstream canvas dimensions found"
            else:
                message = f"group {group}, {name}: blur on a {size:.2f} Mpx canvas"
            if size > MAX_BLUR_MPX:
                message += ": make it at 1/4 size or use the node's own softness"
            else:
                message += f" (max {MAX_BLUR_MPX:g} Mpx)"
            blur_ok = check(size <= MAX_BLUR_MPX, message) and blur_ok
        results[group] = nodes, mpx, nodes_ok and canvas_ok and blur_ok
    return results


def bridge_call(client, op, args, timeout):
    try:
        answer = client.call(op, args, timeout)
    except SystemExit as error:
        raise RuntimeError(f"{op}: {error}") from error
    if not answer["ok"]:
        raise RuntimeError(f"{op}: {answer['error']}")
    return answer["result"]


def append_log(rows):
    with LOG_PATH.open("a", encoding="utf-8") as log:
        header = LOG_HEADER if log.tell() == 0 else ""
        log.write(header + "".join(rows))


def live(args):
    import claude_bridge_client as client

    where = {"item": args.clip, **({"timeline": args.timeline} if args.timeline else {})}
    exported = bridge_call(client, "fusion_export", {**where, "name": "perf_test"}, 120)
    results = offline_checks(Path(exported["path"]).read_text(encoding="utf-8"),
                             DEFAULT_BUDGET_MPX, args.groups)
    print(f"Timing {args.clip} with all groups on and each test group off in turn "
          f"(best of {REPEATS}, wall clock).", flush=True)
    import time

    def run(lua, label, **values):
        return bridge_call(client, "fusion_run", {**where, "run": lua, "label": label, "args": values}, 600)

    def seconds(first, last):
        best = None
        for _ in range(REPEATS):
            start = time.perf_counter()
            run(RENDER_LUA, "perf_test render", first=first, last=last)
            took = time.perf_counter() - start
            best = took if best is None else min(best, took)
        return best

    timing_error = None
    costs = {}
    switched = []
    try:
        for group in args.groups:
            if run(PASS_LUA, "perf_test check", name=group, off=False)["off"]:
                raise RuntimeError(f"group {group} could not be switched on")
        added = {group: [] for group in args.groups}
        for first, last in args.frames:
            count = last - first + 1
            on = seconds(first, last)
            for group in args.groups:
                run(PASS_LUA, "perf_test off", name=group, off=True)
                switched.append(group)
                off = seconds(first, last)
                run(PASS_LUA, "perf_test on", name=group, off=False)
                switched.remove(group)
                cost = (on - off) / count
                added[group].append(cost)
                print(f"TIME {group} frames {first}-{last}: on {on/count:.4f}, off {off/count:.4f}, "
                      f"added {cost:+.4f} s/frame", flush=True)
        costs = {group: max(values) for group, values in added.items()}
    except (RuntimeError, ValueError, KeyError, TypeError, IndexError, OSError) as error:
        timing_error = error
    finally:
        for group in list(switched):      # never leave an element switched off
            run(PASS_LUA, "perf_test restore", name=group, off=False)

    rows = []
    passed = True
    for group, (nodes, mpx, offline_ok) in results.items():
        if timing_error is None:
            cost = costs[group]
            timing_ok = check(cost <= args.budget_s,
                              f"group {group} adds {cost:+.4f} s/frame worst case "
                              f"(max {args.budget_s:g} s/frame)")
            added = f"{cost:+.4f}"
            result = "PASS" if offline_ok and timing_ok else "FAIL"
        else:
            check(False, f"group {group} timing: {timing_error}")
            added, result = "—", "FAIL"
        clip = f"{args.timeline} / {args.clip}" if args.timeline else args.clip
        rows.append(f"| {date.today()} | {clip.replace('|', '&#124;')} | {group} | "
                    f"{nodes} | {mpx:.2f} | {added} | {result} |\n")
        passed = passed and result == "PASS"
    append_log(rows)
    return 0 if passed else 1


def budget(value):
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("budget must be finite and nonnegative")
    return number


def groups_arg(value):
    groups = [part.strip() for part in value.split(",")]
    if not all(groups) or len(groups) != len(set(groups)):
        raise argparse.ArgumentTypeError("expected distinct comma-separated group names")
    return groups


def ranges_arg(value):
    ranges = []
    for part in value.split(","):
        match = re.fullmatch(r"\s*(-?\d+)\s*-\s*(-?\d+)\s*", part)
        if not match or int(match[1]) > int(match[2]):
            raise argparse.ArgumentTypeError("expected comma-separated frame ranges (e.g. 60-119,120-200)")
        ranges.append([int(match[1]), int(match[2])])
    return ranges


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    offline = modes.add_parser("offline")
    offline.add_argument("file", type=Path)
    offline.add_argument("--budget-mpx", type=budget, default=DEFAULT_BUDGET_MPX)
    online = modes.add_parser("live")
    online.add_argument("--clip", required=True)
    online.add_argument("--timeline", default="", help="the clip's timeline when it is not the current one")
    online.add_argument("--groups", type=groups_arg, required=True)
    online.add_argument("--frames", type=ranges_arg, required=True)
    online.add_argument("--budget-s", type=budget, default=DEFAULT_BUDGET_S)
    args = parser.parse_args(argv)
    try:
        if args.mode == "live":
            return live(args)
        results = offline_checks(args.file.read_text(encoding="utf-8"), args.budget_mpx)
        return 0 if all(passed for _, _, passed in results.values()) else 1
    except (OSError, ValueError, RuntimeError, SystemExit) as error:
        check(False, str(error))
        return 1


if __name__ == "__main__":
    sys.exit(main())
