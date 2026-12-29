What it's for: draw editable vector paths and shapes.
Purposes: Shapes and lines · Transitions and reveals

## sPolygon (video 189, 5:34)

From the video:
- Produces vector shapes rather than the regular Polygon node's mask output. It needs sRender for image use and cannot simply replace a mask connection.
- Its viewer drawing and curve tools work like the regular Polygon tools.
- A bordered shape can have its line length shortened and then its position moved along the path.
- Alternate and Non-Zero fill methods can produce different filled regions where a complex path crosses itself.
- Unlike a mask Polygon, it has its own colour and transparency styling.
- In the demo, overlapping semi-transparent copies darken/change colour. Enabling Allow Combining on both makes the overlap appear as one even-coloured shape.

For our comps:
- Line drawing on (write-on): use a border, key **Length** from 0 to 1 and keep **Position** fixed at the start. A short Length with animated Position makes a travelling fragment. Keep vectors editable until sRender.
- See also: [route reveals](../../map-elements/references/map-route-overlay/MAP-ROUTE-OVERLAY.md).
- Untested: compare Allow Combining on overlapping rail sections if their translucent joins look darker.
- Untested: check the fill rule for a self-crossing country or decorative shape before editing its path.
