What it's for: create basic 3D geometry.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Shape 3D (video 130, 18:29)

From the video:
- Shape3D defaults to a plane. Wireframe shows how subdivisions are distributed; the Ico
  shape becomes rounder as its subdivision count increases.
- The material input accepts an image, but cube mapping expects a suitable texture layout.
  Turning Cube Mapping off repeats the demo image on the cube's faces instead.
- Scene inputs let shapes be chained. In the demo, a shape connected through another shape
  uses that shape's origin, instead of each shape being added independently to Merge3D.
- Sphere/cylinder angles can make partial shapes. Cylinder and cone caps must be enabled
  separately when the top or bottom needs closing.
- Lighting visibility depends on both the shape's Affected by Lights setting and the renderer's
  lighting/shadow switches. Cast Shadows and Receive Shadows are separate choices.
- Material **Alpha** and **Opacity** behave differently around specular colour. The speaker
  describes alpha affecting diffuse and specular, with opacity applied before the specular effect.
- **Transmittance** controls light passing through an object. The demo discusses coloured
  transmission and Alpha Detail/Color Detail for how alpha and texture colour affect shadows.
- **Use Target** points the shape towards a picked target; transforms also offer a movable pivot.

For our comps:
- Untested: use simple 3D geometry for a map marker that needs visible thickness during a
  tilted camera move, instead of adding another flat image plane.
- Our railway strokes use the separate sPolygon/sOutline/sRender system. Shape3D creates scene
  geometry; this video does not show those railway shapes being converted into 3D rails.
- Untested: check chained origins and lighting flags before copying a Shape3D marker into
  a country's Merge3D stack.
