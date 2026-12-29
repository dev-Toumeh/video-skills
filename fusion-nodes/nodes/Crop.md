What it's for: change the canvas size or trim empty borders.
Purposes: Movement and transform

## Crop (video 103, 6:31)

From the video:
- Crop changes the image's actual resolution, unlike a mask that only hides pixels.
- Cropping the background before a Merge changes the merged output size too. Cropping only
  the foreground keeps the original background resolution in the demo.
- **Auto Crop** searches the selected channels. On the PNG demo, selecting only Alpha trims
  the empty border; selecting all channels on opaque footage makes no useful crop.
- **Keep Aspect** and **Keep Centered** affect Auto Crop. They cut off part of the example;
  disabling both lets it fit the full visible image.
- The speaker avoids using this tight crop on the animated PNG, whose visible extent changes.

For our comps:
- Untested: trim empty space from a static icon before putting it on a plane, then recheck its
  apparent size and placement because its canvas has changed.
- Keep fixed label and counter canvases consistent. Untested: check for a Crop on the background
  branch if an entire country Multi-Merge unexpectedly changes size.
