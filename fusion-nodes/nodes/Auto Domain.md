What it's for: reduce processing to the moving image's visible bounds.
Purposes: Speed and performance

## Auto Domain (video 109, 8:36)

From the video:
- Auto Domain tightens the **DoD** around image content without changing the image's physical
  dimensions. The aim is to reduce the empty area processed downstream.
- It recalculates for each frame. The animated PNG demo keeps its moving content, unlike
  a fixed tight Crop that could cut it off later.
- The demo's EXRs already carry a tight DoD, and Fusion's generated masked shapes already
  have one too. Another Auto Domain is not automatically useful on these sources.
- Left, bottom, right and top adjustments are relative to the existing domain. Removing
  the upstream Set Canvas Color changes that starting domain and cuts into the demo image.
- The effect can have little visual feedback. The speaker suggests it mainly for large
  composites with many images carrying unnecessary empty space.

For our comps:
- Untested: try it on large transparent PNG loops before a country Multi-Merge, then compare
  playback and check every part of the moving icon remains visible.
- Our railway shapes already render through sRender. Untested: inspect their existing DoD
  before adding domain nodes for speed.

### Map-comp lookup note (ideas untested unless marked)

- **Show DoD / Set Domain / Auto Domain** (speed): viewer Region ▸ Show DoD shows how much
  area a node processes. Auto Domain shrinks it per frame (safe for moving PNG loops). Fusion
  shapes and EXRs already have a tight DoD.
