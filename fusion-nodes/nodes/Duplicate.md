What it's for: repeat images with accumulated transforms and time offsets.
Purposes: Generators and distortions

## Duplicate (video 044, 9:18)

From the video:
- Increasing Copies may appear to do nothing while the copies overlap. In the demo, changing
  Time Offset alone still showed no separation; moving the duplicate centre revealed them.
- **Time Offset** samples copies at different frames. With a negative offset the demo's copies
  appeared as playback advanced; a positive offset made them disappear towards the end.
- Transforms build across the duplicates. The demo's animated Angle made copies turn multiple
  times, rather than giving every copy one simple revolution.
- Colour gain and blur also build across the copies, giving a colour fade and progressively
  softer duplicates. Glow needs some blur to show.
- **Burn In** changes the colour where the copies overlap.
- Duplicate Path lets you draw a path, but the demo still needed centre, pivot and size
  adjustments to arrange the copies along it.
- Demo trick: add a Trails node after Duplicate, blur it and use Screen with reduced gain for
  a softer trailing text effect.

For our comps:
- Untested: could make repeated decorative icons or a trailing entrance after the 3D render.
  Check the time offset carefully before using it with an animated source.

### Map-comp lookup note (ideas untested unless marked)

- **Duplicate:** copies look like nothing until you move the centre; angle, colour and blur add
  up across the copies; Time Offset staggers them in time.
