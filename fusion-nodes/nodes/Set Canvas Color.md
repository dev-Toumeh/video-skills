What it's for: set colour and alpha outside the image's visible bounds.
Purposes: Combining layers and alpha

## Set Canvas Color (video 014, 5:24)

From the video:
- Set Canvas Color sets the area outside the image's **domain of definition (DoD)**, shown
  as a dashed outline in the viewer.
- Transparent canvas and black canvas can look the same on the Edit page. Raising canvas
  alpha to 1 makes the black real, so an alpha-capable export does not lose that background.
- It works inline, avoiding the Background-plus-Merge pair used to supply a flat canvas colour.
- The speaker could not make the green image input work with a JPEG, video or Background.
  He leaves its behaviour unresolved.

For our comps:
- Untested: use it for a solid canvas on a finished 2D archive insert. Check alpha before using
  it on a map overlay that needs transparency.
