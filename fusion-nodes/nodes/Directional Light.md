What it's for: light 3D objects and cast directional shadows.
Purposes: The 3D map scene (planes, camera, lights, materials) · Glow, light and shadow

## Directional Light (video 132, 5:53)

From the video:
- Moving the light does not change its illumination. Rotating it changes the direction
  of the light and shadows.
- The demo's shadows appear after switching Renderer3D from software to hardware rendering.
  The light also has its own Enable Shadows switch.
- A small **Shadow Map Size** makes visibly blocky shadows. Shadow Map Proxy scales that
  resolution for proxy processing; 0.5 uses half the map size in the demo.
- Multiplicative and additive bias help when shadows do not land correctly on other objects
  because of depth conflicts. The speaker suggests adjusting them together in that case.
- **Non-Transmissive Materials** uses only Z for shadow processing instead of the fuller
  channel data, which the speaker describes as a memory saving.
- Variable softness offers spread, minimum softness and filter size. Variable Fast exposes
  the filter size while choosing the other values for less processing.

For our comps:
- Untested: use one directional light for simple solid markers that need a consistent sun
  direction. Our masked-icon template already has its own shadow plane; compare before changing it.
