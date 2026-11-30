---
type: start-here
owner_conversation: Main (backlog and sequence); design work: Mechanics
tags: [v6, improvements, post-event, fingers, start-here]
updated: 2026-11-30
---

# V6 improvements after the comic con (owner findings 2026-11-29/30)

The right gauntlet was built and worn at the comic con and did well (owner, 2026-11-30); the left arm was skipped on 11-27. During assembly and overnight after the event the owner found the issues below. Photos with the owner's notes: `notes/assets/post_con_2026-11-30/` (01–05). **Nothing below is designed or tested yet.** Rules unchanged: no CAD change without the owner's approval of the specific design; never claim a test that did not happen.

| # | Owner finding (evidence) | Requirement | Direction to evaluate (not decided) | Issue |
|---|---|---|---|---|
| R1 | **Rubber-band posts at the knuckles popped off** overnight from the stress of the bands with the fingers bent (photo 05, 3 of 4 circled; photo 03) | **Posts reinforced in the design** (owner 11-30), sized for the **stronger bands of R8** under constant load | Metal anchor through a drilled hole (2 mm steel pin, or the owner's M2 × 8 screws) instead of a printed post; or a thicker post with a fillet, printed so the layers run along the post. Interim repair of the current parts possible the same way | #22 |
| R2 | **No clearance under the knuckle** to replace a band on the fingers closest to the fist (photo 04); owner wants **snap-in band replacement** (photo 02) | A band can be swapped without taking the finger or knuckle apart | Removable band carrier/clip that snaps in and out, or anchors moved to where a hook tool can reach | #23 |
| R3 | **Super glue did not hold the finger covers** | Finger covers **and the top knuckle caps** snap-fit in place, removable for adjustment and **string repair**; **tight enough not to come off at a con or while the fingers move** (owner 11-30) | Snap clips/latches between shell pieces (Base_A/B, Middle_A/B, Tip, Detail) and the finger body tabs; knuckle caps the same | #24 |
| R4 | Fingers should be **snap-fit into the finger slots** | Fingers latch into the knuckle slots and **can be swapped at a con if one breaks** (they get knocked around); secure in use, releasable by hand | Latch on the slot `Piece` with a release tab, instead of the 0.15 mm press fit | #25 |
| R5 | **All parts numbered** for assembly | Every printed part carries its ID | Embossed/debossed ID on a hidden face of every part (shells, finger pieces, inserts) | #26 |
| R6 | String **sticks a little** in the slots, depending on the string | String paths take a **glued-in PTFE tube** | Widen string bores/slots to the tube's outer diameter + clearance (current bores 3.3–3.85 mm; 4 × 2 mm PTFE needs about 4.3 mm); confirm the tube size the owner has | #27 |
| R7 | Thumb (photo 01) | **Owner 11-30: the thumb had the same issues as the other fingers, nothing extra.** R1–R6 apply to the thumb too | — | #14 |
| R8 | **Rubber bands too weak** (owner 11-30). **Band used at the con: black silicone rings 12 × 4 × 0.6 mm, pack of 200 (Amazon.de B0H6GG6SYY, title only; page not readable by Claude)** | **Stronger bands; black preferred.** Owner will share the Amazon listings | Band size/strength sets the load for R1 posts and R2 carrier; pick the band first, then size the posts. Options (Main, 11-30, untested): black NBR O-ring assortment; thicker black bands; orthodontic elastics. Test 2–3 strengths on one finger (return vs effort to curl). **Store with fingers straight** so bands aren't stretched overnight | #28 |

## Open questions for the owner
1. R1: a close photo of one broken post (where it snapped) and the band size used.
2. R3/R4/R2: snaps only, or are small screws (M2, owner has them) or magnets acceptable where snaps are weak?
3. R6: which PTFE tube (outer / inner diameter) do you have or want?
4. R8: the band listings (send title or screenshot: amzn.eu short links can't be opened from Claude's side).
5. Retrofit the parts you have where possible, or reprint as V6? Is the left gauntlet still wanted (with V6 fingers)? Any next event or date?

## Band geometry (agreed 2026-11-30)
Owner measures one finger: band post-to-post distance with the finger **straight** and **fully bent**. Mechanics computes the same two numbers from the model (`originals/`, hinge rotation needed for the bent pose) and compares; if they match, the model is trusted for all ten fingers and the posts/carrier are sized from it. The printed fingers differ from the reference in places (knuckle caps built into the body, owner 11-27).

## Sequence (proposal)
1. Interim repair of R1 on the current gauntlets (metal anchors), so they can be worn again.
2. Mechanics designs R1 + R2 together (same area), then R3/R4 (snap features), R6 (bores), R5 (IDs on every exported file), R7.
3. Test print one finger with all changes before printing ten.

Related: [[HANDOFF]] · [[Mechanics_Start_Here]] · [[Finishing_Finger_Parts_List]] · [[03_Decision_Log]] · [[04_Test_Log]]
