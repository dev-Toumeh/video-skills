# Screenshots: rules

Part of the [bridge skill](../SKILL.md). The functions themselves (`still`, `stills`, `snap`): [functions.md](functions.md).

- **Numbers first.** Every picture costs a lot for Claude to read. Check with `check_comp.lua` / `check_layout.py`;
  take a picture only to judge a framing, when the user asks, or as the last check.
- **Make it cheap.** `still` gives a full-size file and a small preview: read the preview. For a quick look ask for a small
  picture (`max_dimension`), and to look at one area (a label, a marker) crop to it (`roi` = x, y, width, height as
  fractions of the frame):
  ```
  still(item="Military_map.png", frame=120, max_dimension=800)
  still(item="Military_map.png", frame=120, roi=[0.55, 0.30, 0.20, 0.20], max_dimension=600)
  ```
- **Nothing moves.** Since Resolve 21.2 `still` exports the frame directly: the user's playhead and page stay where they
  are, and one export is enough.
- **Which frame:** with `item`, `frame` is a frame of that clip's comp; without `item`, it counts from the start of the
  timeline (timeline frame − start frame, e.g. − 86400), not the absolute record frame.
- **The node layout** is judged with `snap(page="fusion")` (a screenshot of the Resolve window), not with `still`.
- A white frame usually means a render problem, not the comp: note the timecode and say so.
- Never call `Save` on a Fusion image object (it crashes Resolve); Savers don't render from scripts.
