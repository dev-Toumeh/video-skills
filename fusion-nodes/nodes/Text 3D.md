What it's for: create text geometry with depth and materials.
Purposes: Text and titles · The 3D map scene (planes, camera, lights, materials)

## Text 3D (video 155, 20:50)

From the video:
- Text 3D lacks the usual visibility, lighting and shadow controls. The demo puts Override 3D immediately after it to supply them.
- Fonts must also be installed on the computer rendering the comp; saving the comp does not carry the font with it.
- A classic bevel needs both bevel depth and bevel width. A custom bevel profile also stays invisible until its width is increased.
- Layout rotation is separate from the overall transform. Character, word and line transforms rotate those individual units rather than the whole text object.
- Circle layout can fit characters by changing spacing or size. Path layout needs adjustment; the demo's text does not follow the drawn path neatly at first.
- Multiple materials separate the front faces from the bevel and sides. Selecting Image exposes separate image inputs for these materials.
- To leave only the bevel outline, the demo makes the face colour black before lowering its alpha. Replace Material 3D is another way to replace the text material downstream.

For our comps:
- Untested: use for an extruded map title that needs actual 3D depth, with Override 3D for lighting controls.
- Check Arabic shaping and font availability before adapting labels; the demo does not test Arabic.
