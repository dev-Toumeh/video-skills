What it's for: render a 3D scene into a 2D image.
Purposes: The 3D map scene (planes, camera, lights, materials) · Speed and performance

## Renderer 3D (video 129, 15:28)

From the video:
- A 3D scene cannot connect straight to MediaOut. Feed Merge3D through Renderer3D to produce
  the 2D image. With several cameras, the renderer's camera selection can be animated.
- Lighting and Shadows are off by default in the demo. Enable them in the renderer and
  check that Merge3D passes lights through.
- Software rendering uses the CPU; hardware rendering uses the GPU and offers anti-aliasing
  controls. The speaker's GPU gives cleaner shadows, but he says results depend on the hardware.
- Anti-aliasing settings are per output channel, not a choice of only one channel to process.
  Higher sampling affects speed; low-Q and high-Q sampling can be set separately.
- **Z-buffer** transparency can miss layers behind other transparent layers. The speaker
  describes Sorted Accurate for layered transparency and Quick Sort mainly for particles;
  this scene does not demonstrate stacked transparent objects.
- Depth of field is a hardware-renderer accumulation effect. Enable accumulation and depth
  of field, then use Camera3D's Focal Plane to choose what stays sharp; the renderer sets blur
  amount and quality.
- Output channels can include Z, normals, Object ID and Material ID in addition to RGBA.
  The Image tab defaults to timeline size; Auto Crop Data Window limits the processed domain.
- The speaker reports that changing render settings sometimes hides the camera gizmo even
  though the camera still works. He sets its focus first; the glitch does not occur in this demo.

For our comps:
- Our renderer has known flag/glow sorting conflicts. The video's general sorting advice was
  not tested on those planes; keep the documented separate-renderer route for highlights.
- Untested: compare hardware anti-aliasing on thin railway lines and Arabic text at the final
  output size, checking the playback cost before increasing samples.
- Untested: output Z or object/material IDs for a separate finishing effect. Keep labels and
  counters out of any depth blur that would reduce readability.

### Map-comp lookup note (ideas untested unless marked)

- **Renderer3D:** lighting is off by default; hardware renderer anti-aliasing is per channel
  (worth testing on thin rail lines and Arabic text); Z-buffer transparency misses layers
  behind transparent layers (matches our flag/shadow sorting problem). Camera3D's Adaptive
  Near/Far Clip fits the clip range to the scene.
