# Don't freeze or crash Resolve

Part of the [bridge skill](../SKILL.md).

- **Only `GetInput` inputs whose `INPS_DataType` is Number, Point, Text or FuID.** For image/3D inputs use
  `inp:GetConnectedOutput()`. Reading a scene input's value deadlocked Resolve (force quit).
- **Use frame export to inspect image output.** A scripted `Output:GetValue(frame)` on a graph with a broken Loader crashed Resolve 21.2 in `DoMaskTransform` (2026-12-02); `fusion_run` now refuses it, and pastes/comp imports refuse Loaders with a missing file or a still whose name ends in digits (Fusion reads them as a frame number: end such names in `_still`).
- Large 3840x2160 RGBA textures on screen once crashed the GPU upload: keep focus nodes few.
- **Never add UserControls + `tool:Refresh()` by script** (Resolve 21): Refresh rebuilds the tool; after an undo it
  vanished and the comp refused pastes until reopened.
- **A full disk freezes scripting.** Delete stills after looking at them; watch the render cache (`~/Movies/CacheClip`).
- `python3 resolve-bridge/bridge/crash_check.py` lists Resolve crashes since the last run: run it when
  Resolve quit unexpectedly.
- **Never swap Loader files by script** (`Clip`, `LoadSettings`): each opens a "reset your trimming" window; 46 at once plus more calls hung Resolve (2026-12-23). Replace the file under the same name instead. A big compressed PNG in a Loader is unpacked again on every frame (60 MP = 1.5 s): save it uncompressed.
