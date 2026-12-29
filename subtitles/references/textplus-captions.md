# Separate editable Text+ captions (gulf_trains, Studio 21.1.2, 2026-10-30)

Use only when Text+ is asked for; native subtitles are the default.

## Outcome and current project state

The successful result is **separate Text+ title clips on V2**, named `Arabic Text+ captions`.
Click a clip in Edit → Inspector → Title → Text to edit its wording normally.
Each title's Fusion comp contains `Template` (TextPlus) and `MediaOut1`.
`Template.StyledText` is a **static string**, with no expression driving its wording.

The first successful placement created 68 titles. The user then corrected and split many
sentences manually. Later targeted repairs and manual edits brought the live count to **99**
when the outline was applied. This is a historical count, not an invariant: always inspect live.

An earlier native track named `Arabic subtitles` is empty. An earlier expression overlay
inside the V1 video comp remains but is disabled with `Arabic_Captions_Merge.Blend=0`.
Do not enable it alongside the separate titles, or captions will be duplicated.

## Style: tested font, size, placement and outline

| Setting | Verified value |
|---|---|
| Font | `Damascus` |
| Style | `Bold` |
| Text size used initially | `0.065` |
| Some longer phrases during repair | `0.055` for more than 27 characters |
| Center | X `0.5`, Y `0.1` (lower part of portrait frame) |
| Fill | Preserve the user's current Element 1 color |
| Outline | Element 2, black, fully opaque |
| Final outline thickness requested | **`0.05`** |

The size values are this project's tested starting values, not a reason to overwrite a
user-edited title. Prefer 2–3 words instead of shrinking a long sentence to fit.

Text+ Element 2 script inputs, confirmed from its actual input attributes:

```python
outline = {
    'Enabled2': 1,
    'ElementShape2': 1,   # 0 Text Fill, 1 Text Outline, 2 Border Fill, 3 Border Outline
    'Red2': 0, 'Green2': 0, 'Blue2': 0,
    'Alpha2': 1, 'Opacity2': 1,
    'Thickness2': 0.05,
}
```

`SelectElement=1` selects Element 2 (zero based) and exposes its controls in `GetInputList()`.
Preserve the previous selected element after inspection. Element 2 defaulted to outline
appearance but red color: explicitly set appearance and RGB, don't assume black.

The manual method supplied by the user was tested successfully: Inspector → Shading →
Element 2 → Enabled → Text Outline → black → Thickness. Started at `.02`, then user asked
for `.03`, then `.05`. Native exported frame confirmed white Arabic fill with black outlines.
All 99 current captions' outline values were read back and the project saved; text, timing
and Element 1 fill were unchanged.

**Python Point marshaling:** use numeric keys, `{'1':...}` is not the tested shape:

```python
text.SetInput('Center', {1: 0.5, 2: 0.1})
```

A Python list and `{'X':0.5,'Y':0.1}` did not set this input correctly; they left/reset the
center at `.5,.5`. Lua `{0.5,0.1}` works. Check actual readback.

## Working separate-title placement: insert, trim, move

Use the existing Studio bridge connection; do not launch Resolve or use computer control.
Check expected project/timeline and inspect destination track before a mutation. Save and
back up current project state. Times below are frame numbers, with ends exclusive.
The tested timeline is 24 fps, starts at 86400 (`01:00:00:00`), V1 ends at 89879.
Query these for a new project instead of hardcoding them.

For each planned caption, insert at an **empty staging position past the timeline end** so
insertion cannot overwrite the existing V1 map clip. Trim and move it to the caption track:

```python
# resolve comes from claude_bridge_client.studio().GetResolve()
pm = resolve.GetProjectManager()
project = pm.GetCurrentProject()
tl = project.GetCurrentTimeline()

# Ensure the desired video track exists, then stage beyond current end.
# format_timecode converts an absolute frame at the actual timeline frame rate.
tl.SetCurrentTimecode(format_timecode(tl.GetEndFrame() + 48))
item = tl.InsertFusionTitleIntoTimeline('Text+')
assert item

# This build's default Text+ duration was 120 frames, right offset 0.
# All tested requested caption durations were <=112 frames.
assert item.SetRightOffset(item.GetDuration() - desired_duration)
assert item.GetDuration() == desired_duration
assert item.SetPosition({'trackIndex': 2, 'startFrame': absolute_start})
assert item.GetStart() == absolute_start
assert item.GetEnd() == absolute_start + desired_duration
assert item.GetTrackTypeAndIndex() == ['video', 2]

comp = item.GetFusionCompByIndex(1)
text = comp.FindTool('Template')
assert text
comp.StartUndo('Editable Arabic caption')
comp.Lock()
try:
    text.SetInput('StyledText', caption_text)  # static: editable in Edit Inspector
    text.SetInput('Font', 'Damascus')
    text.SetInput('Style', 'Bold')
    text.SetInput('Size', 0.065)
    text.SetInput('Center', {1: 0.5, 2: 0.1})
    for key, value in outline.items():
        text.SetInput(key, value)
finally:
    comp.Unlock()
    comp.EndUndo(True)
assert str(text.GetInput('StyledText')) == caption_text
assert pm.SaveProject()   # SaveProject belongs to ProjectManager, not Project
```

Do not assume negative trim offsets work for durations longer than the default: this was
not needed or verified. Inspect a changed build before applying untested duration behavior.
Restore the user's playhead after placement. Save periodically for a batch (every 10 used
here), then verify all title count/start/end/static text and save at completion.

Read and edit **current live clips** for later changes. `SetPosition`/trim are synchronous
in this tested workflow; read back each result before continuing. Avoid moving a title into
an occupied range until you have planned how to preserve those existing clips.

## Targeted corrections after the user edits

The user manually fixed everything before frame **1841** and explicitly prohibited edits
there. Replaced only titles starting at/after that boundary with 36 meaningful phrases.
Verified earlier IDs/text/start/end unchanged. Original word `كم` at frame1841 already belonged
to the user's corrected `900 كم` title; skipped it when starting the subsequent phrase.
The next spoken phrase started at 1862; do not duplicate `كم` just to fill a boundary.

Later the user identified a missing section at **2616–2740**. Their original narration supplied:
`نحو 111 كيلومترًا، ليربط مدينة الكويت بالحدود السعودية`.
The current preceding clip ended2616 and Qatar started2741. Added only:

| Frames | Text |
|---|---|
| 2616–2663 | نحو 111 كيلومترًا |
| 2663–2705 | ليربط مدينة الكويت |
| 2705–2740 | بالحدود السعودية |

Copied adjacent user-edited styling. These internal boundaries were allocated within the
user's specified range, **not audio word-aligned**. Preserved other clips and saved. SRT was
not rewritten because it would not contain the user's newer manual changes.

## Failures and how to avoid repeating them

### Wrong representation and premature success claims

One Text+ node with a time expression inside V1 is not the requested collection of editable
captions. It made each caption awkward to edit in the Inspector. Do not call it equivalent
to separate Text+ clips. The successful final representation is one static title per caption.

Initially reported success based only on text input readback. Native still then showed tiny
square glyphs at the top: Open Sans did not render Arabic correctly and Y=.9 was the top.
Damascus Bold and Y=.1 fixed it. Check a representative rendered frame as well as API values;
never claim a visual check when only a property was inspected.

The composition attrs reported `Composition2` while Resolve's name list showed `Composition 1`.
Use `GetFusionCompNameList()` for the user-visible name; don't send the user to an internal name.
