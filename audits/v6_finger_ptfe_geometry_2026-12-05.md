# V6 finger geometry / PTFE evidence report — 2026-12-05

## Scope and truth status

This is a **model-derived digital inspection**, not physical validation or release approval. The repository clone did not include the Git-LFS client, so the tracked CAD pointers were hydrated reproducibly from the repository's GitHub LFS media URLs into `scratch/hydrated/` for inspection; the tracked files themselves were not replaced. The original owner-supplied 3MF was hydrated to `/root/.hermes/cache/scratch/Vi_Gauntlet_3mf.3mf`.

## Exact inputs and hashes

| Model | Bytes | SHA-256 |
|---|---:|---|
| `originals/Vi Gauntlet 3mf Project File.3mf` (hydrated cache) | 192,851,495 | `07f60e694fd7db847d10357d4fffd24a59badcdc783af3107d92cf3618aed288` |
| `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Right_Shells/R_13_Knuckles_Right_V5_1.3mf` (hydrated cache) | 4,939,700 | `3acaa6f7f632e11f286854e12a60935d0316cf626fd35f3eef89cff70f4058cc` |
| `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Left_Shells/L_13_Knuckles_Right_V5_1.3mf` (hydrated cache) | 4,937,717 | `b5518719186a2485371a7677cf6e846a190dd3f652292bdb3ec6ac7923c94bd0` |

The tracked original pointer declares the first hash and size; the two V5 paths are the current V5.1 shell paths. The script records the absolute hydrated paths in its JSON output and can be rerun against any equivalent hydrated files.

## Measurements

### Finger / band-post geometry

The supplied original 3MF contains static meshes only. It does not expose a bend angle, hinge transform, or labelled band-post centre datums. Therefore a straight-versus-fully-bent **post-centre spacing cannot be numerically extracted without inventing landmarks or a pose**:

| Variant | Straight spacing | Fully bent spacing | Model evidence |
|---|---:|---:|---|
| Forefinger | UNKNOWN | UNKNOWN | Static source; no post datum / bend parameter |
| Middle finger | UNKNOWN | UNKNOWN | Static source; no post datum / bend parameter |
| Ring finger | UNKNOWN | UNKNOWN | Static source; no post datum / bend parameter |
| Little finger | UNKNOWN | UNKNOWN | Static source; no post datum / bend parameter |
| Thumb | UNKNOWN | UNKNOWN | Static source; no post datum / bend parameter |

Useful reproducible extents, **not post spacing**, from the source mesh include the small forefinger-knot mesh at 23.140 × 31.794 × 20.048 mm and the four source `Fingers_Base` meshes at approximately 47.82 × 35.33–35.41 × 94.176 mm. These extents must not be presented as centre spacing. Physical gate remains UNKNOWN.

### Current string bores / slots and paths

The existing repository audit/build evidence reports four current finger string routes with modelled bore diameters **3.4–3.8 mm**; the minimum is therefore **3.4 mm**. The documented central corridor uses reference assembly coordinates near **X = 194, 202.5, 211, 219.5, 228 mm; Y = 130 mm; Z ≈ 70–470 mm**. These are assembly coordinates, not print-bed coordinates. The current model evidence does not provide a complete per-finger centreline/path-length table.

For the thumb, no confirmed thumb bore is identified in the audit. The V5.5 note records a candidate slanted opening beside the shell-13 key pocket measuring approximately **3.8 × 5.4 mm**, but explicitly requires a 1 mm wire test. That candidate is not a validated route.

### V6 PTFE clearance requirement

Assumption authorised by owner: Bowden PTFE **4.0 mm OD × 2.0 mm ID**. Engineering allowance used here: **0.15 mm radial clearance**, or **0.30 mm diametral**. Consequently:

- Minimum nominal circular opening: `4.00 + 2×0.15 = 4.30 mm`.
- Recommended V6 design target: **≥4.30 mm clear diameter**, with local print/process tolerance and bend friction assessed separately.
- Existing documented 3.4–3.8 mm bores are undersized by **0.50–0.90 mm** relative to the 4.30 mm target; they cannot be claimed PTFE-ready from model evidence alone.
- A rectangular/slot route must provide at least 4.30 mm clear width at its narrowest point, with no seam, support scar, adhesive, or bend-radius interference. The 2.0 mm ID is irrelevant to the external clearance calculation but remains the tendon passage.

### Thumb route / handedness

The available V5.1 shell models are `R_13_Knuckles_Right_V5_1` and `L_13_Knuckles_Right_V5_1`; both hydrated meshes have the same envelope **200.117 × 199.044 × 157.705 mm**. The repository's V5.5 note identifies the right-arm thumb base/key relationship and warns that V5.3 thumb bases were handed incorrectly; the stock thumb base is the left-hand part and the correct-hand base keys into the existing V5.1 square pocket. The candidate shell-13 bore is the **3.8 × 5.4 mm** slanted opening beside that key pocket. Route status: **candidate only; physical wire confirmation UNKNOWN**.

## Verification

From repository root:

```bash
python3 tools/measure_v6_finger_ptfe.py \
  --original /path/to/hydrated/Vi_Gauntlet_3mf.3mf \
  --shell /path/to/hydrated/R_13_Knuckles_Right_V5_1.3mf \
  --shell /path/to/hydrated/L_13_Knuckles_Right_V5_1.3mf \
  --out /tmp/v6_measurements.json
sha256sum /path/to/hydrated/*.3mf
python3 -m py_compile tools/measure_v6_finger_ptfe.py
```

The script uses only Python standard-library XML/ZIP parsing, computes SHA-256 and byte counts, enumerates mesh vertex bboxes, and emits the 4.30 mm clearance calculation plus explicit UNKNOWN gates. No physical print, fit, bend-cycle, string-travel, friction, or PTFE insertion test was performed.
