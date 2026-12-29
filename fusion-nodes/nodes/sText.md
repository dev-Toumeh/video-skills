What it's for: create text in the vector shape system.
Purposes: Text and titles · Shapes and lines

## sText (video 203, 22:59)

From the video:
- Works inside the shape system, unlike Text+. It needs sRender for an image output and does not offer gradient colours.
- Fonts come from the local system. If a collaborator lacks the font, the font changes to a local default while the other settings remain.
- Text Box layout can wrap text or clip it to the box. Circle and Path layouts arrange text on a curve; animating the path position moves it along that curve.
- Character, word and line transforms are independent. Select the intended unit before editing; word rotation rotates whole words, while character rotation rotates letters separately.
- Up to eight shading elements can give the same text different fills, outlines and transforms. Their Priority, Distance or Z Position sorting decides which appears in front.
- Clean Intersections avoids outlines crossing over one another where letters meet. Outline styling also supports outside-only treatment and dashed or dotted lines.
- The demo subtracts text from an ellipse with sBoolean, then feeds that shape directly into Extrude 3D to create a lit 3D cut-out.
- Extrude 3D's bevel material input can take an image, footage or a 3D material separately from its main material. Bender 3D then deforms the extruded result.

For our comps:
- Untested: make a cut-out title or vector badge that combines text with shape graphics before rendering or extrusion.
- Keep Text+ for our existing Arabic labels and counters. Test Arabic shaping and outline intersections separately before trying sText as an alternative.
- Untested: a path layout could label a curved route, if the text remains readable during camera movement.
