"""Offline regression checks for the approved landing and a second silhouette."""

import os
from pathlib import Path
import re
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy import ndimage

ELEMENT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ELEMENT / "scripts"))

from landing_impact import landing_impact, _key_tables


# Original media can be supplied for optional pixel and keyframe comparisons.
REFERENCE_DAM = os.environ.get("LANDING_IMPACT_REFERENCE_PNG")
EXPORT = os.environ.get("LANDING_IMPACT_REFERENCE_COMP")
NUMBER = r"[-+\d.eE]+"


def original_keys(export, name):
    block = re.search(rf"\b{name} = BezierSpline \{{.*?KeyFrames = \{{\n(.*?)\n\s*\}}",
                      export, re.S).group(1)
    keys = {}
    for line in block.splitlines():
        frame, value = re.search(rf"\[(\d+)\] = \{{ ({NUMBER})", line).groups()
        keys[int(frame)] = {"value": float(value)}
        for side, x, y in re.findall(rf"(LH|RH) = \{{ ({NUMBER}), ({NUMBER}) \}}", line):
            keys[int(frame)][side] = (float(x), float(y))
    return keys


def footprint(source):
    with Image.open(source) as texture:
        alpha = texture.convert("RGBA").resize((1024, 1024), Image.Resampling.LANCZOS)
        mask = np.pad(np.asarray(alpha.getchannel("A")) >= 16, 512)
    return mask


def band_coverage(alpha, mask):
    """Fraction of exterior contour reached by visible dust within a 100 px band."""
    border = mask & ~ndimage.binary_erosion(mask)
    exterior_band = (alpha >= 26) & ~mask
    nearest_dust = ndimage.distance_transform_edt(~exterior_band)
    return np.mean(nearest_dust[border] <= 100)


class LandingImpactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory(prefix="landing-impact-")
        cls.addClassCleanup(temp.cleanup)
        directory = Path(temp.name)
        cls.dam_source = directory / "wall.png"
        cls.icon_source = directory / "marker.png"
        wall = Image.new("RGBA", (256, 256))
        ImageDraw.Draw(wall).polygon(((20, 200), (35, 122), (100, 92), (220, 100), (240, 218)), fill="white")
        wall.save(cls.dam_source)
        marker = Image.new("RGBA", (256, 256))
        ImageDraw.Draw(marker).ellipse((34, 32, 222, 220), fill="white")
        marker.save(cls.icon_source)
        cls.dam = landing_impact(cls.dam_source, "ImagePlane3D1", 0.374863641806293, 0.279015,
                                 0.0010532, 0.377, 602, directory / "dam")
        cls.icon = landing_impact(cls.icon_source, "MapIcon", -0.5, 0.2, 0.01, 0.25, 100,
                                  directory / 'icon "{test}"', fps=24)

    def test_dust_dimensions_alpha_and_band(self):
        for result, source, fps, count in ((self.dam, self.dam_source, 60, 48), (self.icon, self.icon_source, 24, 20)):
            with self.subTest(source=source.name):
                mask = footprint(source)
                frames = sorted(Path(result["frames_dir"]).glob("*.png"))
                self.assertEqual(len(frames), count)
                self.assertEqual(result["frame_count"], count)
                self.assertEqual(frames[0], Path(result["first_frame"]))
                for i, frame in enumerate(frames):
                    with Image.open(frame) as image:
                        self.assertEqual(image.mode, "RGBA")
                        self.assertEqual(image.size, (2048, 2048))
                        alpha = np.asarray(image.getchannel("A"))
                        if i * 60 / fps >= 6:
                            self.assertLessEqual(alpha[mask].max(), 63)
                        if i == count - 1:
                            self.assertEqual(alpha.max(), 0)
                        if i in (10, round(10 * fps / 60)):
                            coverage = band_coverage(alpha, mask)
                            self.assertGreater(coverage, 0.7)
                            print(f"{source.name} at {fps} fps, frame {i}: band coverage {coverage:.1%}",
                                  flush=True)

    @unittest.skipUnless(REFERENCE_DAM, "optional approved pixel reference")
    def test_dam_matches_approved_pixels(self):
        source = Path(REFERENCE_DAM)
        with tempfile.TemporaryDirectory() as output:
            result = landing_impact(source, "ImagePlane3D1", 0.374863641806293, 0.279015,
                                    0.0010532, 0.377, 602, output)
            self.assert_approved_pixels(result, source.parent / "dust_impact_v2")

    def assert_approved_pixels(self, result, approved_frames):
        for index in (0, 6, 10, 16, 33, 47):
            with self.subTest(frame=index):
                first = Path(result["first_frame"])
                generated = first.with_name(f"{first.stem[:-4]}{index:04d}.png")
                approved = approved_frames / f"dust_impact_v2_{index:04d}.png"
                with Image.open(generated) as new, Image.open(approved) as old:
                    self.assertIsNone(ImageChops.difference(new, old).getbbox(alpha_only=False))

    def test_setting_structure_and_loader(self):
        for result, impact, count, position, scale in (
            (self.dam, 602, 48, (0.374863641806293, 0.279015, 0.0009), 0.754),
            (self.icon, 100, 20, (-0.5, 0.2, 0.01 - 0.0001532), 0.5),
        ):
            with self.subTest(group=result["group"]):
                setting = Path(result["setting"]).read_text()
                fields = re.sub(r'"(?:\\.|[^"\\])*"', '""', setting)
                depth = 0
                for brace in re.findall(r"[{}]", fields):
                    depth += 1 if brace == "{" else -1
                    self.assertGreaterEqual(depth, 0)
                self.assertEqual(depth, 0)
                group = result["group"]
                self.assertIn(f"{group} = GroupOperator", setting)
                self.assertIn(f'{group}_Frames = Loader', setting)
                self.assertIn(f'{group}_Plane = ImagePlane3D', setting)
                self.assertIn(f'Output1 = InstanceOutput {{ SourceOp = "{group}_Plane"', setting)
                self.assertIn(f'MaterialInput = Input {{ SourceOp = "{group}_Frames"', setting)
                self.assertIn(f"SceneInputN={group}", result["connect"])
                self.assertEqual(re.findall(r"\bLoop = (\d+),", setting), ["0"])
                self.assertIn("PostMultiplyByAlpha = Input { Value = 1, }", setting)
                self.assertIn(f"Length = {count},", setting)
                self.assertIn(f"TrimOut = {count - 1},", setting)
                end = impact + count - 1
                self.assertIn(f"GlobalStart = {impact},", setting)
                self.assertIn(f"GlobalEnd = {end},", setting)
                self.assertIn(f"GlobalIn = Input {{ Value = {impact}, }}", setting)
                self.assertIn(f"GlobalOut = Input {{ Value = {end}, }}", setting)
                for axis, value in zip("XYZ", position):
                    self.assert_plane_value(setting, f"Translate.{axis}", value)
                    self.assert_plane_value(setting, f"Scale.{axis}", scale)

    def assert_plane_value(self, setting, field, expected):
        value = re.search(rf'"Transform3DOp\.{re.escape(field)}"\] = Input '
                          rf'\{{ Value = ({NUMBER}),', setting).group(1)
        self.assertAlmostEqual(float(value), expected, places=14)

    @unittest.skipUnless(EXPORT, "optional original Fusion export")
    def test_60_fps_keys_match_export(self):
        export = Path(EXPORT).read_text()
        snippet = Path(self.dam["lua"]).read_text()
        for suffix, actual in self.dam["keys"].items():
            name = f"ImagePlane3D1_{suffix}"
            self.assertIn(f'name = "{name}"', snippet)
            expected = original_keys(export, name)
            self.assertEqual(actual.keys(), expected.keys())
            for frame, key in actual.items():
                reference = expected[frame]
                self.assertEqual(key.keys(), reference.keys())
                self.assertAlmostEqual(key["value"], reference["value"], places=14)
                for side in set(key) - {"value"}:
                    self.assertAlmostEqual(frame + key[side][0], reference[side][0], places=11)
                    self.assertAlmostEqual(key["value"] + key[side][1],
                                           reference[side][1], places=14)
        self.assertIn('plane:SetInput("Transform3DOp.ScaleLock", 0)', snippet)
        self.assertIn("ctx.set_keys(spline, track.keys)", snippet)

    def test_24_and_30_fps_keys_keep_fractional_times_and_handles(self):
        for fps, keys in ((24, self.icon["keys"]), (30, _key_tables(0.01, 0.25, 100, 0.5))):
            for suffix, original in self.dam["keys"].items():
                actual = keys[suffix]
                self.assertEqual(len(actual), len(original))
                for frame, key in original.items():
                    retimed = actual[100 + (frame - 602) * (fps / 60)]
                    for side in set(key) - {"value"}:
                        self.assertAlmostEqual(retimed[side][0], key[side][0] * fps / 60)
            self.assertEqual(next(iter(keys["DropZ"].values()))["value"], -1)
            self.assertEqual(keys["DropZ"][100]["value"], 0.01)
            self.assertEqual(keys["SquashX"][100]["value"], 0.25 * 1.08)
            self.assertEqual(keys["SquashY"][100]["value"], 0.25 * 0.9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
