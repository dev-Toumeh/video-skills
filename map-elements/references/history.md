# map-elements: history

Dated stories behind the [map-elements](../SKILL.md) rules that belong to no single element (placement, textures, pops, shadows, arrows, buildings). Read only when a rule needs its background.
Moved from the retired graphics page (2026-12-01). Country, flag and outline stories went to [countries history](countries/references/history.md).

## From country-overview-graphics.md (before 2026-11-27 cleanup)

Built by a project-specific source (group `S1_USA` on an ImagePlane3D over the USA plate).
User corrections, in the order they came:

- **The section is about one country: the camera stays above it.** No world opening; the whole-world map is
  for the next section (several countries). The opening shows the **whole country** (USA = Alaska + mainland).
- **Zoom out, don't worry** about sharpness: wide shots (distance about 1.3-1.6x the mainland framing), never
  hugging the subject.
- **Icons inside the country, placed by lon/lat, never on borders or coasts**, labels below still on land; use the
  empty side of the country (the west was empty). Check badge edges and label with a point-in-polygon test on
  `data/geometry_<ISO3>.geojson`. Scatter unevenly, as if by hand; no ring, no grid, no closing polygon.
- **Links are real arrows (PNG from Codex), not thin mask lines.** Each arrow starts at the edge of the $, not
  its centre, and ends at the badge edge; it draws tail to tip (RectangleMask wipe on a Merge over an
  arrow-size transparent Background), then the badge pops in on its word. Codex spec:
  a project-specific source (2400x800, tail (80,560) tip (2320,560), arc up).
  Place with the Merge's own Center/Size/Angle/FlipVert (FlipVert when cos(angle) < 0 keeps arcs bulging up).
- **Soft drop shadow under every badge, arrow and the $**: native only — BrightnessContrast Gain 0 -> Blur
  (10-14) -> Merge under, Center offset (+0.003, -0.014), Blend 0.35 (keyed with the element's pop).
- Labels: Text+ Damascus Bold with an ivory outline (Enabled2, Thickness2 0.12) so they read over water.
- Overlay canvas 1.5x (5760x3240) so close shots stay sharp; Merge sizes x1.5.

## Next section on the same board (Money S2, 2026-11-26)

- Routes: the user's dotted line (Text+ `LayoutType` 3, "●   " x N, `PositionOnPath` = `(time % 24) * 0.0008`)
  with path points `X = x - 0.5, Y = y - 0.5` (same as PolylineMask, verified), revealed by a thick PolylineMask
  write-on along the same points. Moving icons: per-frame XYPath keys from the same resampled points.
- Colours on Ivory Teal: teal dots vanish on the water; oil route near-black, money routes gold.
- Wide rolled shots on the world plate show black past its top: keep wide targets near lat 20-25 and roll <= 2 deg.
- Stills from the Edit page can repeat an old frame: export each still twice (2 s apart) and use the second.
- **Icon heading:** check which way the icon image points. `Oil Tanker Ship.png` has its bow UP: Angle = path heading - 90.
- **"Transfers money / finances a project" beats (Money S2, 2026-11-26):** each destination gets a 3D-looking building
  (bank on the EU, factory on Algeria) that pops in **on its own word** (0 -> 1.15x -> 1 over ~10 frames, soft shadow as
  above). The money never goes straight: Saudi -> USA (flash at the US) -> back to the building, "like the ship" (the $
  is a moving icon on a dotted gold route). Build: `S2_Transfers` section of `money_s1_build.py`.
- **3D models = flat Blender iso renders, not Fusion meshes:** `SurfaceFBXMesh` with these OBJ/FBX models blacked out
  the whole render. Render the model in Blender (iso view, transparent, sRGB) to a PNG and use a Loader
  (`assets/3d-objects/money/*_iso.png`, script in the session scratchpad `render_iso.py`).
- **Blocking beat (Money S3, 2026-11-26):** group `S3_Block` (`money_s1_build.py`): the new $ rides the existing payment
  path (no new dots) and stops where it enters the USA; red X = two rounded RectangleMasks (+-45 deg) on a red
  Background, popped by the Merge Size, soft shadow. Full-screen parts go after the renderer (`S3_Shake` Transform,
  Edges Mirror, 2-3 px for 6 f -> `S3_Flash` Merge red 35% -> 0 over 10 f -> MediaOut). Timeline marker `SFX_ERROR`.
  Fusion scripting cannot put a new node inside an existing group (AddTool and Paste land top-level); place it next to
  the group. A glow on the overlay blurs its labels: keep it only on its beat.

## Military S1 factories (2026-11-27)

- **Icons for real places sit at their real sites, and the shot shows the whole country** (user: "show the whole USA
  ... don't gather them just in the corner"). The first pass squeezed the 4 plants into the close framing; wrong. Widen
  the camera, keep the true lon/lat, nudge only to keep an icon on land (Newport News/Groton ~1 deg inland).
- **Damascus has no Latin glyphs:** "طائرات F-35" rendered "طائرات ▯▯▯▯". Any label with Latin letters/digits uses Arial
  Bold (`font_for()` in `military_build.py`).
- Labels at whole-country framing: one short product line, Text+ Size 0.12 on a 1920x1080 canvas; the two-line
  product + company label at 0.075 was unreadable.

## From country-overview-graphics.md (2026-11-27 cleanup)

Camera framing now belongs to map-camera-moves; adding country stacks belongs to map-app; the old 5760×3240 overlay rule is retired in favour of small textures no larger than 3840×2160.
The Money S1 arrow specification used 2400×800 images, tail (80,560), tip (2320,560), and an upward arc; `military_build.py` used `font_for()` to choose Arial Bold for mixed labels.
The red X, shake and flash recipe already lives in diagrams/references/map-beats.md.
