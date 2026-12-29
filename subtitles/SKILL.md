---
name: subtitles
description: Subtitles in DaVinci Resolve - native subtitle clips from the script and word timings, caption splitting rules, reading a project's subtitle style, and separate editable Text+ captions. Use when adding, timing, splitting, styling or fixing subtitles.
---

# Subtitles

Journal tag: **subtitle**; read it before building.

## Native subtitles: working method (syria-railway, Studio 21.1.2, 2026-11-24) - use this first

An earlier try failed (Codex, gulf_trains: ImportMedia returned []; why is not known); `project_db.write_captions` also refused tracks without captions.
1. Write the SRT from the **script text**, never from the transcript's spelling. Word times: Whisper per clip (`voice_timing.py`),
   aligned 1:1 with the script words (here 215 of 215). Same caption rules as below (2-4 words, names kept whole).
   Generate the SRT from the approved script and word timings. Use the timeline's own start time when converting frames.
2. Save and export the project (.drp) first. `MediaPool.ImportMedia([srt])` -> one clip of Type Subtitle.
3. `tl.AddTrack('subtitle')`, then `MediaPool.AppendToTimeline([{'mediaPoolItem': it, 'trackIndex': 1, 'recordFrame': start}])`.
   Every caption becomes its own native clip, but **recordFrame is ignored**: they land at the timeline end plus the SRT's timecode.
4. Move each one back by the same offset with `item.SetPosition({'trackIndex': 1, 'startFrame': n})`.
5. Check: count, every start/end and `GetName()` (the caption text) against the SRT, and video/audio tracks unchanged; save.
Style (font, size, position) is per track in the Inspector; no API for it was found.
Reading a style from a saved project (read-only copy of Project.db): `Sm2TiTrack` Type 2, `FieldsBlob`, zstd part, protobuf; numbers are
stored doubled (zigzag: 92 = 46, 30 = 15), missing = default. Block 136 = Character (18 font, 19 size), block 56 = Stroke (23 colour, 24 size).
Decoded against the Inspector: syria-railway = Open Sans Semibold 46, stroke black size 1, Outside Only. Pakistan = Open Sans **Bold**,
default size, stroke black size **15**, whether Outside Only is on there is not confirmed. The user set the style by hand.


- Don't use `CreateSubtitlesFromAudio` as a probe, and never delete a timeline while analysis may run: see [the crash](references/transcription-and-crash.md).
- Ask before any computer/UI control; use the running bridge.

## User's caption rules

- **Think about the complete phrase before choosing a split.** Read the sentence,
  identify names and connected words, then choose natural spoken boundaries.
- Aim for **2–3 words in each caption section**, with **4 words maximum in the
  worst case** when needed to keep the phrase meaningful. Do not fill captions
  with whole long sentences or split mechanically every two or three words.
- **Keep a complete name in one caption.** For example, `United Arab Emirates`
  and `الإمارات العربية المتحدة` are each one name: never put `United Arab` /
  `Emirates`, or `الإمارات العربية` / `المتحدة`, in separate caption sections.
  Move surrounding words to the preceding or following caption instead.
- Split at natural boundaries in the spoken language, not a fixed character limit. If an indivisible
  name itself exceeds four words, flag that conflict rather than silently breaking
  the name or claiming to satisfy the word limit.
- Keep names and tightly connected phrases together: `الإمارات العربية المتحدة`,
  `تم إنجاز`, `شبكة قطارات الاتحاد`, `سلطنة عمان`, `جسر الملك حمد الجديد`.
- Never leave `المتحدة` detached from its country name or `تم` detached from `إنجاز`.
- A relative clause such as `التي تمتد…` can begin a new caption.
- Preserve the user's manually corrected text, timing, font, position and clip structure.
  If the user gives a frame range, only edit that range. Snapshot IDs/text/start/end outside
  it and compare afterward. Do not regenerate the entire track from an older SRT.
- Use the user's original narration to resolve missing words. A saved AI transcript is not
  a complete or authoritative account of the audio. Do not add original-script passages
  merely because they exist on paper if the final voice-over omits them.

## More

- [Separate Text+ captions](references/textplus-captions.md): insert, trim, move; Damascus font, outline values.
- [Word timings, SRT tools, the crash](references/transcription-and-crash.md).
