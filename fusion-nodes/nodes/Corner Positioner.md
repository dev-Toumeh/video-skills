What it's for: fit an image to four corners.
Purposes: Movement and transform · Following a point / tracking

## Corner Positioner (video 035, 5:53)

From the video:
- Corner Positioner fits an image or mask into a plane using its four corners. It does not follow
  a moving frame by itself; that needs tracking.
- The speaker disconnected Planar Tracker from the rest of the comp while tracking, saying other
  connections sometimes caused problems. He set a reference frame before tracking forward.
- Demo order: create a Planar Transform from the track, then feed the insert through **Corner
  Positioner → Planar Transform → Merge foreground**. Adjust the corner pin to fit the frame.

For our comps:
- Untested: useful for fitting archive footage into a tilted 2D frame after the map render.
  Our map elements already use 3D planes, so keep their perspective in the 3D scene.
