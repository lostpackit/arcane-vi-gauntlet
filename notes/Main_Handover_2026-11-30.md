---
type: handover
from: Claude (Main conversation, claude.ai project "Arcane Gauntlets")
to: next Main agent (possibly Hermes)
date: 2026-11-30
---

# Main role handover (2026-11-30 21:40 CET)

The owner (Erich) may move the **Main / coordinator** role from this Claude conversation to **Hermes**. Everything Main knows is in the repo; this page is the index.

## What Main owns
`HANDOFF.md` (current-state block, open work queue, pending decisions), [[00_Project_Hub]], `AGENTS.md`, [[Conversation_Starters]], deadline/phase plans ([[Deadline_Plan_2026-11-28]] closed; [[V6_Improvements_Start_Here]] current), cross-topic questions, "clean up the vault". Topic files belong to their conversations (Electronics & LEDs, Print queue, Mechanics, Finishing): read them, don't edit them; leave inbox notes in `notes/inbox/` instead.

## Where the project stands
- **Right gauntlet built, worn at the comic con (11-29), did well.** Left arm skipped on 11-27; its shells are partly printed (Print queue note).
- **Phase now: V6 improvements** (R1–R8) from the owner's post-event findings: [[V6_Improvements_Start_Here]], photos `notes/assets/post_con_2026-11-30/`, issues #22–#28 and #14. Design work belongs to **Mechanics**. Nothing designed yet.
- **Next owner action:** measure one finger, band post-to-post, straight and fully bent; choose the new band (owner wants black; Main suggested a black NBR O-ring assortment vs thicker latex; the con band was black silicone 12 × 4 × 0.6 mm and too weak). Then Mechanics checks the model against the measurement and designs R1 + R2 first.
- **Still waiting on the owner:** answers in the V6 note (snaps vs M2 screws/magnets, PTFE tube size, retrofit vs reprint, left gauntlet still wanted, next event date); LFS uploads in HANDOFF "Owner upload needed" (Copilot does them; verify each file against its SHA-256 manifest after push).

## How this owner works (keep doing this)
- No CAD/geometry change without his approval of the specific design; never claim a print, fit, test or purchase that did not happen; label computed results as computed.
- **Amazon short links (amzn.eu) and Amazon product pages cannot be fetched** (robots): ask for a screenshot or the product title, and say plainly when a page could not be opened.
- "Update the vault" = update HANDOFF, the topic note, Decision/Test logs and a session note, commit, push. "Update yourself" = sync from GitHub, read what other conversations pushed, merge inbox notes addressed to Main, refresh HANDOFF/Hub/plan. Keep HANDOFF under ~120 lines (archive older entries verbatim in `notes/handoff_archive/`).
- He works with several AIs: GitHub Copilot syncs and uploads large files (Git LFS); topic chats each own their files; images he sends in one chat are invisible to the others, so copy them into `notes/assets/` when another topic needs them.
- Prefers short, plain answers; German Amazon; Bambu X1C + A1 Mini; SUNLU black PLA, 3 walls, 3 % infill for shells.

## Lessons from this phase
- **Check part handedness before designing an interface.** Main's V5.3 thumb joint used the left-hand stock thumb base on the right arm (caught by Mechanics, V5.5). Mirror-test any stock part before fitting it.
- Exported 3MF object names must be set (an early batch showed as `geometry_0` in Bambu Studio); mirrored meshes must keep outward normals (an early left-insert batch was inside-out).
- Surrogate slicer times (PrusaSlicer) ran about 2× the owner's Bambu Studio estimates; ask for a Bambu number early.

## Session record
Main's dated log: `notes/sessions/2026-11-22_claude_main.md`. Older Claude work: `notes/sessions/2026-11-14…2026-11-21`.
