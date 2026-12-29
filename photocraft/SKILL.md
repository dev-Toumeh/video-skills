---
name: photocraft
description: PhotoCraft, the open-source Rust reimplementation of Photoshop - layers, masks, type, smart objects, PSD and PDF import, with a headless CLI, a control channel and an MCP server. Use whenever the user mentions PhotoCraft or a .pcraft file, or describes the job without naming it - edit a photo, open or check a PSD, turn PDF pages into artboards, make a transparent PNG, batch-resize or convert images (HEIC, NEF, PCX, XCF), remove a background, script or repair a layered file. Early alpha - prefer the CLI over the GUI.
---

# PhotoCraft

Written for **v0.23.1**; how it was checked: [audit-basis.md](references/audit-basis.md).

## Overview

PhotoCraft is "Image editing; an open-source, clean-room reimplementation of Adobe Photoshop, rebuilt in pure Rust" (`README.md`), MIT/Apache-2.0 dual licence, `storytold/photocraft`. The native app is egui/eframe 0.37 on wgpu, using the shared `craft-ui` docking, with a CPU compositor kept as the reference oracle; the same engine and UI compile to WebAssembly (`apps/photocraft-web`). Every menu item, tool and dialog is one engine command, so the UI, `photocraft-cli`, the loopback JSON control channel and the MCP server run the same code (`crates/engine/src/cmd.rs` `build()`). Maturity is **early alpha**; `docs/gaps.md` is the ranked shortfall list against Photoshop 2026 (its header lags the code in three places this round — PDF read, tool count and dead preferences; the code and generated scorecard win). All 664 Photoshop menu items are *wired* to a command (`docs/parity-checklist.md:5`); wiring is dispatch, not behaviour.

## Quick start

The CLI ships inside the app: `/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli` (call it by this path if it is not on `PATH`).

```sh
photocraft-cli info file.pcraft --detail        # size, mode, layer tree, text, warnings (JSON)
photocraft-cli convert file.pcraft file.png     # export; the extension picks the format
photocraft-cli commands --filter blur           # find a command id for `run`
```

## Read only what the job needs

| Job | Page |
|---|---|
| Convert, inspect, edit or batch files; install the CLI | [cli.md](references/cli.md) |
| Can it do X, can it read or write format Y | [capabilities.md](references/capabilities.md) |
| Something is refused, missing or looks wrong | [limitations.md](references/limitations.md) |
| Launch the app, open, save, shortcuts, settings, crash recovery | [app.md](references/app.md) |
| MCP, control channel, choosing the right way to automate | [automation.md](references/automation.md) |
| Prove a file is right before handing it over (always, it is alpha) | [verification.md](references/verification.md) |
| Evidence per claim | [evidence.md](evidence.md) |

## Rules

- Headless CLI first, MCP second, the live app only when the UI itself is needed. Never drive the GUI blind.
- Verify every export: reopen it with `info` and read the warnings on stderr.
- Never edit tiles or blobs inside a `.pcraft` by hand, and never overwrite a source file.
- Don't promise Photoshop-grade PSD fidelity, generative AI features or a stable UI.
