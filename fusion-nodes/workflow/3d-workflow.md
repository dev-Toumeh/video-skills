# 3D workflow: shapes, nodes, cameras, lights, materials

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 38 - 3D Graphics Overview (16:24)

From the video:
- Use several Merge3Ds for separate scene branches, such as objects and lights, then combine those branches. Their input sockets have no foreground/background stacking priority.
- Renderer3D converts a scene into a 2D image; it does not itself write a file. Add a Saver afterward if a disk export is needed.
- Software and Hardware rendering can look different. The demo's soft spotlight shadows show unwanted lines in Software mode.
- The speaker still finds the 3D environment laggy on a 4090; a powerful GPU alone does not guarantee smooth interaction.
- The 3D viewer's lighting and shadow display options are separate things to check while inspecting a scene.
- The viewer has Z-buffer, Full Sort and Quick Sort transparency options. The episode lists them without demonstrating a sorting fix.
- View the scene through a light in the Camera menu to see exactly where it points.
- The viewer's camera-copy command can move a selected light to the current perspective view. The demo places the spotlight from the desired viewing position.
- Middle-mouse dragging moves the view; Control with the wheel zooms, and Alt with middle mouse changes the view around the dragged position in the demonstration.
- An ImagePlane can carry moving footage, receive shadows, and be made independent of scene illumination through Affected by Lights.
- Renderer3D's Output Channels can include Z and vectors for downstream effects. Enable the required channels and confirm them in the output viewer's Channels menu.

For our comps:
- Untested: use separate Merge3D branches for each country and its related lighting to keep the large scene readable.
- Untested: compare the 3D viewer's sorting modes when inspecting holes, but verify the actual Renderer3D output separately; the episode does not establish these as a render fix.
- Untested: enable only the output passes needed by downstream map effects and check their survival through later nodes.

## Ep 39 - 3D Shapes and Objects (32:55)

From the video:
- Increase Shape3D subdivisions when a curved surface looks faceted. Each primitive has its own radius, section and other geometry controls.
- Alembic Mesh loads the demo's animated object as one node. Import Alembic Scene instead breaks the scene into independent object nodes for separate edits and materials.
- FBX Mesh3D similarly brings in a model as one object. Fusion > Import FBX Scene builds the separate shapes, material connections and a root node.
- Imported FBX scale may need a large correction; the demo uses 0.01 for its particular downloaded model.
- Complex imported materials, including bump and alpha setups, may fail or need rebuilding even when the scene import includes materials.
- Extrude3D has separate main and bevel material inputs. The demo projects video onto both surfaces.
- Fog must follow the Merge3D containing everything it should affect. Plugging it into that Merge3D as another object does not give the demonstrated result.
- Fog Distance and Fog Color control the overall effect. A Fast Noise connected to Density Texture makes patterned fog; animating Seethe Rate moves it.
- Cube3D has separate front, back, left, right, top and bottom material inputs, unlike a simple Shape3D cube's single material setup.
- Cube faces expect square textures in this demo. A widescreen video appears squashed; a square Background and matching mask make a cleaner procedural face graphic.
- A face's material color tints its image texture. Set that color to white when the source image should retain its original colors.
- Procedural cube-face graphics can retain alpha, making a cube assembled from transparent logos or patterns.
- Connecting one shape directly into another makes a transform hierarchy. Moving or rotating the downstream shape moves the connected assembly together.
- Ribbon3D creates ribbons between chosen start and end positions, with controls for line count, thickness and width.
- The speaker sees Ribbon3D in the scene viewer but not in Hardware Renderer3D output. Software rendering restores it on his machine; he does not confirm this on other systems.
- Text3D exposes a texture input after its shading material is set to Image. Mapping Level can apply the image across a Word instead of separately per Character.
- Disable Use One Material to give Text3D's face and bevel separate materials. Setting the bevel material to Image exposes its own texture input.
- A Transform on the incoming image can position a particular part of the video inside the text.

For our comps:
- Untested: use separate scene imports when an imported icon needs individual parts recolored or moved; keep a single mesh when independent edits are unnecessary.
- Untested: test animated density fog on a small scene before adding it to the full map.
- Untested: check renderer compatibility before building route effects around Ribbon3D.

## Ep 40 - 3D Nodes (18:18)

From the video:
- Bender3D offers Bend, Taper, Twist and Shear, with axis, angle and center controls, for deforming text or other 3D shapes.
- Displace3D needs an image connected to its displacement input. The selected channel drives the geometry; the demo uses Luma from animated Fast Noise and then moving footage.
- Displace3D Scale reduces an overly strong deformation; changing the source image changes the moving surface result.
- Text3D lacks the visibility and lighting controls shown on the other objects. Override3D supplies those controls after the text.
- In Override3D, first enable the override, such as Do Visible, then choose the desired value. Shadow Receiver and Shadow Caster can also be controlled.
- Replace Normals can improve incorrect surface lighting on imported or deformed geometry, but does not fully repair the demo's disconnected cylinder caps.
- Weld3D joins the cylinder's separate cap edges before displacement, preventing the cap separation shown without it.
- Inspect Vertex Normals through the viewer's 3D Options when checking these repairs.
- Soft Clip makes objects fade near the camera instead of abruptly intersecting it. Opacity Distance and Transparency Distance set the fade region.
- The speaker particularly recommends Soft Clip for 3D particles moving toward and through the camera.
- Triangulate3D converts imported quad geometry to triangles. It has no settings in this demo; Fusion's own primitives are already triangulated.
- Replicate3D places source shapes on destination geometry. The demo connects Text3D as Destination and small spheres as the replicated input.
- Adding a second source shape initially places it at the same replication positions. Steps and Jitter can change the arrangement; adjust source size separately.

For our comps:
- Untested: Soft Clip may make extreme fly-throughs gentler, but it deliberately fades geometry and will not repair z-fighting or transparency sorting.
- Untested: use Weld3D and Replace Normals when a deformed imported icon develops seams or strange shading.
- Untested: Replicate3D could distribute small markers over a destination shape; compare its result and cost with our current route graphics.

## Ep 41 - 3D Cameras (13:49)

From the video:
- Camera3D supports Perspective and Orthographic views; its transform can be animated like a normal 3D scene object.
- Connecting an image to Camera3D's pink image input reveals Image, Material and Projection controls that are absent without that connection.
- Without Enable Camera Projection, the connected image serves as the camera background. Enabling projection also puts it across scene objects.
- Camera projection can be treated as Light, Ambient Light or Texture. Multiple projections introduce Projector ID and Projector Priority controls.
- Projector3D behaves like a spotlight and has its own image input. It can project onto geometry independently of the viewing camera.
- To restrict the projection to text, the demo puts the projector and text in a separate Merge3D, then merges that branch into the larger scene.
- The same source image can remain on the viewing camera as background while a separate Projector3D handles the objects.
- Spherical Camera is used for 360/VR output. The demo puts it inside a large sphere textured with a lat-long EXR image.
- Disable Affected by Lights on the enclosing sphere to see the image at its source brightness without adding interior lights.
- Viewer > 360 View > Auto or Lat Long changes how the spherical result is inspected. The flat Edit-page display still looks distorted because the output is intended for VR.
- For a normal 2D view into that environment, use Camera3D instead, disable the viewer's 360 mode, and animate the ordinary camera rotation.
- The demo resets the ordinary camera's Angle of View to 45 degrees before looking around the panorama. This is a demo adjustment, not a general required value.

For our comps:
- Untested: isolate Projector3D with one country's objects in its own Merge3D when a projected highlight should affect only that branch.
- Untested: an ordinary camera inside a textured sphere could provide an environment behind the map without producing VR output.

## Ep 42 - 3D Lighting (10:17)

From the video:
- With scene lighting enabled and no lights connected, the demo's objects appear black. Disabling scene lighting restores the default appearance.
- Ambient Light casts no shadows and lights the scene the same way wherever it is positioned.
- Directional Light's position does not change illumination. Rotate it to change the lighting direction, as with distant sunlight.
- Point Light emits in all directions, and its position relative to the objects changes the result.
- Spotlight position and rotation both matter. Cone Angle sets the beam width; Penumbra Angle softens its edge, and Drop Off alters the falloff.
- Soft shadows are expensive on the speaker's system. He recommends setting up the scene and lights first, then refining shadow softness near final rendering.
- Low geometry subdivisions can create visible lines in light and shadow on curved objects. Increasing subdivisions removes those lines in the demo.
- Dome Light uses an EXR version of the lat-long environment image in this demonstration; the speaker warns against supplying the .HDR version.
- Dome Light can be rotated, recolored and adjusted with Intensity. Its environment becomes easier to see reflected after changing the object's specular settings.
- Rotating the Dome Light causes a visible update delay even on the speaker's powerful computer.

For our comps:
- Untested: postpone soft-shadow refinement while keying the big map comp, then restore it for final checks and rendering.
- Untested: avoid moving a Directional Light to solve a lighting change; use rotation for direction and Intensity for strength.
- Untested: compare shadow cost before using Dome Light or many soft-shadow lights on icon planes.

## Ep 43 - 3D Textures and Materials (20:31)

From the video:
- Blinn, Phong, Ward and Cook Torrance give different specular responses. The demo compares them on the same shape through a Switch.
- A white shader can appear yellow because of warm scene lighting. Check illumination before correcting the material color.
- Image and video textures can drive a shader's diffuse color. The green material connection carries the completed shader to the object.
- There is no dedicated AO input in this setup. Multiply the ambient-occlusion image over the diffuse texture with a Merge before feeding the shader.
- Merge Blend controls how strongly AO darkens the diffuse image.
- Inputs named Color use RGB in the speaker's explanation. Scalar inputs such as Specular Intensity Material and Specular Exponent Material are demonstrated using image alpha.
- Text connected to Specular Intensity Material makes only the letter-shaped alpha regions shiny. The intensity control still adjusts that shininess.
- An alpha gradient connected to Specular Exponent Material varies the specular falloff across the surface.
- Downloaded grayscale specular textures may have no useful alpha. The demo converts luminance with Bitmap before using the texture to drive intensity.
- Bitmap alone cannot connect to the shader's intensity input in this setup. Matte Control with Combine Alpha > Copy transfers it into an image that can connect.
- Matte Control thresholds or Color Curves can then reshape the texture driving specular intensity.
- Route the normal/bump texture through Bump Map before connecting the shader's white bump input.
- In the demo, Bump Map mode gives a very strong effect. Height Map exposes Height Scale for tailoring strength; this is the speaker's chosen look adjustment.
- Ward exposes Spread U and Spread V for the highlight shape. Cook Torrance instead has Roughness and Refractive Index controls and corresponding material inputs.
- Material Merge blends complete materials. Its Blend can animate between the stone shader and a shader carrying moving footage.
- Templates > Fusion > Shaders contains ready-made examples. Open their groups to inspect the actual nodes used to build materials such as Checker Plate and Lizard.

For our comps:
- Untested: check alpha rather than only RGB when a texture connected to an icon's specular controls seems to do nothing.
- Untested: use Multiply AO for a textured 3D icon that needs surface depth, while keeping lighting and material tint separate.
- Untested: inspect built-in shader groups before creating a complex reusable material from scratch.
