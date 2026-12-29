What it's for: make bright image areas glow.
Purposes: Glow, light and shadow

## Glow (video 054, 6:56)

From the video:
- The white **Glow Mask** input is separate from the normal effect mask. Demo trick: Bitmap
  from the source's luminance selects the lights that produce the glow.
- **Merge Under** puts the glow beneath the source image rather than over it.
- The speaker combines **Solarize** with **Threshold** and colour scales to turn the source's
  lights purple. He adjusts the threshold to remove the effect from the face.
- Pushing the glow made already-clipped lights look worse. The speaker looks for a useful
  middle setting; the glow cannot recover detail already clipped in the footage.
- Demo finishing step: blend in a strongly colour-corrected branch to add a little purple to
  the surroundings as well, so they match the changed lights.

For our comps:
- Untested: use the dedicated Glow Mask when only selected parts of an icon should emit glow.
- Our track and border templates already have tuned glow branches. Keep those templates; for
  3D glow that cuts holes in flags, the documented separate-renderer route still applies.

### Map-comp lookup note (ideas untested unless marked)

- **Glow / Soft Glow have a separate Glow Mask input** (white) that picks what glows, apart from
  the normal effect mask.

See also: [glow a thin line or border without making it fat](../../map-elements/references/countries/COUNTRIES.md): tuned border glow and running-light templates.
