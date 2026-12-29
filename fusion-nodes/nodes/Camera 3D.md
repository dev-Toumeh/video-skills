What it's for: frame and aim a camera in the 3D scene.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Camera 3D (video 128, 21:26)

From the video:
- Merge3D is the scene hub: new connections add inputs, its transform moves the whole merged
  scene, and **Pass Through Lights** controls whether lights continue through it.
- **Adaptive Near/Far Clip** fits the clipping range to the scene objects. Angle of View and
  Focal Length are linked; changing one updates the other.
- Focal Plane sets the focus distance, but depth of field also needs the hardware/OpenGL
  renderer's depth-of-field settings enabled. Moving the camera's focal plane alone is not enough.
- **Use Target** lets the camera aim at a picked scene position. Film-back presets change
  the aperture dimensions, so the visible framing changes too.
- Connecting an image adds Image, Material and Projection tabs. An image plane is a backdrop;
  a projection lands on receiving geometry, including the demo's plane and cube.
- For projection, the speaker enables lighting and shadows in Renderer3D. Bright ambient
  light washes the projection out; lowering it makes the projected image visible again.
- An image plane affected by lighting becomes dark when renderer lighting is enabled without
  a suitable light. Turning off Affected by Lighting or adding ambient light restores it.
- The Material tab applies to the camera's image plane, not its projection. Import Camera
  accepts only the listed scene formats; the speaker points to FBX Importer for other cameras.

For our comps:
- Our map uses one Camera3D with Use Target. Untested: check clipping and film-back changes
  before correcting missing planes or unexpected framing by moving country elements.
- Untested: keep a camera-attached backdrop separate from map-mounted ImagePlane3D elements
  when a background should stay fixed in frame during map moves.
- Untested: use a separate camera/render test for projections or depth of field. Our city
  labels and counters need to stay clear during close map shots.
