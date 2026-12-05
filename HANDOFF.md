---
type: agent-handoff
project: arcane-vi-gauntlet
status: active
updated_date: 2026-12-05
last_agent: Hermes default
sync_state: pushed `c48760e5` (final bookkeeping pending)
tags:
  - handoff
  - agents
  - vi-gauntlet
---

# Cross-agent handoff: READ FIRST

> The authoritative current state for every agent and every AI conversation. Read [AGENTS.md](AGENTS.md) first.
> **Keep this file short (target under 120 lines).** It holds the current state and the last few actions only. Detail goes in `notes/sessions/`; older entries move **verbatim** to `notes/handoff_archive/`. See "Context continuity" in AGENTS.md.

## Start here by topic
| Working on | Read |
|---|---|
| Anything | [Project Hub](notes/00_Project_Hub.md), then this file; **who owns what: [Conversation starters](notes/Conversation_Starters.md)** |
| **Current phase: V6 improvements** | **[V6_Improvements_Start_Here](notes/V6_Improvements_Start_Here.md)** (photos in `notes/assets/post_con_2026-11-30/`) |
| **Taking over Main (e.g. Hermes)** | **[Main handover 2026-11-30](notes/Main_Handover_2026-11-30.md)** |
| Printing V5 parts | **[Print queue to 2026-11-28](notes/Print_Queue_Start_Here.md)**, [Print order](releases/v5/Vi_Gauntlet_X1C_V5_Draft/PRINT_ORDER.md), [Parts inventory](releases/v5/Vi_Gauntlet_X1C_V5_Draft/Inventory/V5_Parts_Inventory.md) |
| Glue-up, paint, final assembly | **[Finishing plan](notes/Finishing_Plan_2026-11-28.md)**, [Finishing Start Here](notes/Finishing_Start_Here.md) |
| LEDs, wiring, WLED, firmware | [LED_Wiring_Start_Here](notes/LED_Wiring_Start_Here.md) |
| Why something was decided | [Decision log](notes/03_Decision_Log.md) |
| What has been tested | [Test log](notes/04_Test_Log.md), [Release gates](docs/RELEASE_GATES.md) |

## Current state (2026-11-30, Main)
- **Comic con done: the right gauntlet was built and worn and did well** (owner, 2026-11-30). The left arm was skipped on 11-27 (Decision Log); its shells are partly printed (see Print queue).
- **Now: V6 improvements** from the owner's post-event findings: [V6_Improvements_Start_Here](notes/V6_Improvements_Start_Here.md) (R1 band posts broke, R2 band replacement access, R3 snap-fit covers + knuckle caps, R4 fingers snap into slots, R5 part numbers, R6 PTFE-ready string paths, R7 thumb = same issues as fingers, R8 stronger black bands). Issues #22–#28, #14. Photos: `notes/assets/post_con_2026-11-30/`. Design work belongs to **Mechanics**; nothing designed yet; owner questions listed in the backlog note.
- Earlier detail (deadline build, electronics, finishing) is in the archived entries and the topic Start Here notes; V4 stays NO-GO.

## Open work queue (GitHub issues)
- **Owner upload needed (checklist 2026-11-25, Main).** Use Git LFS (`.gitattributes` covers 3MF). Verify every file against the named manifest after push. Do **not** commit the local deletion of root `README.md`.
  1. `Vi_Gauntlet_V5_Print_Pack_named.zip` → replace the repo-root folder `Vi_Gauntlet_V5_Print_Pack/` with the zip's folder (same layout; correct part names #21; fixed left inserts #20; adds `0_Parts_Inventory/`). Check: its `SHA256_MANIFEST.txt`.
  2. `Repo_Upload_Issues_2_and_20.zip` → copy its `releases/` folder over the repo and run the two `git mv` lines in its `UPLOAD_STEPS.md` (R/L_08 V5_2 + mount concepts #2, fixed left inserts #20, retire R/L_08 V5_1). Check: `V5_2_SHA256_MANIFEST.txt`, `L_INSERTS_NORMALS_FIX_SHA256.txt`.
  3. `V5_4_Left_Arm_Spare_Match_v2.zip` (not the first version) → its three `*_SPAREMATCH.3mf` into `releases/v5/Vi_Gauntlet_X1C_V5_Draft/V5_4_Spare_Twins/`. Check: `V5_4_Spare_Twins/V5_4_SHA256_MANIFEST.txt`.
  4. Button pod v2 → `electronics/concepts/2026-11-22_controller_placement_option_A/print/`: `Button_Pod_v2_HUAZIZ_for_18p0_beech_rod.3mf` (sha256 7425796004f8b14a396e2a5766327ba33556f17445459482982151da1e913e04, the one in use) and optionally `..._for_18p8_printed_handle.3mf` (3f067b0a2a6a792a52ef75ada5a1e22c3fb7df476628ec5d2d095cd0cf514148). Plus the Electronics conversation's sled R/L + vented cover 3MFs (that conversation has their names).
  4b. Board sled + cover (Claude Electronics, 2026-11-26, delivered in chat) → same `print/` folder: `Sled_Right_Arm_M2_CONCEPT.3mf` (sha256 5c67b087bd2af200…), `Sled_Left_Arm_M2_CONCEPT.3mf` (sha256 4703d322c064471a…), `Board_Cover_vented_mic_both_arms_v3_1.3mf` (sha256 648b232a1bdd6a2a…).
  5. Optional: V5.5 clean thumb-base reprints `R_Thumb_Base_V5_5_mirrored.3mf`, `L_Thumb_Base_V5_5_stock.3mf` → `releases/v5/Vi_Gauntlet_X1C_V5_Draft/V5_5_Thumb_Fix/` (Mechanics conversation delivered them; check `V5_5_SHA256_MANIFEST.txt`).
  - Done: V5.3 thumb package (Copilot 2026-11-25, `/V5_3_Thumb_Joint/`, verified) **but V5.3 is withdrawn**; keep for history. Superseded, do not upload: `V5_4_Left_Arm_Spare_Match.zip` (v1), `L_Inserts_Normals_Fix.zip`, `V5_2_changed_files.zip`, `Vi_Gauntlet_V5_Print_Pack.zip` (unnamed).
- Print/fit: #4 ring fit with real strip, #5 finger string pull, #6 dowel fit, #7 handle, #8 gauge/cover retention, #14 thumb route, #15 supports, #16 centre seam.
- Electronics: #9 mounts vs hardware (pods printed + fitted on beech rods, final; sled v3 R/L + cover v3.1 printing next), #10 controller pin map, #11 WLED on device, #12 firmware build, #13 current/temperature.
- Bambu Studio slice: #3.

## Pending owner decisions
- **V6 (see the V6 note):** measure one finger (band post-to-post, straight and fully bent); choose the stronger black band; snaps only or M2 screws/magnets where snaps are weak; PTFE tube size; retrofit existing parts or reprint as V6; is the left gauntlet still wanted; next event date.
- Superseded 11-30: button LEDs (dropped 11-28), 0.6 mm nozzle / left-arm fallback (deadline passed), part labelling (now V6 R5), lens undersides (cosmetic, as printed).

## Latest actions (newest first; one short entry each)
### 2026-12-05 13:10 UTC, Hermes default
- Final audit bookkeeping pushed and verified: branch remote `c48760e5d7b22749c0bd40e75f14cc0c156e8b40`; worktree clean; `main` untouched. Owner packages and LFS payloads remain BLOCKED.
- Files: report + session note + handoff. Sync: PUSHED `c48760e5` (final bookkeeping pending).

### 2026-12-05 13:08 UTC, Hermes default
- Final bookkeeping verified after push: audit branch remote is `715fed1d613657e5ac141d1249bb7939ebffbe89`; worktree clean; `main` untouched. Owner packages/LFS payloads remain BLOCKED.
- Files: report + session note + handoff. Sync: PUSHED `715fed1d` (final session bookkeeping pending).

### 2026-12-05 13:06 UTC, Hermes default
- Committed report, handoff, and session note and pushed non-production branch `audit/v5-canonical-assets-2026-12-05`; remote ref verified at `156057b9d7f0251e6caedd48f594c14b3ef4be92`. `main` untouched. No PR opened because required owner packages are absent.
- Files: `docs/V5_CANONICAL_ASSET_SYNC_AUDIT_2026-12-05.md`, `notes/sessions/2026-12-05_default_v5-canonical-assets.md`, `HANDOFF.md`. Sync: PUSHED `156057b9` (final bookkeeping update pending).

### 2026-12-05 13:04 UTC, Hermes default
- `git diff --check` passed; only intended report, session note, and handoff files are present on `audit/v5-canonical-assets-2026-12-05`. Acceptance sections and explicit BLOCKED entries verified.
- Sync: LOCAL (ready to commit/push audit branch).

### 2026-12-05 13:02 UTC, Hermes default
- Wrote `docs/V5_CANONICAL_ASSET_SYNC_AUDIT_2026-12-05.md` on the non-production audit branch. It lists missing packages/files and targets, active/superseded counts, manifest/LFS commands, object-name verification, and explicit BLOCKED states; no CAD payload was changed.
- Sync: LOCAL (uncommitted; nested manifest command correction pending).

### 2026-12-05 12:57 UTC, Hermes default
- Created non-production branch `audit/v5-canonical-assets-2026-12-05` from clean `main` for the report. No production paths or assets changed.
- Files: none yet. Sync: LOCAL (branch not pushed).

### 2026-12-05 12:55 UTC, Hermes default
- Read V5/V5.1/V5.2/V5.4/V5.5/L_INSERTS manifests and queried GitHub issues #2/#20/#21. All three issues are OPEN; owner ZIPs are not in the clone. Representative LFS OID matches its manifest hash, but payload is not hydrated.
- Files: `notes/sessions/2026-12-05_default_v5-canonical-assets.md`. Sync: LOCAL (audit in progress).

### 2026-12-05 12:52 UTC, Hermes default
- Enumerated V5/V5.1/superseded paths and manifests for issues #2/#20/#21. Only historical V3 ZIP is tracked; owner-requested packages are absent. Active V5.1 has 13 right + 13 left shells; superseded has 5 + 5 shell files. CAD paths are LFS-managed; CLI unavailable, so hydration remains unverified.
- Files: `notes/sessions/2026-12-05_default_v5-canonical-assets.md`. Sync: LOCAL (audit in progress).

### 2026-12-05 12:50 UTC, Hermes default
- Started audit for V5 canonical asset synchronization covering issues #2, #20, and #21. Clone is clean at `73c6a7d`; required docs read. Git LFS CLI is unavailable, so pointer/manifest evidence must be inspected without claiming hydrated objects. Owner-upload packages remain unproven and are BLOCKED until supplied.
- Files: `notes/sessions/2026-12-05_default_v5-canonical-assets.md`. Sync: LOCAL (audit in progress).

### 2026-11-30 21:40 CET, Claude (Main)
- Owner may move Main to Hermes: wrote **`notes/Main_Handover_2026-11-30.md`** (ownership, status, next owner actions, how the owner works, lessons), refreshed HANDOFF topic table + pending decisions (stale items superseded), Conversation_Starters Main row/prompt for the V6 phase, Hub link. Claude project memory updated.
- Sync: PUSHED (see git log).

### 2026-11-30 20:15 CET, Claude (Main)
- Owner V6 clarifications recorded (Decision Log, V6 note, issues): R7 thumb = same as fingers; R1 reinforce posts; R3 tight snap covers for string repair; R4 swap at a con; new R8 stronger black bands (#28).
- Sync: PUSHED (see git log).

### 2026-11-30 20:15 CET, Claude (Main)
- Owner: gauntlets worn at the comic con, did well; post-event findings recorded (Test Log, Decision Log), photos added, V6 backlog note + issues #22–#27 (and #14 comment). Next: owner answers, then Mechanics designs R1+R2 first.
- Sync: PUSHED (see git log).

### 2026-11-27 20:45 CET, Claude (Finishing conversation)
- Owner (evening, ~4 h left): right arm only. Reported: final two-half join glued and drying, thumb joint glued, finger rubber bands (black) tested and pull the finger straight, finger shells 2 coats blue cured, body primer coat 1. Forgot to mount the sled before the final join; owner thinks the cuff opening is big enough to reach the ceiling spot (not tested).
- Owner decisions: sled glued with epoxy (UHU Plus Schnellfest, Claude proposal accepted; vault had Poly Max) on **Sat morning**, after the blue paint; finger gold + finger epoxy assembly Sat; LED wiring tonight takes priority over finger gold. Matte-white groove still not confirmed by owner. Computed only; nothing here is a fit test.
- Files: Finishing Start Here, Decision Log, Test Log, session note. Sync: see git log.

### 2026-11-27 09:28 UTC, Copilot SDK (original finger reference)
- Owner supplied the original 3MF and specified that only its fingers remain correct for this project; use it as a finger reference, not as the current gauntlet design. Supplied file and tracked `originals/Vi Gauntlet 3mf Project File.3mf` match exactly: 192,851,495 bytes, SHA-256 `07f60e694fd7db847d10357d4fffd24a59badcdc783af3107d92cf3618aed288`. Independent remote LFS readback matched; temporary cache removed. Project README, asset map, hub and decision log updated in commit `1d62bcf`. Diff check passed, link target exists, LFS count 190; no CAD or release gates changed. Sync: remote main verified at `6ae6f4f` (2026-11-27 09:31 UTC); this handoff update accompanies the final checkpoint. Next: follow existing physical-test blockers.

### 2026-11-27 11:00 CET, Claude (Finishing conversation)
- Owner skipping the left arm; right arm: thumb joint and final join glue today, fingers painted and shells glued on after. Read the finger design from the project 3MF: parts list + sort guide in [notes/Finishing_Finger_Parts_List.md](notes/Finishing_Finger_Parts_List.md) (37 parts: 5 bodies + 32 shells; knuckle caps are built into the body, owner 11-27). Computed only; shell assembly unconfirmed until dry fit.
- Sync: PUSHED (see git log).

### 2026-11-26 14:40 CET, Claude (Electronics & LEDs)
- Owner printing the board sled: re-exported Sled R/L (unchanged v3) + new **cover v3.1** with two 3 mm mic sound holes; 3MFs delivered in chat (LFS, owner/Copilot upload). Print README updated.
- Sync: PUSHED (see git log).

### 2026-11-26 07:20 CET, Claude (Electronics & LEDs)
- Onboard mic PASS (owner clap test). WLED presets **v4**: +5 Misfit Toys, +6 Playground (sound-reactive, stencil over dim base, IDs checked in v16.0.1 source); Next look 1 → 6. Not yet tried on the board.
- Sync: PUSHED (see git log).

### 2026-11-25 02:35 CET, Claude (Main sweep)
- Scheduled sweep: one new commit (Finishing right-arm glue-up guide, rod 249 mm). Linked the guide in the topic table and Deadline plan; rod length in Current state. Archived older entries verbatim. Mechanics inbox note still waits for Print queue. No new owner decisions for memory.
- Sync: PUSHED (see git log).

### 2026-11-25 01:55 CET, Claude (Main)
- Merged the Main part of the Mechanics inbox note (thumb V5.3 withdrawn; the error was Main's V5.3 build using the left-hand stock base on the right arm). Deadline plan v2 and Current state updated: L_13 = V5_1, thumb joint = key + epoxy after a wire test; V5.5 reprints added to the upload checklist. Inbox note left for Print queue (marked Main-merged). Claude project memory updated.
- Sync: PUSHED (see git log).

### 2026-11-25 01:50 CET, Claude (Mechanics)
- **Thumb V5.3 WITHDRAWN.** The stock Thumb_Base is the LEFT-hand part (mirror fit 0.013 mm); V5.3 forced it onto the right arm. The correct-hand base keys into the existing V5_1 square pocket, so no socket or dowel is needed. **Print `L_13_Knuckles_Right_V5_1`, not V5_3.** Printed V5.3 bases are swapped (`L_` = right arm), plug the stray hole. Printed R_13 V5_3 is usable (pocket intact). Files: `releases/v5/.../V5_5_Thumb_Fix/`; inbox note for Print queue and Main. **Owner upload needed:** `R/L_Thumb_Base_V5_5` 3MFs (optional reprints).
- Sync: PUSHED (see git log).

### 2026-11-25 03:00 CET, Claude (Finishing conversation)
- Wrote the right-arm glue-up guide [notes/Finishing_Assembly_Guide_Right_Arm.md](notes/Finishing_Assembly_Guide_Right_Arm.md) (+ PDF sent to owner): 4 rounds, 57 dowels, figures. **Beech rod 249 mm** (computed socket floor-to-floor 251.0; owner re-measures). Stages 5 and 9 (knuckles) wait for finger string test and thumb joint. Sled and wires before stages 7 and 10. Nothing glued or fitted yet.
- Sync: PUSHED (see git log).


Older entries: [snapshot 2026-11-22](notes/handoff_archive/HANDOFF_SNAPSHOT_2026-11-22.md), [snapshot 2026-11-21](notes/handoff_archive/HANDOFF_SNAPSHOT_2026-11-21.md), [archive 2026-11](notes/handoff_archive/HANDOFF_ARCHIVE_2026-11.md).

## Entry template
```markdown
### YYYY-MM-DD HH:MM, <agent>
- Action / result (PASS / FAIL / UNKNOWN / BLOCKED, with facts):
- Files / evidence:
- Next:
- Sync: LOCAL / PUSHED <sha> / UNSYNCED <reason>
```
