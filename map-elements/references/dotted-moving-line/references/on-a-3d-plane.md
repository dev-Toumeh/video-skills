# Dotted route on a 3D plane (test method)

Part of [Dotted moving line](../DOTTED-MOVING-LINE.md). Tested once in a test comp, not in a real video; the base for the generator.


- Resample the route in world units; make a small square transparent canvas around its bbox with margin, centre `(cx, cy)` and world side `S`, as in the test build (its script is lost; the resulting comp is `export_test_me_check.comp` (deleted since)) (example only).
- Set explicit matching Width/Height and `UseFrameFormatSettings=0` on the canvas and Text+; use `LayoutType=3`, repeated `●   ` glyphs, and centred path points `X=(wx-cx)/S`, `Y=(wy-cy)/S`.
- Polyline points are offsets from the centre; on a non-square canvas X uses canvas-width units and Y uses canvas-height units (`X=px/W-0.5`, `Y=0.5-py/H` for top-down pixels), so calculate each axis separately; see the [Fusion manual](https://documents.blackmagicdesign.com/UserManuals/Fusion7_Manual.pdf).
- Reveal Text+ with a thick, unfilled PolylineMask along the same points (`WriteLength` 0 → 1), masking a Merge over the transparent canvas; feed the Merge to its own ImagePlane3D at `(cx, cy)` with uniform scale `S`.
- Show the plane above the comp's base planes and start write-on on the same frame using [z-order-and-write-on.md](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
- For a clean loop, measure centre-to-centre dot gap `g` and path length `L` in the same units; with period `N` frames and `m` whole dot gaps per loop, use `PositionOnPath=(time % N)*m*g/(N*L)` (speed `v=m*g/(N*L)` per frame), then check the reset and route ends after any font, tracking or path change.
