What it's for: create titles and animate their characters with modifiers.
Purposes: Text and titles

## Text+ (video 334, 31:15)

From the video:
- Fonts must exist on the rendering computer. Reading direction includes right-to-left for Arabic or Hebrew; kerning, ligatures and stylistic features depend on the font.
- Text Box layout separates wrapping from clipping. With Clip to Text Box on, text outside the box disappears; turning it off leaves that text visible. Path position can be animated to move text along a drawn path.
- Character, word and line transforms work at different levels. Adapt Width to Angle changes character spacing as letters rotate; turning it off keeps them together.
- Up to eight shading elements can supply fill, outline and shadow within one Text+. Higher Priority values appear in front when sorting by Priority; the actual numbers matter only relative to one another.
- For overlapping translucent letters, Composite layers their transparency, Solid keeps colour and transparency consistent, and Transparent knocks out overlaps. Clean Intersections helps prevent overlapping outlines; Adapt to Perspective adjusts outlines for tilted text.
- Selecting Image shading exposes an image input. Mapping Level decides whether the image or gradient covers the full image, text, each line, word or character. Area sampling can improve image-shading edges at a greater processing cost.
- Border Fill and Border Outline create backing shapes at text, line or word level, with extension and rounding controls. Each shading element can have its own transforms and softness.
- Viewer manual-position controls move individual characters, including spaces. Those offsets survive later layout and character-spacing changes. Auto Resolution uses the timeline size; disable it to set a separate text canvas.

For our comps:
- Check reading direction, ligatures and font availability on Arabic labels; the speaker mentions Arabic but does not demonstrate our fonts.
- Unexpected label offsets may come from stored manual character positions. Check these as well as the layout centre before moving the whole label.
- Untested: Text+ border shading could supply a simple label backing inside one node. Keep our working counter and city-label templates as the starting point, and check clipping on their fixed canvases.

## Text+ Modifiers (video 335, 10:42)

From the video:
- Add text modifiers from the Styled Text field's right-click menu, then edit them in the Modifiers tab.
- Timecode follows playback automatically and offers offset and frame-rate settings. Text Timer instead needs Start/Stop and can work as a countdown, elapsed timer or clock.
- Follower needs an animated property before its effect appears. The demo keyframes rotation in Follower, then adds delay so letters turn one after another.
- Follower supports left-to-right, right-to-left, inside-out, outside-in and random ordering. Character Range can exclude the first or last characters from the effect.
- The delay has to fit the animation's duration; the demo adjusts timing so the final letters finish within the clip.
- Text Scramble chooses from its substitute-character list. Restricting that list limits possible replacements; disabling automatic animation allows keyframed randomness only in selected parts of the clip.
- Character Level Styling uses the viewer's manual-position selectors to choose letters. The demo animates one character's size and another's rotation independently.

For our comps:
- Untested: try Follower for a label entrance, checking right-to-left order and joined Arabic letters before adopting it.
- Timecode and the manually started Text Timer do not demonstrate our distance-counter behaviour; keep copying the existing working counter group.
- Untested: a restricted scramble alphabet could suit a short numeric reveal, but test readability and the final settled value.

### Map-comp lookup note (ideas untested unless marked)

- **Text+:** manual character offsets (viewer manual-position) survive later layout changes:
  check them when a label is offset strangely. Border Fill makes a label backing inside the same
  Text+. Follower can animate letters right-to-left (test joined Arabic letters first).
- Right-aligned text (Arabic, RTL lists), tested 2026-11-28: `HorizontalLeftCenterRight = 1`, `HorizontalJustificationNew = 2`.
