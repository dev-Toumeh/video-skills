# 2D and 3D particles

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 45 - 2D Particles (21:50)

From the video:
- The basic chain is pEmitter → pRender → a 2D output or Merge. Connecting pRender to MediaOut makes it use 2D mode and disables the mode choice.
- Number is particles emitted per frame; Lifespan is each particle's lifetime in frames. The demo uses 60 frames for two seconds at 30 fps.
- Number Variance and Lifespan Variance avoid identical births and deaths. Position Variance spreads the birth positions outside the tight initial region.
- Temporal Distribution > Randomly Distributed makes emission less synchronized.
- Velocity gives particles their own movement; Velocity Variance and angle variance spread their speeds and directions.
- Increase pRender's Subframe Accuracy when fast movement produces visible lines or stepping. It costs more processing.
- Inherit transfers the animated emission region's movement to the particles. It supports variance and negative values as well as positive values.
- Region defines where births happen. A Bezier can be drawn as the source, while Bitmap can use an image-derived selection.
- The demo isolates bright wrist wraps with Bitmap's Luminance controls, selects Bitmap as the emitter region, and drags the Bitmap node into that region control.
- The bitmap region can use Alpha, Red, Green or other chosen channels; emission then follows the selected image areas as the footage moves.
- Color Life Controls change color across particle age. Moving the gradient stops changes how long particles retain each color.
- Size Controls can vary size and change it over life or with velocity. Fade Controls soften birth and death instead of making particles appear or disappear abruptly.
- In 2D mode, pRender has built-in blur and glow. The speaker removes these while demonstrating other controls to improve speed.
- Put particle-effect nodes between emitter and renderer. pDirectionalForce changes motion; pBounce uses a region boundary with Elasticity, variance, Roughness and Surface Motion controls.
- pVortex's Strength changes attraction and direction; Power changes the vortex effect's strength. The demo reverses the rotation through the Strength control.
- Combine emitters with pMerge and assign different Set numbers. A force node's Conditions can then Affect Specific Sets or exclude them instead of affecting every particle.
- Conditions can also select by Age or Probability, and each force can have its own conditions in the same chain.
- Templates > Fusion > Particles includes examples such as Blowing Leaves and Steam. Inspect their node chains to learn how the effects are built.

For our comps:
- Untested: emit brief particles from a route matte or highlight bitmap for a reveal, using Sets to keep each country's effect independent.
- Untested: disable particle blur/glow while arranging the animation, then restore them for final checks.
- Untested: use Number and Lifespan together to control how many particles remain alive before adding the system to the large comp.

## Ep 46 - 3D Particles (11:38)

From the video:
- A 3D particle branch still needs pEmitter and pRender. Connecting pRender to Merge3D makes it use 3D mode automatically.
- Position the emitter through Region's Translation, Rotation and Pivot controls to place it inside the scene.
- The speaker uses Point Cluster because it is light on his system. He warns that Blob style with many 3D particles can become very heavy or crash his setup.
- To make custom star particles, create sStar → sRender, select Bitmap in the emitter's Style, and connect the rendered star to the bitmap input.
- Lower emission count before using the bitmap style. The demo uses two births per frame and a long lifespan to keep visible stars without a large birth rate.
- Rotation, Spin and their X/Y/Z variance give each particle a different orientation and movement.
- Always Facing Camera can hide the expected tumbling. Disable it when particles should rotate freely through 3D space.
- pBounce with Region > Mesh exposes a mesh input. Connect the sphere there for collisions and also to Merge3D if it should be visible.
- Moving the sphere changes where particles bounce. Bounce Roughness and Spin alter their motion after impact.
- Scene lighting can affect the particles along with the collision object; the demo adds a Spotlight to the existing Ambient Light.
- pRender's Pre Generate Frames simulates earlier frames so the first visible frame already contains particles. The demo uses 120 for its 120-frame composition.

For our comps:
- Untested: use Pre Generate Frames for continuous atmosphere that must already be present when the map shot starts.
- Untested: compare Point Cluster with bitmap particles at low counts before adding any 3D particle branch to the large comp.
- Untested: Always Facing Camera could keep symbol particles readable during camera moves; disable it for deliberate tumbling.
