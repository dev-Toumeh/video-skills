# Job: test a built section against its brief

Part of [element-builder](../../SKILL.md): testing a whole section, where [testing](../testing/TESTING.md) tests one element. Read only: never change nodes while testing.

## Rules

- **Every brief requirement and every builder claim gets a row** with its evidence (numbers or a still); a missing
  deliverable is a row too.
- **No proof, no PASS:** write "unverified" when the evidence can't support a pass.
- **State the method:** tolerance (±3 frames), the comp-frame conversion, and what counts as the start: the first key of
  the move (an eased pop starts on its key, even if it barely changes there); a deliberate early start the builder logged
  is judged against its logged frame.
- **One onset definition for all beats:** record rest value, first change, peak and settle for each.
- **Scope = the round's part of the brief:** list which deliverables (values node, templates, markers) belong to this
  part; the rest is "out of scope", not "fail".

## Steps

1. **Before the build** (or from the builder's notes): record the real timeline's clip count per track and end frame,
   so "untouched" can be proven afterwards.
2. **Find the comp.** Test the numbers **before the section is packed** when you can (every tool takes the clip name
   then). Inside a compound clip: see [functions.md](../../../resolve-bridge/references/functions.md) for the current way;
   when several loaded comps share the same node names, prove which one is on the timeline (not just equal tool counts).
3. **Word timings:** reuse the builder's file, but spot-check 2–3 key words against the voice really on the timeline
   ([voice_timing.py](../../../../resolve-bridge/bridge/tools/voice_timing.py), one run per source file); stale word tables
   happen (Military `W` was ~20 f late).
4. **Numbers first:** for each beat read the driving values at its frames with `fusion_run` (start, peak, end) and compare
   with the word (tolerance ±3 frames). Check every row of a list, not a sample, and every animated interval.
   `check_comp.lua` covers 3D map comps only.
4b. **Map sections:** probe every keyed camera channel, and the visible width it gives (height and lens together), over the whole section (speed, reversals, lowest height, how long
   each subject stays in frame); routes go to the right places and stay on screen; a moving object stays on its path and
   points along it at the start, middle and end.
5. **Data and text:** names, values, order and colours against the brief; Arabic joined, no boxes, Latin in Arial.
6. **Edit page:** handles (20 frames at 24 fps) and what they show, compound trimmed to the visible range, both cuts,
   the last beat's reading time before the cut, real timeline as in step 1.
6b. **Build quality:** export the live comp (before packing, or ask the builder for the export) and run `check_layout.py`; user controls editable (inputs, not expressions);
   palette and easing as the skills say; media linked; the reusable template saved if the brief asked for one.
   Look for blank or parked stretches: **parked = the picture moves under ~1 px per frame (at 3840 wide) for more than
   12 frames**; a near-empty frame (blank plate, nothing shown) is a defect too.
7. **Stills last:** at most one per beat, one of them in the middle of each motion (scan, grow), small ([screenshots.md](../../../resolve-bridge/references/screenshots.md)); look for
   clipped or crowded text, overlaps, missing shadows, wrong direction.
8. **Report:** a pass/fail table with the numbers, defects (severity, frame, fix), and where the skills didn't help.
