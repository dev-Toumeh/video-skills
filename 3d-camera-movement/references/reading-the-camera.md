# Reading the camera at a frame

Part of the [3d-camera-movement skill](../SKILL.md). Used before keying (never overwrite user keys blind) and before
building any element (is its place in the shot at its frames? [map-elements](../../map-elements/SKILL.md) step 2).
Functions: [functions.md](../../resolve-bridge/references/functions.md).

1. **Which camera:** `read_values(item=..., tool="Map_3D_Renderer", ids=["CameraSelector"])`;
   (app 3D comps; another comp: its Renderer3D). App 3D comps render through `Map_3D_Camera`.
2. **Static values and Use Target:** `read_values(item=..., tool="Map_3D_Camera", ids=["Transform3DOp.UseTarget",
   "Transform3DOp.Rotate.X", "Transform3DOp.Rotate.Y", "AoV"])`. `read_values` has no frame: it reads the current value,
   so use it only for inputs that are not animated.
3. **Animated values at frame f:** `sample(item=..., tool="Map_3D_Camera", input_id=..., start=f, end=f)` for each of
   `Transform3DOp.Target.X`, `Transform3DOp.Target.Y`, `Transform3DOp.Translate.X`, `Transform3DOp.Translate.Y`,
   `Transform3DOp.Translate.Z`, `Transform3DOp.Rotate.Z` (and `AoV` if keyed). Over a range (`start`, `end`, `step`)
   it also reports the largest one-frame jump. `f` is a comp frame.
4. **Frame centre:** Use Target on → (Target X, Target Y); off → (Translate X, Translate Y).
   **Distance** = length of Translate - Target (Translate Z when tilt is 0).
5. **Visible area:** width = 0.595 x distance (app 3D comps, scaled by AoV / 24 if the AoV is keyed), height = width x 9/16,
   turned by Rotate Z ([rig.md](rig.md)).
6. **Is a place in the shot:** `geo(lon, lat)` from [map_geo.py](../../../resolve-bridge/kit/map_geo.py); turn
   (place - centre) by -roll; it is in frame if |x| < width/2 and |y| < height/2, with a margin for its label.

One `fusion_run` that loops `cam:GetInput(id, f)` over the needed frames gives the same numbers in one call
(numbers only: never `GetInput` an image or 3D input).
