# V5 physical-test and slicing execution packet

**Scope:** GitHub issues [#3](https://github.com/lostpackit/arcane-vi-gauntlet/issues/3)–[#8](https://github.com/lostpackit/arcane-vi-gauntlet/issues/8) and [#15](https://github.com/lostpackit/arcane-vi-gauntlet/issues/15).

**Packet status: READY FOR CONTROLLED EXECUTION, not evidence of execution.** This document records inputs, acceptance measurements and evidence locations. No Bambu Studio result, physical measurement, print result or release approval is asserted here. Repository HEAD inspected: `73c6a7d23b13e0c4902401fcb507bdd6498f722b`.

## 1. Canonical inputs and evidence

Use the release tree, not the historical root print-pack copy:

- Canonical draft root: `releases/v5/Vi_Gauntlet_X1C_V5_Draft/`
- Execution order and dimensions: [`releases/v5/Vi_Gauntlet_X1C_V5_Draft/PRINT_ORDER.md`](../releases/v5/Vi_Gauntlet_X1C_V5_Draft/PRINT_ORDER.md)
- Digital geometry checks: `V5_Verification.json`, `V5_1_Verification.json`, `V5_2_SIMULATION_REPORT.md`
- Surrogate mass table: `V5_Surrogate_Slice_Light_Settings.csv` (PrusaSlicer surrogate; **not** Bambu Studio)
- Build/dowel record: `V5_build_log.json`, `V5_2_build_log.json`
- Repository-wide gate rules: [`docs/RELEASE_GATES.md`](RELEASE_GATES.md)
- Existing test evidence and limits: [`notes/04_Test_Log.md`](../notes/04_Test_Log.md)
- Issue requirements: GitHub issues #3, #4, #5, #6, #7, #8, #15 (links above)

### Asset-control blockers before slicing

1. **#2 is open:** the canonical release tree still contains `Right_Shells/R_08_LightBand_Rear_RingCarrier_V5_1.3mf` and its left counterpart. V5.2 changes the trough-to-hand-channel wire link from 2 mm to 4 mm. Do not silently substitute V5.1 for a V5.2 claim; record the exact revision in the slice row.
2. **#20 is open:** all five `Inserts/L_*.3mf` need the supplied inverted-normal fixes. Do not slice left inserts as release-ready until the replacement files and manifest are verified.
3. **#21 is open:** current release 3MFs retain the object-name problem (`geometry_0`) until the named pack is uploaded and manifests regenerated. This affects operator identification, not geometry; record the actual file/package used.
4. The worker clone lacks the `git lfs` command and shows 129–132-byte pointer files. That is **UNKNOWN**, not proof of missing remote assets. Hydrate and verify hashes with Git LFS before opening a slicer.
5. Never use `Superseded_V5_DO_NOT_PRINT/` or root `Vi_Gauntlet_V5_Print_Pack/` as a current V5.2/V5.1 source without an explicit comparison.

## 2. Required execution inputs

### Printer and machine

- Final shells: **Bambu Lab X1 Carbon**, 0.4 mm nozzle; verify the exact printer identity and firmware/profile export.
- A1 Mini is suitable for the T2, ring-cover, R_07/R_09 and other coupons only; do not infer X1C shell results from A1 output.
- Record build plate, nozzle diameter, plate type, brim width, bed keep-outs and supports. The nominal 256 × 256 × 250 mm envelope is a computed check, not a Bambu keep-out check.

### Material and process

- Record spool brand/type, colour, density, lot, moisture/drying state and whether it is LW-PLA, standard PLA or PETG.
- Shell candidate: the current queue says SUNLU matte-black standard PLA, 3 walls, 3% infill; the canonical surrogate is **standard PLA, 1.24 g/cm³, 2 walls, 3 top/bottom layers, 8% gyroid, 5 mm brim, build-plate supports**. Run and record both the actual profile used and any comparison profile; do not label surrogate values as actual.
- Ring cover/crystal/lenses: clear or translucent standard PLA.
- Handle, dowel and finger-load parts: standard PLA or PETG; **not LW-PLA**.
- Support policy for #3/#15: begin from file pose; build-plate-only supports unless the operator records a deliberate change. Preserve dowel faces, string bores, thumb socket, LED trough/channel, cover seat and visible faces.

### Hardware and measurement tools

- 6 × 30 mm dowels (or controlled substitute); caliper, depth gauge, pin gauges/drill-size set, scale, ruler, pull-force gauge or known weights, timer and camera.
- Ring test: actual LED sample and its measured width/thickness, connector/wire, 50-pixel V5.2 target layout, cover, gauge and a 24-hour powered test setup.
- Electronics test: actual strip, controller, buttons, level shifter/power arrangement, fuse, wire and removable mounting method. The bought BTF strip is documented as 5 mm wide, 160 LEDs/m; the V5.2 simulation is for 7.2 × 2.2 mm, 144 LEDs/m. Treat these as different inputs until measured and selected.

## 3. One-row-per-part slice record

Copy one row for every actual Bambu Studio slice. Empty result fields are intentional and must remain blank until execution. The `surrogate` columns are reference-only.

| Part / exact canonical path | Revision control | Surrogate filament g | Surrogate support g | Actual profile / plate / orientation | Bambu time / filament / support | Preview checks (#3/#15) | Status |
|---|---|---:|---:|---|---|---|---|
| `Right_Shells/R_01_Cuff_Left_Front_V5.3mf` | V5 | 121.33 | 7.8 | record | record | brim, keep-out, support | UNKNOWN |
| `Right_Shells/R_02_Cuff_Left_Rear_V5.3mf` | V5 | 202.19 | 20.2 | record | record | brim, keep-out, support | UNKNOWN |
| `Right_Shells/R_03_Cuff_Right_Front_V5.3mf` | V5 | 120.48 | 7.0 | record | record | brim, keep-out, support | UNKNOWN |
| `Right_Shells/R_04_Cuff_Right_Rear_V5.3mf` | V5 | 199.74 | 19.2 | record | record | brim, keep-out, support | UNKNOWN |
| `Right_Shells/R_05_LightBand_Front_Left_V5.3mf` | V5; high-support review | 497.83 | 133.1 | record | record | unreachable branches; visible faces | UNKNOWN |
| `Right_Shells/R_06_LightBand_Front_Right_V5.3mf` | V5; high-support review | 495.73 | 130.6 | record | record | unreachable branches; visible faces | UNKNOWN |
| `Right_Shells/R_07_LightBand_Rear_Left_V5.3mf` | V5; A1/X1C test | 105.16 | 10.7 | record | record | brim ≤7 mm if A1; dowel faces | UNKNOWN |
| `Right_Shells/R_08_LightBand_Rear_RingCarrier_V5_1.3mf` | **V5.1 only until #2** | 409.32 | 131.6 | record | record | wire slot, trough, supports | BLOCKED |
| `Right_Shells/R_09_LightBand_Rear_Right_V5.3mf` | V5; A1/X1C test | 148.86 | 25.8 | record | record | brim ≤7 mm if A1; dowel faces | UNKNOWN |
| `Right_Shells/R_10_Wrist_Left_V5_1.3mf` | V5.1; 181 × 225 mm footprint | 285.28 | 29.5 | record | record | X1C keep-outs; handle socket | UNKNOWN |
| `Right_Shells/R_11_Wrist_Right_V5_1.3mf` | V5.1; 181 × 225 mm footprint | 289.28 | 33.4 | record | record | X1C keep-outs; handle socket | UNKNOWN |
| `Right_Shells/R_12_Knuckles_Left_V5_1.3mf` | V5.1; T2 prerequisite | 491.63 | 108.7 | record | record | unreachable branches; string bore | BLOCKED |
| `Right_Shells/R_13_Knuckles_Right_V5_1.3mf` | V5.1; T2 prerequisite | 475.91 | 102.6 | record | record | unreachable branches; string bore | BLOCKED |
| `Inserts/R_Ring_Light_Cover_translucent.3mf` | V5; #4 | 27.44 | 2.8 | record | record | cover seat / support | UNKNOWN |
| `Inserts/R_Pressure_Gauge_Insert.3mf` | V5; #8 | 49.58 | 9.5 | record | record | removable retention surfaces | UNKNOWN |
| `Inserts/Handle_OnePiece_18p8x250.3mf` | V5; #7; print twice or use rod | 22.74 | 0.3 | record | record | flat orientation / supports | UNKNOWN |
| `Inserts/Dowel_Peg_5p9x30_optional.3mf` | optional V5 | not in light CSV | not in light CSV | record | record | diameter/length | UNKNOWN |
| `Test_Coupons/T2_Knuckle_Slot_Forefinger_Coupon.3mf` | V5; #5 | 121.32 | 16.0 | record | record | horizontal bore support | UNKNOWN |

**Left-side rows:** repeat the same schema with the exact `Left_Shells/L_*` or `Inserts/L_*` path and record #20 normal-fix state. Do not call them mirror-equivalent for slicing until the named, checksum-verified files are present. Electronics concepts are not current canonical slice targets: `Mounts_CONCEPT/mounts_spec.json` defines them, while the actual mount files are governed by #2 and hardware fit.

## 4. Physical-test measurement cards

### T2 finger coupon / string pull — #5

- Part: `Test_Coupons/T2_Knuckle_Slot_Forefinger_Coupon.3mf`; nominal 105 × 115 × 75 mm.
- Measure and record: forefinger core seat/no filing; slot piece seat; bore diameter at entry/mid/exit (modelled **3.4–3.8 mm**, horizontal); cord diameter; pull force, travel, full curl and free return; support blockage and any rework.
- Digital reference only: core running clearance about **0.8–1.8 mm**, slot-piece deepest overlap ≤**0.15 mm**. A prior owner report in `notes/04_Test_Log.md` is not an independently rerun result; it does not clear #5 here.
- PASS requires measured fit, unobstructed/reworked documented bore, repeatable curl/release and evidence photo/video. Any filing or support blockage without controlled re-test is FAIL or UNKNOWN, not PASS.

### Dowel and seam fit — #6

- Parts: `Right_Shells/R_07...`, `R_08...`, `R_09...`; then representative seams across the arm.
- Input: **6 × 30 mm** dowels; sockets nominal **Ø6.4 mm**, approximately 16 mm per side; build record counts **57** sockets/dowels per arm.
- Measure insertion force/fit, depth per side, socket/rod diameter, seam gap/flushness and whether all 07|08|09 faces close without forcing. Record drill/XY compensation if used; no unrecorded enlargement.
- Digital reference is 0.2 mm minimum radial gap and ≥15 mm socket depth, not a physical acceptance. PASS needs dry-fit photos and caliper/depth results for the tested interfaces.

### Handle — #7

- Part: `Inserts/Handle_OnePiece_18p8x250.3mf`, or identify the actual 18–19 mm tube/rod cut to 250 mm; standard PLA/PETG only if printed.
- Measure bar length/diameter, socket entry, engagement each side, rod deflection and load test after 10|11 bond. Digital references: Ø18.8 × 250 mm bar, Ø19.3 mm sockets, 12.3 mm engagement/side, 0.25 mm radial gap, 6.1–8.6 mm wall behind socket; computed floor-to-floor is 251.0 mm and a 249 mm rod was recommended for the printed stack.
- PASS requires both sockets fully engaged, no crack/slip, and a documented load test of at least 3× expected assembled gauntlet weight. Do not perform the load test on an unbonded or unsafe assembly.

### Ring / cover / gauge — #4 and #8

- Parts: `R_07`, `R_08` current approved revision, `R_09`, `Inserts/R_Ring_Light_Cover_translucent.3mf`, `Inserts/R_Pressure_Gauge_Insert.3mf`.
- Measure trough width (**CAD 27.1 mm**) and wall height/depth (about **13.0–13.3 mm**); measure actual strip width/thickness and circumference. Seat **50 LEDs** only if the selected strip/profile calls for the V5.2 7.2 mm × 2.2 mm strip; otherwise record the alternate configuration.
- Check strip and wires through the notch, cover fully seated, gauge/cap removable by hand, halo, 24-hour retention and dead pixels. Digital V5.2 references are 5.56 mm clearance below cover, 4.0 mm V5.2 wire-link sphere and 0 mm model interference; these are not physical PASS criteria.
- For #8, record owner decision: gauge bonded to cover plus 2–3 removable putty dots, or approved new latch geometry. A magnet-pocket approach is historical and rejected in the issue description unless redesigned.

### Electronics and physical access

- Record actual strip identity and measured dimensions. The hardware note records BTF `HD-5V-2020-160-W-IP30`, 5 mm PCB, **91 LEDs/arm target (55 ring + 36 hand)**; V5.2 simulation targets **83 pixels (50 + 33)** on 7.2 mm/144 LEDs/m. This mismatch is **BLOCKED** until an owner-selected sample is measured against the channel.
- Record controller clearance against the documented Adafruit 6160 envelope **31.6 × 19.8 × 7.3 mm**, button dimensions (documented 12 × 12 × 7 mm nominal, 13.4 mm over legs, 14.64 mm over tabs), wiring gauge, connector, fuse and battery/power access.
- Verify no battery is trapped against skin, no permanent electronics cavity is cut before owner approval, and the sled is reachable after assembly. `Mounts_CONCEPT/mounts_spec.json` is catalogue-based, not a hardware fit result.
- PASS requires measured clearance, strain relief, service access and a controlled power/temperature test. Missing hardware, unresolved strip choice or catalogue-only dimensions are BLOCKED/UNKNOWN.

## 5. Status rules and dependency graph

- **PASS:** reproducible evidence exists for the exact revision, printer/material/profile/hardware and measurement; cite file path, date and artifact.
- **FAIL:** the stated acceptance criterion is measured and not met, or a required geometry/fit/safety condition is contradicted by evidence.
- **UNKNOWN:** not run, incomplete evidence, computed-only result, owner report not independently rerun, or tool output lacks the required input identity.
- **BLOCKED:** execution cannot validly begin or be accepted because a dependency/input is unresolved. Current blockers: #2 for V5.2 shell 08; #20 for left inserts; #21 for named object/operator traceability; T2 before #3 shell 12/13; selected electronics/strip hardware before #4/#8 electronics acceptance.
- Never promote UNKNOWN/BLOCKED to PASS from a surrogate slice, CAD simulation, nominal bed envelope, screenshot, or another agent's summary.

Recommended order: resolve asset dependencies #2/#20/#21 and LFS hydration → slice one-row records for #3/#15 → print/measure T2 (#5) → ring/dowel tests (#4/#6) → handle (#7) → gauge retention (#8) → electronics access/fit. Update `notes/04_Test_Log.md` and `docs/RELEASE_GATES.md` with each actual result, then update `HANDOFF.md` and the session log.
