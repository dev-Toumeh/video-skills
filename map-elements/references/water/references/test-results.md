# Water test results

Part of [water](../WATER.md).

| Date | Case | Test | Result |
|---|---|---|---|
| 2026-12-02 | `tests/test_water.py` (offline) | Dated shorelines at 0.15 / 0.5 / 1 vs traces | PASS: 0 px missing; ≤ 339 px extra (lake borders, about 1%) |
| 2026-12-02 | offline | Seam at full fill | PASS: 0 interior px below full alpha |
| 2026-12-02 | offline | 1 px dry lines while filling (0.1–0.5) | PASS: 0 (38 left at 0.75–1 are gaps in the 2021 traces) |
| 2026-12-02 | offline | Flood starts at the inlet / Nasser low exact at 0, area never shrinks while rising | PASS |
| 2026-12-02 | offline | Placement: traced Nasser low vs package satellite water | PASS: IoU 0.934, best shift (0, 0) px |
| 2026-12-02 | `skill-tests / WaterRig / Water_Toshka_v2` (flat 4K) | Look: dry, Nasser rim, filling, drying, full | PASS by stills (`resolve-bridge/bridge/snaps/20261202-23*water_v2*`) |
| 2026-12-02 | same | Performance | PASS: 13 nodes, 8.49 Mpx, 0 blur, worst +0.0246 s/frame |
| — | 3D map + standard camera move | Behaviour | NOT RUN: plane transform matches the hand-measured detail-plane offsets; live paste open |
