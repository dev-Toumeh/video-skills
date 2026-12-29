What it's for: normalize channel ranges or adjust brightness and contrast.
Purposes: Colour

## Auto Gain and Brightness Contrast (video 007, 4:11)

From the video:
- Auto Gain automatically adjusts the image's tonal range; its mask can restrict that adjustment.
- Brightness Contrast processes its controls from top to bottom. Earlier adjustments affect
  what the later controls receive.
- The speaker says **Clip Black** and **Clip White** only work on 32-bit float images, clipping
  values below 0 or above 1. He distinguishes the source depth from Fusion's float processing.

For our comps:
- Our flag and counter fades already use BrightnessContrast Gain with Alpha enabled.
  Untested: check processing order before combining a fade with colour changes in the same node.
