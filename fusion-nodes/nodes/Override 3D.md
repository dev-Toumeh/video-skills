What it's for: override visibility or lighting rules across a scene branch.
Purposes: Glow, light and shadow

## Override 3D (video 143, 5:16)

From the video:
- Override3D changes shared settings on all scene content upstream of it. The demo first
  merges the three shapes, then places the override after that merge.
- The **Do** switches choose which properties to override; the value beside each switch
  chooses the replacement. Enabling a visibility override is separate from making objects visible.
- Enabled overrides take precedence over each upstream node's settings. Individual controls
  remain editable, but their values do not win while that override is active.
- Keep lights or other objects outside the overridden branch if they should be unaffected.
  Specific objects can also be excluded.
- Text3D and 3D particle systems lack some controls found on Shape3D. Override3D can supply
  visibility, lighting, matte, blend and ID settings for them.

For our comps:
- Untested: apply one visibility or lighting rule to a country's 3D elements by overriding
  that branch before it joins the main scene. Keep unrelated country branches outside it.
- Untested: use this for shared 3D properties in a reusable group, while checking which
  per-plane settings it would replace. Our labels use Text+ images, not the demo's Text3D.

### Map-comp lookup note (ideas untested unless marked)

- **Override 3D** applies one visibility or lighting rule to everything upstream (for example
  one country's branch). Enabled overrides win over each node's own setting.
