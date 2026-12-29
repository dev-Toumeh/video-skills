---
name: video-sound
description: Sound effects for map videos in DaVinci Resolve - search the local library or Epidemic Sound, align waves with camera zooms, set levels against the voice, place and relink clips. Use when sourcing, adding, timing, levelling or fixing sound effects.
---

# Video sound

- **Library:** search the configured project library with `FRAMES_SFX_LIB="/path/to/library" python3 resolve-bridge/kit/sfx_index.py find whoosh short`. Search before generating.
- **Epidemic Sound:** If the optional connector is configured, use the [Epidemic Sound MCP](https://developers.epidemicsound.com/docs/mcp/). Read `EPIDEMIC_SOUND_MCP_API_KEY` from the environment and use it only as a bearer token. For a cue the user cannot name, use the on-screen action at the given frame to search with `SearchSoundEffects` (`query.term`). When they provide an Epidemic effect as a reference, use `SearchSimilarToSoundEffect` with its catalog ID. Return up to three candidates for audition with their catalog or preview links and durations when available.
- **Movement sounds that work:** [movement-sounds.md](references/movement-sounds.md), the list to pick from.
- **Camera zooms:** [zoom-sound.md](references/zoom-sound.md).
- **Levels:** stereo momentary LUFS (K-weighted) after a 150 Hz high-pass (what a phone plays), never mono RMS; deep rumbles are refused ([zoom-sound.md](references/zoom-sound.md)). Slow moves stay below the voice, only fast ones rise above it.
- **Place:** import, `AppendToTimeline` with `mediaType=2`, then set volume on the clip with `SetProperty('AudioVolume', dB)`. A changed sound gets a new file name that says which sound it is: under the same name Resolve can keep playing cached audio, and the user cannot see the change. Use empty tracks; check them first.
- **Element sounds, from the user's finished videos** (read 2026-12-22): labels `Put Down`, line drawn `Reel Spin`, years `ES_Tick, Fast`, counters `Game Timer` very quiet, big beats `Hit`, text and cuts `Cutting`, `typing-1`. `build/sfx_elements.py` in the oil border short places them from the animation keys, on their own tracks, `Put Down` at -27.5 LUFS on a phone (the user's level in gulf_trains). Not yet judged there.
- **Before re-levelling** compare the live volume with the one last set: leave clips the user changed.
- Review playback when available. Report measured timing and levels if playback is unavailable.
