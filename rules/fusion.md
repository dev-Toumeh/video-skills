# Fusion rules (inside a comp)

Part of [JOBS.md](../JOBS.md).

- **Focus nodes.** In a live comp, keep connected only the nodes the current task needs (camera, plate, borders,
   paper and the element you are working on). Reconnect everything before the user plays it back.
- **The comp stays organized.** No overlapping nodes, nothing far from its stack, no crossings, no wide stacks, every
   group shows all its nodes. Enforced by the bridge: nodes are added, removed and moved only through its wrappers, and
   any change that breaks the layout is refused with an error. Rules: [layout-rules.md](../resolve-bridge/references/layout-rules.md).
- **The live comp is the source of truth** once anyone has edited it by hand. Build scripts create new things.
   Never redeploy a script over a section that was edited live: patch the live comp instead.
- **Images go inside a Fusion comp.** Never place an image on the timeline and make a Fusion clip from it. Create a
   Fusion Composition in the media pool (in the component's own bin, findable there), then bring the image into it.
- **Keep the comp light:** a drawing on a small map plane gets the pixels it shows on screen (540x960 or 1080x1920), never a 2160x3840 canvas; a full-frame merge that is on screen for 2 s gets an Enabled Region for those frames (`SetAttrs({TOOLNT_EnabledRegion_Start={[1]=f}, ...})`); no plate over about 15 MP. Pictures in a Loader: save PNGs uncompressed ([why](../video-export/SKILL.md#render-speed)). Hidden nodes still cost full time, also in low-quality playback. Measure with `TOOLN_LastFrameTime` per tool (oil border short: 6.1 s to 1.9 s a frame, same pixels, 2026-12-22).
