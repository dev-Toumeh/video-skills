# Verification protocol

Part of [PhotoCraft](../SKILL.md).

## Verification protocol

PhotoCraft is alpha: verify every artefact, never trust a silent export.

1. **Round-trip smoke test** in a scratch directory: `photocraft-cli run --new '{"width":64,"height":64,"background":"white"}' --cmd layer.new.layer --out t.pcraft`, then `photocraft-cli info t.pcraft`, then `photocraft-cli convert t.pcraft t.png` and open the PNG in another viewer. For edits, insert a command between `--new` and `--out` and read each command's JSON line.
2. **PDF checks**: `photocraft-cli convert doc.pdf out.pcraft --pdf-dpi 150 --pdf-pages 2-4` then `info out.pcraft`; confirm the artboard count and per-page pixel size, and read the warning when the page limit or DPI cap kicked in. An editable import that falls back warns per page — never assume the text is text.
3. **Read the warnings.** Depth reduction, CMYK→RGB, dropped layers, clipped values and missing fonts print to stderr on `convert`/`run`/`batch` and appear in `info`/`app.save` `warnings`. An export with no warning is the only export you should believe.
4. **Version projects.** Keep the `.pcraft` for lossless re-edits and hand Photoshop the PSD/PSB; keep the original source. Re-saved PSDs are not byte-identical, and `.pcraft` migrates on load — never downgrade a bundle.
5. **Update only between projects.** This skill documents 0.23.1 (`v0.23.1`, commit `45066c48`); a launcher auto-update can change how files save. If the installed app differs, re-verify formats and counts (`PhotoCraft --version` prints version, commit and build date — `crates/engine/src/build_info.rs`; the bundled `photocraft-cli --version` prints the same triple).
6. **Prefer reversible operations.** Work on copies (`image.duplicate`, or `history.newDocument` which creates a new active document by default), inspect `document.inspect` history, and remember automation saves never fire script events.
