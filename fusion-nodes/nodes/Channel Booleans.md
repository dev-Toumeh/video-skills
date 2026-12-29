What it's for: combine or copy individual colour and alpha channels.
Purposes: Masks and cut-outs

## Channel Booleans (video 005, 15:01)

From the video:
- Channel Booleans combines channel values rather than compositing by alpha like Merge.
  Demo: multiply ambient occlusion into diffuse colour, then add diffuse lighting in another node.
- Adding two opaque alphas gives 2. Set the alpha operation to **Do Nothing** when it should
  stay unchanged, and inspect alpha values before passing the result downstream.
- Demo trick: copy the background's red channel into alpha while leaving RGB unchanged to
  create a matte from that channel.
- The effect mask limits the operation. The separate matte input does nothing until a channel
  is set to use **Matte**; selecting it for alpha actually replaces the alpha with that mask.

For our comps:
- Untested: copy an icon's useful colour channel into alpha when its supplied alpha is missing.
- Keep Merge/Multi-Merge for our ordinary icon and country layers; the demo shows that Channel
  Booleans does not automatically combine their alphas in the same way.

### Map-comp lookup note (ideas untested unless marked)

- **Channel Booleans adding two opaque alphas gives 2.** Set alpha to Do Nothing.
