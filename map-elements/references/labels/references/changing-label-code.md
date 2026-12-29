# Changing the label code (label.py)

Read this only when you change [label.py](../scripts/label.py): a new style, a fix, or a new option.
You do **not** need it to put a label in a video. Back to [Labels](../LABELS.md).

## Steps

1. **Run the tests before you change anything**, so you know they pass:
   ```
   resolve-bridge/.venv/bin/python -m pytest skills/map-elements/references/labels/tests -q
   ```
   Expected: `208 passed`. Takes under a second; Resolve is not needed.
2. **Make your change** in `scripts/label.py`.
3. **Run the tests again.** All must pass.
   - The tests compare each approved style with a saved copy of its output in `tests/golden/<style>.setting`.
     If a test fails, your change altered an approved style: fix the code.
   - Never overwrite a golden file to make a test pass.
4. **Try it in Resolve before any real video**, in the project **skill-tests**:
   - Timeline **Labels**: a still map. Build it with [scene.py](../../../../element-builder/references/testing/scripts/test-scene/scene.py).
   - Timeline **3D Test**: the standard camera move (pan, zoom, roll). Build it with
     [env3d.py](../../../../element-builder/references/testing/scripts/test-scene/env3d.py); measure where labels sit with
     [measure_env3d.py](../../../../element-builder/references/testing/scripts/test-scene/measure_env3d.py).
5. **New or changed style only: prove it matches the original** by measuring pixels with
   [measure.py](../../../../element-builder/references/testing/scripts/measure.py). It must be within 2 px.

## What the tests check

- Every approved style still produces the same nodes.
- Labels sit exactly on their place on the map, and `level` labels only rotate.
- West mirrors east for city markers; only measured sides are allowed.
- Wrong input (unknown style, bad frame size) stops with an error.
- Each option works: shadow, pop speed, dot colour, default letter size.
