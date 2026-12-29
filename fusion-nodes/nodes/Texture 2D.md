What it's for: supply an image as a material texture.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Texture 2D (video 173, 9:10)

From the video:
- Sets image metadata for texture use and relies on the object's UV coordinates. Enabling texture-coordinate output on Renderer3D exposes those channels in the rendered image; the shape already has the coordinates.
- In the UV Map demo, a wrong planar mapping makes the sphere look wrong. Changing it to spherical fixes that part of the problem.
- Wrap repeats the image, Clamp extends edge colours, Black clips outside the image, and Mirror reflects its edges.
- Texture 2D lets a Bitmap result become a shape texture, including its alpha. In the demo those transparent areas also affect shadows on an inner shape.
- Putting the texture into Blinn's diffuse input adds control over colour and specular.

For our comps:
- Untested: a possible bridge for a generated Bitmap mask used as a 3D material. Check its alpha and shadows before replacing an existing icon setup.
