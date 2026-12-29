---
name: journal
description: The project journal - the record of finished jobs per project with what is still open and unverified; the to-do list between sessions. Use at the start of a job (journal_get) and after finishing one (journal_add), when the workspace has enabled the journal.
---

# The journal

Part of [JOBS.md](../JOBS.md).

## What it is

One shared record of finished jobs across all video projects, written by contributors and agents. Each entry says what was
done, and what is still **open** or **unverified**, so a new session knows where things stand without a handoff.
It is served by the bridge's small web server (the [bridge](../resolve-bridge/SKILL.md) skill), but it is not a Resolve
tool: it works even when Resolve is closed.

- File: choose a local path with the frames server's `--journal` option or `FRAMES_JOURNAL` environment variable
- Web page: http://127.0.0.1:1745/journal (search, filter by tag, add an entry by hand)

## How to use it

1. **At the start of a job:** `journal_get(project="example-video")`: the 8 newest entries only (~4 k characters). The
   **open** and **unverified** lines are what's left to do. Older entries only when the job needs them: `q=<word>`
   searches the whole history, `limit=0` returns everything (~30-70 k characters: avoid). Always pass `project`.
2. **After each finished job:** `journal_add(who, project, task, link, section, done, open, unverified, tags)`.

## Fields

| Field | What goes in | Limit |
|---|---|---|
| `who` | Author | The bridge currently accepts `claude`, `codex` or `user` |
| `project` | Project slug | Nonempty, single-line text; no length cap |
| `section` | Part of the video, e.g. `Military S1` | ≤40 characters, single line |
| `task` | One line describing the work | ≤120 characters, nonempty |
| `link` | File or `resolve:<project>/<timeline>` | Nonempty, single-line text; no length cap |
| `done` / `open` / `unverified` | Result and remaining work | ≤400 characters each, single line |
| `more` | Optional legacy detail | ≤1000 characters |
| `tags` | Tags from the list below | At most 2 |
| `date` | Optional entry date | Valid `YYYY-MM-DD`; defaults to today |
| `id` | Optional entry identifier | Nonempty text; no length cap; generated when omitted |

**Tags:** fusion, camera, map-element, subtitle, sfx, export, app, bridge, skill, data, thumbnail.
Never the project name, never new tags (the server refuses them).

## Code

Server and tests: `resolve-bridge/frames/` (`frames_server.py`, `journal.py`, `journal.html`,
`migrate_journal.py`).
