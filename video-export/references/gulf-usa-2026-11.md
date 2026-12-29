# Why gulf_trains and USA were soft (measured 2026-11-24)

| Video | Map enlarged (sampled frames) | Bitrate | Result |
|---|---|---|---|
| Pakistan `full-video.mp4` | 1.9-2.6x | 43 Mbps | sharp (user: very good) |
| Syria `test 1.mov` | 1.5-2.4x | ProRes | sharp |
| Gulf `full-version.mp4` | 2.6-6.5x | 10 Mbps | soft |
| USA `Wy_Usa_is_so_big_3.mp4` | 6.4-9x | 42 Mbps | soft where only the base map shows |

- **Method:** SIFT match of frames to `satellite_detail.png`; discard matches with few inliers. Close-up plates can be sharper than the number suggests.
- **USA:** base map zoom 1.9, about 16 km per px (Pakistan 2.3 km, Gulf 1.9 km, Syria 0.44 km; `meters_per_pixel` in metadata.json).
- **Gulf:** 9 of 73 sampled points (every 2 s) were at or below 2.5x; 40 were 5x or more; 106-110 s and 124-128 s were 16-20x (Camera3D1 Z 0.30-0.37). Large close-up planes found: Qatar and Bahrain; whether they cover those shots was not checked.
- **Gulf export:** preset `YouTube - 2160p`, H.264. The music version re-encoded `full-version.mp4` (two compressions).
- **Gulf colour:** about 26-29 levels redder than the 29 Oct render; `main` has a Primary Offset node (very likely cause; values not readable by the API, intention not confirmed).
- **Not the cause:** timeline and Renderer3D were 2160x3840 (project default 2160x2160 was overridden).
- Not fixed as of this note: the videos have not been re-exported.

Formula: `enlargement = H / (2 * Z * tan(AoV/2)) / (image_width / plane_scale)`; gulf: about 5.9 / Z. Checked against frames at 70 s and 100 s. It assumes a straight-on camera with no parent transform, vertical AoV, and a landscape plate; tilted cameras and portrait plates are untested.
