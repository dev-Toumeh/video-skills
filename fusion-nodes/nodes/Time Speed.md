What it's for: play a source at a fixed speed or in reverse.
Purposes: Time and retiming

## Time Speed (video 114, 8:57)

From the video:
- Time Speed applies a fixed speed: 1 is normal, 0.5 is half speed, 2 is double speed,
  and negative values reverse playback. Speed has no animation button in the demo.
- **Delay** offsets when playback begins; a negative delay advances the source instead.
- **Nearest** repeats or drops frames and can look jittery. **Blend** mixes adjacent frames;
  **Sample Spread** changes that mix and can show doubled outlines.
- Freeze Frame holds a chosen frame, but the speaker cannot animate it into a sequence of
  freezes. Animating Delay also gives unwanted intermediate results in his attempt.
- The Flow interpolation option needs Optical Flow data. Its setup is deferred to another video.

For our comps:
- Untested: use a fixed speed on an imported icon sequence when only its overall rate needs
  changing. Use our TimeStretcher route for animated timing and holds.
