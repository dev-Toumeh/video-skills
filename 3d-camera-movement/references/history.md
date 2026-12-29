# map-camera-moves history: full v1 skill text before the 2026-11-27 cleanup


# Map camera moves (v1)

The user's most time-consuming job is camera movement; this skill exists so Claude (and Codex)
can produce a first camera the user only needs to touch up. Everything here was measured from the
user's own projects (Resolve `الكويت`, `pakistan`) and their finished video, or learned from their
feedback on gulf_trains (2026-10-25/26).

## 1. The style in one paragraph

Always moving, never parked. A slow drift, then a big quick move to the next subject, framed
completely differently: region-wide, then a city close-up, then wide again, every 2-4 seconds.
The map rolls (±15-40°) between beats. Keys flow *through* each other (Fusion's Smooth), so the
camera keeps moving through every key; only deliberate holds and the very start and end are flat.

**Never an empty map (user, 2026-10-26):** something must always be happening. If no line, train,
label or graphic is animating in a stretch, either build something for it (a sticker, a number,
a pop-up graphic tied to the voice-over) or give the camera a bold move there. Check every gap
between animations, not only the beats.

## 2. Targets (measured; check every camera against them)

| What | Target | Source |
| --- | --- | --- |
| Distance range | close **0.5-0.66** on subjects, wide **3.5-5.3** on overviews | Kuwait/Pakistan keys |
| Beat spacing | a key every **30-110 frames** (24 fps) | Kuwait/Pakistan keys |
| Roll (Rotate Z) | ±15-40° between beats, slow drift (≈0.1°/frame typical) | Kuwait/Pakistan |
| Tilt | small (0-15°), now and then more for drama | Kuwait/Pakistan |
| Keys | flow through (slope = next − previous); flat only for holds and ends | Kuwait: 26 of 34 distance keys flow through |
| Motion of the finished video (optical flow, 2160 wide) | median ≈5 px/frame, 90% ≈24, bursts >40 in ≈5% of frames, **still: ≈1% of frames under 1 px, ≈8% under 2 px** | user's `full-video.mp4` |
| Reference (what they learned from) | median 2.9, still 21% | `videoplayback.mp4` |

## 3. The rig

`Camera3D1` with **Use Target on**: the target sits on the subject; the camera is placed south of it
for tilt: `P = T + d·(0, −sin tilt, cos tilt)`; **Rotate Z still works with Use Target** (roll);
a roll equal to a line's heading (degrees counter-clockwise from north) makes it run up the frame.
Rotate X/Y stay 0. Labels and stickers turn with the roll so they stay upright (their Rotate Z =
camera roll, position orbited around their station; never a Transform3D pivot: it moves the plane).

## 4. From voice-over to beats

1. List the story moments with frames: **ask the user for word timings** (they answer fast), or use
   `bridge/tools/voice_timing.py` for many words.
2. Give each moment a **shot**:

| Shot | Distance | Use for |
| --- | --- | --- |
| `wide` | 3.0-3.7 | the region, the start, "how does X look?" |
| `reveal` | 2.8-3.0 | a whole line or network right after it draws |
| `medium` | 1.0-1.6 | a line drawing, a country |
| `close` | 0.55-0.7 | a train on a station, a sticker, a port as it is named |
| `follow` | 0.7-0.8 | riding with a train: target on the train at its stations |
| `whip` | 1.5-1.8 | a fast travel between two far subjects (the biggest burst) |
| `drift` | ±5% of the last | the slow part before a punch (keeps it moving) |

3. Rhythm: **drift, then punch** (20-30 frames for a big change), arrive a few frames *before*
   the word. Never two holds in a row; if two beats share a target, change distance or roll.
4. Roll: one slow drift through a section (e.g. 20→28° along a north-west line), not a new
   angle per key; swing it on whips.
5. Close shots: put the target between the subject and its label so both are in frame.

## 5. Build and check (gulf_trains tools, `resolve-bridge`)

- Beats live in the video config (`kit/configs/<video>.json` → `camera.beats`:
  `[frame, [target x, y] | null, distance, tilt, roll]`, `null` = the user's own framing).
- `kit/build.py <config> <outdir>` → `camera.lua_table`; key it with
  `generators/stroke_tracks/build_camera.lua` through the `fusion_run` MCP tool.
- Check in Resolve, never only in the model: read every frame back and find the largest one-frame
  step (a jump shows as one spike; a designed punch as a smooth rise and fall), the minimum camera
  height, then stills at each beat (`stills` MCP tool) for framing and labels at the edges.
- Planned v1 helpers: `kit/camera_story.py` (story moments → beats) and `kit/camera_check.py`
  (targets above, offline).

## 6. Pitfalls we hit (each cost a round)

- `spline:SetKeyFrames` from a script takes handles **relative** to the key; absolute ones made every
  segment bulge and snap ("jumping between the points").
- Holds and flat handles at turning points read as stops/cuts; a global cubic spline rounds a
  reversal into a fast U-turn at section changes. Use flow-through keys and avoid reversing at speed.
- Rolling with every small bend of a line zig-zags; measure a line's direction over a long stretch.
- Labels at frame edges on close shots; check stills.
- The camera the renderer uses may not be the one you think (gulf_trains renders through `Camera3D1`,
  not `Map_3D_Camera`); read `Renderer3D.CameraSelector`.
- Add depth of field only at the very end, before rendering (user's choice).

## 7. Updating this skill

The user refines it. When they correct a camera, add the rule here with the number behind it
(measure their keys or video, as in section 2) and the date.

## 8. Tools

Turn a timed story into `[frame, target, distance, tilt, roll]` camera beats with
`python kit/camera_story.py kit/configs/<video>.json --story story.json`. The
shot names use the table in section 4; optional per-moment distance, tilt, roll,
and offset values override the defaults. `--write` stores both the beats and
story in the config's `camera` section.

Example story:

```json
[
  {"frame": 0, "shot": "wide", "subject": {"region": [[-0.4, -0.2], [0.3, 0.25]]}},
  {"frame": 120, "shot": "close", "subject": {"city": "riyadh"}}
]
```

Check the planned camera with
`python kit/camera_check.py kit/configs/<video>.json --from 0 --to 785`.
Add `--video rendered.mp4` to compare sampled optical flow from the render.
The report checks distance, key spacing, motion, roll speed, camera height,
and pan reversals against the measured targets above.

## 9. Whole-video first pass that the user liked (syria-railway, 2026-11-23, "amazing")

Example output: vertical 2160×3840, 60 fps, 6207 frames.
- Word times for every place name first (Whisper per clip), then one beat per name, arriving about 5-15 frames
  before the word; a pull-back or whip between sections. 70 beats, 40-175 frames apart at 60 fps.
- Beat = [frame, target, distance, tilt, roll]. Position, target, distance and roll are one Hermite curve each:
  slopes flow through the keys, limited to 2x the smaller neighbouring slope and 0 at turning points, so
  there is no overshoot. Follow shots take their target from the train's own position at that frame.
- Check offline before keying: project every city at its pop frame (dot AND label inside the frame), screen
  speed median/p90/max with the worst frames, share of still frames. Speed targets in section 2 are per 24 fps
  frame: divide by 2.5 at 60 fps. The first pass was too fast; pulling back (x1.45 close, x1.15 medium) fixed most
  of it and kept the map sharper. Final: median 4.5 px/frame, 3.5% still.
- Check the camera's static Rotate X/Y are 0 (a viewer drag had left Y at 6.3: every shot swung sideways), and
  refuse to overwrite user keys without looking at them first.
- `c:BezierSpline({})` on an unkeyed input leaves a stray key at the playhead; run SetKeyFrames(k, true) a second time
  and compare the live curve with the plan.
- The user then asked for closer zooms (2026-11-23): train shots at distance 1.5-2.0 with a beat every 35-50 frames aimed at the
  train (it stays centred); fast-named cities stay wider. Distances here: visible width = 0.191 x distance (map 1.333 wide).

History and other approaches (measurements behind sections 1-6): camera-moves.md (now further down in this file).

**Sharpness limit:** keep the map enlarged 2.5x or less; closer shots need a close-up plate. Check with the video-export skill (`scripts/map_enlargement.py`) while designing the camera.

## 10. One-country section (china sv usa Money S1, 2026-11-26)

- Camera stays above the country the section is about; open on the **whole** country (USA incl. Alaska needs ~150
  deg of longitude in Mercator because Alaska is tall). Beats: wide country -> mainland on the country's name ->
  closer on the key graphic -> out on "a whole network" -> lean toward each icon as it appears -> out at the end.
  Catmull-Rom (flow-through) keys, roll drift within about +-12 deg (one overlay plane holds text, so keep it small).
- **App 3D comps (AoV 24, aperture 0.8315x0.4677): visible width = 0.595 x distance**, not 2*tan(12)*16/9 = 0.756
  (measured: frame 0 showed 275 of 360 deg). Use the measured value when framing.
- A wide view past 180 deg longitude shows black: add a copy of the world plate shifted by its own width
  (`Map_3D_World_BG_Wrap`).
- Dark strip at the top of a wide opening = the camera sees past the plate top: lower the target latitude a few
  degrees (Money S1: geo(-117,54) -> 51) and re-key only the camera.


---

# camera-moves.md (folded in here on 2026-11-28, when the skill was reworked)

The measurements and stories below were a reference file; the rules taken from them now live in
[style.md](style.md), [rig.md](rig.md) and [keying.md](keying.md).


Read from the user's own Resolve projects `pakistan` and `الكويت` (2026-10-25), out of
copies of their `Project.db` (comp blob in `Sm2TiCompositionTable.CompositionBA`: 4-byte
size + zlib → a Qt map; its `0_data` holds a second zlib stream = the .comp text).

## The user's style

- **Rig:** one `Camera3D` animated directly, **Use Target on**. Camera X/Y stays almost
  fixed above the map; framing comes from the **Target** (look-at point on the subject)
  and **Translate Z** (distance = zoom). AoV 19.26, aperture 0.263 × 0.468 (portrait).
- **Rhythm:** a key every ~30–110 frames (≈ one per sentence/subject), with deliberate
  **holds** of 25–100 frames (two equal keys) on the frames that matter.
- **Zoom:** wide range, close Z 0.5–1.1, wide 3.5–5.3, alternating in and out. Kuwait
  opens with a fast push 2.3 → 0.66 in 37 frames, then pulls out to 4.9 by frame 350.
- **Roll (Rotate Z):** the signature move, the map turns **±15–40°** between beats
  (Pakistan -39°, Kuwait -31°): keeps it alive and lines the subject up with the tall frame.
- **Tilt (Rotate X/Y):** mostly 0–5°, a few dramatic beats at 16–25°.
- **Easing:** smooth Bezier keys that keep moving through each key (sloped handles);
  flat handles only on holds. The camera rarely stops dead.

## Another approach (YouTube, "Master 3D Camera Movement in DaVinci Resolve (in 5 Minutes)")

Don't animate the camera itself: chain Transform3Ds after a still Camera3D, one per
movement (push-in Z, then pan/rotate), each new one inserted between the camera and the
previous transform; **overlap** the moves (the next starts while the last runs); smooth
keys (S) and shape the handles; a very light Perturb shake on Z rotation.

## Another approach (YouTube, koalanof, "Animate maps like Vox in Davinci Resolve", shared by the user)

- The line writes on (polyline Length 0 → 1); the camera gets a key each time the line's
  head reaches a city, with that point centred; keys far apart (~60 frames).
- Tilt the camera 20–30° (Rotate Y/X) so the map lies back in perspective.
- Never end still: a slow push-in after the journey, then pull back to reveal the route.
- Smooth keys one by one in the Spline editor; too many keys make it jiggle.
- Depth of field: Renderer3D OpenGL + Accumulation Effects (blur ~0.02, quality 4),
  camera focal plane keyed every second to keep the subject sharp. Motion blur optional
  (very heavy).

## Combined plan proposed for gulf_trains (2026-10-25, not yet approved)

The user's rig (Use Target, roll, holds, big zoom range) plus the Vox ideas: tilt 15–25°
on follow shots, the target follows the line's growing end during the write-on and the
train during the ride (keys at stations only), a reveal pull-back after an arrival.

## Built for gulf_trains 0-785 (2026-10-25)

`resolve-bridge/generators/stroke_tracks/mkcamera.py` (beats: frame, target, distance, tilt,
roll) → `camera.lua_table` → `build_camera.lua` keys `Camera3D1` (Use Target on, Rotate X/Y 0,
keys on Translate X/Y/Z, Target X/Y, Rotate Z; Catmull-Rom handles, flat on holds and ends).
Checked on stills:
- Use Target puts the target exactly mid-frame; tilt = camera south of the target
  (P = T + d·(0, -sin θ, cos θ)); **Rotate Z still works with Use Target** and a roll equal
  to a line's heading (degrees CCW from north) makes it run straight up the frame.
- Roll over a line's direction measured across ±0.1 world units; shorter spans swing it.
- From 785 the camera holds the user's framing (measured: target = the map point at the
  frame centre, from the station-dot homography on a frame without trains).
- **Labels upright while rolling:** each label plane's Rotate Z = the camera roll, and its
  Translate = station + its offset turned by the roll (cos/sin expressions), pivot 0
  (`upright_labels.lua`). A Transform3D pivot does not work for this: Fusion scales
  around the pivot too, so a non-zero pivot moves the plane even at roll 0.

## Continuity: what made it feel like cuts (user feedback, 2026-10-25)

Measured against the user's own cameras (screen motion per frame at 2160 wide):

| | speed median | roll °/frame | pan turns > 10°/frame |
| --- | --- | --- | --- |
| user Kuwait | 17 px | 0.12 | 13 frames |
| user Pakistan | 2.9 px | 0.15 | 0 |
| first build | 21 px | 0.29 | 20 (at every section change) |
| after fixes | 17 px | 0.09 | 1 |

Rules that fixed it:
- No holds and no flat handles mid-sequence (the camera parked); ~40–60 frames for big changes.
- **No fast U-turns:** a plain cubic spline through the keys rounds a direction reversal
  into a whip at section changes. Use monotone cubic slopes per value (PCHIP, no
  overshoot): a value then only stops where it turns back, and that key must have zoom or
  roll still moving, so the camera is never still and never whips.
- Roll as one slow drift, not following every line heading (that zig-zagged).
- Check before showing: compute speed, roll speed and sharp pan turns per frame from the keys.

**Pitfall (cost a round of "jumping between the points", 2026-10-25):** `spline:SetKeyFrames()`
from a script takes `LH`/`RH` **relative to their key** (`{ -frames, -value }`, `{ +frames,
+value }`), while a .comp/.setting file stores them **absolute**. Absolute handles passed to
`SetKeyFrames` made every segment bulge and snap onto the next key. After keying, read the
input back every frame (`GetInput(id, f)`) and check the largest one-frame step.

## Big moves and smooth-through keys (user feedback, 2026-10-26)

"The fast movement is big, not just like what we have" / "apply smoothness on all camera frames,
check my version keyframes". Measured:

- **Keys flow through, like Fusion's Smooth (S):** Kuwait distance keys 26 flow-through, 7 holds,
  1 flat at a turn; roll 24/8/0. So the slope at a key = next minus previous (Catmull-Rom), flat only
  on true holds and at the ends. The PCHIP version (flat at every turning point) made moves feel small
  and careful. (`kit/templates/mkcamera.py` and `generators/stroke_tracks/mkcamera.py` `handles()`.)
- **Zoom range:** the user's cameras go from ~0.5-0.66 (city close-up) to ~3.7-5.3 (region); use the
  same: close on subjects, wide on reveals, framing changes completely every 2-4 s.
- **Optical-flow motion of the user's own video** (`shorts/pakistan/videos/
  full-video.mp4`, 2160x3840 @24): median 4.9 px/frame, 90% 24, max 113; still only 1% of frames,
  medium (10-40 px) 28%, fast (>40) 5%. The reference it learned from (videoplayback.mp4): still 21%,
  fast 2%. So: always moving, with real bursts. (Measure with OpenCV Farneback on 270x480 gray frames.)
- Check close shots for labels at the frame edge (Ras Al-Khair needed the target moved toward its label).


---

# The old job file jobs/key-camera.md (folded into SKILL.md "Keying a camera" on 2026-11-28)


1. **Word frames:** list the section's story moments with frames (voice_timing.py or the user).
2. **Read the live camera** first (its current keys and which camera the renderer uses); never overwrite user keys blind.
3. **One shot per moment** from the shot table in SKILL.md, arriving 5-15 frames before the word.
   One-country sections stay above that country.
4. **Frame with numbers:** visible width = 0.595 x distance (app 3D comps). Every subject that must be in frame
   (icons, labels) should fit inside that width at its frame, with margin.
5. **Check offline:** `kit/camera_check.py` (spacing, motion, roll speed, reversals, still frames).
6. **Key it** in one `SetKeyFrames(..., true)` per input with relative handles; then read the curve back at a few frames.
7. **One still per beat at most** (Edit page first, export twice), only for beats where framing is tight.
8. **Hand over:** the user judges by playback; journal it (done / open / unverified).
