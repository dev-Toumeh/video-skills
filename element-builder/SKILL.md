---
name: element-builder
description: How every new or rebuilt video element (label, badge, counter, dotted route, country, icon, any Fusion element) is built and proven before it goes into a video - turning an approved design into one reusable function with styles matched to the original by pixel measurement (design to template), then testing it in the skill-tests Resolve project (its own test environment, look / behaviour / performance tests, pass by numbers). Use when the user likes a design and wants it reusable, when rebuilding an element type, before testing any element, or when adding a test environment.
---

# Element builder

Part of [JOBS.md](../JOBS.md).

## What it is

The one way we make an element: **build it** from the approved original as code with styles, then **test it** in
`skill-tests` until the numbers pass. Only then does it go into a real video. The finished element lives with its own
skill (for example [map-elements](../map-elements/SKILL.md) → labels); this skill holds the method and the test tools.

## How it works

| Step | What it covers | More |
|---|---|---|
| **1. Design to template** | Every existing version, save the live original, one code file with every look as a style, match by measurement, the element's folder | [design-to-template](references/design-to-template/DESIGN-TO-TEMPLATE.md) |
| **2. Testing** | The skill-tests project, one environment (timeline + Fusion Composition) per element, look / behaviour / performance tests, results table | [testing](references/testing/TESTING.md) |
| **Whole section** | Checking a finished section against its brief, read only: one row per requirement with evidence | [test-section](references/test-section/TEST-SECTION.md) |

Test tools: [testing/scripts](references/testing/scripts/) (`measure.py`, `perf_test.py`, `new_env.py`, `test-scene/`).

## Rules

- Never by eye: an element is built when the look test is within 2 px and it passed its tests in its environment.
- Test in a dedicated Resolve project and keep the production composition available for comparison.
- An element enters a video only after step 2 passed.
