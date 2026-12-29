# The setup: pieces, owners, folders

Part of [JOBS.md](../JOBS.md).

## What you are working with

| Piece | What it is | Skill |
| --- | --- | --- |
| **DaVinci Resolve Studio** | Editor for timelines and Fusion compositions | (used through the bridge) |
| **The bridge** | Live scripting connection to the open Resolve project | [resolve-bridge](../resolve-bridge/SKILL.md) |
| **The journal** | Record of finished jobs; the to-do list between sessions | [journal](../journal/SKILL.md) |
| **The map app** | Makes map packages and the base Fusion comp | [map-generator](../map-generator/SKILL.md) |
| **Remotion** | Code animations rendered as clips | [remotion official skills](../remotion-official/remotion-best-practices/SKILL.md), [local rules](../JOBS.md#Remotion) |
| **Project files** | Each video's scripts, data and handoffs | Use the project directory selected for the job |
| **These skills** | Rules and job steps for video work | [where the setup lives](#Where%20the%20setup%20lives) |
| | | |

## Which skill owns what

| Topic | Skill |
|---|---|
| Saved motion templates (not map elements) | [motion-templates](../motion-templates/SKILL.md) |
| Remotion clips (code animations) | [remotion-clip](../motion-templates/references/remotion-clip.md), official `/remotion-best-practices` |
| Building elements: design to template, testing, the skill-tests project | [element-builder](../element-builder/SKILL.md) |
| New video, comp size | [new-project](../new-project/SKILL.md) |
| What one Fusion node does, performance tricks | [fusion-nodes](../fusion-nodes/SKILL.md) (look up one node; never read it whole) |
| Fusion and Resolve scripting API reference | [davinci-resolve-fusion](../davinci-resolve-fusion/SKILL.md) (API lookups only) |
| Live edits, stills, keys, pastes in the open Resolve project | [resolve-bridge](../resolve-bridge/SKILL.md) |
| Offline .drp/.drt/.drx work, grading, conform | `resolve-*` skills of the davinci-resolve MCP when installed |
| Map packages, plates, coordinates | [map-generator](../map-generator/SKILL.md) |
| Elements on the map | [map-elements](../map-elements/SKILL.md) |
| Camera | [3d-camera-movement](../3d-camera-movement/SKILL.md) |
| Record of finished jobs, to-do between sessions | [journal](../journal/SKILL.md) |

## Where the setup lives

See the [installation guide](../README.md) for skill registration and the optional companion tools.
Resolve bridge and map generator paths in shell examples are relative to the workspace root.
Put project conventions and handoffs in the project's own instructions. Keep private media, credentials, and
machine-specific settings in a local directory outside version control.
