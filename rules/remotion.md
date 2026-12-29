# Remotion rules

Part of [JOBS.md](../JOBS.md).

- **Paper, fonts, handles:** with `House rules: on`, see [house rules](house-rules.md#look). Otherwise follow the project's style.
- **Time to the voice:** the key beat lands on its word (`voice_timing.py` frames).
- **Editable and deterministic:** every value in the clip's config json; randomness only through seeded `random()`.
- **Swap in place:** same length + handles → `ReplaceClip` on the pool clip keeps cuts and transitions.
- **Official skills stay untouched:** general know-how from `/remotion-best-practices` (`skills/remotion-official/`). Steps: [remotion-clip](../motion-templates/references/remotion-clip.md).
