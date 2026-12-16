# Scene plan review — round 3 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (round 2 revision), checked against
the six accepted pictures (`a-golden-hour.png` = gh, `afternoon-clear.png` =
ac, `evening-practicals-a2.png` = ev, `view-back.png` = vb,
`side-wall-left-v2.png` = swl, `side-wall-right.png` = swr) and the method in
`references/scene-plan.md`.

Verdict: **not signed yet — no BLOCKER, 1 MAJOR, 9 MINOR.** Both round-2
majors were addressed, but the new `hanging_lantern_work` anchor lands inside
the inboard post at (-4.8, 2.8), so the fixture would hang through the post.
All other round-2 findings are fixed or reduced to coordinate/wording details.

## Round-2 findings — status

| R2 finding | Verdict | Check |
| --- | --- | --- |
| **MAJOR-1** Leaning angles don't reach wall/post | **Fixed** | Frames bases at +/-6.82 with 8 deg: 1.15 m frame moves top 0.16 m -> x 6.98 (wall 7.0), z contact ~1.14; 1.25 m frame reaches 6.994; 1.05/1.1 m frames reach 6.97 (2-3 cm short, see minor 7). Backdrops centre (-5.45, 2.5), y span 2.08-2.93 (bears on post face y 2.62-2.98 across ~0.3 m), 11 deg over 2.7 m moves tops from base ~-5.5 to ~-4.975 = post face -4.98, contact z 2.6-2.7 below brace zone. Roll patterns named per roll. Contact numbers now self-consistent. |
| **MAJOR-2** Lantern anchors | **Partly fixed — MAJOR below** | `aisle_a` anchor (1.1, -2.8, 4.95) on the y=-2.8 tie beam underside, |x|<3.15 clear of braces, drop 0.8 -> z ~4.15; `aisle_b` (-0.9, 2.8, 4.95) clear; stage (0.3, -8.4, 4.95) clear; all anchors z=4.95; E4/E5 updated; confidence split recorded. But `hanging_lantern_work` at (-4.7, 2.8, 4.95) is inside the post (MAJOR-1 below). |
| 15 R2 minors | **Fixed except details** | Confidence statements added to sections 3, 5, 7. S17 flights chosen 1.0 wide at +/-1.45..2.45 (2.9 m gap, measured against armchair, matches gh measure ~+/-1.4..2.35). `crate_right_1` (-4.15, 2.05) clears post base. `chair_left_2` named and placed (see minor 2). `bench_jug_left` moved to left mid (5.65, 0.05, 0.92) on bench top clear of boxes. `rolled_poles_left` (base 5.95, -7.1, 25 deg -> wall, z ~2.15) and `tub_left` (upright 5.15, -7.35) stated. `ladder_right_b` added at (-5.3, -1.9) with view-conflict row; `stool_right_b` shifted to (-5.2, -0.75) (clears ladder by 0.6 m). swl camera row, typo, entrance chest wording, prop-table box positions (y -5.35 / -6.25 clear of lantern), shelf contents (jars dropped), fortune-table distance (3.5-4.5 m) and provenance rows fixed. Remaining details in minors 1-9. |

---

## BLOCKER

None.

## MAJOR

### MAJOR-1. `hanging_lantern_work` anchor is inside the inboard post (and nearby x-values cross a brace)
- **Pictures / region:** `evening-practicals-a2.png` upper right (`ev_top`),
  lantern over the right workbench side.
- **Contradiction:** The row anchors it at (-4.7, 2.8, 4.95) on the y=2.8 tie
  beam underside with drop 1.2 -> lantern z ~3.75; E4 repeats (-4.7, 2.8,
  ~3.75). The inboard post at that truss line sits at (-4.8, 2.8): section
  0.36 m -> x -4.98..-4.62, y 2.62..2.98, z 0-5.2. The anchor point, the
  1.2 m chain and the lantern body (radius ~0.075 at z ~3.75) all lie inside
  the post volume: the fixture would be buried in the post.
- The rest of the y=2.8 tie beam near there is not free either: braces run
  from the post (x -4.8, z 4.15) to x +/-3.15 and +/-6.45 at z 5.12, so a
  chain from z 4.95 at x between 3.15 and 6.45 crosses a brace (at x -4.2 the
  brace is at z 4.50; at x -5.4 it is at z 4.50). The brace-free span of the
  tie beam is only |x| < 3.15.
- **Fix:** Choose a real, clear anchor:
  - y=2.8 tie beam inside the clear span at x ~ -2.8 (matches the lantern's
    screen position in `ev_top`, estimated world x ~ -3.1), anchor
    (-2.8, 2.8, 4.95), drop 1.2 -> z ~3.75, no post/brace contact; or
  - the revised purlin at s=4.4 (x = -3.42, z 7.64) running along y: anchor
    (-3.42, 0.2, 7.64) with drop ~4.3 -> same ~3.3-3.7 lantern height; this
    also matches the ev screen position and avoids braces (y=0.2 is clear of
    them).
  Update the row, support text, E4 and confidence wording to match.

---

## MINOR

1. **Stale crate coordinates after the shift.** `crate_right_1` row is now
   (-4.15, 2.05), but `rope_coil_right` is still "target (-4.2, 2.3, 0.5) on
   crate top" (0.25 m off the crate centre in y; coil would overhang), the
   view-conflict row still says "plan row sets -4.2, 2.3", and Q6 still says
   "(-4.2,2.3)". Set all to (-4.15, 2.05) (coil z 0.5 on top).
2. **`chair_left_2` overlaps `tub_left`.** chair_left_2 (5.4, -7.5) yaw 25
   footprint ~x 5.15..5.65, y -7.75..-7.25; tub_left (5.15, -7.35) radius 0.25
   spans x 4.90..5.40, y -7.60..-7.10 -> overlap ~0.25 x 0.35 m. Move chair to
   about (5.75, -7.9) (clear of tub, poles base (5.95, -7.1) and
   frames_left_b y -6.53..-5.78), or move the tub toward the prop table.
3. **Section 5 right mid cluster omits `ladder_right_b`.** Its conflict row
   and provenance list it under right mid/backdrops at y = -1.9; add it (with
   its box) to the right mid cluster bullet and order/occlusion note.
4. **Stale "Painted-perspective" sentence for swl.** Line 46 still says "swl
   places the stage right foreground"; the revised camera row correctly says
   "stage appears at the right edge in the midground". Align the sentence.
5. **`pulley_right` anchor z.** Row gives (-6.8, 2.8, 5.05) "from tie beam
   underside" while every other hanging row now uses beam underside z 4.95;
   state 4.95 (or note the rope starts inside the beam at 5.05).
6. **`rolled_poles_left` wall stop.** Base (5.95, -7.1), wall gap 1.05 m,
   lean 25 deg: a 2.2 m pole reaches x 6.98 (z 1.99), a 2.4 m pole reaches
   x 7.07 (through wall by 7 cm); stated contact z ~2.15 corresponds to
   ~2.37 m poles. Cap pole lengths at ~2.4 m or move base to x 5.90, and state
   z contact range 2.0-2.2.
7. **Frames contact tolerance.** With base +/-6.82 and 8 deg, 1.15 and 1.25 m
   frames reach x 6.98 / 6.994 (contact), but `frames_left_b` (1.05 m) and
   `frames_right_b` (1.1 m) reach 6.968 / 6.975, 2.5-3.2 cm short of the wall.
   Use base +/-6.84 for those two or 8.5 deg so the stated top contact holds.
8. **Document header.** "Version: round 1 revised after adversarial review r1"
   is stale; update to the current revision and fill the review log after
   sign-off.
9. **`hanging_lantern_work` / E4 wording** must change together with MAJOR-1
   (position, drop, support and "seen ev / anchor inferred" note).

---

## Note

Once MAJOR-1's anchor is moved off the post/brace zone and the small
coordinate/wording fixes above are applied, no finding remains above
sub-visible detail level at the judged cameras; the plan otherwise reconciles
all six pictures, the structure, items, clusters, both lighting states and
provenance consistently.
