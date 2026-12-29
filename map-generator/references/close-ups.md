# Close-ups (sharp local imagery)

Part of [map-generator](../SKILL.md).

- **External satellite footage** (Google Earth Studio): ask for a static straight-down export of the plate's bbox, put it
  on the plate's plane and let the Fusion camera make the move; altitude = (bbox height / 2) / tan(vertical FOV / 2).
  Matched cut = same bbox as the stylized plate, crossfade 8–10 frames. Example: military/s3/s3_build.py.

- **Before building a section, list the comp's plates and their density** (px per degree from the package metadata,
  `map_geo.py`): the closest shot may enlarge a plate at most 2.5×; otherwise add a detail plate. Keep each video's plate list (name, px/deg) in its
  project HANDOFF.
- In the app: `fusion/closeup_lod.py`. `plan_closeups()` picks the views that zoom past
  `MAX_DETAIL_MAGNIFICATION` of the detail image (3.0 in 3D). `ensure_images()` fetches each plate
  with `core.exporter.choose_tile_zoom()` + `stitch_bbox(source, key, zoom, bbox_mercator,
  (w, h), progress, stage)` and caches it in the package's close-up folder.
  `fusion/generator.py` puts each one on its own `Map_Closeup_NN_FFFF_Plane` (Z 0.0005, full-res
  Loader → Fade merge with a Visibility spline → ImagePlane3D). The texture is not composited into the
  base map first, because that would throw away its pixels.
- **From a script, for a hand-built comp** (gulf_trains does this; its comp is not app-generated):
  1. Take the mercator bbox of the area (with margin) and keep the image aspect equal to the bbox
     aspect, so pixels are square. Max 3840×2160, the free Resolve limit.
  2. Run with `PYTHONPATH=app`: `zoom,_ = exporter.choose_tile_zoom(mpp_ground, lat, source['max_zoom'])`,
     then `exporter.stitch_bbox(...)`. Use the package's `metadata['imagery']['source']`, so the
     colours match the detail image.
  3. The plane: Translate = the bbox centre in world units, Scale = the bbox width in world units
     (ImagePlane3D takes its height from the image aspect), Z 0.0005, two-sided lighting.
  4. Check the alignment: draw `geometry_<ISO3>` on a copy of the plate. The coastlines must match.
  4b. **Keep the plate 3840×2160 (16:9).** A square 3840×3840 plate (qatar_close_up.png, MapSnap,
     2026-10-29) placed by the mercator formula came out ~1.5× too big in gulf_trains; the user fitted
     it by hand at Translate (−0.00823, −0.05852, 0.0004), Scale 0.133 (formula gave −0.01223,
     −0.06933, 0.2058). MapSnap saves no bounds: find them by matching against the package's
     `satellite_wide.png` (cv2.matchTemplate over scales), then check a city dot sits on its coast.
  4c. **MapSnap plate for gulf_trains** (2026-10-29, Bahrain): POST `/api/mapsnap/export` on
     127.0.0.1:8787 with `bbox_mercator` (16:9, 4k) → bounds known exactly. **The formula Scale is
     ~1.55× too big in gulf_trains: multiply it by 0.646** (user's Qatar fit 0.133/0.2058; Bahrain
     0.22086→0.1427 fits the Manama dot and the flag, centre unchanged from the formula). Cause not
     found yet. Never shift the centre to hide a scale error; check in Fusion's top view too.
     Keep the scale lock on (X=Y=Z).
  5. Ask the user for the frames where it fades in and out (frames page), because a different tile
     zoom can show a colour seam at its edge.
