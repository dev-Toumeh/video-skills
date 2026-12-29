# Remotion clip: build, export, place

Part of [motion-templates](../SKILL.md).

Rules: [JOBS.md → Remotion](../../JOBS.md#Remotion). General Remotion know-how: `/remotion-best-practices` (official, never edited).
Remotion for flat full-frame graphics, ticking numbers, data boards, other code-driven animations; Fusion for anything on the 3D map or that the user edits in Resolve.

Use the Remotion project's own composition IDs, asset directories, typography and overlays.

- **Time first:** word frames from `voice_timing.py` on the placed clip; in code `T(record) = record - start`.
- **Handles:** use the project requirement. A 0.8 s handle at each end is about 20 frames at 24 fps and 48 at 60 fps. Set `handleSeconds` in the config,
  content time = frame - handle. Before = background only or first-frame hold; after = motion continues. Place with
  `startFrame = handle`, `endFrame = handle + visible - 1`; the record range stays the word range.
- **Two compositions each:** 1920 preview over a still of the real frame (`public/`), and 3840x2160 24 fps for Resolve.
- **Export:** `npx remotion render src/index.ts <Id>4K out/<name>.mov --codec=prores --prores-profile=4444 --pixel-format=yuva444p10le --image-format=png` (transparent; ~3 min for 4K, slower with hundreds of SVG filters).
- **Place:** `fusion_run` on the selected timeline: check the track range is empty, `ImportMedia`, `AppendToTimeline` (`mediaType = 1`, `endFrame = length`). A new export gets a new file name (Resolve keeps the old one cached); swap the clip where the user left it (they move clips by hand). Same length + handles: `mpi:ReplaceClip(newPath)` on the item's pool clip keeps cuts and transitions.
- **Example look:** cards = ivory `#fbf8f1`, flat shapes, soft shadows; Damascus Bold for Arabic, Arial Bold for digits and `$` (system fonts, as in Fusion; older clips use Noto Sans Arabic); keep motion through every hold (slow push, idle sway).
- **Optional paper finish:** `<PaperOverlay/>` (`src/PaperOverlay.tsx`, values `src/config/paper.json`: file rotated 90°, scaled to cover, opacity 0.75) as the last child of the root `AbsoluteFill`.
- **Real people / logos:** Wikimedia Commons files with licence noted next to them (`public/ceos/CREDITS.txt`, `public/logos/SOURCES.txt`); CC BY needs a credit in the description. Code draws people as flat illustration only.
- **Exact cut frames:** a 3D CSS container scales with `scale3d` (`scale()` leaves Z and bends tilted cards); on the cut frames draw the screenshot as a plain 2D image; clamp-held effects (shake) must be 0 outside their range. Prove with a pixel diff = 0.
- **Limits:** not editable in Resolve.
