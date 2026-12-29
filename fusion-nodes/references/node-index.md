# Node index

Part of [fusion-nodes](../SKILL.md).

## Find a node by purpose

Complete “I want to…”; choose a node below.

### Transitions and reveals

- [B-Spline](<../nodes/B-Spline.md>): draw smooth masks; includes Polygon
- [Dissolve](<../nodes/Dissolve.md>): cross-fade images or wipe
- [Fast Noise](<../nodes/Fast Noise.md>): generate moving noise or a textured wipe
- [Mask Paint](<../nodes/Mask Paint.md>): rough hand-drawn write-ons or masks
- [Rectangle](<../nodes/Rectangle.md>): shape masks and wipes; includes Ellipse and Triangle
- [sOutline](<../nodes/sOutline.md>): outline write-on via Length + Position
- [sPolygon](<../nodes/sPolygon.md>): line write-on via border Length + Position

Line drawing on (write-on): sPolygon or Rectangle border, Length + Position.

See also: [Route reveals](../../map-elements/references/map-route-overlay/MAP-ROUTE-OVERLAY.md).

### Text and titles

- [sText](<../nodes/sText.md>): create vector text
- [Text 3D](<../nodes/Text 3D.md>): make extruded text
- [Text+](<../nodes/Text+.md>): create titles and animate characters

### Shapes and lines

Masks (B-Spline/Polygon) = input mattes; vectors (sBSpline/sPolygon) = graphics rendered by sRender.

- [sBoolean](<../nodes/sBoolean.md>): join shapes or cut one shape out of another
- [sBSpline](<../nodes/sBSpline.md>): draw smooth vector shapes
- [sDuplicate](<../nodes/sDuplicate.md>): repeat shapes with offsets or along a path
- [sEllipse](<../nodes/sEllipse.md>): draw vector ellipses
- [sExpand](<../nodes/sExpand.md>): thicken or shrink a vector silhouette
- [sGrid](<../nodes/sGrid.md>): repeat shapes in a grid
- [sJitter](<../nodes/sJitter.md>): give repeated shapes random variation
- [sMerge](<../nodes/sMerge.md>): layer vector shapes in connection order
- [sNGon](<../nodes/sNGon.md>): draw regular polygons
- [sOutline](<../nodes/sOutline.md>): outline write-on via Length + Position
- [sPolygon](<../nodes/sPolygon.md>): line write-on via border Length + Position
- [sRectangle](<../nodes/sRectangle.md>): draw vector rectangles
- [sRender](<../nodes/sRender.md>): turn vector shapes into an image for compositing
- [sStar](<../nodes/sStar.md>): draw vector stars
- [sText](<../nodes/sText.md>): create vector text
- [sTransform](<../nodes/sTransform.md>): move, rotate and scale vector shapes

### Masks and cut-outs

Masks (B-Spline/Polygon) = input mattes; vectors (sBSpline/sPolygon) = graphics rendered by sRender.

- [B-Spline](<../nodes/B-Spline.md>): draw smooth masks; includes Polygon
- [Bitmap](<../nodes/Bitmap.md>): make a mask from an image’s brightness or alpha
- [Channel Booleans](<../nodes/Channel Booleans.md>): fix missing alpha using a colour channel
- [Erode Dilate](<../nodes/Erode Dilate.md>): trim fringes or thicken a cut-out edge
- [Mask Paint](<../nodes/Mask Paint.md>): rough hand-drawn write-ons or masks
- [Matte Control](<../nodes/Matte Control.md>): clean cut-out edges or combine masks
- [MultiPoly](<../nodes/MultiPoly.md>): edit several masks and holdouts together
- [Paint](<../nodes/Paint.md>): paint, clone and repair
- [Rectangle](<../nodes/Rectangle.md>): shape masks and wipes; includes Ellipse and Triangle

### Combining layers and alpha

- [Alpha Divide](<../nodes/Alpha Divide.md>): fix bright edges when recolouring an icon; includes Alpha Multiply
- [Custom Tool](<../nodes/Custom Tool.md>): build an image effect with channel math
- [Dissolve](<../nodes/Dissolve.md>): cross-fade images or wipe
- [Merge](<../nodes/Merge.md>): layer and position images
- [Set Canvas Color](<../nodes/Set Canvas Color.md>): fix colour beyond visible image bounds
- [Switch](<../nodes/Switch.md>): switch branches

### Glow, light and shadow

- [Ambient Light](<../nodes/Ambient Light.md>): add even 3D lighting
- [Directional Light](<../nodes/Directional Light.md>): cast directional light and shadows
- [Drop Shadow](<../nodes/Drop Shadow.md>): add a Resolve FX drop shadow
- [Fog 3D](<../nodes/Fog 3D.md>): add depth haze
- [Glow](<../nodes/Glow.md>): make bright image areas glow
- [Highlight](<../nodes/Highlight.md>): add star-shaped sparkles to bright spots
- [Hot Spot](<../nodes/Hot Spot.md>): make a lens flare
- [Light Rays](<../nodes/Light Rays.md>): add light shafts with source selection and shimmer
- [Override 3D](<../nodes/Override 3D.md>): hide a 3D branch or change how it receives light
- [Rays](<../nodes/Rays.md>): cast rays from bright areas
- [Shadow](<../nodes/Shadow.md>): make a shadow from alpha
- [Soft Glow](<../nodes/Soft Glow.md>): add soft glow

Glow = halo; Soft Glow = softer halo; Highlight = star sparkles. Rays = simple shafts; Light Rays = source selection/shimmer. Shadow = alpha shadow with optional depth; Drop Shadow = Resolve FX offset/blur.

See also: [Glow a thin line or border (without making it fat)](../../map-elements/references/countries/COUNTRIES.md): tuned glow/running-light templates.

### Blur and sharpen

- [Blur](<../nodes/Blur.md>): soften image detail and edges
- [Defocus](<../nodes/Defocus.md>): simulate out-of-focus blur
- [Directional Blur](<../nodes/Directional Blur.md>): blur along a chosen direction

### Colour

- [Alpha Divide](<../nodes/Alpha Divide.md>): fix bright edges when recolouring an icon; includes Alpha Multiply
- [Auto Gain](<../nodes/Auto Gain.md>): fix flat contrast automatically; includes Brightness Contrast
- [Color Corrector](<../nodes/Color Corrector.md>): adjust image colour and tonal ranges
- [Color Gain](<../nodes/Color Gain.md>): recolour an icon or adjust its colour balance

### The 3D map scene (planes, camera, lights, materials)

- [Ambient Light](<../nodes/Ambient Light.md>): add even 3D lighting
- [Blinn](<../nodes/Blinn.md>): give 3D surfaces a lit or shiny finish
- [Camera 3D](<../nodes/Camera 3D.md>): frame the 3D scene
- [Directional Light](<../nodes/Directional Light.md>): cast directional light and shadows
- [Duplicate 3D](<../nodes/Duplicate 3D.md>): repeat geometry with staggered transforms
- [Extrude 3D](<../nodes/Extrude 3D.md>): extrude shapes with bevels
- [Image Plane 3D](<../nodes/Image Plane 3D.md>): put images on 3D planes
- [Locator 3D](<../nodes/Locator 3D.md>): glue a 2D label to a 3D map point (tested)
- [Renderer 3D](<../nodes/Renderer 3D.md>): render 3D to an image
- [Replicate 3D](<../nodes/Replicate 3D.md>): copy geometry onto vertices or particles
- [Text 3D](<../nodes/Text 3D.md>): make extruded text
- [Texture 2D](<../nodes/Texture 2D.md>): put an image texture on a 3D material
- [Texture Transform](<../nodes/Texture Transform.md>): reposition a texture on a surface
- [Transform 3D](<../nodes/Transform 3D.md>): move a whole 3D branch
- [Ribbon 3D](<../nodes/Ribbon 3D.md>): make a ribbon from motion
- [Shape 3D](<../nodes/Shape 3D.md>): create basic 3D geometry

### Following a point / tracking

- [Corner Positioner](<../nodes/Corner Positioner.md>): fit an image to four corners
- [Grid Warp](<../nodes/Grid Warp.md>): deform an image with a grid
- [Locator 3D](<../nodes/Locator 3D.md>): glue a 2D label to a 3D map point (tested)

### Movement and transform

- [Camera Shake](<../nodes/Camera Shake.md>): add handheld movement or a brief impact shake
- [Corner Positioner](<../nodes/Corner Positioner.md>): fit an image to four corners
- [Crop](<../nodes/Crop.md>): resize canvas or trim borders
- [DVE](<../nodes/DVE.md>): flip and tilt a 2D image or title
- [Merge](<../nodes/Merge.md>): layer and position images
- [Motion Trails](<../nodes/Motion Trails.md>): trail moving images
- [Perspective Positioner](<../nodes/Perspective Positioner.md>): flatten a perspective surface for painting
- [Resize](<../nodes/Resize.md>): set an image's pixel dimensions
- [Scale](<../nodes/Scale.md>): change pixel dimensions by a relative amount
- [Transform](<../nodes/Transform.md>): move, rotate and scale images

### Animate: keys and expressions

Set keys, ease motion, move keys together, or link a value with an expression/pick whip.

See also: [Keyframes and splines](../workflow/keyframes-and-splines.md), [Expressions, modifiers and macros](../workflow/expressions-modifiers-macros.md).

### Time and retiming

- [Keyframe Stretcher](<../nodes/Keyframe Stretcher.md>): extend a hold; keep entrance and exit speed
- [Motion Trails](<../nodes/Motion Trails.md>): trail moving images
- [Time Speed](<../nodes/Time Speed.md>): change speed or reverse playback
- [Time Stretcher](<../nodes/Time Stretcher.md>): animate holds and speed ramps

Time Speed = constant speed/reverse; Time Stretcher = keyed source frames/ramps; Keyframe Stretcher = longer hold with unchanged entrance/exit speed.

### Generators and distortions

- [Duplicate](<../nodes/Duplicate.md>): repeat images with offsets
- [Fast Noise](<../nodes/Fast Noise.md>): generate moving noise or a textured wipe
- [Grid Warp](<../nodes/Grid Warp.md>): deform an image with a grid
- [Background](<../nodes/Background.md>): make solid colours and gradients
- [Displace](<../nodes/Displace.md>): distort an image with ripples or a map

Use Duplicate for images, [sDuplicate](../nodes/sDuplicate.md) for vectors, [Duplicate 3D](<../nodes/Duplicate 3D.md>) for geometry.

### Particles

- [Replicate 3D](<../nodes/Replicate 3D.md>): copy geometry onto vertices or particles

See also: [Particles workflow](../workflow/particles.md).

### Media in and out

- [Loader](<../nodes/Loader.md>): bring in images or cached renders
- [MediaIn](<../nodes/MediaIn.md>): read timeline media; includes MediaOut
- [Saver](<../nodes/Saver.md>): save images or a branch cache

### Speed and performance

- [Cache to Disk / Pre-render](../workflow/quick-tips.md): compute a settled branch once.
- [Auto Proxy](../workflow/quick-tips.md): lower detail while dragging.
- [Short render range](../workflow/quick-tips.md): Control-drag to preview one beat.
- [Preview Motion Blur off](../workflow/performance-and-pipeline.md): bypass it in the playback menu.
- [Force Cache](../workflow/quick-tips.md): prioritize a node’s RAM cache.

- [Auto Domain](<../nodes/Auto Domain.md>): speed up big transparent layers; follow moving bounds
- [Loader](<../nodes/Loader.md>): bring in images or cached renders
- [Renderer 3D](<../nodes/Renderer 3D.md>): render 3D to an image
- [Saver](<../nodes/Saver.md>): save images or a branch cache
- [Set Domain](<../nodes/Set Domain.md>): speed up big transparent layers; set bounds manually

See also: [Speed, preview and cache shortcuts](../workflow/quick-tips.md), [Performance and pipeline](../workflow/performance-and-pipeline.md).

### Organizing nodes (groups, macros, routers)

- [Fuse](<../nodes/Fuse.md>): add a custom tool unavailable in the built-in nodes
- [Group](<../nodes/Group.md>): tidy a stack while keeping its nodes editable
- [Macro](<../nodes/Macro.md>): reuse a setup with only its chosen controls exposed
- [Pipe Router](<../nodes/Pipe Router.md>): route wires clearly and mark insertion points
- [Sticky Note](<../nodes/Sticky Note.md>): leave readable notes beside nodes
- [Underlay](<../nodes/Underlay.md>): mark and move nodes together
- [Wireless Link](<../nodes/Wireless Link.md>): hide a long connection

## Find a node by name

Companion names share notes. Text+ includes modifiers.

<!-- NODE-NAME-INDEX:START -->

[Alpha Divide](<../nodes/Alpha Divide.md>) · [Alpha Multiply](<../nodes/Alpha Divide.md>) · [Ambient Light](<../nodes/Ambient Light.md>) · [Auto Domain](<../nodes/Auto Domain.md>) · [Auto Gain](<../nodes/Auto Gain.md>)

[B-Spline](<../nodes/B-Spline.md>) · [Background](<../nodes/Background.md>) · [Bitmap](<../nodes/Bitmap.md>) · [Blinn](<../nodes/Blinn.md>) · [Blur](<../nodes/Blur.md>)

[Brightness Contrast](<../nodes/Auto Gain.md>) · [Camera 3D](<../nodes/Camera 3D.md>) · [Camera Shake](<../nodes/Camera Shake.md>) · [Channel Booleans](<../nodes/Channel Booleans.md>) · [Color Corrector](<../nodes/Color Corrector.md>)

[Color Gain](<../nodes/Color Gain.md>) · [Corner Positioner](<../nodes/Corner Positioner.md>) · [Crop](<../nodes/Crop.md>) · [Custom Tool](<../nodes/Custom Tool.md>) · [Defocus](<../nodes/Defocus.md>)

[Directional Blur](<../nodes/Directional Blur.md>) · [Directional Light](<../nodes/Directional Light.md>) · [Displace](<../nodes/Displace.md>) · [Dissolve](<../nodes/Dissolve.md>) · [Drop Shadow](<../nodes/Drop Shadow.md>)

[Duplicate](<../nodes/Duplicate.md>) · [Duplicate 3D](<../nodes/Duplicate 3D.md>) · [DVE](<../nodes/DVE.md>) · [Ellipse](<../nodes/Rectangle.md>) · [Erode Dilate](<../nodes/Erode Dilate.md>)

[Extrude 3D](<../nodes/Extrude 3D.md>) · [Fast Noise](<../nodes/Fast Noise.md>) · [Fog 3D](<../nodes/Fog 3D.md>) · [Fuse](<../nodes/Fuse.md>) · [Glow](<../nodes/Glow.md>)

[Grid Warp](<../nodes/Grid Warp.md>) · [Group](<../nodes/Group.md>) · [Highlight](<../nodes/Highlight.md>) · [Hot Spot](<../nodes/Hot Spot.md>) · [Image Plane 3D](<../nodes/Image Plane 3D.md>)

[Keyframe Stretcher](<../nodes/Keyframe Stretcher.md>) · [Light Rays](<../nodes/Light Rays.md>) · [Loader](<../nodes/Loader.md>) · [Locator 3D](<../nodes/Locator 3D.md>) · [Macro](<../nodes/Macro.md>)

[Mask Paint](<../nodes/Mask Paint.md>) · [Matte Control](<../nodes/Matte Control.md>) · [MediaIn](<../nodes/MediaIn.md>) · [MediaOut](<../nodes/MediaIn.md>) · [Merge](<../nodes/Merge.md>)

[Motion Trails](<../nodes/Motion Trails.md>) · [Multi-Merge](<../nodes/Merge.md>) · [MultiPoly](<../nodes/MultiPoly.md>) · [Override 3D](<../nodes/Override 3D.md>) · [Paint](<../nodes/Paint.md>)

[Perspective Positioner](<../nodes/Perspective Positioner.md>) · [Pipe Router](<../nodes/Pipe Router.md>) · [Polygon](<../nodes/B-Spline.md>) · [Rays](<../nodes/Rays.md>) · [Rectangle](<../nodes/Rectangle.md>)

[Renderer 3D](<../nodes/Renderer 3D.md>) · [Replicate 3D](<../nodes/Replicate 3D.md>) · [Resize](<../nodes/Resize.md>) · [Ribbon 3D](<../nodes/Ribbon 3D.md>) · [Saver](<../nodes/Saver.md>)

[sBoolean](<../nodes/sBoolean.md>) · [sBSpline](<../nodes/sBSpline.md>) · [Scale](<../nodes/Scale.md>) · [sDuplicate](<../nodes/sDuplicate.md>) · [sEllipse](<../nodes/sEllipse.md>)

[Set Canvas Color](<../nodes/Set Canvas Color.md>) · [Set Domain](<../nodes/Set Domain.md>) · [sExpand](<../nodes/sExpand.md>) · [sGrid](<../nodes/sGrid.md>) · [Shadow](<../nodes/Shadow.md>)

[Shape 3D](<../nodes/Shape 3D.md>) · [sJitter](<../nodes/sJitter.md>) · [sMerge](<../nodes/sMerge.md>) · [sNGon](<../nodes/sNGon.md>) · [Soft Glow](<../nodes/Soft Glow.md>)

[sOutline](<../nodes/sOutline.md>) · [sPolygon](<../nodes/sPolygon.md>) · [sRectangle](<../nodes/sRectangle.md>) · [sRender](<../nodes/sRender.md>) · [sStar](<../nodes/sStar.md>)

[sText](<../nodes/sText.md>) · [Sticky Note](<../nodes/Sticky Note.md>) · [sTransform](<../nodes/sTransform.md>) · [Switch](<../nodes/Switch.md>) · [Text 3D](<../nodes/Text 3D.md>)

[Text+](<../nodes/Text+.md>) · [Text+ Modifiers](<../nodes/Text+.md>) · [Texture 2D](<../nodes/Texture 2D.md>) · [Texture Transform](<../nodes/Texture Transform.md>) · [Time Speed](<../nodes/Time Speed.md>)

[Time Stretcher](<../nodes/Time Stretcher.md>) · [Transform](<../nodes/Transform.md>) · [Transform 3D](<../nodes/Transform 3D.md>) · [Triangle](<../nodes/Rectangle.md>) · [Underlay](<../nodes/Underlay.md>)

[Wireless Link](<../nodes/Wireless Link.md>)

<!-- NODE-NAME-INDEX:END -->
