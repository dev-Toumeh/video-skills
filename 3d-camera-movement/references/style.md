# Continuous-motion camera style

Part of the [3d-camera-movement skill](../SKILL.md). This is an optional style for projects that want continuous motion. Measurements and example projects are in [history.md](history.md).

## Style

- **Always moving, never parked.** Slow drift, then a big quick move to the next subject, framed differently:
  region-wide, city close-up, wide again, every 2-4 seconds.
- **Opening fly-in from far:** one continuous ease-out from the wide shot into the first beats (zoom eased in log width, every channel one way, arriving at the next key's own speed); no extra key that overshoots and comes back, no braking when it reaches the ground (user, 2026-12-19; `build/mkA_far.py` in the oil border short).
- **Going to another country = one flight:** rise, travel, come down on one shared satellite plate, never a cut to a separate map (user, 2026-12-21). Two clips are fine only if the join matches in picture, position and speed; the flags of the countries left behind stay on until they leave the frame (`build/mkFlight.py` in the oil border short).
- **Drift, then punch:** a big change takes 20-30 frames (24 fps); ~40-60 frames when it crosses the map. The drift and punch come from the flowing curve between beats, never from extra keys (they stop the camera: [keying.md](keying.md)).
- **Frame the detail being explained:** while something is being marked (an area, arrows, lines), it fills about a third to half of the frame width; pull back only as far as the next detail needs. A pull-back to 4.5x wider made the marked sea tiny and was "wrong" (user, 2026-12-22; fixed in `build/mkClose.py`, oil border short). Its drawing starts as the camera arrives, never over an empty view.
- **Big moves, no bouncing:** one thought = one path (a dive, travel along it, ONE pull-back). Zoom changing direction at every phrase (7 times in 14 s) was "not acceptable" (user, 2026-12-22); at most one change of zoom direction per 4-5 s. Example: `build/mkCalm.py` in the oil border short.
- **No braking key near a cut between two clips:** the zoom must keep its speed through the cut (check the zoom % per frame 30 frames either side in the rendered files). A key 18 frames before the cut braked it and the user saw "the movement stopped suddenly" (2026-12-22). Already rendered: lay a patch over it (`build/join_patch.py` in the oil border short).
- **Arrive 5-15 frames before the word.** Never two holds in a row; if two beats share a target, change distance or roll.
- **Never an empty map:** if nothing animates in a stretch, add a graphic tied to the voice or a bold camera move.
- **Keys flow through** (Smooth / Catmull-Rom); flat only for deliberate holds and the very start and end.
- **Roll is one slow drift per section,** not a new angle per key; swing it on whips. Measure a line's direction over a
  long stretch (about ±0.1 world units), never per small bend.
- **One-country section:** stay above that country; open on the whole country, mainland on its name, closer on the key
  graphic, lean toward each icon as it appears, out at the end. Roll within about ±12°. Wide shots of one country:
  about 1.3-1.6x the country framing.
- **Wide shots on the world plate:** target near latitude 20-25, roll at most 2°, so no black shows beyond the plate.
- **World maps / long videos (the numbers above come from one-country Shorts):** slow, small moves (user 2026-11-28:
  Shorts moves "don't fit"); most beats regional; in a hold every channel (pan, zoom, roll, tilt) drifts toward the next
  shot; a channel reverses only at a full stop (ease to 0 first). Bad examples: Military 80-117, Money 220-235.
- **Close shots:** put the target between the subject and its label so both are in frame.
- **Every zoom is direct A → B (in and out):** one progress per segment drives pan, zoom (log width), tilt and roll; zoom
  in: B slides on a straight screen line to its spot; zoom out: A slides away straight. Never pan and zoom on separate
  curves (they detour left-down-up). Code: `cam_direct()` in `military/m4/s45_rebeat.py`.
- **Depth of field** only at the very end, before rendering.

## Shots

| Shot | Distance (gulf_trains rig) | Use for |
| --- | --- | --- |
| `wide` | 3.0-3.7 | the region, the start, "how does X look?" |
| `reveal` | 2.8-3.0 | a whole line or network right after it draws |
| `medium` | 1.0-1.6 | a line drawing, a country |
| `close` | 0.55-0.7 | a train on a station, a sticker, a port as it is named |
| `follow` | 0.7-0.8 | riding with a train: target on the train at its stations |
| `whip` | 1.5-1.8 | a fast travel between two far subjects (the biggest burst) |
| `drift` | ±5% of the last | the slow part before a punch |

Distances depend on the rig: in app 3D comps frame by visible width instead ([rig.md](rig.md)).

## Targets (24 fps; check every camera against them)

| What | Target |
| --- | --- |
| Distance (gulf_trains rig) | close 0.5-0.66, wide 3.5-5.3 |
| Beat spacing | a key every 30-110 frames |
| Roll | ±15-40° between beats, slow drift (~0.1°/frame) |
| Tilt | 0-15°, more now and then for drama |
| Motion of a finished video | median ~5 px/frame, 90% ~24, bursts >40 in ~5% of frames, still (<1 px) ~1% |
| Sharpness | map enlarged 2.5x or less; closer needs a close-up plate (check with [map_enlargement.py](../../video-export/scripts/map_enlargement.py)) |

**Measure in px per second, not per frame** (dividing the 24 fps numbers by 2.5 gave a camera that parked between punches, Egypt short 2026-12-02). The user's liked videos, 2160 wide: syria-railway median 475 px/s, p90 1081, max 2406, 3.4 speed cycles per 10 s; Pakistan 138 / 585 / 2595 / 2.5. A drift stays above ~150 px/s. Compare a camera with [compare_cams.py](../scripts/compare_cams.py).
