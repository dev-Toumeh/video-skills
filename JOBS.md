# Jobs: start here

Start here for map videos and Resolve workflows. Find the job and
follow its numbered steps. Each step names the one rule file it needs, so read that file and not the whole skill.

## Before you start

1. For live Resolve work, run `bridge_status` → `info` → `clips` ([resolve-bridge](resolve-bridge/SKILL.md), "How to use it").
2. If the workspace uses the journal, read its recent entries with `journal_get(project=...)` ([journal](journal/SKILL.md)).
3. Pick the job in [Jobs](#Jobs) and follow its steps.

## Jobs

| Job | Steps |
|---|---|
| Start a new map video or a new section | [new-project](new-project/SKILL.md) skill |
| Add something on the map (icon, label, flag, outline, line, arrow, counter) | [map-elements](map-elements/SKILL.md) skill |
| Key or fix the camera for a section | [3d-camera-movement](3d-camera-movement/SKILL.md) skill |
| Edit a live comp, check it, or fix "something is missing" | [resolve-bridge](resolve-bridge/SKILL.md) skill |
| Diagram, chart, graphic beat (badge, arrow, red X) | [diagrams](diagrams/SKILL.md) skill |
| Text roll, icon pop-in, GIF loop, arrow reveal, carousel | [motion-templates](motion-templates/SKILL.md) skill |
| Code animation as a clip (Remotion: tickers, data boards, scales) | [remotion-clip](motion-templates/references/remotion-clip.md) in motion-templates |
| Subtitles | [subtitles](subtitles/SKILL.md) skill |
| Sound effects | [video-sound](video-sound/SKILL.md) skill |
| Test a built section against its brief | [test-section](element-builder/references/test-section/TEST-SECTION.md) in element-builder |
| Export or render | [video-export](video-export/SKILL.md) skill |
| Thumbnail or cover | [thumbnails](thumbnails/SKILL.md) skill |
| Build or rebuild an element: make an approved design reusable, then test it in a dedicated Resolve project | [element-builder](element-builder/SKILL.md) skill |

## Rules

### General (every job)

- **House rules:** if the workspace's `AGENTS.md` says `House rules: on`, read and follow the [owner's rules](rules/house-rules.md) in every job. If not, skip them: use the user's own style.
- **Read light.** JOBS.md, then the job file, then only the rule files its steps link to. History files
   (`references/history.md`) hold the stories behind the rules; open them only when a rule is unclear.
   A page over ~6 KB: list its headings, then read one section:
   `python3 skills/scripts/section.py resolve-bridge/references/functions.md ["Snapshots"]`.
- **Check with numbers before images.** Run `resolve-bridge/assets/check_comp.lua` (wiring, show/hide frames; 3D map
   comps only: on a 2D comp its empty answer means nothing, read the values with `fusion_run`)
   first. Take a still only to confirm a framing, when the user asks, or as the last check. Each still costs a lot.
- **Anti-bloat.** A new lesson goes into the existing rule it belongs to, as one short line. Create a new
   rule only when no rule fits, and a new file only when no file fits. Never append a dated story to a rules file:
   put the story in that skill's `history.md` if it is worth keeping.
- **Handoffs and journal:** keep them in the project's own ignored folder and the [journal](journal/SKILL.md), if the workspace uses them.
- Render only with the user's OK.

### Edit page

Before touching the timeline: [edit-page.md](rules/edit-page.md) (focus the timeline, one section = one compound clip, handles).

### Remotion

Before a code-animation clip: [remotion.md](rules/remotion.md) (handles, project style, voice timing).

### Fusion

Before touching a comp: [fusion.md](rules/fusion.md) (focus nodes, comp stays organized, live comp is the truth, images inside a comp).

## More

- What each piece is, which skill owns a topic, where the setup lives: [setup.md](rules/setup.md).
- Ideas not yet placed as rules: [TODO.md](TODO.md).
- After changing a skill: `python3 skills/scripts/check_skills.py` (links, page sizes).
