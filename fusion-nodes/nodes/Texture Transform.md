What it's for: move, rotate and scale texture coordinates.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Texture Transform (video 174, 9:40)

From the video:
- Moves the texture in UVW coordinates while leaving the shape in place. The adjusted texture stays attached when the shape rotates.
- The demo corrects footage squashed onto a cube by adjusting texture scale and then translation. The change applies on every cube face.
- Transforming only the diffuse image leaves a separately generated bump map out of alignment. Copying those values to a regular image Transform does not fix it in the demo.
- Put Texture Transform after Blinn to transform diffuse, bump and the other material components together.
- Noise in the source produces unwanted bumps. The demo softens the source with Fusion's Noise Reduction before generating the bump.

For our comps:
- Untested: adjust artwork on a 3D object without moving its geometry; keep a complete material together when it includes bump detail.
