# Frozen or broken render (syria-railway, 2026-11-24; worked)

- **Symptom:** percent and file size stop, one core at 100%; `sample <pid>` shows `ImageCacheManager::FreeSpace2` (Fusion cache). Stop does not let go; force quit. Trigger not proven; a fresh Resolve rendered past the same frame.
- **Before a long render:** restart Resolve. Watch file growth, not the percent/ETA.
- **Don't discard the partial MP4.** No `moov`, but `mdat` holds whole H.264 frames. `python3 skills/video-export/scripts/recover_mp4_example.py PARTIAL.mp4 REF.mp4 OUT.h264 --offset OFFSET` pulls them out using the SPS/PPS of a good render with the same settings (find the media payload offset in the partial MP4). Decode it all, cut at an IDR frame, render only the rest.
- **Join:** concat annex-B streams; ffmpeg's `dts2pts` mishandled the negative POCs, so take display order from ffprobe frame positions (`scripts/mux_by_display_order_example.py`, PyAV). Check frame count, even timestamps, full decode, pictures around the join.
- **Sound:** one full render with `LoadRenderPreset('Audio Only')` (WAV, 6 s). An audio-only MP4 job did not start.
- **Old render used as a tail clip on the timeline** goes stale after comp changes: compare the last frames before exporting.
- Custom API render settings: format mp4/H264, VideoQuality 90000 (kbps), ExportSubtitle + SubtitleFormat BurnIn gave 89 Mbps at 60 fps.
