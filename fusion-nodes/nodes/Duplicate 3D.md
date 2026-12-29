What it's for: repeat geometry with transforms and staggered animation.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Duplicate 3D (video 138, 13:31)

From the video:
- Copies initially overlap. The fence demo offsets a repeated post to reveal the row instead
  of creating each post as a separate Shape3D.
- The first copy is numbered 0. Setting the first copy to 1 hides the original while retaining
  the duplicates, without a separate visibility branch.
- **Time Offset** offsets the source animation for each copy. The rotating-post demo changes
  from all posts moving together to staggered movement.
- **Accumulated** builds transforms through successive copies; **Linear** applies linear
  increments instead. Changing this affects the repeated rotation pattern.
- **Duplicate Path** uses X/Y/Z path curves in the Spline panel, not a path drawn directly
  in the viewer. The speaker's quick test switches positions and is left rough.
- Jitter needs a nonzero translation, rotation, pivot or scale amount before a random seed
  can make a visible difference.
- Region defaults to **Ignore**, covering the whole scene. Mesh regions use the green input;
  their size comes from the supplied shape. Winding rules and ray direction can change which
  copies pass the region test, and the speaker finds the selection hard to predict.

For our comps:
- Untested: repeat simple 3D posts or decorative markers without a separate node for each copy.
- Our railway sleepers are already part of the stroked shape system. Untested: use Duplicate3D
  only for a separate geometry-based detail shot, after checking its performance.
- Untested: stagger a repeated marker's source animation with Time Offset, checking whether
  accumulated transforms give the intended spacing and orientation.

### Map-comp lookup note (ideas untested unless marked)

- **Duplicate 3D:** setting the first copy to 1 hides the original. Jitter does nothing until a
  translate/rotate/scale amount is set.
