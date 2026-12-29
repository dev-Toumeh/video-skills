# countries: history

Dated stories behind the rules of [countries](../COUNTRIES.md). Read only when a rule needs its background.

## From highlights-and-flags.md (now countries) (before 2026-11-27 cleanup)

- **Highlighting on the map: two versions** (user, 2026-10-29). Copy the template, never rebuild:
  - **v1 border glow** for country outlines: [border_glow_highlight_v1.setting](../assets/border_glow_highlight_v1.setting)
    (the user's `SAU_Border_Highlight_Group`): PolylineMask `<CC>_Path` (Write Length draws it on,
    Level fades it) on a white Background, inner (Blend 0.55, size 7) + outer (0.3, 22) Glow, into
    `<CC>_Local_Elements_MultiMerge`. Don't use it on a track: on a line it becomes a wide milky band
    over the flag.
    App-made comps already hold the group (Blend 0): key `<CC>_Path` Write Length and `<CC>_Merge` Blend, no new nodes.
    "More glow, less width" (user, 2026-11-24, 1024-px canvas): Border Width 0.0018 (neighbours 0.0014),
    inner Glow 0.85 / size 8 / Blend 0.45, outer Glow 0.89 / size 28 / Blend 1. The line looks wide when the inner glow is
    strong, and a Glow value near 0.95+ turns into a thick solid band.
    **A neighbour's glow cuts a hole in the main flag when its plane is higher** (Turkey over Syria, 2026-11-24): its faint
    pixels write depth. Put the main country's plane on top of its neighbours (syria-railway Z: IRQ 0.0007, TUR 0.0009,
    JOR 0.0011, SYR 0.0014, tracks 0.002+), and the country that glows while others are on lowest. Glow size and border
    width follow the canvas, so scale them by main plane scale / that plane's scale (Turkey x0.36, Jordan x1.53).
  - **Any glow/highlight on a map plane cuts a hole in the flag behind it** (beige desert band
    around the line, North highlight frame 370, 2026-10-29): `Map_3D_Renderer` was
    `RendererOpenGL.TransparencySorting = 0` (Z-buffer), so the glow's almost-clear pixels write
    depth and the flag plane fails the depth test. **Fix: set it to 1 (Sorted)** — verified at 370,
    flag green continues under the glow. Raising the tracks plane Z (0.01) did not help. Slower
    playback; if too slow, render the highlight with its own Renderer3D + the map camera and merge
    it over the map render in 2D ([counters.md](../../counters/COUNTERS.md) "Light halo / holes").
    **But Sorted (1) and mode 2 make every element in front of a flag look see-through** (tracks,
    labels, counters washed out by the flag's colour, frame 278, 2026-10-30): the semi-transparent
    flag planes get drawn over them. So keep the renderer at 0 and use the separate-Renderer3D
    route for highlights, not the sorting switch.
- **Flag fades per country** (gulf_trains, 2026-10-29): `<CC>_Flag_Fade` (BrightnessContrast, Alpha on,
  Gain keyed) between `<CC>_Local_Elements_MultiMerge` and `<CC>_Plane`. All flags but Saudi fade out
  110→120; each fades back in over the 10 frames before its first own element (border highlight or
  tracks): UAE 1695, Oman 1994, Kuwait 2550, Qatar 2822 (close-up), Bahrain 2951 (wide view).
- **Optional vectors are OFF by default (user, 2026-11-26, china sv usa):** in app comps each `<CC>_Flag_Border_Geometry`
  takes the `<CC>_Entire_Ring_NN_Border` outputs of `<CC>_Entire_Optional_Group`; the user unlinks them (SAU, CHN, then
  USA). The app now generates them unlinked (`FLAG_BORDER_RINGS_CONNECTED = False`); older comps: leave those inputs empty; borders between countries come from the
  separate border layer (`Borders_Color` / `Borders_Width`).
- **Flag emblems and multi-part countries (user, 2026-11-26, china sv usa; app fixed the same day, uncommitted):**
  - Emblem on a solid field (China, Vietnam, Turkey...): the emblem keeps its natural SMALL size and sits in the
    upper-left of the shape, fully inside; the field colour fills the rest (`<CC>_Flag_Field` Background ->
    `<CC>_Flag_On_Field` Merge -> `<CC>_Flag_Masked_On_Working_Canvas` with Center 0.5/0.5, Size 1). Covering the whole
    bbox with the flag rectangle cannot keep China's stars inside (they land in the Xinjiang tip).
    China: Size 0.64 x the old cover size, most upper-left spot inside the shape eroded ~6 px.
  - Far-apart parts (USA mainland + Alaska): one whole flag per part (`<CC>_Flag_Part1`, `Part2` + `Part2_Area` mask).
  - US flag = real 1.9:1 proportions (canton 0.4 L x 7/13 F) with the stripes continuing down
    (`USA_tall_3800x3800.png`), width-fit per part, top at the part's top: the 4:3 flag-icons crop made the stars half
    the flag ("in real they take a small part of the upper-left corner").
  - Fix flags in the app (map-generator) too, not only in the comp (user: "fix them from the root").

## From highlights-and-flags.md (2026-11-27 cleanup)

The map border layer and fixing generated flags in the app now belong to map-app; the current transparency rule replaces the earlier suggestions to change sorting or solve halos by rearranging country planes.

## From graphics (2026-12-01 cleanup)

Moved from the retired graphics page (2026-12-01). Source: china sv usa, Money S1-S2.

### From country-overview-graphics.md (before 2026-11-27 cleanup)

- **Flag from the first frame, solid.** App comps set `<CC>_Flag_Masked_On_Working_Canvas` Blend 0.7 (map shows
  through); the user wants 1.0 ("no need for transparent") — on the flat Ivory Teal map of china sv usa; on Esri satellite it is 0.75 (2026-12-18). `<CC>_Enabled` Which 0 = flag.

### Next section on the same board (Money S2, 2026-11-26)

- "Same board": extend the same Fusion clip and zoom out from the previous section's framing; don't cut to a new
  comp. Other countries' stacks: first add them to the existing world package with the map app's **Add country**
  (`POST /api/animation/<name>/country`, see map-app), then generate the app comp and copy their
  top-level blocks (brace-counted), rescaling plane Translate/Scale onto our world plate
 . Raise loaders' GlobalEnd / HoldLastFrame when extending.
- **Borders like the user's references (`main/Aj+/maps/china-1.png`, `usa-1.png`):** the Ivory Teal plates show
  borders too faintly. Codex renders Natural Earth land borders (#5F5A5A, 3 px at 7680) per plate bbox, water pixels
  removed; each goes on a plane copying its plate's transform,
  just above it (world -0.0004, wide 0.0001, detail 0.0003).
  The 3 px lines were invisible at viewing size (user: "I can't see the black borders"): thicken in Fusion with
  `ErodeDilate` X/YAmount 0.0003 then colour with a Background (EffectMask = the thickened borders). The user wants ONE place to edit: `Borders_Color`
  (colour) and `Borders_Width` (X/YAmount); the other layers follow by expressions (`Borders_Color.TopLeftRed`, ...).
- **"Borders" = a bold black outline around the CHOSEN countries only** (user's own clips `china-1`, `usa-1` on the
  china sv usa timeline: China red with a thick black outline, other countries keep the map's thin borders). I first
  darkened every country's border with a world border layer: wrong ("don't tell me you changed the borders of unchosen
  countries"). Do it with each country's app `<CC>_Border_Highlight_Group`: `<CC>_Core` black, glows Blend 0,
  `<CC>_Path` WriteLength 1, `<CC>_Merge` Blend 1, BorderWidth = 0.0042 * USA_Plane scale / that country's plane scale.
  Look at the user's reference clip in the timeline first (still at its frames), not just the file name.
- **Outline for extra parts (Alaska):** `<CC>_Path` traces only the main ring. Add a top-level PolylineMask
  (`USA_Path_Alaska`) from the geojson ring, mask coords X = (wx - Tx)/S, Y = (wy - Ty)/(S*H/W) with the plane's
  Translate T and Scale S (verified to 4e-6 against `USA_Path`), then plug it into `USA_Path.EffectMask` (masks add)
  and link its BorderWidth by expression to `USA_Path.BorderWidth`.
- **Outline on a newly added country: set only the look, never bulk-copy another country's inputs** (2026-11-26, EU/DZA
  took half an hour): copying every Number input from `SAU_*` moved the masks (MaskWidth/Height differ per country) and
  restoring the file values switched the glows back on (blurry halo). Set exactly: `<CC>_Core` TopLeftRed/Green/Blue 0,
  `<CC>_Inner_Merge` and `<CC>_Outer_Merge` Blend 0, `<CC>_Path` WriteLength 1 and BorderWidth (scaled), `<CC>_Merge`
  Blend 1. Extra islands (EU: Scandinavia, Ireland, Mediterranean islands): one PolylineMask per ring above ~3000 km2,
  chained into `<CC>_Path.EffectMask`, BorderWidth expression `<CC>_Path.BorderWidth` (like Alaska).
- **Big composite shapes (EU) = ONE image, not the app stack** (user, 2026-11-26: the app's EU stack had 676 nodes,
  "horrible, we can't work with it", and a blobby coast from the 1024-px canvas + 4-px simplification). Codex renders
  a 6144-px flag PNG cut to the full geometry (`main/Aj+/maps/money/eu_flag/`, spec
  a project-specific source); `money_eu_image.py` builds 6 native nodes:
  `EU_Flag` (Loader, **PostMultiplyByAlpha 1**, else the PNG's blue in transparent pixels floods out and hides the
  outline) -> `EU_Outline_Black` (BC Gain 0) -> `EU_Outline_Grow` (ErodeDilate, Filter 3 circle; **the one width
  control**) -> `EU_Outline` (flag over grown black) -> `EU_Flag_Fade` -> `EU_Plane` (on the PNG's Mercator bbox).
  After any paste put the new stack in the country rows (Algeria went beside SAU under CHN, EU in the row under SAU).
- **"Algeria looks transparent":** its flag's right half is white, close to the Ivory Teal land; the stack was already
  solid (`DZA_Flag_Masked_On_Working_Canvas` Blend 1, same as SAU). Check that Blend first, answer in one line.
