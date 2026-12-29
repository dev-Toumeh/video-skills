What it's for: write a branch to disk for export or caching.
Purposes: Media in and out · Speed and performance

## Saver (video 003, 3:30)

From the video:
- Connect Saver to the branch you want to write, including an intermediate result. It is
  independent of MediaOut and does not choose what appears on the Edit page.
- **Render All Savers** in the Fusion menu renders all Saver nodes together.
- Fusion works in 32-bit float; Saver's format settings choose the saved depth, compression
  and channels. The demo saves OpenEXR.
- Demo trick: save an expensive branch, then read it with Loader. Playback is faster because
  the upstream work no longer needs to be recalculated.

For our comps:
- Untested: cache a finished, expensive map branch to disk for reuse. Keep the editable source
  group so later track, label or counter changes can be rendered again.

### Map-comp lookup note (ideas untested unless marked)

- **Saver → Loader cache** (see Cache to Disk in the workflow performance notes, which is simpler): write a finished, heavy branch to disk and read it back with a
  Loader so playback stops recalculating it. Keep the source group for later changes. Fusion ▸
  Render All Savers renders every Saver.
