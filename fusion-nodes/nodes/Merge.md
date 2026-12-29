What it's for: layer images and control foreground transforms.
Purposes: Combining layers and alpha · Movement and transform

## Merge and Multi-Merge (video 004, 7:43)

From the video:
- Merge has Background, Foreground and an optional mask input (the blue one). Foreground goes on top.
  If the result looks wrong (back layer in front), swap the two inputs.
- Merge tab: move/size/angle/flip the **foreground** only; Apply Mode (normal, screen, multiply…)
  and Operator (Over, In, Held Out, Atop, XOr). The settings under them change with the operator.
- **Edges** says what happens outside the foreground's domain of definition (DoD) when it is smaller
  than the frame: canvas, wrap, duplicate (extend), mirror. Filter Method is the resampling filter.
- **Invert Transform** inverts the foreground transform after everything else.
- **Flatten Transform** bakes the transform here. Without it, Fusion concatenates transforms
  through the chain (a later Transform/Merge reuses this one's maths), which "sometimes" links
  values you didn't want linked downstream. Flatten stops that.
- Channels tab: Perform Depth Merge (uses Z channels when they come in).
- Settings tab (common to most tools) is about the **output**: Blend, colour channels processed,
  mask apply (invert / multiply), Use Object / Use Material (3D ID masks), motion blur.
- **Multi-Merge**: one Background and any number of Foreground layers. The input stays white
  ("empty") until you connect; each new connection adds a layer **in connection order (first
  connected = first layer)**. In the Inspector you pick a layer to edit; each layer has the same
  Merge-tab controls on its own. The **layer list can be reordered** (drag a layer to the back)
  without touching the wires: the main reason to use it over chained Merges.
- Multi-Merge has **no Flatten Transform** and **no Channels tab** (no depth merge).

For our comps:
- We already use `<CC>_Local_Elements_MultiMerge`. Draw order is the layer list, not the wire
  order, after a reorder: when an element looks hidden, check the list order before the wiring.
- If an element needs a depth merge or its transform must stop concatenating, use a plain Merge.
- A Transform → Merge → Transform chain concatenates (no double filtering): good for sharpness;
  if a later move drags something it shouldn't, turn on Flatten Transform on the Merge.

### Map-comp lookup note (ideas untested unless marked)

- **Multi-Merge draws in layer-list order, not wire order** (and the list can be reordered). An
  element hidden in `<CC>_Local_Elements_MultiMerge`: check the layer list first. Multi-Merge has
  no Flatten Transform and no depth merge; use a plain Merge when you need those.

### Map-comp lookup note (ideas untested unless marked)

- **Merge Flatten Transform** stops transforms from concatenating further down the chain. Use it
  when a later move drags something it shouldn't.
