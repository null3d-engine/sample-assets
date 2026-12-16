# Scene plan review — round 4 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (round 3 revision), checked against
the six accepted pictures and the method in `references/scene-plan.md`.

## Verdict: PASS — signed off.

No BLOCKER or MAJOR remains. Every round-3 finding is fixed and the only
leftovers are sub-visible tolerances and one stale coordinate in a question
text.

## Round-3 findings — verification

| R3 finding | Verdict | Check |
| --- | --- | --- |
| **MAJOR** `hanging_lantern_work` anchor inside post | **Fixed** | Anchor moved to (-2.8, 2.8, 4.95) on the y=2.8 tie beam underside, inside the brace-free span |x| < 3.15, drop 1.2 -> z ~3.75; 0.8 m outside the reserved aisle; no post (at +/-4.8) or brace contact; row text and E4 updated to (-2.8, 2.8, ~3.75); close to the ev screen position (~-3.1). |
| Minor 1 stale crate coordinates | **Fixed** | Row, conflict table and `rope_coil_right` all at (-4.15, 2.05) / z 0.5 (crate clears post base). |
| Minor 2 `chair_left_2` overlapped `tub_left` | **Fixed** | Moved to (5.75, -7.9) yaw 25; footprint ~x 5.42..6.08, y -8.23..-7.57, clear of tub (x 4.90..5.40, y -7.60..-7.10), pole base (5.92, -7.1), frames_left_b and wall; section 5 updated. |
| Minor 3 `ladder_right_b` missing from right mid cluster | **Fixed** | Added to the right mid bullet with position (-5.3, -1.9) and order/occlusion ("stands in front of frames/wall"); provenance row updated; conflict row present. |
| Minor 4 stale swl perspective phrase | **Fixed** | Painted-perspective sentence now says swl shows the stage at the right edge in the midground, matching the camera table. |
| Minor 5 `pulley_right` anchor z | **Fixed** | (-6.8, 2.8, 4.95) from tie beam underside, drop 2.0; clear of brace end (6.45) and birdcage_right_a (-6.3). |
| Minor 6 rolled poles wall stop | **Fixed** | Base (5.92, -7.1); lengths 2.2-2.4 m; 2.4 m pole top centre x ~6.93 + radius 0.10 touches wall x 7.0 at z ~2.18; stated z 2.0-2.2. |
| Minor 7 frames contact tolerance | **Fixed** | Bases +/-6.83, lean 8.5 deg: top centres reach 6.987-7.017 for 1.05-1.25 m heights, contact z 1.04-1.24 as stated (within panel radius/tolerance). |
| Minor 8 header/review log | **Fixed** | Version reads "round 3 revised after adversarial review r3"; review log rows 0-3 populated, row 3 pending r4 sign. |
| Minor 9 lantern row/E4 sync | **Fixed** | Row and E4 agree on (-2.8, 2.8, ~3.75), drop 1.2, "fixture presence seen ev; anchor inferred". |

## Residual notes (sub-visible, no action required before sign-off)

1. Q6 question text still quotes the old crate target "(-4.2,2.3)" while the
   row, conflict table and rope coil use (-4.15, 2.05); wording only, update at
   the next edit.
2. The shortest rolled pole (2.2 m) at 25 deg from base 5.92 has its outer
   surface ~5 cm short of the wall; it reads as resting on the taller poles in
   the bundle — negligible.
3. `frames_right` nominal top reaches -7.017 (1.7 cm into wall plane);
   contact/panel-thickness tolerance only.

## Sign-off

The plan reconciles all six accepted pictures: frame, cameras, sections and
view conflicts; structure and load path; openings and reserved zones; all
items with support, gravity, parts, materials and sizes; clusters with order
and occlusion; both lighting states with per-source evidence; materials, use
and wear; ambiguities with numbered author questions; and provenance. The
builder may record this round in the review log and update the mock-up
registry and builder from the signed plan.
