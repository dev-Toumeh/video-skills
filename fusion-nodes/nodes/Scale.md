What it's for: change pixel dimensions by a relative amount.
Purposes: Movement and transform

## Scale (video 107, 2:43)

From the video:
- Scale changes the actual image dimensions, like Resize. It uses a relative multiplier
  instead of an exact pixel width and height; 2 makes the image twice as large.
- **Lock XY** keeps the horizontal and vertical scale together.
- Unlike Resize, it has no Auto Resolution or Keep Frame Aspect controls. Its filter can be
  restricted to High Q processing.

For our comps:
- Untested: scale a prepared image by a known ratio when its pixel dimensions need to change.
  Use Transform for a label or icon's animated size on a fixed canvas.
