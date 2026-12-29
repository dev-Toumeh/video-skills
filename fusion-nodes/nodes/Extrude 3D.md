What it's for: give vector shapes 3D thickness and bevels.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Extrude 3D (video 139, 7:31)

From the video:
- Ordinary Rectangle masks do not work as the source. The demo uses an **sEllipse** from
  Fusion's shape system, connected directly to Extrude3D and then Merge3D.
- Extrude3D provides its own transform for placing and rotating the result in the 3D scene.
- Bevel Depth alone is not enough to reveal a bevel: the speaker also increases **Bevel Width**.
  Front and back bevels can be enabled separately.
- **Custom** extrusion adds a profile graph. Editing its points changes the bevel profile
  instead of keeping the Classic shape.
- Excessive curve tessellation makes the demo's result break up or disappear.
- The green input is the main material; pink is the bevel material. A plain image does not
  map usefully onto the bevel in the demo; the speaker leaves proper texture mapping for later.
- **Override Diffuse Color** changes the supplied material's colour. Turn it off to use the
  input material's original colour.

For our comps:
- Untested: feed a simple shape-system marker into Extrude3D for a raised symbol on the map.
  This video demonstrates sEllipse, not our full sPolygon/sOutline railway stack.
- Untested: test a small railway-shape sample before proposing solid 3D rails. Check open
  paths, bevels, scene scale and rendering cost before touching the existing templates.
