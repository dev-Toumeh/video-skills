What it's for: add depth-based haze to a 3D scene.
Purposes: Glow, light and shadow

## Fog 3D (video 140, 4:02)

From the video:
- Fog3D changes scene geometry's colour by depth to suggest fog. It does not create a physical
  fog volume like the speaker's Blender/Houdini examples.
- Put it after the shapes and scene merges, before Renderer3D. **Show Fog in View** enables
  its preview in the 3D viewer.
- The speaker reports edge glitches during sideways camera moves with Linear distance.
  Radial can help those edges but may cause problems near the camera centre instead.
- Exponential modes expose density; near/far fog distance controls where the change happens.
- Demo trick: connect Fast Noise to the green texture input and change Seethe to vary the fog.

For our comps:
- Untested: add restrained distance haze for a tilted map overview. Check moving-camera edges
  and label contrast before using it across the whole scene.
