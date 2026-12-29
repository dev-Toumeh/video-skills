# Zoom waves aligned with the camera (syria-railway, 2026-11-24; timing measured; user: "the sound was great")

Use [waves.py](../scripts/waves.py) with per-frame camera positions, a sound library, and a JSON cue list. Each cue row is `["clip.wav", 0.0, 2.5, 0]`, with the in and out times in seconds and a direction of 1 for zoom in, -1 for zoom out, or 0 for either. Run with `--render` to create the audio files and then pass the resulting `waves.json` to [loud.py](../scripts/loud.py). Use [measure.py](../scripts/measure.py) to compare with the rendered video.

- Zoom speed = -d ln(camera distance)/dt. Each burst is one wave; skip bursts under 0.2 (about 20% size change).
- **Pick from the list:** [movement-sounds.md](movement-sounds.md) says which sounds work, which do not and which are not judged yet. Waves only, no whooshes. Prefer a sound whose own rise and fall match the move (stretch near 1).
- **A wave follows the camera:** it leads slightly (see [movement-sounds.md](movement-sounds.md)), rises and falls with the move. Aligning only the loud part brought waves in up to 1.3 s late (user, 2026-12-22). `build/sfx_follow.py` in the oil border short does it from the motion tracked in the rendered video (`sfx_check.py`) and errors if a wave is heard over 6 frames off.
- **Small overlaps between two waves are fine** (user, 2026-12-22): put them on separate tracks, never cut one short.
- Varispeed (`asetrate`, 0.6-1.5) matches the loud part's length to the burst; pick the take needing least change.
- Clip volume follows speed (80%) + distance (20%): stereo momentary LUFS -31 (slow) to -20 (fast); voice median -25.
- **Phone check (2026-12-22):** a wave that is mostly below 150 Hz is near silent on phones although the meter calls it loud. Refuse a source that loses over 3 dB through a 150 Hz high-pass or has under 25% of its sound above 150 Hz, never slow a wave below 0.88x, and measure levels after the high-pass. Deep waves that pass get their rumble cut and some body added.
  Never level by mono RMS: wide stereo waves cancel 3-4 dB and low tones mislead (first pass made a slow wave too loud).
- Keep volume on the clip: `TimelineItem.SetProperty('AudioVolume', dB)` works in 21.1. Only speed/fades are baked.
- `measure.py` checks keys against the rendered video by optical flow (syria: correlation 0.999, 0 frame offset).
- AppendToTimeline `endFrame` is exclusive for audio here: n-1 gives a clip one frame short.
- gulf_trains by the user: Fast 01, Fast 03, short-Fast4, Long-slow1, ai swells, mostly -4 to -14 dB, hand-trimmed.
- **Newest script:** `shorts/When_Oil_Turned_a_Border_into_a_Dispute/build/sfx_movement.py` reads the live camera (zoom, pan and turn together), so the user's own keys count; re-read the camera and run it again after any camera change. Levels relative to the voice median: -7 dB (gentle) to +3 dB (fastest). Awaiting the user's ear (2026-12-21).
- **Verdicts one by one:** when the user judges waves singly, swap only that one with `build/sfx_fix.py` (same short); it records the rejected sound per spot and locks the planner, so nothing else changes.
- **Opening dive from frame 0:** the sound needs a fast attack and a fall as long as the dive (~4 s), starting whole at 0; a normal whoosh loses its build-up there and was rejected (user, 2026-12-22).
