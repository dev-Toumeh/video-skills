# flood-blue

Part of [water](../WATER.md).

Made for 3840×2160, 60 fps (Toshka test). Water RGB (0.07, 0.30, 0.42), rim RGB (0.42, 0.78, 0.95), shadow
opacity 0.18, softness 2 px, offset (1.5, 2.5) px, basins RGB (0.40, 0.29, 0.17) at 0.16, canal 11 px.

| Piece | How it works |
|---|---|
| Arrival field | Per lake, the geodesic distance (px) the water travels from its inlet, band by band through the dated traces; baked 16-bit, one channel per lake |
| Fill control | Moves one threshold through the field (CustomTool `Setup` expression, piecewise through the anchors); at each anchor the water is exactly that date |
| Unreachable parts | Start when the front is nearest, delayed by the straight gap to them |
| Seams | Lakes of one group add up in one tool; border pixels and 1 px cracks get wet with their neighbours |
| Shadow | A second field, softened and shifted, so it follows the moving shoreline |
| Rim | Tints water that is new since fill 0; islands enclosed by the base level go under first, untinted |
| Dry patch | Satellite water inside the lakes' area, replaced by nearby sand, colour-matched to the ground around it |

![filling](../assets/flood-blue_filling.png)
