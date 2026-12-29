# Word timings, SRT tools and the auto-caption crash

## Source transcription and SRT

`resolve-bridge/kit/captions.py` reads per-source `GetTranscription()` word timings,
accounts for edited A1 source ranges and produces caption times relative to timeline start.
The existing transcripts were already available; actual SRT generation did not need a new
AI job or external transcription API.

The original file is:
`shorts/gulf_trains_lines/captions/gulf_trains_ar.srt`.
It initially had 68 blocks, max 25 characters. **That character-count grouping was inadequate**
and is superseded by the semantic/word-count rules above. The live manually edited track
is now newer than this file. Do not resync it wholesale.

Spelling fixes used: `القويفات→الغويفات`, `ضن→ضمن`, `حفية→حفيت`,
`بالإحساء→بالأحساء`. These are not evidence of a full wording review.
The generated final tail exceeded the video by 12 frames; title placement clamped its end
so a subtitle would not extend onto black after the video.

New bridge tools implemented during the session:
- `subtitle_transcriptions`: read source words; optionally start one missing source.
- `subtitles_srt`: wait for each missing source, map words to timeline, generate SRT,
  spelling corrections, and backup before an explicitly requested overwrite.
- `subtitle_add_track`: add/save an empty native subtitle track. This does **not** import captions.
- `subtitle_textplus_apply` and `subtitles_textplus_from_srt`: the older **single expression
  overlay** approach. These do not create/update the separate title clips and should not be
  used to overwrite the successful editable track.

## Crash: asynchronous auto-caption job and premature timeline deletion

A temporary ~10-second timeline was sent to `CreateSubtitlesFromAudio`. It returned True,
then immediately `Inactive`. The agent treated that as finished, switched away and deleted
the temporary timeline while analysis was starting. Log recorded auto-caption start at
2026-10-30 15:13:01.242 and timeline switch at15:13:01.269; signal11 crash at15:13:07.
Premature cleanup is a strong hypothesis, **not a proven root cause from the stack**.

Do not repeat this probe. After accepting an async render/transcription/analysis operation,
wait for actual completion/failure before switching/deleting its timeline or associated
objects. An initial `Inactive` is not completion. Prefer source transcript readiness for
per-clip transcription. On timeout leave the job's timeline intact and report status.
`mcp/async_jobs.py` records the initial-Inactive lesson, with tests.

Actual report: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/crash_archive.txt`.
The matching `/Library/Logs/DiagnosticReports/Resolve_*.diag`
was a disk-write microstack report, not the crash report. Saved Project.db passed integrity
check and retained Timeline1. No app was reopened through tools after the crash.
