What it's for: shade 3D surfaces with a material.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Blinn (video 160, 12:47)

From the video:
- Connecting Blinn as an external material disables material editing inside the shape; edit Blinn instead.
- Opacity fades the whole material, including specular. Diffuse alpha can leave the specular visible, giving a glass-like result.
- In the demo, shadow transmittance needs the software renderer. Alpha Detail makes the shadow follow diffuse alpha; Color Detail adds diffuse colour to it.
- Downloaded PBR maps are not a direct set of matching inputs. The demo uses albedo for diffuse, a metallic image for specular intensity and exponent, and a height image through Bump Map for the bump input.

For our comps:
- Untested: useful for a lit 3D icon or title that needs different shiny and dull regions.
