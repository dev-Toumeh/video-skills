---
name: thumbnails
description: Video covers (thumbnails) for YouTube Shorts and TikTok made in PhotoCraft from a map still - titles, map highlights, city labels and crop-safe versions, editable .pcraft files. Use when making, changing or exporting a thumbnail or cover, or when scripting PhotoCraft.
---

# Thumbnails in PhotoCraft

Use PhotoCraft to build a layered cover from a still.

[build_cover.py](assets/build_cover.py) takes an input still, a short title, an output stem, and an installed font.

```sh
python3 skills/thumbnails/assets/build_cover.py still.png "A River Divided" thumbnails/cover --font "Noto Sans"
```
CLI details and pitfalls: [photocraft-cli.md](references/photocraft-cli.md). Everything else about the app: **photocraft** skill.

## Steps
1. Check free disk space: each .pcraft is about 21 MB.
2. Choose a still at the working aspect ratio and a title supported by the video. The example uses a 2160×3840 still.
3. Build the layered .pcraft at 2160x3840, export PNG at 1080x1920, into the project's existing thumbnails folder (`thumbnails/` or `images/thumbnails/`; never create a second one). Export the versions the brief calls for.
4. Open the layered project in PhotoCraft if needed for review.
5. Review each exported PNG at the target platform's crop and display size.
6. New name for a changed version if the user may have the file open.
7. Once the user edits a .pcraft by hand, that file is the source: export it (`image.imageSize` → PNG), never rebuild from the script.

## Example styles
| Style | Look | From |
|---|---|---|
| A outlined | White lines, key line #ffd84a, black stroke 20, shadow | Pakistan |
| B yellow box | Black text on #ffee00 | Kuwait |
| C line boxes | White/yellow text on a solid colour, one box per line | USA |
| D oil word (two words) | One word white, one in the topic's material (black oil, yellow edge, drips); objects stand beside the text, never on the border between the countries. | Ghana / Ivory Coast |

These examples can use a white glowing outline around the focal country. Choose fonts for the language and project style.

## Platforms (y in the 1080x1920 PNG)
| | YouTube Shorts | TikTok |
|---|---|---|
| File | `youtube_*` | `tiktok_*_safe` |
| Title | from about y 180 | **title, flags and faces** all inside y 255-1665 |
| Why | 9:16 cover; keep the bottom clear | TikTok shows only the middle 3:4, y 240-1680, sides uncut in the example crop |

If the photo's subject sits too low, move the photo up and extend the bottom with video frames matched to it; shrinking only the title is not enough. A still with a wider camera leaves room at the sides.
