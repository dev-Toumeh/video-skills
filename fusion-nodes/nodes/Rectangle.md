What it's for: create shape masks, wipes and moving border arcs with Ellipse and Triangle.
Purposes: Transitions and reveals · Masks and cut-outs

## Rectangle, Ellipse and Triangle (video 028, 13:11)

From the video:
- Chaining masks exposes **Paint Mode** on the receiving node, so shapes can add, merge or
  subtract. Multi-Merge can combine them too, but the masks then have no Paint Mode controls.
- Ellipse has a resize handle that keeps its proportions. Triangle has no centre control;
  position its three corners directly.
- Turn off **Solid** to use a border. Shorten its Length to see the end caps: rounded and square
  caps extend beyond the line end, while flat caps stop at it.
- Animate **Position**, rather than Angle, to move a short border around a stretched shape
  without rotating the whole shape. Position accepts typed values above 1: 0 → 4 makes four laps.
- A new mask uses the project resolution. Fusion does not automatically resize source footage
  to the timeline size as the Edit page does.
- The background sets a Merge's output size. A smaller background can crop larger foreground
  footage; check sizes before combining them.

For our comps:
- Line drawing on (write-on): turn **Solid** off, key border **Length** from 0 to 1 with **Position** fixed at the start. A short Length with animated Position makes a travelling arc.
- Untested: animate an Ellipse border's Position for a moving arc around a city dot.
- Our map layers use fixed canvases. Check mask and image sizes before adding a label or counter
  mask, especially when the timeline is portrait and the layer is landscape.

### Map-comp lookup note (ideas untested unless marked)

- **Chained masks get Paint Mode** (add, subtract, merge…) on the receiving mask. Combining masks
  in a Multi-Merge loses those controls.

### Map-comp lookup note (ideas untested unless marked)

- **Moving arc around a city dot:** Ellipse with Solid off, a short border Length, animate
  **Position** (not Angle). Position can be typed past 1: 0 → 4 makes four laps.
