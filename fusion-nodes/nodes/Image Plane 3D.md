What it's for: put a 2D image on a plane in the 3D scene.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Image Plane 3D (video 141, 5:51)

From the video:
- ImagePlane3D brings a 2D image or graphic into the 3D scene. The green input takes its image;
  the scene input can chain other scene content, or the output can connect to Merge3D.
- The Loader-fed EXR keeps its alpha on the plane. The demo also adds a Gamut conversion to
  sRGB to correct the displayed image colour.
- With lighting affecting the plane, ambient intensity changes the image brightness.
  The speaker uses full ambient intensity to show the image's colours.
- The material colour multiplies/tints the supplied image. Leave it white for the original
  image colour rather than mixing in another colour.
- Displayed normals and tangents belong to the flat plane, not to objects pictured in its image.
- Demo trick: put a second image plane behind the alpha-bearing rider, feed it moving road
  footage, then adjust Z positions for a simple layered scene.

For our comps:
- We already put country images, labels, counters and masked icons on planes. Untested: check
  the material tint and Affected by Lighting when an imported plane's colours look wrong.
- Our map overlays use small Z separations. Untested: inspect their scene positions before
  changing alpha to fix a plane that disappears behind another one.
- Untested: use a moving archive-footage plane behind an alpha icon for a separate 3D insert,
  keeping it in the appropriate country's scene stack when it is map-mounted.
