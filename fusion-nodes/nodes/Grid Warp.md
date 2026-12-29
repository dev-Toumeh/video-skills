What it's for: deform an image with an editable grid.
Purposes: Generators and distortions · Following a point / tracking

## Grid Warp (video 043, 14:35)

From the video:
- Grid Warp opens on **Destination**. Set up the grid in **Source** first, then deform the
  destination; the two grids describe where pixels come from and where they go.
- More subdivisions make the warp smoother but increase GPU work. They are separate from
  the editable grid's X/Y point count.
- **Edit Line** fits a grid around a drawn outline. **Set Mesh to Entire Image** resets the
  fitted points to cover the whole image.
- Demo order: track the eye, connect the source grid's centre to the tracker, then use
  **Copy Source to Destination** before editing the destination grid.
- Connecting only the source centre was not enough for the moving eye. The destination's
  **Out Center** also had to be connected to the tracker position.
- Demo trick: merge two differently warped background branches, add Glow and Halation, then
  mask the person out to keep the distortion in the background.

For our comps:
- Untested: warp an archive insert or a separate background accent while keeping labels clear.
- Our map geometry needs stable positions. Untested: put any decorative warp on a separate 2D
  branch after rendering, rather than on the shared railway image.
