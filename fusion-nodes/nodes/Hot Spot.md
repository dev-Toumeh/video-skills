What it's for: generate an animated lens flare.
Purposes: Glow, light and shadow

## Hot Spot (video 046, 12:17)

From the video:
- Rotation has no visible effect on a round hotspot until its aspect is changed.
- Secondary hotspots and lens-reflection elements depend on the primary hotspot's position;
  moving the primary also changes their arrangement.
- The green **Occlude** input is separate from the blue effect mask. Select the channel
  used for occlusion as well as connecting the image.
- Demo trick: make an inverted, softened luminance Bitmap from the footage, connect it to
  Occlude and select Alpha. The animated flare disappears when it passes behind the matte.
- Occlusion aberration modes can stretch the hotspot inward or outward. Flare In grows
  stronger near the image centre; Flare Out grows stronger towards the edge.
- The speaker could not colour the lens-ring effect independently of the flare colour.

For our comps:
- Untested: add a brief lens flare to a bright city or icon reveal after Renderer3D, using a
  separate occlusion matte if it must pass behind another element.
