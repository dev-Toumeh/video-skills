What it's for: build a 3D ribbon from motion.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Ribbon 3D (video 149, 9:46)

From the video:
- Generates an array of subdivided lines between start and end points. It has no overall transform; the demo adds Transform 3D after it.
- The speaker says it is meant for the hardware renderer, but his software renderer also shows it. In hardware mode his lines disappear until he enables Accumulation Effects; he uses 0.0001 for the depth-of-field setting.
- The texture input accepts an image, rather than a material node.
- Fast Noise into Displace 3D deforms the ribbons. Animating the noise makes the lines move; footage can drive displacement and supply the ribbon colours at the same time.
- Joint style changes sharp corners. Bender 3D can then bend, taper, twist or shear the result.

For our comps:
- Untested: a displaced ribbon array could make a decorative network background. Check renderer visibility before using it.
