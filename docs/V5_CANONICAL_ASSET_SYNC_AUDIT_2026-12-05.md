# V5 canonical asset synchronization audit — issues #2, #20, #21

**Audit date:** 2026-12-05 UTC  
**Repository:** [`lostpackit/arcane-vi-gauntlet`](https://github.com/lostpackit/arcane-vi-gauntlet)  
**Audited commit:** `73c6a7d` (`main`, clean after `git fetch origin`)  
**Audit branch:** `audit/v5-canonical-assets-2026-12-05`  
**Status:** **BLOCKED — owner-supplied packages are absent; no asset replacement was performed.**

## Executive result

The clone contains the existing V5/V5.1 draft pointers and manifests, but none of the owner-delivered replacement ZIPs named by issues #2, #20, and #21. The Git LFS client is not installed in this environment, so the repository contains pointer files rather than hydrated CAD payloads. Manifest hashes and pointer OIDs can be compared; they are **not** a substitute for downloading and hashing the actual 3MF payloads.

No production branch or `main` was modified. Because the required packages are not present, no synchronization commit or PR was prepared.

## Evidence index

- Project handoff and owner upload checklist: [`HANDOFF.md`](../HANDOFF.md), especially the V5 package list and superseded-assets warning.
- Asset inventory and prior transfer claims: [`docs/ASSET_MAP.md`](ASSET_MAP.md), V5 sections.
- Canonical draft README and package history: [`releases/v5/Vi_Gauntlet_X1C_V5_Draft/README_V5_DRAFT.md`](../releases/v5/Vi_Gauntlet_X1C_V5_Draft/README_V5_DRAFT.md), sections “Current print set”, “V5.2”, “V5.3”, “V5.4”, and “V5.5”.
- [Issue #2 — upload V5.2 files and retire shell 08](https://github.com/lostpackit/arcane-vi-gauntlet/issues/2): OPEN.
- [Issue #20 — upload fixed left inserts](https://github.com/lostpackit/arcane-vi-gauntlet/issues/20): OPEN.
- [Issue #21 — named 3MF objects](https://github.com/lostpackit/arcane-vi-gauntlet/issues/21): OPEN.

## Active versus superseded counts

Counts below are tracked path counts from the audited clone, not claims that LFS payloads are hydrated.

| Area | Files present | Exact path / interpretation |
|---|---:|---|
| Canonical active right shells | 13 | `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Right_Shells/`; shell 08 is currently `_V5_1` because V5.2 is missing |
| Canonical active left shells | 13 | `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Left_Shells/`; shell 08 is currently `_V5_1` because V5.2 is missing |
| **Active shell total** | **26** | One file per shell per arm in the current folders |
| Superseded right shells | 5 | `.../Superseded_V5_DO_NOT_PRINT/Right_Shells/`: old V5 shells 08, 10, 11, 12, 13 |
| Superseded left shells | 5 | `.../Superseded_V5_DO_NOT_PRINT/Left_Shells/`: old V5 shells 08, 10, 11, 12, 13 |
| **Superseded shell total** | **10** | README in the superseded directory is additional documentation, not a CAD file |
| V5 base manifest rows | 33 | `V5_SHA256_MANIFEST.txt`; includes 23 active V5-era rows plus 10 superseded shell rows |
| V5.1 addition manifest rows | 16 | `V5_1_SHA256_MANIFEST.txt`; five revised shell numbers per arm plus six inserts |
| V5.2 replacement rows | 4 expected / 0 present | `V5_2_SHA256_MANIFEST.txt`; two shell 08 files plus two mount concepts |
| V5.4 spare-match rows | 3 expected / 0 present | `V5_4_Spare_Twins/V5_4_SHA256_MANIFEST.txt` |
| V5.5 thumb-fix rows | 2 expected / 0 present | `V5_5_Thumb_Fix/V5_5_SHA256_MANIFEST.txt` |

The root `Vi_Gauntlet_V5_Print_Pack/` is a backup print-pack folder, not the canonical release path. Its manifest has 42 rows, but it does not prove that the named replacement ZIP has been supplied.

## Explicit BLOCKED package/file matrix

### BLOCKED — issue #2: V5.2 shell 08 and mount concepts

**Owner package:** `Repo_Upload_Issues_2_and_20.zip` (owner comment says it was delivered outside GitHub; it is not in this clone).  
**Issue:** [#2](https://github.com/lostpackit/arcane-vi-gauntlet/issues/2).  
**Expected manifest:** `releases/v5/Vi_Gauntlet_X1C_V5_Draft/V5_2_SHA256_MANIFEST.txt`.

Missing package members and exact target paths:

1. `R_08_LightBand_Rear_RingCarrier_V5_2.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Right_Shells/`
2. `L_08_LightBand_Rear_RingCarrier_V5_2.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Left_Shells/`
3. `Button_Pod_Handle_Clip_2x_12mm_tact_CONCEPT.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Mounts_CONCEPT/`
4. `Electronics_Sled_80x45_CONCEPT.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Mounts_CONCEPT/`

Required follow-up after the owner package is supplied: move the existing `Right_Shells/R_08_LightBand_Rear_RingCarrier_V5_1.3mf` and `Left_Shells/L_08_LightBand_Rear_RingCarrier_V5_1.3mf` into `Superseded_V5_DO_NOT_PRINT/{Right_Shells,Left_Shells}/`, then update the relevant manifest paths. Do not copy or fabricate the four missing payloads.

### BLOCKED — issue #20: corrected left inserts

**Owner package:** `L_Inserts_Normals_Fix.zip` (also referenced as part of `Repo_Upload_Issues_2_and_20.zip`; not in this clone).  
**Issue:** [#20](https://github.com/lostpackit/arcane-vi-gauntlet/issues/20).  
**Expected manifest:** `releases/v5/Vi_Gauntlet_X1C_V5_Draft/L_INSERTS_NORMALS_FIX_SHA256.txt`.

Missing corrected payloads and exact target paths:

- `L_Crystal_translucent.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/Inserts/`
- `L_Hand_Lens_A_translucent_81mm.3mf` → same `Inserts/`
- `L_Hand_Lens_B_translucent_46mm.3mf` → same `Inserts/`
- `L_Pressure_Gauge_Insert.3mf` → same `Inserts/`
- `L_Ring_Light_Cover_translucent.3mf` → same `Inserts/`

The current left-insert pointer OIDs match the ordinary V5.1 manifest, not the five fix-manifest hashes. That mismatch is expected while the owner package is absent; it is not permission to replace the files with guessed or regenerated contents.

### BLOCKED — issue #21: named V5 print pack

**Owner package:** `Vi_Gauntlet_V5_Print_Pack_named.zip` (delivered 2026-11-21 according to the issue body; not in this clone).  
**Issue:** [#21](https://github.com/lostpackit/arcane-vi-gauntlet/issues/21).

Expected synchronization target:

- Replace the repo-root `Vi_Gauntlet_V5_Print_Pack/` folder with the package folder, preserving the package layout and its `SHA256_MANIFEST.txt`.
- Replace the canonical V5/V5.1/V5.2 payloads under `releases/v5/Vi_Gauntlet_X1C_V5_Draft/` only from the owner package(s), then regenerate/update `V5_SHA256_MANIFEST.txt`, `V5_1_SHA256_MANIFEST.txt`, and `V5_2_SHA256_MANIFEST.txt` from the exact installed payloads.
- Verify every 3MF's internal object name is its file stem, rather than `geometry_0`.

No named package contents are available to inspect, so no replacement or manifest regeneration was performed.

### BLOCKED — related owner-supplied V5 packages documented in the handoff

These are not present either and must not be inferred from manifests:

- `V5_4_Left_Arm_Spare_Match_v2.zip` → its three `*_SPAREMATCH.3mf` files into `releases/v5/Vi_Gauntlet_X1C_V5_Draft/V5_4_Spare_Twins/`.
- Optional `V5_5` thumb files → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/V5_5_Thumb_Fix/`.
- Button pod v2 and the board sled/cover owner files → `electronics/concepts/2026-11-22_controller_placement_option_A/print/`.

These remain separate from the #2/#20/#21 acceptance set, but the absence was recorded because this audit covers all active/superseded V5 synchronization paths.

## Reproducible verification commands

Run from the canonical release directory after the owner has supplied and installed the packages:

```bash
cd releases/v5/Vi_Gauntlet_X1C_V5_Draft
sha256sum -c V5_SHA256_MANIFEST.txt
sha256sum -c V5_1_SHA256_MANIFEST.txt
sha256sum -c V5_2_SHA256_MANIFEST.txt
sha256sum -c L_INSERTS_NORMALS_FIX_SHA256.txt
(cd V5_4_Spare_Twins && sha256sum -c V5_4_SHA256_MANIFEST.txt)
(cd V5_5_Thumb_Fix && sha256sum -c V5_5_SHA256_MANIFEST.txt)
```

For Git LFS object and payload verification:

```bash
git lfs install
git lfs fetch --all origin
git lfs checkout
git lfs ls-files -l
# Confirm a tracked path is an LFS pointer before hydration:
git cat-file -p HEAD:releases/v5/Vi_Gauntlet_X1C_V5_Draft/Right_Shells/R_08_LightBand_Rear_RingCarrier_V5_1.3mf
# After checkout, compare the actual payload, not the pointer text:
sha256sum releases/v5/Vi_Gauntlet_X1C_V5_Draft/Right_Shells/R_08_LightBand_Rear_RingCarrier_V5_1.3mf
```

The LFS pointer's `oid sha256:` must equal the corresponding manifest hash, and the hydrated file's `sha256sum` must independently equal that same hash. This audit could only perform the pointer comparison because `git lfs` is not installed and the CAD files were not hydrated.

### Object-name verification for issue #21

A 3MF is a ZIP. After LFS hydration, verify every model's `3D/3dmodel.model` XML object name against the file stem; do not rely on the filename alone:

```bash
python3 - <<'PY'
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET

root = Path('releases/v5/Vi_Gauntlet_X1C_V5_Draft')
files = sorted(root.rglob('*.3mf'))
for path in files:
    with ZipFile(path) as z:
        model_name = next(n for n in z.namelist() if n.lower() == '3d/3dmodel.model')
        xml = ET.fromstring(z.read(model_name))
    objects = [e for e in xml.iter() if e.tag.rsplit('}', 1)[-1] == 'object']
    names = [e.attrib.get('name') for e in objects]
    expected = path.stem
    if expected not in names or any(n == 'geometry_0' for n in names):
        raise SystemExit(f'FAIL {path}: expected {expected!r}, objects={names!r}')
    print(f'OK {path}: {names!r}')
print(f'checked {len(files)} hydrated 3MF files')
PY
```

This command must be run only after the owner package has been installed and LFS payloads are hydrated. On the current clone, it cannot produce valid model-object evidence because the tracked `.3mf` paths are three-line LFS pointers.

## Verification conclusion

- **PASS:** repository, branch, issue state, manifests, tracked path inventory, and pointer-to-manifest OID comparisons were inspected.
- **UNKNOWN:** hydrated LFS payload bytes and internal 3MF object names; Git LFS CLI is unavailable here.
- **BLOCKED:** all owner package uploads and all asset replacement work. The exact missing packages and target paths are listed above.
- **Not done by design:** no ZIP contents were invented, no replacement 3MF was generated, no `main` change was made, and no production PR was opened.
