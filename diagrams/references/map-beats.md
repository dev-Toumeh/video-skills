# Diagram beats on a 3D map (Money S1-S3, china sv usa V1 92532-93200, 2026-11-26)

Placement, texture size, pops and shadows follow the [map-elements](../../map-elements/SKILL.md) Rules; this page is how the beats are built.
The example combines three graphic beats in one board.

- **Overlay groups on image planes**: draw 2D on a transparent canvas no larger than 3840x2160 (crop to the element for close-ups), put it on
  an `ImagePlane3D` that copies the plate's Translate/Scale, a hair above it (Z 0.002-0.0034), one group per scene.
- **$ and badges inside the country**, placed by lon/lat, scattered by hand (no ring/grid); label under each badge
  (Damascus Bold, ivory outline Thickness2 0.12 so it reads over water).
- **Arrows are Codex PNGs**, not thin mask lines; draw tail to tip with a RectangleMask wipe on a Merge over an
  arrow-size transparent Background; start at the $ edge, end at the badge edge. Place with the Merge's
  Center/Size/Angle; set FlipVert when `cos(angle) < 0` so the arc keeps bulging up.
- **Moving icon** (tanker, $): per-frame XYPath keys along a resampled Catmull-Rom route; check which way the image
  points (tanker bow up: Angle = heading - 90); dotted route = Text+ dots on a path + PolylineMask write-on.
- **Money via a country** ("like the ship"): Saudi -> USA (flash ring) -> destination; the destination object pops on
  its word.
- **3D-looking objects** (bank, factory): render the model flat in Blender (iso view, transparent, sRGB) to a PNG;
  Fusion mesh nodes (`SurfaceFBXMesh`) blacked out the whole render. Pop 0 -> 1.15x -> 1 over 10 f + soft shadow.
- **Blocked payment** (S3): a new $ rides the existing path (no new dots) and stops where it enters the country; on
  the word, same frame: red X (two rounded RectangleMasks +-45 deg on a red Background, Merge Size 0 -> 1.1 -> 1 in
  8 f, shadow), full-screen red flash (Merge after the renderer, Blend 0.35 -> 0 in 10 f), shake 2-3 px for 6 f
  (Transform after the renderer, Edges Mirror), the $ turns grey; timeline marker `SFX_ERROR` (red) for the sound.
- **Glow on a network** only on its beat (SoftGlow Gain 0 -> 1.6 -> 0): a lasting glow blurs the labels.
- **Timing of several money flows** (user, 2026-11-26): when the voice lists actions ("transfer money, finance a project,
  sell oil ... it has to go through this network"), only the objects pop on their words; ALL the money routes and coins
  move together on "it has to go through this network" (same window as the oil money, each passing the US flash).
- **One colour per flow** so they can be told apart: oil route near-black, oil money gold, bank transfer EU blue
  (0.22, 0.45, 1.0), factory transfer green (0.22, 0.80, 0.36). Darker blue/green vanished on the teal water.
- Re-keying a pasted group live: pasted splines get renamed (`<Tool><Input>`), so reach them via
  `tool[input]:GetConnectedOutput():GetTool()`; clear with `DeleteKeyFrames(-1e5, 1e5)` before `SetKeyFrames`.
