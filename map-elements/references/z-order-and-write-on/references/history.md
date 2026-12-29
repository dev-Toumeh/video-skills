# z-order-and-write-on: history

Dated stories behind the rules of [z-order-and-write-on](../Z-ORDER-AND-WRITE-ON.md). Read only when a rule needs its background.

## From z-order-and-write-on.md (2026-11-27 cleanup)

Historical snapshot; commands, paths and advice below may be retired or superseded by the current rule pages.

City labels, plane order, plane fades and write-on keys

- **City labels are cut in half:** a 2D node inside the label (`_Pop`, `_Text`, `_Box_Shape`) was
  moved past the edge of the label's fixed canvas (`_Box` 1000×600; e.g. `_Pop` Center y 1.295).
  Keep `_Pop` Center at 0.5, 0.5, `_Box` at 1000×600, text Size 0.11 and plane Scale 0.1647 for
  every city (a bigger canvas makes the label bigger and pop from elsewhere).
- **Placing labels: ask on the frames page, then rebuild (2026-10-27).** Read the live labels
  (`generators/stroke_tracks/read_city_labels.lua` via fusion_run, args `groups`, `frame`; save the
  result), post `frames/labels.py ask --data <read.json>`, and the user drags each box and sets
  appear / fade / leader on http://127.0.0.1:1745. Then `frames/labels.py get <id> > answer.json` and
  `generators/stroke_tracks/rebuild_labels.py answer.json`: it rebuilds each label with
  `kit/city_label.py` `build_city_label()` (the one label builder) and swaps it into the same merge
  input. A rebuilt label is clean: hand nudges inside the old one are not kept.
- **Label beside its dot: give a side, never a raw offset.** Each city's config `placement` is
  `{"side": "n|s|e|w|ne|nw|se|sw", "gap": 8}`; `kit/uae_native.py` `label_offset` puts the box edge
  (diagonal: its corner) `gap` px outside the dot ring (radius 26 px on the 1000 px label canvas),
  from the box's real size. For labels already in the comp, run
  `generators/stroke_tracks/place_city_labels.lua` (fusion_run, args `labels = {{group, side, gap}}`):
  it reads the live box size, rewrites the `_Plane` Translate expressions
  (`station + rot(camera roll) · offset`) and the `_Pop` Pivot, and resets a moved `_Pop` Center,
  `_Box_Shape` Translate or `_Text` CharacterOffset (it reports each reset). Why (2026-10-27): the
  old configs had `offset: [±180, ±180]` box centres whatever the box size, so short names floated
  a label-height away and long ones covered the dot; hand-moved 2D nodes (Al-Ghuwaifat `_Pop`
  Center, Dubai box + text) moved them further. To move a label, change its side, not the nodes.
- **A plane missing in a Merge3D view but visible through the camera** (or flickering): it sits at the
  same Z as another plane (z-fighting). Lift overlays above what's under them. gulf_trains layers:
  country plane 0, `<CC>_Tracks_Plane` Translate Z **0.002** (user fix for UAE_Tracks_Plane,
  2026-10-26), city dot 0.00207, label 0.01. Every new country's tracks plane gets Z 0.002.
- **Fade a 3D plane by its image's alpha, never by `MtlStdInputs.Diffuse.Opacity`** (2026-10-27):
  a plane at opacity 0 still blocks what's behind it, punching holes that show the raw satellite
  through the country flag. Put a Merge (transparent Background, the image as Foreground, Blend
  animated) between the image and the plane, as the app does for close-ups.
- **Labels float above their dots: close, tilted cameras show parallax** (2026-10-27, Bahrain):
  - labels at Z 0.01 over dots at 0.00207 shifted ~150 px at camera distance 0.19 with a 39° tilt,
    so the leaders missed the dots, although the map positions were exact;
  - labels that follow the camera (`follow_camera` in `kit/city_label.py`) come down to
    0.00207 + 0.00793·factor²;
  - check close shots on a still, not with the numbers alone.
- **Write-on keys: two keys, not one per frame.** A track's reveal is the `Write Length` of
  `<CC>_<Line>_Rail_Edge_<i>`; key it 0 → 1 with flat handles at 1/3 of the span (same as
  smoothstep). The user deleted per-frame keys by hand (2026-10-26); generators now write two keys
  (branches: keys where their own length leaves 0 and reaches 1).
  To move a write-on (2026-10-29, North 200→177): read where each rail leaves 0 / reaches 1, stretch
  those frames to the new range, `SetKeyFrames({[a]={0,RH={d,0}},[b]={1,LH={-d,0}}},true)` with
  **relative** handles d=(b-a)/3 (absolute ones gave 0.01 at mid). Old keys can survive the replace:
  remove them with `DeleteKeyFrames(f-1,f+1)` (a range; `(f,f)` deletes nothing), then check 2 keys
  and ~0.5 at mid.


## Circle under a moving group (from graphics, 2026-12-01 cleanup)

- User liked it, 2026-11-28 (china sv usa, Military): copy `S2F_CircleO` + `S2F_Render` from `Military_map.png`;
  `S2_fleet_circle_blue.png` (US blue, 30% fill, solid ring). The original faded the plane's `Diffuse.Opacity`
  from the group's fade curve; the rule now is a Merge Blend (plane opacity punches holes).
