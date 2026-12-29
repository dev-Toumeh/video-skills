What it's for: prepare premultiplied colour for correction and restore it with Alpha Multiply.
Purposes: Combining layers and alpha · Colour

## Alpha Divide and Alpha Multiply (video 057, 11:52)

From the video:
- These nodes change RGB in relation to alpha; the alpha channel itself stays the same in
  the side-by-side demo.
- Demo order for colour work on a premultiplied image: **Alpha Divide → colour correction →
  Alpha Multiply**. This exposes the colour before applying alpha again.
- Colour nodes' **Pre-Divide/Post-Multiply** checkbox performs that pair internally. The speaker
  turns it off when using the separate nodes, to avoid doing both operations twice.
- Separate nodes let you inspect the unmultiplied image in the middle. The checkbox gives
  the final result without that intermediate view.
- Unmultiplying the demo image exposes harsh bright edges. They settle back into the composite
  when Alpha Multiply is restored after the colour correction.
- Raising brightness without the final multiply changes the transparent surroundings too.
  The checkbox or the explicit node pair keeps the final adjustment within the image's alpha.

For our comps:
- Untested: check premultiplication when recolouring an icon or brightening a Text+ branch
  produces a visible rectangle or bright edge.
- Untested: inspect between the separate nodes for difficult edge work; use the internal
  checkbox for a simpler correction when that intermediate view is unnecessary.

### Map-comp lookup note (ideas untested unless marked)

- **Alpha Divide → colour fix → Alpha Multiply** (or the colour tool's Pre-Divide/Post-Multiply
  box, but not both) when recolouring an icon gives bright edges or a visible rectangle.
