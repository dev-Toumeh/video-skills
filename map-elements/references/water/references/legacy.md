# Legacy water in the Egypt short

Original implementation recorded in the Egypt short (2026-11-30). See [Water](../WATER.md) for its successor and current test status.

## What exists

| Piece | What it does | Source |
|---|---|---|
| **Lake water** | A real lake's shape fills with colour, then fades in, grows, shrinks ("evaporates") or fades out on keys | `water_layer()` in `shorts/Why_Egypt_threw_water_in_the_disert/build/mklakes.py` |
| **Canal flow** | Water draws itself along a real canal line, start → end | `canal()` in the same file |
| **Masks from real data** | Lake and canal shapes from OpenStreetMap turned into masks aligned to the map package's detail plate | `shorts/Why_Egypt_threw_water_in_the_disert/data/.build.py` (Codex) |

Built `.setting` files (never pasted at the new timing): `build/S1_Nasser.setting`, `S1_Lake98.setting`, `S1_Canal.setting`.
Data: `data/masks/*.png`, `data/canal_px.json`, `data/preview.jpg` (alignment preview).

## How it is built

**Lake water** (one chain per lake, prefix `<P>`):
Loader (mask PNG, white + alpha, 2160x3840 = the detail plate) → ErodeDilate `<P>_Shrink` (Amount keyed: negative =
smaller lake, the "evaporate"; positive = rises) → Blur 1.5 `<P>_Soft` → Background in water colour, masked by it →
Merge over a transparent Background, Blend keyed `<P>_FadeBlend` (fade in/out) → ImagePlane3D just above the detail
plane (Z 0.00035–0.00045 in the Egypt comp).

**Canal flow:** PolylineMask (open line from `canal_px.json`, BorderWidth 0.0022, SoftEdge 0.0006), `WriteLength`
keyed 0 → 1 by curve `<P>_PathLength` → Background in brighter blue, masked by it → ImagePlane3D (Z 0.00055).

**Masks:** OSM lakes/canal → shapely → Web Mercator → detail-plate pixels using the package's
`json/metadata.json` (`pixel_transform`) → drawn 4x supersampled, box-downscaled → PNG.

Colours used: lake (0.07, 0.30, 0.42) close to Esri water; canal (0.20, 0.62, 0.85); a rising lake glow (0.35, 0.75, 1.0).

## Known problems (from the Egypt handoff)

- Evaporation is only a shrink; no drying look (sand colour, cracked bed, fading edges) yet.
- Pasting: Fusion renamed curves (`XAmount`→`Amount`, `WriteLength`→`Length`), which aborted the paste and dropped the
  canal's EffectMask link. The scripts now name the curves themselves (`<P>_ShrinkAmount`, `<P>_PathLength`).
- Loaders need `HoldLastFrame` (or GlobalEnd) set to cover the whole comp, or the water vanishes early.
- Masks are tied to one package's detail plate (2160x3840); another package needs new masks.

## To do when it becomes a template

Save the live version, pick styles (lake appear / rise / evaporate / disappear, canal flow), one `water.py` with the
mask builder, test in skill-tests, pictures, user approval.
