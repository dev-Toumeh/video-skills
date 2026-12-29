# The headless CLI

Part of [PhotoCraft](../SKILL.md).

### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `PhotoCraft.app`; it does not put `photocraft-cli` on your `PATH`. It
**does** ship a copy inside the bundle at `/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli`,
the same build as the app, so a launcher install can use that binary directly. The CLI is
published on the app's GitHub release, `photocraft-cli-0.23.1-macos-universal.zip` (120.5 MB), so
`photocraft-cli` answering *command not found* means "not installed yet", not "not supported".

Find it, in this order:

1. **On `PATH`** — `command -v photocraft-cli`. If it answers, `photocraft-cli --version` must report
   the version this skill was written against (0.23.1). A different version means the CLI and the app
   have drifted: re-read *Verify against your installed version* before trusting ids.
2. **Bundle copy** — `"/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" --version`; to make
   it callable as `photocraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/PhotoCraft.app/Contents/MacOS/photocraft-cli" ~/.local/bin/photocraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.23.1
REL="https://github.com/storytold/photocraft/releases/download/v$APP_VER"
ASSET="photocraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/photocraft-cli" && cd "$HOME/Downloads/photocraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "photocraft-cli-$APP_VER-macos-universal/photocraft-cli" "$HOME/.local/bin/photocraft-cli"
"$HOME/.local/bin/photocraft-cli" --version
```

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing
`photocraft-cli` of a different version without telling the user. Prefer the bundle copy (step 2) — it
is the same commit as the app; a downloaded CLI is only needed on a machine without the app. Building
from source (`cargo install --path apps/photocraft-cli --locked`) is a developer path only — full Rust
toolchain, minutes of compiling; prefer the release binary above.

### Headless CLI

```sh
photocraft-cli convert in.pdf out.pcraft [--pdf-dpi 300] [--pdf-pages 2-7] [--pdf-editable]
photocraft-cli convert in.psd out.pcraft [--format <ext>] [--quality 1-100] [--tiff-layers] \
    [--tiff-compression none|lzw|zip] [--tiff-transparency on|off] [--tiff-pyramid] \
    [--jpeg-format baseline|optimized|progressive] [--pcraft-full-composite] \
    [--metadata none|all] [--no-maximize-compatibility] \
    [--tga-bits 24|32] [--dpx-bits 8|10|12|16] [--dds-compression none|bc1|bc2|bc3] [--dds-mipmaps] \
    [--in-place] [--approve-high-memory] [--gpu|--no-gpu]
photocraft-cli info out.pcraft [--compact] [--detail]   # JSON: size, mode, depth, layer tree, warnings
photocraft-cli run in.png --cmd layer.new.layer --params '{"name":"Ink"}' \
                        --cmd filter.blur.gaussianBlur --params '{"radius":3}' \
                        --out out.psd <same export flags>
photocraft-cli run --new '{"width":800,"height":600,"background":"white"}' --cmd document.inspect --out new.pcraft
photocraft-cli batch --actions actions.json [--action <name>] --in ./raw --out ./graded [--format jpg] [--in-place]
photocraft-cli droplet job.pcdroplet ./images [--out ./done]
photocraft-cli commands [--json] [--filter blur]
photocraft-cli mcp [--bridge 127.0.0.1:7878] [--control-token <hex> | --control-token-file <path>] \
                   [--automation-read-root <dir>]... [--automation-write-root <dir>]
photocraft-cli serve [--port <port>] [--control-token <hex> | --control-token-file <path>] \
                   [--automation-read-root <dir>]... [--automation-write-root <dir>]
```

Behaviour that bites: each `--params` belongs to the `--cmd` before it; `run` needs exactly one of `<FILE>` or `--new`, and at least one `--cmd` or `--out`; command results are one JSON line each on stdout while warnings go to stderr; `convert`/`run` refuse an `<OUT>` that is the `<IN>` unless `--in-place`; `batch` refuses an `--out` equal to `--in` (canonicalised, so symlinks count), refuses to overwrite a same-named output, and fails the file whose nested action fails; `--quality` sets JPEG and lossy WebP (without it WebP is lossless); `--metadata none` leaves the document's XMP and free-form text out of flat exports (PSD/PSB/`.pcraft` always keep XMP); `--no-maximize-compatibility` writes Photoshop's white placeholder into a layered PSD/PSB merged image (Bitmap, Indexed and Duotone still write the real image); `--pdf-dpi` must be a positive finite number, `--pdf-pages` is 1-based ("3" or "2-7"), and a range beyond the page count is refused by name; an operation the memory gate refuses needs `--approve-high-memory` here, or `file.approveMemory` over automation; MCP `--bridge` and `serve --port` refuse automation roots/token flags they cannot honour.
