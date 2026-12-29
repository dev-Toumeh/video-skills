#!/usr/bin/env python3
"""Build a layered portrait cover and PNG from a 2160 × 3840 still with PhotoCraft."""
import argparse
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("still", type=Path)
    parser.add_argument("title")
    parser.add_argument("output", type=Path, help="output stem without an extension")
    parser.add_argument("--font", required=True, help="installed font family")
    parser.add_argument("--cli", default="photocraft-cli")
    args = parser.parse_args()
    if not args.still.is_file():
        parser.error(f"Still does not exist: {args.still}")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    project = args.output.with_name(args.output.name + ".pcraft")
    preview = args.output.with_name(args.output.name + ".png")
    if project.exists() or preview.exists():
        parser.error("Choose a new output stem to preserve the existing cover.")
    text = {
        "x": 1080, "y": 760, "text": args.title, "align": "center",
        "font": args.font, "weight": 700, "size": 190, "color": "#ffffff", "name": "Title",
    }
    stroke = {"size": 18, "position": "outside", "color": "#000000"}
    subprocess.run([
        args.cli, "run", str(args.still.resolve()),
        "--cmd", "type.create", "--params", json.dumps(text, ensure_ascii=False),
        "--cmd", "layer.layerStyle.stroke", "--params", json.dumps(stroke),
        "--out", str(project.resolve()),
    ], check=True)
    subprocess.run([
        args.cli, "run", str(project.resolve()),
        "--cmd", "image.imageSize", "--params", '{"width":1080,"height":1920}',
        "--out", str(preview.resolve()),
    ], check=True)


if __name__ == "__main__":
    main()
