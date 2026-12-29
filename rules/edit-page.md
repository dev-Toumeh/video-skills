# Edit page rules (the timeline)

Part of [JOBS.md](../JOBS.md).

- **Focus the timeline.** Working on one section: `timeline_focus([section])`; before the user plays the whole video or
   exports: `timeline_unfocus()`. More: [functions.md](../resolve-bridge/references/functions.md) → Timeline.
- **One section = one compound clip.** Like a function in code: each section's video goes in one component, so the
   main timeline is a short row of sections, never layers thrown on top of each other. Audio (voice, music, effects)
   stays on the main timeline.  By function: `pack_section` (also builds the handles; name the timeline). Confirm which timeline the edit targets.
   **Exception:** a section that is a single Fusion clip with nothing above it stays a plain
   Fusion clip, not a compound (compounds hide their comps from the API). Its handles are spare frames in its own comp.
   Existing compounds stay as they are.
- **Handles on every component and every rendered clip** (Remotion: [rules](../JOBS.md#Remotion), renders: [rule](../motion-templates/SKILL.md#Rules)). Each keeps ~0.8 s of spare frames (20 frames at 24 fps, 48 at 60 fps)
   before its first visible frame and after its last, so a transition on the main timeline has material to use.
   Take them from unused footage in the source if it has enough; if not, hold a still of the first (or last) frame
   for that length. The handles sit outside the visible range: trim the component on the main timeline back to the
   original start and end, so timing and content don't move.
