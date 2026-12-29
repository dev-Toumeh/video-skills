What it's for: load images and sequences, including cached renders.
Purposes: Media in and out · Speed and performance

## Loader (video 002, 9:07)

From the video:
- Loader reads files directly from disk without adding them to the Media Pool. The speaker
  uses it to keep large EXR sequences out of the pool.
- MediaIn selects an EXR layer and maps its channels automatically. Loader needs the layer's
  red, green, blue and alpha channels selected manually in the Format tab.
- Missing frames can fail, hold the previous frame, output a colour or wait for the next frame.
- Source colour-space and gamma choices pass metadata; they do not perform a colour conversion.
- Demo trick: isolate an EXR emission pass with a second Loader, blur it, then add it with
  Channel Booleans. Leave alpha unchanged: adding both alphas gave 2 instead of 1.

For our comps:
- We already use Loader for PNG animation sequences. Untested: check its missing-frame behaviour
  when an icon loop stops unexpectedly.
- Untested: keep externally rendered sequences on disk through Loader when the Media Pool
  would otherwise become crowded.
