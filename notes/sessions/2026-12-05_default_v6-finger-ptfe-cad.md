# Session — V6 finger/PTFE CAD evidence — 2026-12-05

## Actions and outcomes

- Cloned `lostpackit/arcane-vi-gauntlet`, fetched origin, and created branch `evidence/v6-finger-ptfe-2026-12-05` from `origin/v6-owner-input-gate`.
- Read mandatory project handoff, asset map, release gates, sync protocol, and V6 Start Here note.
- Found Git-LFS client unavailable in the environment. Hydrated exact repository LFS media for the owner original 3MF and current R/L V5.1 shell 13 models into ignored `scratch/hydrated/`; verified hashes against the tracked original pointer and recorded shell hashes.
- Added `tools/measure_v6_finger_ptfe.py`, a standard-library-only parser that computes SHA-256, byte counts, 3MF mesh bboxes, PTFE clearance, and explicit unknown gates. Executed it successfully, producing `scratch/v6_measurements.json`.
- Added `audits/v6_finger_ptfe_geometry_2026-12-05.md` with exact inputs, numerical 4.30 mm design target, documented 3.4–3.8 mm current bore range/path evidence, thumb handedness/candidate route, and the honest result that straight/bent post-centre spacing is not encoded in the static source meshes.

## Verification

- `python3 -m py_compile tools/measure_v6_finger_ptfe.py` PASS.
- Measurement script execution PASS; original mesh object count 76; each hydrated V5.1 shell mesh count 1 and envelope 200.117 × 199.044 × 157.705 mm.
- SHA-256: original `07f60e694fd7db847d10357d4fffd24a59badcdc783af3107d92cf3618aed288`; R shell `3acaa6f7f632e11f286854e12a60935d0316cf626fd35f3eef89cff70f4058cc`; L shell `b5518719186a2485371a7677cf6e846a190dd3f652292bdb3ec6ac7923c94bd0`.

## Gates

- Model-derived PTFE target: 4.30 mm clear diameter using 0.15 mm radial allowance.
- Model-derived current bore range: 3.4–3.8 mm, therefore below target by 0.50–0.90 mm.
- Straight/bent band-post centre spacing: UNKNOWN because static meshes contain no pose parameter or labelled post landmarks; no physical validation claimed.
- Thumb route: candidate 3.8 × 5.4 mm slanted opening beside shell-13 key pocket; physical wire gate UNKNOWN.

## Sync

Files changed: `tools/measure_v6_finger_ptfe.py`, `audits/v6_finger_ptfe_geometry_2026-12-05.md`, this session note, and `HANDOFF.md`. Commit/push pending after handoff update.
