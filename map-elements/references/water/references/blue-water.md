# Blue water

Made for the 3840×2160, 60 fps Toshka test. The teal fill uses RGB (0.07, 0.30, 0.42) from the Egypt shore-mask builder. The optional cyan highlight uses (0.35, 0.75, 1.0), the existing Nasser highlight palette. The previous live canal used RGB (0.20, 0.62, 0.85). The new rig uses one water color for both shorelines and the canal as requested.

The new shadow uses opacity 0.23, a 3 px softness band, and an offset of 1.5 px right and 2.5 px down. The sand depressions use an opacity of 0.22. Each body remains a separate image layer and shares one color control. A cropped distance texture stores each dated mask. The renderer interpolates the distances and thresholds the interpolated result with an antialiased edge.

See the bundled [water example configuration](../examples/toshka.json).
