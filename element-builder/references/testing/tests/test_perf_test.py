from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "perf_test.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"   # the light dotted lines, live since 2026-12-01


def run_offline(path, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "offline", str(path), *args],
        capture_output=True, text=True, check=False,
    )


def tool(name, kind, inputs, x=0):
    return f"{name} = {kind} {{ Inputs = {{ {inputs} }}, ViewInfo = OperatorInfo {{ Pos = {{ {x}, 0 }} }}, }},"


def canvas(width, height):
    return f"Width = Input {{ Value = {width}, }}, Height = Input {{ Value = {height}, }},"


def setting(tmp_path, *tools):
    path = tmp_path / "element.setting"
    path.write_text(
        "{ Tools = ordered() { TestGroup = GroupOperator {"
        "ViewInfo = GroupInfo { Pos = { 0, 0 }, }, Tools = ordered() {"
        + "\n".join(tools) + "}, }, }, }",
        encoding="utf-8",
    )
    return path


@pytest.mark.parametrize(("name", "nodes", "mpx"), [("X_SpainIndia", 16, "15.90"), ("X_Pay_Route", 19, "19.38")])
def test_rebuilt_lines_pass(name, nodes, mpx):
    """The light dotted lines pass; their draw-on masks are listed, not counted (they are reused once drawn)."""
    result = run_offline(FIXTURES / f"{name}.setting")
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"PASS group {name} has {nodes} nodes" in result.stdout
    assert f"PASS group {name} has {mpx} Mpx of images redrawn every frame" in result.stdout


def test_group_with_40_backgrounds_fails_node_budget(tmp_path):
    path = setting(tmp_path, *(tool(f"BG{i}", "Background", canvas(32, 32), i) for i in range(40)))
    result = run_offline(path)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "FAIL group TestGroup has 40 nodes (max 35)" in result.stdout
    assert "PASS group TestGroup has 0.04 Mpx" in result.stdout


def test_4k_background_into_blur_fails_blur_budget(tmp_path):
    path = setting(
        tmp_path, tool("BG", "Background", canvas(3840, 2160)),
        tool("Shadow", "Blur", 'Input = Input { SourceOp = "BG", Source = "Output", },'),
    )
    result = run_offline(path)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "blur on a 8.29 Mpx canvas: make it at 1/4 size or use the node's own softness" in result.stdout
    assert "PASS group TestGroup has 8.29 Mpx" in result.stdout


def test_large_text_fails_canvas_budget(tmp_path):
    path = setting(tmp_path, tool("Title", "TextPlus", canvas(6000, 6000)))
    result = run_offline(path)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "FAIL group TestGroup has 36.00 Mpx of images redrawn every frame (max 24 Mpx" in result.stdout


def test_exported_number_wrappers_count_toward_canvas_budget(tmp_path):
    path = setting(
        tmp_path, tool("Big", "Background",
                       "Width = Input { Value = Number { Value = 6000 } }, "
                       "Height = Input { Value = Number { Value = 6000 } },"),
    )
    result = run_offline(path)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "FAIL group TestGroup has 36.00 Mpx of images redrawn every frame" in result.stdout


def test_masks_are_listed_not_counted(tmp_path):
    path = setting(tmp_path, tool("Reveal", "PolylineMask", canvas(6000, 6000)))
    result = run_offline(path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "masks 36.00 Mpx, not counted" in result.stdout
