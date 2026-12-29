What it's for: extend a template's hold while keeping entrance and exit speeds.
Purposes: Time and retiming

## Keyframe Stretcher (video 112, 6:41)

From the video:
- Keyframe Stretcher lets an Edit-page Fusion composition become longer while preserving
  its entrance and exit animation, stretching the middle hold instead.
- **Source Start/End** describe the original composition range. The demo uses 0–120, with
  the entrance finished at 24 and the exit beginning at 94.
- The speaker sets **Stretch Start/End** to 25–93, just inside that hold, so the animated
  edges keep their original speeds. Including animation in the stretch changes its speed.
- **Stretch Edges Instead** makes the demo's entrance and exit much slower when the clip
  is extended. It stretches the opposite parts of the range.
- The speaker reports glitches when shortening the composition below its original duration
  in his current version. Extending it works; the shortening issue remains unresolved.
- Placement matters: after the merged lower third it retimes everything; on one text branch
  it stretches only that text, while the other graphic still exits at its old time.

For our comps:
- Untested: make a reusable label or counter card hold longer while preserving its pop and
  exit. Place it after all branches whose timing should follow the new duration.
- Untested: try it in a template before exposing duration as a reusable control. Check shorter
  instances separately because the speaker's shortening example glitches.

### Map-comp lookup note (ideas untested unless marked)

- **Keyframe Stretcher** makes a template longer and keeps its entrance and exit speed: set
  Stretch Start/End one frame inside the hold (demo: animation 0–24 and 94–120 → stretch 25–93).
  Put it after every branch that should follow. Lengthening worked; shortening glitched. Could
  replace re-keying label and counter holds.
