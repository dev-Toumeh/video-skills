What it's for: animate source timing, holds and speed ramps.
Purposes: Time and retiming

## Time Stretcher (video 115, 13:44)

From the video:
- The speaker shows that an Edit-page speed ramp does not appear as the retimed source inside
  Fusion. He uses TimeStretcher when graphics and footage need to follow the same retiming.
- A new TimeStretcher starts with Source Time keyed at 0. Until another Source Time key is
  added, it holds frame 0 rather than playing the clip.
- Source Time maps an output frame to a source frame. Demo: output frame 60 samples source
  frame 12 for slow motion, then a later key jumps ahead for faster playback.
- Two keys with the same source value create a hold. Decreasing source values makes playback
  reverse; a large source change across a few output frames makes it very fast.
- Put TimeStretcher after the footage-and-text Merge to retime their animation together.
  The speaker views the original and retimed branches side by side to choose the source frames.
- Edit the Source Time curve in the Spline editor for ramps. Smoothing can push it below
  source frame 0; the speaker corrects that overshoot in the demo.
- Nearest repeats/drops frames; Blend mixes them and can show multiple letter outlines.
  Sample Spread is also animatable. Flow setup is left for the Optical Flow video.

For our comps:
- We already use Loader → TimeStretcher for PNG loops. Untested: use Nearest when checking
  exact source frames so blended outlines do not hide a bad loop seam.
- Untested: shape the Source Time curve for an icon's pause or speed change, checking that
  smooth handles stay within the loaded sequence range.
- Untested: retime a complete label or counter group only when all its branches should move
  together; a node on just one branch will leave the others on their original timing.

### Map-comp lookup note (ideas untested unless marked)

- **TimeStretcher starts keyed at Source Time 0:** it holds frame 0 until a second key exists.
  Use Nearest (not Blend) when checking a PNG loop seam. Smoothed curves can overshoot below
  frame 0.
