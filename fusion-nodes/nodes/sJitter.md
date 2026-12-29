What it's for: randomize vector shape placement and appearance.
Purposes: Shapes and lines

## sJitter (video 201, 8:17)

From the video:
- After sGrid, it varies the copies' positions, sizes and rotations instead of keeping a perfect grid.
- Fixed uses specified offsets; Random varies them within the entered limits. Changing the seed produces a different arrangement.
- Shape rotation is only around Z. Point Jitter instead distorts the individual points of each shape, giving different results on rectangles and ellipses.
- The speaker warns that Point Jitter can be very CPU-heavy, especially before extrusion; he avoids it for the 3D example.
- The result can feed Extrude 3D directly. To tilt the extruded result on X or Y, the demo uses Extrude 3D or Transform 3D, while keeping Z variation in sJitter.

For our comps:
- Untested: add controlled variation to decorative markers or background patterns, while keeping real railway geometry exact.
