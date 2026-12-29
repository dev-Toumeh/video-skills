# Country vectors (the polygons)

Part of [Countries](../COUNTRIES.md). Group `<CC>_Entire_Vectors`.

**Made by:** the map generator. **Status:** app-made.

The polygons that define the country, drawn from its real border (`data/geometry_<ISO3>.geojson`): one per piece of
land (mainland, each island, each hole). Germany has 22, Egypt 10.

## Two kinds

| Kind | Which polygons | Merged in | On by default |
|---|---|---|---|
| **Main** | The mainland, every piece at least 5% of the largest, all holes | `<CC>_Entire_Shapes` | Yes |
| **Optional** | Small islands (under 5% of the largest) | `<CC>_Entire_Optional_Islands` | No: in the comp, unplugged; plug in only when the story needs it |

## Every polygon has two versions: fill and border

| | Fill | Border |
|---|---|---|
| Node | `<CC>_Entire_Ring_NN_Fill` | `<CC>_Entire_Ring_NN_Border` |
| Solid | on | **off** |
| BorderWidth | – | 0.0003 (small islands 0.0001) |

The trick: the border is an **instance** of the fill (`SourceOp = <Fill>`), so both always have the same points. Only
two settings differ: `Solid = 0` turns the shape into a line, and `BorderWidth` sets its thickness.

## Where they go

The main polygons → `<CC>_Local` → `<CC>_Render`; that picture cuts the flag out (mask of the
[working canvas](fade.md)) and is also the plain-colour version ([flag or colour](flag-or-colour.md)).
The flag's own border pieces (`<CC>_Flag_Border_Geometry`) are generated empty, optional in the same way.

## Tested

2026-11-30 (Germany, `exports/germany_country_test`, skill-tests timeline "Countries Test"): 22 polygons, 1 main and
21 optional (unplugged, no flag on the islands); every border is an instance of its fill.

Code: `map-generator/fusion/generator.py` (`_shape_territory`; settings `ESSENTIAL_RING_AREA_RATIO`,
`DEFAULT_BORDER_WIDTH`, `TINY_ISLAND_BORDER_WIDTH`, `FLAG_BORDER_RINGS_CONNECTED`).
