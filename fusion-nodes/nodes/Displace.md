What it's for: warp or refract an image with a map.
Purposes: Generators and distortions

## Displace (video 037, 8:07)

From the video:
- Displace needs a map image to distort or refract the main image. **Radial** works around a centre;
  **XY** gives independent horizontal and vertical displacement using chosen channels.
- Choosing Alpha gives no useful variation when the map is fully opaque. Demo fix: Bitmap set to
  luminance creates an alpha mask, which can then drive Alpha refraction.
- **Light Angle** becomes visible once Light Power is high enough. The map channel used for
  lighting can be chosen separately from the refraction channel.
- Demo trick: track raindrop footage to a window, extract its luminance with Bitmap, then use it
  as the displacement map. Adjust refraction and lighting for a watery window look.
- The speaker says a finished version would also need stabilisation, tracking and correct sizing;
  the quick demo leaves some of that work unfinished.

For our comps:
- Untested: a moving noise map could distort an overlay for a watery entrance. Apply it to a
  separate image branch so the railway geometry and labels stay readable.
