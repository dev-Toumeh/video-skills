# Keyframes from a script

Part of the [bridge skill](../SKILL.md). Keys can be set with the `set_keys` function (one input, all its keys, then a
jump check) or inside `fusion_run`.

- `spline:SetKeyFrames({[f] = {v, LH = {...}, RH = {...}}}, true)`: handles are **relative** to the key.
  `GetKeyFrames()` (Studio) also returns relative handles, but one can come back scaled (×~95 seen live): never
  round-trip handles you didn't write; compute them from a `fusion_export` instead.
- **In `fusion_run`, set keys with `ctx.set_keys(spline, keys)`**, not `spline:SetKeyFrames(keys, true)` directly:
  Resolve 21.2 can keep an old key next to the new ones, and deleting that stray rewrites its neighbours' handles to
  nonsense. `ctx.set_keys` (and the `set_keys` function) delete strays, set the keys again and check the count.
  Write all keys of a spline in one call.
- **Adding keys to a long curve:** `spline:SetKeyFrames(keys, false)` merges (same-frame keys are overwritten); `true` deletes every other key (wiped a 34-key camera, 2026-12-19).
- Moving keys by `d` frames: write fresh relative handles; don't add `d` to them.
- `tool:AddModifier(id, "BezierSpline")` adds a key at the playhead with the old value: delete every key you didn't set.
- `DeleteKeyFrames(lo, hi)` keeps the key at `lo`; one key: `(f - 0.5, f + 0.5)`. `(-1e6, 1e6)` deletes nothing.
- **Time-warping a baked camera (a key on every frame):** resample to whole frames from the old values; warping each key
  moves glitches hidden between frames onto real frames.
- After keying, check the `fusion_export` with a parser that reads both handles (the `set_keys` read-back can be stale);
  sample the curve at a few frames.
- Read a value you just set in a **new** `fusion_run`: reading it in the same run can return the old value.
