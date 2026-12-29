What it's for: add handheld movement or a brief impact shake.
Purposes: Movement and transform

## Camera Shake (video 102, 12:00)

From the video:
- The Fusion tool is the Camera Shake entry marked **CSHK** (or CSH). The similarly named
  entry without that abbreviation is a Resolve effect that also works in Fusion.
- Demo trick: tune mainly the vertical shake and its speed to the runner's footsteps,
  imagining the camera operator running behind her.
- Sine gives smoother movement, Rectified Sine is more jittery, and Square Wave looks mechanical.
- Copying the same shake downstream and enabling **Invert Transform** cancels the demo's shake.
- **Flatten Transform** stops the transform information being carried further down the chain.
- Shake exposes image edges. The node can wrap, duplicate or mirror them; the speaker's usual
  workflow is a later Transform that enlarges the image enough to hide the edges.

For our comps:
- Untested: add a short 2D shake after Renderer3D for an impact beat. Leave room for the edge
  crop and check that nearby Arabic labels stay readable.

## Camera Shake (video 256, 5:47)

From the video:
- Covers the Studio-only Resolve FX version, not the Fusion Camera Shake tool covered earlier in the course.
- Its motion blur blurs the generated shake; it does not add blur for movement already inside the footage.
- Pan, tilt and rotation have a shared speed control separate from the overall Speed Scale. Zoom has its own amplitude, speed and inward/outward choices.
- Rectified sine variants stop on one side of the motion; the speaker compares this to a camera hitting something below or above it.
- Pause length, interval and randomness can interrupt the shake. Edge blanking can be filled by replication, reflection or wrapping, or hidden by zooming the crop.

For our comps:
- Untested: add a brief impact shake after Renderer3D; check that zooming the crop does not cut off Arabic labels.
