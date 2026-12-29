What it's for: render vector shapes onto an image canvas.
Purposes: Shapes and lines

## sRender (video 187, 3:37)

From the video:
- Shape nodes describe vector graphics. sRender turns their result into an image that can feed MediaOut or the rest of an image chain.
- A shape's viewer controls can be visible before it is rendered; connect it to sRender to get the rendered result.
- Auto Resolution uses the timeline dimensions. Turn it off before setting a separate output size.
- The node accepts an effects mask, so the rendered shape result can also be masked.

For our comps:
- Our railway sPolygon/sOutline/sMerge branches need this conversion before image effects or a texture on ImagePlane3D.
- Check Auto Resolution when copying a railway render between portrait and landscape timelines; our track canvases have explicit dimensions.
