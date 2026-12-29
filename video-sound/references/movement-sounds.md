# Movement sounds: the list

Part of the [video-sound skill](../SKILL.md). Which sounds work for camera moves, by the user's ear. Files are in
a project-specific sound library. "Up" and "down" = seconds the sound rises and falls: pick one close to the move, so it
needs little stretching.

## Works

| Sound | Up / down | Good for | Heard in |
|---|---|---|---|
| `waves/ES_Swooshes, Whoosh, Classic, Long, Processed 02 - Epidemic Sound.wav` | 1.8 / 1.7 | Big dives (cut the rumble, trim the tail) | oil border 11 |
| `waves/Fast 01 .wav` | 0.3 / 0.9 | The opening (natural, cut the rumble) | oil border 01, gulf_trains |
| `waves/long Fast .wav` | 0.7 / 1.0 | Medium moves (natural, cut the rumble) | oil border 02 |
| `waves/long-slow2.wav` | 1.5 / 1.7 | Long gentle moves | oil border 04, syria-railway |
| `waves/ Long-slow2.wav` | 2.0 / 1.8 | Long build-ups (cut the rumble) | oil border 03, 05, 08 |
| `waves/Long-slow1.wav` | 0.6 / 1.9 | Long fall, pull-outs (not as an opening: disliked at oil border 01) | syria-railway, gulf_trains |
| `waves/Fast 02.wav` | 0.4 / 0.8 | Fast dives | syria-railway |
| `waves/Fast 03.wav` | 0.4 / 1.0 | Fast dives (disliked stretched 1.7x at oil border 02) | syria-railway, gulf_trains |
| `waves/Fast 04.wav` | 0.3 / 0.3 | Short punches only (rejected stretched 2x at oil border 06 and 11) | syria-railway |
| `waves/short-Fast4.mp3` | 0.2 / 0.2 | Very short punches | gulf_trains |

## Does not work

| Sound | Why |
|---|---|
| `whoosh/ES_Swooshes, Whoosh, Airy, Wind 04 - Epidemic Sound.wav` | Rejected as the opening (oil border 01) |
| `whoosh/Whooshs slow.wav` | Rejected on a long slow move (oil border 05) |
| `waves/ai-long-slow-swell-2.mp3` | Rejected when stretched to double (oil border 05) |
| `whoosh/ES_Swooshes, Whoosh, Water, Long Low Pass By, Doppler 02 - Epidemic Sound.wav` | Only rumble: silent on phones |
| `whoosh/ES_Swooshes, Whoosh, Low, Short 02 - Epidemic Sound.wav` | Only rumble: silent on phones |
| `whoosh/ES_Swooshes, Whoosh, Low, Short 04 - Epidemic Sound.wav` | Only rumble: silent on phones |
| `whoosh/ES_Swooshes, Whoosh, Softs - Epidemic Sound.wav` | Only rumble: silent on phones |
| `waves/Water, Doppler, Low Whoosh03.wav` | Water sound; only rumble: silent on phones |
| `waves/Water, Doppler, Low Whoosh02.wav` | Water sound (user, 2026-12-22) |
| `waves/Water, Doppler, Low Whoosh01.wav` | Water sound (user, 2026-12-22) |
| `waves/short-Fast2.wav` | Only rumble: silent on phones |
| `waves/short-light.wav` | Only rumble: silent on phones |
| `whoosh/ES_Swooshes, Whoosh, Airy, Wind 02 - Epidemic Sound.wav` | Whoosh, disliked (oil border 02) |
| `whoosh/ES_Designed, Whoosh, Dark, Airy, Creepy 01 - Epidemic Sound.wav` | Whoosh, replaced as the opening (oil border 01) |
| `whoosh/ES_Swooshes, Whoosh, Cinematic, Big 02 - Epidemic Sound.wav` | Whoosh |
| `whoosh/ES_Swooshes, Whoosh, Dark, Tonal, Cinematic - Epidemic Sound.wav` | Whoosh |

## Not judged yet

| Sound | Up / down | Where to hear it |
|---|---|---|
| `waves/ES_Swooshes, Whoosh, Classic, Long, Low End, Cinematic - Epidemic Sound.wav` | 1.6 / 1.7 | not placed yet |
| `waves/ES_Swooshes, Whoosh, Classic, Dark, Medium, Cinematic - Epidemic Sound.wav` | 0.7 / 0.9 | not placed yet |
| `waves/ES_Swooshes, Whoosh, Classic, Dark, Fast 02 - Epidemic Sound.wav` | 0.4 / 0.7 | not placed yet |
| `waves/ES_Swooshes, Whoosh, Classic, Fast 03 - Epidemic Sound.wav` | 0.3 / 0.6 | not placed yet |
| `waves/ai-long-slow-swell-1.mp3` | 1.0 / 0.8 | oil border 13, 22 |
| `waves/ai-wind-swell-1.mp3` | 0.8 / 0.9 | oil border 15 |
| `waves/ai-wind-swell-2.mp3` | 0.7 / 0.3 | oil border 20 |

## Rules

- **Waves only, no whooshes** (user, 2026-12-22): sounds from `waves/`; the whole `whoosh/` folder counts as Does not work. The Epidemic title does not tell them apart: the user's waves are its **"Classic"** family (`Fast 01` = "Classic, Dark, Fast 01", `long Fast` = "Classic, Fast 01"). Search "Classic, Dark" or "Classic, Long", save in `waves/`; skip "Airy", "Wind", "Cinematic Big".
- **No water sounds at all** (user, 2026-12-22): they need special speakers or headphones and mostly do not come through. Nothing with "Water" in its title, also not Epidemic's "Classic, Water, Wave".
- **One sound belongs to one camera move, from key to key.** Read the boundaries from the camera keys, not from the speed of the picture: the camera hardly ever stops, so speed alone gave starts and ends a second or more off. All six edges the user set by hand sit within 11 frames of a camera key (2026-12-22). Re-read the keys and track the picture again after every camera change or new render. `build/sfx_keys.py` in the oil border short does this: no stretching, tail trimmed at the end of the move, error if a wave is late or rings on.
- **Sounds follow the 3D map camera, not the picture** (user, 2026-12-22): read start, end, direction and speed of every move from the camera keys in the comp; no render and no pixel tracking needed. `build/sfx_camera.py` in the oil border short does it from the saved comp of each section and lists every move (match with the finished video 0.998-1.000); `sfx_match.py` shows which moves have no wave. Update the saved comp in its table after a camera change.
- **A zoom that changes direction is two moves, two sounds** (user, 2026-12-22): out, then in, even when the camera never slows down at the turn (a flight is fastest at its highest point, so speed alone hides it). Each sound peaks where its own zoom is fastest. `sfx_keys.py` splits there, with an error if one sound crosses a turn.
- **A move starts at its first visible motion,** not at its fast part: a slow push that grows into a zoom is one long move and needs one long build-up (user gave frame 218532, the script had 218657). Stretch at most 1.3x.
- **The sound leads the camera:** clearly heard about 10 frames (60 fps) before the move starts, loudest 10-30 frames before the fastest frame. Exactly on the camera already sounds "too late" (user, 2026-12-22).
- **The sound ends when the camera stops.** At the stop it is already faint; trim a longer tail there with a short fade. A tail that rang 1.3 s past the end of a dive was cut by the user (2026-12-22).
- **Read the live clips first:** volumes and positions the user changed stay.
- **Keep a wave natural:** its own speed and shape, start chosen so the loudest moment meets the fastest frame; stretched and reshaped waves were rejected.
- **Automatic choices come from Works only.** A sound outside the list goes in as a single trial, then moves to Works or Does not work after the user's verdict.
- **No silent stretch while the camera moves.** Small moves get a quiet wave too; a 10 s hole was noticed at once (user, 2026-12-22). List the gaps over 2 s after placing.
- **Slow movement, low volume** (user, 2026-12-22, said more than once: "the volume is higher than it should be"). Set it from the real speed of the picture, bass included, voice at -22 LUFS: 4 px/frame -37, 6 -35, 13 -32, 17 -28, 28 -25, 54 -22 (2160 wide, 60 fps). It matches four of the user's own edits within about 1 dB. When unsure, go lower. `build/sfx_levels.py` in the oil border short checks a whole timeline.
- **Never use a sound under Does not work.** `build/sfx_follow.py` in the oil border short reads this page and stops with an error.
