# Media Offline

Part of the [bridge skill](../SKILL.md).

**What it means:** Resolve shows a red "Media Offline" frame where a clip should be, because it can't find that clip's
file. Nothing is lost; the link from the project to the file is broken. The fix is to point it back at the file.

## Why it happens (check in this order)

| Cause | How you recognise it | Fix |
|---|---|---|
| **1. The file moved or was renamed** on disk | The clip shows offline in the media pool too | Same file name, new folder: **relink** the clip to the folder. New name: **replace** the clip with the new file, after checking both have the same length |
| **2. A Fusion comp uses a clip that was deleted from the media pool** | Every clip in the pool is online, yet the comp's picture is offline | Import the file again and point the comp's MediaIn node at the new clip |
| **3. Resolve hasn't caught up yet** | It appeared right after a relink or import | Wait a few seconds and check again |

Always check the comps' MediaIn nodes as well, not only the timeline: one broken MediaIn can make a whole nested
timeline show offline (seen on `china sv usa`, 2026-11-25).

## How (with the bridge)

All in `fusion_run`, where `ctx.project` is the open project:
- **Status of a pool clip:** `clip:GetClipProperty("Online Status")`.
- **Relink** (cause 1, same name): `ctx.project:GetMediaPool():RelinkClips({clip}, "/new/folder")`.
- **Replace** (cause 1, new name): `clip:ReplaceClip("/path/new_name.mov")`.
- **Which clip a MediaIn uses** (cause 2): its `MediaID` input; compare it with the pool clips' `GetMediaId()`.
- **Re-point a MediaIn** (cause 2): import the file (`ImportMedia({path})`), then set the MediaIn's `MediaID` to the new
  clip's id.
