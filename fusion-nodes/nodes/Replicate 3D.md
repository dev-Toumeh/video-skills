What it's for: place copies of geometry at supplied positions.
Purposes: The 3D map scene (planes, camera, lights, materials) · Particles

## Replicate 3D (video 148, 12:59)

From the video:
- Replicate3D places supplied geometry at particles or mesh vertices. Put it after that
  particle system or mesh, then connect the geometry to replicate to its additional inputs.
- The particle demo replaces blobs with cubes and toruses. Connecting another source adds
  another geometry input; the emitter's size still affects the copies.
- **Step** skips placements, useful for a lighter preview while choosing the look, or as
  part of the final pattern.
- **Loop** cycles through geometry in input order. **Random** selects among the inputs,
  with jitter controls available to vary the result.
- **Time Offset** staggers incoming geometry's animation. At zero, the copies spin together;
  changing it offsets their rotations in time.
- Alignment can keep source orientation or follow the placement's normals/tangents.
  **TBN Aligned** uses tangent, binormal and normal for particle alignment.
- Object colour keeps the supplied geometry's appearance. Particle colour uses emitter colour,
  including colour over life; Combined mixes the supplied texture with particle colour rather
  than simply mixing the shapes' assigned flat colours in the demo.
- The second demo uses a sphere instead of particles. Copies appear on its vertices, with
  the same source animation, time offset and randomization controls.

For our comps:
- Untested: populate a separate decorative 3D scene with repeated icons or geometry, using
  Step for a lighter preview and Time Offset for staggered movement.
- Untested: compare this with Duplicate3D when positions already come from a mesh or particles.
  The demo does not provide geographic placement for cities or railway sleepers.
