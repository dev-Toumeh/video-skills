What it's for: make a 2D element follow a 3D map point.
Purposes: The 3D map scene (planes, camera, lights, materials) · Following a point / tracking

## Locator 3D (video 142, 9:29)

From the video:
- Locator3D converts a 3D point into 2D coordinates. It needs a camera and the image dimensions;
  place it after the camera in the scene chain and select the right camera if there are several.
- Its initial position is the 3D world's origin, not the centre of the camera image. The
  speaker uses top and front views to place it on a cube corner.
- **Make Renderable**, under Normals/Tangents, displays its crosshair in the render and Edit
  page. This is useful to check the point; it does not need to stay visible to supply coordinates.
- Demo trick: merge a small 2D Ellipse after Renderer3D and connect its Centre to
  **Locator3D Position**. The dot follows the cube corner as the camera moves.
- The projected coordinates already exist, so there is no need to track the rendered crosshair
  to recover that same movement.
- The speaker says the green Target input should place the locator at an object's origin,
  but it does not work in his test. Resetting transforms returns it to world origin instead;
  he advises checking the location rather than trusting that connection.

For our comps:
- Untested: attach a 2D dot or callout after Renderer3D to a known map position while the
  camera moves, without a separate tracking pass.
- Untested: keep Arabic Text+ at a fixed screen size while its anchor follows the map through
  a locator. Check occlusion separately because the demo only attaches a 2D dot.
- Untested: use the renderable crosshair to verify an anchor, then disable it before output.
  Check the selected camera and resolution against the map renderer.

### Map-comp lookup note (ideas untested unless marked)

- **Locator 3D → a 2D element that follows a map point.** After the Camera3D, it turns a 3D
  position into 2D screen coordinates. Connect a 2D Ellipse or Text+ Center (merged after
  Renderer3D) to its Position and it follows the point through camera moves, at a fixed screen
  size. Could give labels and dots a constant size with no plane scaling (see the
  camera-following-sizes idea). Its Target input didn't work in the video: place it by hand.
  **Tested on syria-railway (2026-11-23):** 21 city labels, constant size, upright while the
  camera rolls. Recipe: [map route overlay](../../map-elements/references/map-route-overlay/MAP-ROUTE-OVERLAY.md).
