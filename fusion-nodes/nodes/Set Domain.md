What it's for: limit the image area processed downstream.
Purposes: Speed and performance

## Set Domain (video 113, 8:00)

From the video:
- Set Domain manually limits the image's DoD. The speaker uses it to reduce unnecessary
  processing on a large graphic, even after its visible content has been scaled down.
- Viewer **Region → Show DoD** shows the domain of the node being viewed. Viewing the final
  Merge shows that combined domain, rather than each input graphic's separate bounds.
- **Set** mode offers visible boundaries that can be dragged in the viewer. **Adjust** mode
  changes the existing bounds with left, bottom, right and top values.
- The foreground input supplies reference bounds. In Adjust mode, connecting the demo's
  1920×1080 footage makes its domain the starting point for the larger logo branch.
- **Copy**, **Union** and **Intersect** choose how the domain is combined. The demo chains
  two Set Domain nodes and uses Union to combine their regions.

For our comps:
- Untested: inspect an oversized transparent icon branch directly with Show DoD before
  restricting it. Include its shadow, blur and full animated travel in the chosen bounds.
- Untested: use a shared image as the domain reference when several 2D country layers must
  process within the same bounds.
