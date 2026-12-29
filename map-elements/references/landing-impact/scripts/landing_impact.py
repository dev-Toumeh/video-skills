#!/usr/bin/env python3
"""Build a native Fusion dust group and the landing keys for an existing map plane."""

import argparse
import hashlib
import math
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import _dust


STYLES = {"default": _dust}

PARK_Z = -1.0
DROP_START_Z = 1.6
REFERENCE_REST_Z = 0.0010532
FIRST_HOP_Z = 0.14
SECOND_HOP_Z = 0.03
DUST_Z_GAP = REFERENCE_REST_Z - 0.0009
DUST_SCALE = 2.0

SQUASH_FRAMES = (-1, 0, 2, 4, 7)
SQUASH_X = (1.0, 1.08, 1.08, 0.98, 1.0)
SQUASH_Y = (1.0, 0.90, 0.90, 1.03, 1.0)

INPUTS = {
    "DropZ": "Transform3DOp.Translate.Z",
    "SquashX": "Transform3DOp.Scale.X",
    "SquashY": "Transform3DOp.Scale.Y",
}


def _key_tables(rest_z, scale, impact_frame, time_scale):
    """Build Fusion's SetKeyFrames table with handles relative to their key."""
    start_z = rest_z + (DROP_START_Z - REFERENCE_REST_Z)
    first_hop_z = rest_z + (FIRST_HOP_Z - REFERENCE_REST_Z)
    second_hop_z = rest_z + (SECOND_HOP_Z - REFERENCE_REST_Z)
    jump_third = (start_z - PARK_Z) / 3

    # Handles use (frame offset, value offset), measured from the exported spline.
    drop = (
        (-9, PARK_Z, None, (1/3, jump_third)),
        (-8, start_z, (-1/3, -jump_third), (8/3, 0)),
        (0, rest_z, (-8/3, 0.9), (2/3, 0)),
        (2, rest_z, (-2/3, 0), (4/3, 0.12)),
        (6, first_hop_z, (-4/3, 0), (4/3, 0)),
        (10, rest_z, (-4/3, 0.10), (2/3, 0.03)),
        (12, second_hop_z, (-2/3, 0), (2/3, 0)),
        (14, rest_z, (-2/3, 0), None),
    )

    def squash(factors):
        return [
            (frame, scale * factor,
             ((SQUASH_FRAMES[index - 1] - frame) / 3, 0) if index else None,
             ((SQUASH_FRAMES[index + 1] - frame) / 3, 0)
             if index + 1 < len(SQUASH_FRAMES) else None)
            for index, (frame, factor) in enumerate(zip(SQUASH_FRAMES, factors))
        ]

    tables = {}
    for suffix, rows in (("DropZ", drop), ("SquashX", squash(SQUASH_X)),
                         ("SquashY", squash(SQUASH_Y))):
        tables[suffix] = {}
        for offset, value, left, right in rows:
            key = {"value": value}
            for side, handle in (("LH", left), ("RH", right)):
                if handle is not None:
                    key[side] = (handle[0] * time_scale, handle[1])
            tables[suffix][impact_frame + offset * time_scale] = key
    return tables


def _number(value):
    return format(value, ".16g")


def _quote(value):
    """Quote a Fusion/Lua string, including a literal backslash in a file path."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    escaped = escaped.replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t")
    return f'"{escaped}"'


def _key_lua(plane_name, tables):
    blocks = []
    for suffix, keys in tables.items():
        rows = []
        for frame, key in keys.items():
            handles = "".join(
                f", {side} = {{ {_number(key[side][0])}, {_number(key[side][1])} }}"
                for side in ("LH", "RH") if side in key
            )
            rows.append(f"        [{_number(frame)}] = {{ {_number(key['value'])}{handles} }},")
        blocks.append(
            f'    {{ input = "{INPUTS[suffix]}", name = "{plane_name}_{suffix}", keys = {{\n'
            + "\n".join(rows) + "\n    } },"
        )
    tracks = "\n".join(blocks)
    return f'''function(ctx)
local comp = ctx.comp
local plane = assert(comp:FindTool("{plane_name}"), "Missing element plane {plane_name}")
assert(plane:GetAttrs().TOOLS_RegID == "ImagePlane3D", "Expected an ImagePlane3D")
local tracks = {{
{tracks}
}}
for _, track in ipairs(tracks) do
    track.port = assert(plane[track.input], "Missing input " .. track.input)
    local output = track.port:GetConnectedOutput()
    track.spline = output and output:GetTool()
    assert(not track.spline or track.spline:GetAttrs().TOOLS_RegID == "BezierSpline",
           "Input already driven by a non-spline tool: " .. track.input)
    local named = comp:FindTool(track.name)
    assert(not named or named == track.spline, "Spline name already in use: " .. track.name)
end
plane:SetInput("Transform3DOp.ScaleLock", 0)
for _, track in ipairs(tracks) do
    local spline = track.spline
    if not spline then
        spline = comp:BezierSpline({{}})
        track.port:ConnectTo(spline.Value)
    end
    spline:SetAttrs({{ TOOLS_Name = track.name }})
    ctx.set_keys(spline, track.keys)
end
return {{ plane = "{plane_name}", splines = #tracks }}
end
'''


def _dust_setting(group, first_frame, x, y, z, scale, impact, count):
    loader = group + "_Frames"
    plane = group + "_Plane"
    last_index = count - 1
    end = impact + last_index
    return f'''{{
    Tools = ordered() {{
        {group} = GroupOperator {{
            CtrlWZoom = false,
            Outputs = {{
                Output1 = InstanceOutput {{ SourceOp = "{plane}", Source = "Output", }},
            }},
            ViewInfo = GroupInfo {{
                Pos = {{ 0, 0 }},
                Size = {{ 385, 66, 192.5, 33 }},
                Direction = "Horizontal",
                PipeStyle = "Direct",
                Scale = 1,
                Offset = {{ -82.5, 0 }},
            }},
            Tools = ordered() {{
                {loader} = Loader {{
                    Clips = {{
                        Clip {{
                            ID = "Clip1",
                            Filename = {_quote(str(first_frame))},
                            FormatID = "PNGFormat",
                            Length = {count},
                            LengthSetManually = true,
                            TrimIn = 0,
                            TrimOut = {last_index},
                            ExtendFirst = 0,
                            ExtendLast = 0,
                            Loop = 0,
                            GlobalStart = {impact},
                            GlobalEnd = {end},
                        }},
                    }},
                    Inputs = {{
                        GlobalIn = Input {{ Value = {impact}, }},
                        GlobalOut = Input {{ Value = {end}, }},
                        PostMultiplyByAlpha = Input {{ Value = 1, }},
                    }},
                    ViewInfo = OperatorInfo {{ Pos = {{ 0, 0 }}, }},
                }},
                {plane} = ImagePlane3D {{
                    Inputs = {{
                        ["Transform3DOp.Translate.X"] = Input {{ Value = {_number(x)}, }},
                        ["Transform3DOp.Translate.Y"] = Input {{ Value = {_number(y)}, }},
                        ["Transform3DOp.Translate.Z"] = Input {{ Value = {_number(z)}, }},
                        ["Transform3DOp.Scale.X"] = Input {{ Value = {_number(scale)}, }},
                        ["Transform3DOp.Scale.Y"] = Input {{ Value = {_number(scale)}, }},
                        ["Transform3DOp.Scale.Z"] = Input {{ Value = {_number(scale)}, }},
                        MaterialInput = Input {{ SourceOp = "{loader}", Source = "Output", }},
                    }},
                    ViewInfo = OperatorInfo {{ Pos = {{ 165, 0 }}, }},
                }},
            }},
        }},
    }},
}}
'''


def landing_impact(element_png, plane_name, x, y, rest_z, scale, impact_frame, out_dir,
                   fps=60, style="default") -> dict:
    """Generate dust media, a paste-ready setting, and a fusion_run snippet.

    Coordinates and scale are from the resting ImagePlane3D. Impact is a comp
    frame. The map surface is at Z 0. The return value also includes the
    relative-handle key tables and a Merge3D connection hint.
    """
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", plane_name):
        raise ValueError("plane_name must be a Fusion tool identifier")
    if style not in STYLES:
        raise ValueError(f"Unknown landing impact style: {style}")
    if not all(math.isfinite(value) for value in (x, y, rest_z, scale, fps)):
        raise ValueError("Position, scale and fps must be finite")
    if rest_z <= 0 or scale <= 0 or fps <= 0:
        raise ValueError("rest_z, scale and fps must be positive")
    if not isinstance(impact_frame, int):
        raise ValueError("impact_frame must be an integer comp frame")

    dust = STYLES[style]
    count = math.ceil(dust.FRAME_COUNT * fps / dust.REFERENCE_FPS)
    group = plane_name + "_Dust"
    out_dir = Path(out_dir).expanduser().resolve()
    frames_dir = out_dir / f"{plane_name}_dust"
    setting_path = out_dir / f"{group}.setting"
    lua_path = out_dir / f"{plane_name}_Landing.lua"
    element_png = Path(element_png).expanduser()
    # Content-specific media paths avoid Fusion's path cache and preserve prior pastes.
    digest = hashlib.sha256(element_png.read_bytes())
    digest.update(f"{style}:{float(fps)}".encode())
    digest.update(Path(dust.__file__).read_bytes())
    stem = f"dust_{digest.hexdigest()[:16]}_"
    first_frame = frames_dir / f"{stem}0000.png"
    dust_z = rest_z - min(DUST_Z_GAP, rest_z / 2)
    keys = _key_tables(rest_z, scale, impact_frame, fps / dust.REFERENCE_FPS)

    frames_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out_dir) as temp:
        temp = Path(temp)
        if not first_frame.is_file():
            dust.generate_frames(element_png, temp, stem, count, fps)
            # Publish frame zero last so a retry never picks up a partial sequence.
            for frame in sorted(temp.glob(f"{stem}*.png"), reverse=True):
                frame.replace(frames_dir / frame.name)

        staged_setting = temp / setting_path.name
        staged_lua = temp / lua_path.name
        staged_setting.write_text(
            _dust_setting(group, first_frame, x, y, dust_z, DUST_SCALE * scale, impact_frame, count),
            encoding="utf-8",
        )
        staged_lua.write_text(_key_lua(plane_name, keys), encoding="utf-8")
        staged_setting.replace(setting_path)
        staged_lua.replace(lua_path)

    return {
        "frames_dir": str(frames_dir),
        "first_frame": str(first_frame),
        "frame_count": count,
        "setting": str(setting_path),
        "lua": str(lua_path),
        "group": group,
        "connect": f"Map_3D_Scene.SceneInputN={group}",
        "keys": keys,
    }


def main():
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("element_png", type=Path)
    parser.add_argument("plane_name")
    parser.add_argument("x", type=float)
    parser.add_argument("y", type=float)
    parser.add_argument("rest_z", type=float)
    parser.add_argument("scale", type=float)
    parser.add_argument("impact_frame", type=int)
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--fps", type=float, default=60)
    parser.add_argument("--style", choices=STYLES, default="default")
    print(json.dumps(landing_impact(**vars(parser.parse_args())), indent=2))


if __name__ == "__main__":
    main()
