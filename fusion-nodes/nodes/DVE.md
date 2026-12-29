What it's for: flip and tilt a 2D image or title.
Purposes: Movement and transform

## DVE (video 104, 11:58)

From the video:
- DVE creates old-style perspective flips and spins directly on a 2D image, including text.
- The white mask input selects the part to transform; the blue effect mask restricts where
  the overall effect is applied. The demo moves a masked head separately from its surroundings.
- Put the pivot at the intended hinge before rotating. The demo places it at the bottom of
  the selected circle so rotations turn around that point.
- Perspective has no visible effect with X/Y rotation at zero; it becomes visible once the
  image is tilted on those axes.
- Demo trick: combine coloured and softened Text+ copies with Multi-Merge, animate the combined
  title through DVE, then add Film Damage for a retro title entrance.

For our comps:
- Untested: give an archive title a retro flip after the map render. Our map-mounted labels
  already use 3D planes and the scene camera for their perspective.
