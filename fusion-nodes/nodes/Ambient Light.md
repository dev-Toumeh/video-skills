What it's for: light 3D surfaces evenly without shadows.
Purposes: The 3D map scene (planes, camera, lights, materials) · Glow, light and shadow

## Ambient Light (video 131, 3:02)

From the video:
- Ambient Light has no direction and does not cast shadows. It lights object surfaces evenly.
- Its position does not change the render. The speaker moves it far away and gets the same
  result; the gizmo can simply be moved out of the way while editing.
- A connected light still needs Merge3D's **Pass Through Lights** and the renderer's Lighting
  enabled to affect the rendered scene.

For our comps:
- Untested: use ambient fill for simple 3D markers that need even colour, then check that
  lighting does not change our map and label planes unexpectedly.
