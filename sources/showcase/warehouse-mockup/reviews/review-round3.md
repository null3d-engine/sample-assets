# Review round 3 — verdict

Checked `layout.json` (70 items), `build_mockup.py`, updated `spec.md`, and all
14 fresh renders (`afternoon_*` and `evening_*`: hero, back, side_left,
side_right, top_plan, cutaway, grey_hero).

## Verdict

**No BLOCKER or MAJOR remains.** The two round-2 MAJOR items are fixed in
geometry and visibly fixed in the renders, all round-2 minors are fixed, and
the exact rotated-footprint check finds no unintended item overlaps and an
empty central aisle.

## Prior findings

| Finding | Verdict | Evidence |
| --- | --- | --- |
| **MAJOR-1** Hoops perpendicular to wall / half buried / workbench hoop hidden | **Fixed** | `build_item()` hoop now `torus(..., axis='x')` (ring in YZ wall plane, no wall penetration), `hoop_right` moved to [-6.9, 0.5, 2.6] above bench centre and clear of backdrops (y 1.78-2.63), `hoop_entrance` [-6.9, 10.3, 2.6]. `afternoon_side_right.png` and `evening_side_right.png` show a full ring on the wall above the right workbench; `afternoon_back.png` shows both right-wall hoops as full circles; `afternoon_hero.png` shows the bench hoop as an ellipse on the wall. |
| **MAJOR-2** Chain rails across the wall | **Fixed** | `chains_left` [6.92, 3.2, 1.7] yaw 90 and `chains_right_b` [-6.92, 8.8, 1.7] yaw 90; with yaw 90 the builder's local-x spread maps to world y along the wall and the links hang at x = 6.92 just off the wall face. `afternoon_hero.png` and the left-wall crop of `afternoon_side_left.png` show a horizontal row of six hanging chains behind the cape rack; `afternoon_back.png` / `evening_back.png` show the chains and full `hoop_entrance` at the right entrance cluster. |
| **Minor 1** Frames rotated 90 degrees | **Fixed** | `frames_left` and `frames_left_b` yaw 90; `frames_right` and `frames_right_b` yaw -90. In `afternoon_side_left.png` (`frames_left`) and `afternoon_side_right.png` (`frames_right_b`) and the back view (`frames_right`) each group now reads as three broad leaning panels facing the room. |
| **Minor 2** `crate_left_1` intersected `trunk_g` | **Fixed** | `crate_left_1` moved to [5.55, 6.4, 0]; exact overlap check clear; `afternoon_side_left.png` shows the cream crate separate in front of the entrance-left shelf, left of the dark trunk with resting cage. |
| **Minor 3** `frames_left` intersected `wall_shelf_left_b` | **Fixed** | `frames_left` moved to [6.55, 4.65, 0] yaw 90 — clear of shelf (y 6.1-7.5), trunk_g (y <= 5.88) and cape rack (y <= 3.85); renders between the cage trunk and the cape rack as `a-golden-hour.png` draws the dark leaning panels. |
| **Minor 4** Ladder/crate and suitcase/trunk clips | **Fixed** | `ladder_left` [6.55, -4.55], `suitcase_a` [2.75, 9.55]; exact rotated-box (SAT) check reports no intersection for either pair; aisle stays clear (x >= 2.4). |
| **Minor 5** Roof windows rectangular | **Accepted, by design** | Unchanged rectangular flat skylights; count (5/side), slope sides and bay centres remain correct; `spec.md` now states the mock-up stand-ins are rectangular. |
| **Minor 6** Right-wall shelf handedness | **Fixed** | `wall_shelf_right_a` yaw 180 at [-6.95, 3.7]; back panel now 5 cm off the wall with contents facing the room; `afternoon_side_right.png` shows boxes facing the room. (Side boards still extend ~6 cm into wall, hidden; harmless.) |
| **Minor 7** Entrance chest table out of hero frame | **Mostly addressed** | `entrance_chest_table` moved to [-6.55, 12.25] (clear of `frames_right` at 11.2 by 0.18 m; visible at left edge of `afternoon_back.png`). It is still outside the 18 mm hero camera FOV, since any right-wall object at x = -6.55 needs y < ~6.9 to enter the hero frame. Position matches the side-wall-right entrance cluster; accept unless the owner wants it in the hero picture (would need a camera/cluster change). |
| **Minor 8** Inventory vs `spec.md` | **Fixed; tiny doc leftovers** | `spec.md` now has gables "none; plain brick", roof-window rectangular note, trunks 4 designs/11 copies, birdcages 5 (4 hanging + 1 resting), new rows 26-33 matching the new items. Two cosmetic leftovers: row 1 shell description still lists "gable windows" (line 61), and row 23 still says 4 hoops/hooks while the mock-up has 2 hoops plus 2 chain rails. Layout `size` metadata for the two hoops still reads [0.55, 0.05, 0.55] though the built ring lies in the wall plane (about 0.05 x 0.55 x 0.55); metadata only, no render effect. |
| **Minor 9** Diamond box faces audience (+y) | Accepted | Unchanged; correct for the hero view, out of frame in the side views. |

## New/other checks

- Exact rotated-footprint overlap test: only intended support stacks remain
  (`trunk_b` on `trunk_a`, `trunk_c` on `trunk_b`, `trunk_i` on `trunk_h`,
  `birdcage_resting` on `trunk_g`, `rope_coil_*` on crates, `arch_lantern` on
  `prop_table`). No accidental intersections.
- Clear aisle x [-2, 2], y [-9, 12.5] has no intruding floor items.
- `afternoon_top_plan.png` / `evening_top_plan.png` show the wall clusters and
  stage layout with the aisle clear; `afternoon_cutaway.png` /
  `evening_cutaway.png` show the shell and stage unchanged.
- Renders show all new items in their concept spots: diamond box and side
  table at stage-right, prop table/arch lantern/chair at left stage bay,
  resting cage on dark trunk at left entrance, 3-high left foreground stack,
  right entrance trunk stack, entrance hoop, stools, floor lantern by the
  backdrops post, post rope on the y=-2.8 post, entrance chest table.
- No regression seen in the evening state (`evening_hero.png`,
  `evening_side_left.png`, `evening_side_right.png`): stage spots on the stage
  corners, practicals lit, hoops/chains/panels read correctly.

## Remaining gaps (all minor / cosmetic)

1. Rectangular roof-window stand-ins (by design for this flat shell pass).
2. `entrance_chest_table` outside the hero camera FOV (visible in back view);
   optional camera/cluster change only if hero framing must include it.
3. `spec.md` row 1 still lists "gable windows" in the shell contents; row 23
   count (4 hooks/hoops) not aligned with 2 hoops + 2 chain rails built.
4. Hoop `size` entries in `layout.json` still use the old x-facing extents
   (metadata only).
5. Frames' canvas face sits on the wall side after the yaw 90/-90 rotation, so
   the room sees the wood colour; cosmetic.
