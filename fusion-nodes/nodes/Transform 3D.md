What it's for: move and rotate a whole 3D branch.
Purposes: The 3D map scene (planes, camera, lights, materials)

## Transform 3D (video 156, 7:32)

From the video:
- Supplies transforms for 3D tools that lack them. A separate Transform 3D also makes a moved object easy to spot in the node graph while its own transform stays at zero.
- After Merge3D it moves all incoming objects together and preserves their arrangement. Its position in the graph decides which objects it affects.
- Import Transform brings in transformation data only, not the scene geometry. The speaker has no supported scene file and does not demonstrate a successful import.
- The speaker reports occasional jumps when its gizmo overlaps an object's own transform gizmo. He cannot reproduce it in this demo; saving and reopening sometimes helps.

For our comps:
- Untested: place after a country's Merge3D to move a complete country element stack together.
- Keep shared movement outside copied label or counter internals so their local layout remains easy to inspect.

### Map-comp lookup note (ideas untested unless marked)

- **Transform 3D after a country's Merge3D** moves that whole stack together.
