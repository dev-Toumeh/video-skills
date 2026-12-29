What it's for: leave trails behind moving images.
Purposes: Movement and transform · Time and retiming

## Motion Trails (video 296, 8:17)

From the video:
- This Studio-only Resolve FX tool makes ghost copies. Trail Length is the number of copies, not a measured distance.
- Drop-off compounds over the copies: the demo's 0.5 gives 50%, then 25%, then 12.5% opacity.
- The blue effects mask limits where the effect is applied. Use Key/Mask Input instead reads the image's alpha; the demo supplies that alpha through Channel Boolean.
- Normally each successive copy comes from one frame further back. Reuse Current Frame instead makes every copy show the same current pose.
- Pan, zoom and rotation separate the copies spatially. Composite Gamma can help adjust the brightness of overlapping copies.
- Black borders can be softened; the demonstrated replicate, reflect and wrap modes do not offer that same softness control.

For our comps:
- Untested: add a short ghost trail to a moving icon after its motion is rendered. Check alpha so the whole map does not trail too.
- Untested: Reuse Current Frame could make a repeated icon graphic without showing earlier PNG-loop poses.
