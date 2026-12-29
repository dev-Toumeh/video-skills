# House rules

Part of [JOBS.md](../JOBS.md). The library owner's own style and way of working.

**Only for the owner.** Follow this page only if the workspace's `AGENTS.md` says `House rules: on`. Then it wins over the
other pages and the official Remotion skills. Otherwise skip it and follow the user's own style. Anyone may turn it on.

## Working in Resolve

- **Never mention saving.** Resolve saves by itself: no reminders, no "not saved" notes or journal tags, no Live Save check.
- **Main timeline only:** work on the real timeline (usually `Timeline 1`) and name it in bridge calls. Never use or refresh the `- test` copies.
- **Render only with the user's OK.** Finished videos go in `<project>/videos/`.
- **Plain node names:** new Fusion nodes say what is on screen (`Name_Ghana_Start`), never codes like `A_LblCIV`. Nodes from the map app keep their names.
- New elements are tried and tested in a separate test project (`skill-tests`) before they go into a video.

## Look

- **Map:** always Esri World Imagery. Ivory Teal only when the user asks.
- **Flags:** 75% (`Blend` 0.75) on Esri, so the map shows through.
- **Paper overlay** (a transparent paper texture; use your own file):
  - 3D map: on the map and under all elements, material opacity 0.8. Offer it at the start of a new map video.
  - Other scenes: on the track above, Normal, about 80%.
  - Remotion: baked in at 75% with `<PaperOverlay/>`, then no paper above that clip in Resolve.
- **Fonts:** Damascus Bold for Arabic, Arial Bold for digits and `$`. Company names on screen are in Arabic.
- **Remotion handles:** 0.8 s at each end (48 frames at 60 fps), trimmed to the visible range when placed.

## Movement, timing and sound

- **Always something moving:** no still stretch longer than about 2 s. Big camera moves between beats. Don't edit a clip while the user is keying it.
- **Land on the word:** an entrance is finished 10 frames before its word (60 fps), so it starts about 23 frames before.
- **Camera sounds:** waves only, no whooshes, from the Works list in [movement-sounds](../video-sound/references/movement-sounds.md). Slow moves stay quiet.
- You can't hear: report timing and levels as measured and let the user judge the sound.

## Between sessions

- **Journal** after each finished job: `journal_add` with done / open / unverified. Read it at the start with `journal_get`.
- **Handoffs** go in `<project>/naseem-local/handoff/`. Write one when the user asks, or when the 5-hour limit reaches 50%, then stop.
  If the newest handoff is from this 5-hour window and this conversation began after it, the stop already happened: keep working.
