
# Video Skills

**Teach Claude Code or Codex how to edit videos in DaVinci Resolve.**

An AI assistant can control Resolve, but it doesn't know how a good map animation, camera move or subtitle is made.
Video Skills gives it that knowledge: step-by-step guides, ready-made Fusion templates and small scripts, collected
while making real videos. You ask for something in plain language, and the assistant opens the right guide and follows it.

> "Add a label for Berlin that pops up when the voice says the name."

You don't have to read the guides yourself. They are normal text files, so you can open and change any of them.

## What it helps with

| Job | Try asking |
|---|---|
| **Map videos** | "Start a new map video about the Suez Canal." |
| **Things on the map** | "Draw a dotted route from Mumbai to Dubai with a ship moving along it." |
| **Camera moves** | "Fly from Germany to Egypt in one movement." |
| **Titles and motion** | "Let two icons pop in next to each other." |
| **Diagrams and charts** | "Make a bar chart that compares these two numbers." |
| **Subtitles** | "Make subtitles from this script and time them to the voice." |
| **Sound effects** | "Find a soft wave sound for this zoom." |
| **Export** | "Check the project before I export it." |
| **Thumbnails** | "Make a cover for this short from frame 120." |

The full list is in [JOBS.md](JOBS.md). That is also where the assistant starts.

## How the pieces fit together

| Project | What it does | Needed? |
|---|---|---|
| **Video Skills** (this one) | Tells the assistant *how* to do a job | Yes |
| [Resolve Bridge](https://github.com/dev-Toumeh/resolve-bridge) | Lets the assistant work in your open Resolve project | For all work inside Resolve, and for the scripts that make labels and routes |
| [Map Generator](https://github.com/dev-Toumeh/map-davinci) | Makes the satellite maps, borders and flags | For new maps |

You also need **Python 3.10 or newer** and **Claude Code** or **Codex**. Resolve Bridge needs a Mac and
DaVinci Resolve **Studio**, the paid version.

## Set it up

The skills are set up for **one folder**, your video workspace. The assistant sees them only when you start it there,
so your other projects stay as they are.

**1. Make a workspace and download the skills into it.** Keep the folder name `skills`.

```sh
mkdir video-workspace
cd video-workspace
git clone https://github.com/dev-Toumeh/video-skills.git skills
```

**2. Add the other two projects** if you want them. Then follow the README in each folder to install it. For Resolve
Bridge, skip its step "Connect your assistant": step 3 here does that for this folder only.

```sh
git clone https://github.com/dev-Toumeh/resolve-bridge.git
git clone https://github.com/dev-Toumeh/map-davinci.git map-generator
```

For animations made with code, also get [Remotion's own skills](https://github.com/remotion-dev/skills):
`npx skills add remotion-dev/skills`.

**3. Connect everything.** Run this in the workspace folder:

```sh
python3 skills/scripts/register_skills.py
```

It sets up both Claude Code and Codex. Add `--client claude` or `--client codex` for only one of them. It keeps files
you already have, and you can run it again at any time, for example after installing Resolve Bridge.

**4. Start the assistant in the workspace folder** with `claude` or `codex`. The first time, it asks whether you trust
the folder, and Claude Code also asks about the `resolve-bridge` connection. Say yes to use them.

**5. Check that it works.** Ask:

> "Which video skills do you have, and which one would you use to add a city label?"

It should name `map-elements`.

## What the setup adds to your folder

```text
video-workspace/
  skills/               this project
  resolve-bridge/       optional
  map-generator/        optional
  AGENTS.md             tells the assistant to start at skills/JOBS.md
  .claude/skills/       links to the skills, for Claude Code
  .agents/skills/       links to the skills, for Codex
  .mcp.json             Resolve Bridge connection, for Claude Code
  .codex/config.toml    Resolve Bridge connection, for Codex
```

The links point to the `skills` folder, so when you update or change a skill, both assistants use the new version.
Nothing is added to your home folder (`~/.claude`, `~/.codex`). If a skill or connection is installed there, it still
works in every folder.

**Use your own style.** Write your rules in `AGENTS.md`, for example your fonts, colours, map source and caption style.
They stay yours when you update the skills. My own rules are in [house rules](rules/house-rules.md). They are off for you;
to work the way I do, change `House rules: off` to `on` in `AGENTS.md`.

**Remove it.** Delete the links in `.claude/skills` and `.agents/skills`, and the `resolve-bridge` entry in `.mcp.json`
and `.codex/config.toml`.

## If something doesn't work

| Problem | Try this |
|---|---|
| The assistant doesn't know the skills | Start it in the workspace folder itself, not in `skills/` or another subfolder, and start a new session. |
| Codex finds the skills but not Resolve Bridge | Codex ignores `.codex/config.toml` until you trust the folder. |
| Claude Code doesn't show Resolve Bridge | Type `/mcp` and approve it. |
| Claude Code ignores `AGENTS.md` | Start `claude` in the folder and accept the trust question. If the folder has its own `CLAUDE.md`, add the line `@AGENTS.md` to it. Update Claude Code if it is old. |
| It stopped working after you moved the folder | Remove the `resolve-bridge` entry from both files above, reinstall Resolve Bridge in the new place, then run step 3 again. |
| "kept your own ..." | You already have a skill with that name. Rename it, then run step 3 again. |

## For developers

| Folder | What is inside |
|---|---|
| `JOBS.md`, `rules/` | Start page and the rules for every job |
| `map-elements/`, `3d-camera-movement/`, `map-generator/` | Map videos |
| `motion-templates/`, `diagrams/`, `element-builder/` | Fusion templates, charts, and how to build new elements |
| `subtitles/`, `video-sound/`, `video-export/`, `thumbnails/` | Finishing a video |
| `resolve-bridge/`, `fusion-nodes/`, `davinci-resolve-fusion/` | Working with Resolve and Fusion |

- **After changing a skill:** `python3 skills/scripts/check_skills.py` checks links and page sizes.
- **Paths** in the guides start at the workspace folder, unless a page says otherwise.
- **Examples from real videos:** paths such as `shorts/...`, `main/...`, `build/...` and `prototypes/...` point to the
  author's own projects. They show where a lesson came from and are not included.
- **Not included:** Blackmagic's Fusion manual and scripting text belong to Blackmagic. The assistant uses the files installed
  with Resolve; [this skill](davinci-resolve-fusion/SKILL.md) explains how to add the manual.
- **Private files** go in `skills/.local/`, which git ignores.
- **Try a template without Resolve:** the [landing impact](map-elements/references/landing-impact/LANDING-IMPACT.md)
  script writes a Fusion `.setting` file and its dust pictures.

```sh
cd skills
python3 -m pip install numpy Pillow scipy
python3 map-elements/references/landing-impact/scripts/landing_impact.py \
  map-elements/references/dotted-moving-line/assets/white.png Example_Plane \
  0 0 0.01 1 24 .local/landing-example --fps 24
```
