---
name: video-export
description: Exporting (rendering) map videos from DaVinci Resolve without losing sharpness - pre-export checks of map enlargement, bitrate, render preset, re-encoded sources and colour casts, and checking the finished file. Use before any export, when choosing render settings, or when a finished video looks soft, blurry, low resolution, blocky or off-colour.
---

# Video export

Right pixel size does not mean sharp. gulf_trains and USA were both 2160x3840 and still soft; see [gulf-usa-2026-11.md](references/gulf-usa-2026-11.md) for the measurements.

Never start a render without the user's OK. The checks below only read.

## Before the export

1. **Source:** export the original comp and timeline, never a finished MP4 on the timeline (second compression). To change music, put it on the original timeline.
   **Exception, lighter version (Full HD, X):** if a finished 4K render exists, don't render again in Resolve: make the smaller file from it with ffmpeg (1080x1920, H.264 High, ~25 Mbps, copy the audio). First check that its length matches the timeline and that nothing was edited since; if unsure, ask (user, 2026-12-16).
2. **Size:** check the timeline and `Renderer3D` against the requested output resolution. A custom timeline setting overrides the project default.
3. **Map enlargement:** run `scripts/map_enlargement.py` with the project open. Aim for **2.5x or less**; above that plan a close-up plate (map-generator) or a tighter base map. Do this when the camera is designed, not at the end.
4. **Colour:** check the Color page nodes of the main clip; `GetToolsInNode` lists e.g. `Primary Offset`. Ask whether a correction is intended; don't reset it.
5. **Settings:** do not use the `YouTube - 2160p` preset (it gave about 10 Mbps). Use a custom H.264 or H.265 with a restricted bitrate:

| Video | Bitrate |
|---|---|
| 2160x3840, 24 fps | 40-60 Mbps |
| 2160x3840, 60 fps | 80 Mbps or more |
| master | ProRes (check disk space: Syria 103 s = 14.6 GB) |

6. **Disk space and Cache to Disk:** check `df -h /` and `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/DiskCache`; a node with Cache to Disk wrote ~250 MB per frame (192 GB), the disk filled, the render stopped at ~80% and nodes went red (Egypt short, 2026-12-06). The API can't switch it off: the user unticks it on the node.
7. **No Renderer3D motion blur on map comps:** with it on (Quality 3 or 5) every frame failed to render (Egypt short, 2026-12-06).

   Bitrates are our recommendation, based on the good Pakistan (43) and USA (40) files; 60 fps: 90 Mbps used for syria-railway.

8. **Turn back on what was switched off for editing:** `Renderer3D` anti-aliasing (RGBA HighQuality) in every map comp, the original camera in `CameraSelector`, switched-off clips and nodes. Compare a few frames with the last approved render; a forgotten second camera showed up only this way (2026-12-23).
9. **Time it before the full render:** render 16-30 frames of each heavy part and multiply. Over the project's render budget = find the cause first, see below.

## Render speed

A 2-minute 4K60 short should take about 30 minutes, not hours. The bitrate changes file size and quality, not the time.

- **Usual cause: big compressed pictures.** A Loader unpacks its PNG again on every frame; MediaIn stills did not show this. Measured on the oil border short (2026-12-23): 60 MP map = 1.5 s a frame, 48 MP = 1.2 s, all clouds together = 0.3 s; anti-aliasing only 0.05-0.2 s.
- **Find it:** after a short render read `TOOLN_LastFrameTime` of every tool, slowest first.
- **Fix (before every first render of a project):** a PNG is a packed picture, and Resolve unpacks it again for each frame. Save it unpacked: bigger file, same pixels, same name, so nothing changes in the project.
  1. See which pictures are slow: `python3 skills/video-export/scripts/uncompress_pngs.py PROJECT_FOLDER`
  2. No render running: run it again with `--fix`. It checks every pixel and keeps the originals in `images/originals_compressed/`.
  3. Restart Resolve, render 16 frames, compare the time. Oil border short: 2.6 s to 0.25 s a frame, 5 hours to about 30 minutes.
- **Never swap Loader files by script**, and Fusion in Resolve has no TIFF loader: [freezes-and-crashes](../resolve-bridge/references/freezes-and-crashes.md).
- **Long render (over an hour):** restart Resolve, render about 10 parts split at scene cuts, sound as its own WAV, then join with ffmpeg `concat` and `-c:v copy` into the project's `videos/`. A crash then costs one part. Check that every part exists: Resolve skipped the first video job without an error (2026-12-23); a new file name fixed it.
- **Uncompressed is not enough for a huge picture:** 50 MP uncompressed still cost 0.93 s a frame.
- **During a render send Resolve nothing.** Watch the output file from outside: an MP4 can be read with `ffprobe` only when it is finished.
- Free space: Playback > Delete Render Cache > All (it was 90 GB). The user does this, with no render running.

## After the export

`python3 scripts/check_export.py FILE...` prints size, fps and bitrate, and warns when low. Then compare a frame at 100% with a Resolve still or an earlier render for sharpness and colour, and look at the closest shots.

## Diagnosing a soft video

- Soft in a high-bitrate render too: the **map** is enlarged. No export setting fixes it.
- Softer than another render of the same shot: **compression**.
- Colour differs from an earlier render: compare mean RGB of the same frame, then look at the Color page.
- Render froze, or the MP4 will not open: [frozen-render.md](references/frozen-render.md) (frames can be recovered).
