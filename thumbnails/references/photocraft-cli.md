# photocraft-cli (measured on 0.23.1)

`/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli`

- `commands --json --filter <text>` gives a command's parameters. Check it; don't guess names.
- `run <file> --cmd <id> --params <json> ... --out x.pcraft`: commands run in order. `--out x.png` flattens (the warning is normal).
- `run` refuses to write over its input without `--in-place`.
- Useful: `type.create`, `shape.create`, `layer.layerStyle.{stroke,outerGlow,dropShadow,blendingOptions}`, `image.imageSize`.
- Outline only: shape + stroke + `layer.layerStyle.blendingOptions` `{"fillOpacity":0}`. Second stroke on a layer: `"add":true`.
- Arabic joins and reads right to left correctly with Noto Sans Arabic and KufiStandardGK. `type.create` x,y is the baseline; `align:center`.
- Text does not fit itself to a box: check the returned `bounds` or the image. Noto 900 was wider than first estimated.

# Country outline on a camera still

The project's `mask_XXX.svg` is flat; the still is in perspective. Fit a homography by least squares from 8 or more border
corners (mask point index -> still pixel) and print the residuals. Syria: 7 px or less with 8 points; two misread landmarks gave 13-21 px, so drop outliers.

- Stroke outside 34 + inside 9. Outside only left a sand gap; centre 58 hid the coastal railway.
- The outline covers city dots and labels on the border: draw them again above it. Old labels are baked into the still, so new boxes must cover them.
