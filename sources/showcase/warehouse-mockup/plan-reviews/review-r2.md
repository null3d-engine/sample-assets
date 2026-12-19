# Scene plan review — round 2 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (round 1 revision), checked against
the six accepted pictures (`a-golden-hour.png` = gh, `afternoon-clear.png` =
ac, `evening-practicals-a2.png` = ev, `view-back.png` = vb,
`side-wall-left-v2.png` = swl, `side-wall-right.png` = swr) and the method in
`references/scene-plan.md`. Per the builder's note, the plan is the target and
the 82-item layout/builder are stale; geometry checks below test the plan's own
stated numbers for self-consistency and contact.

Verdict: **not signed yet — no BLOCKER, 2 MAJOR, 15 MINOR.** Both round-1
blockers and M1, M3–M6 are fixed; M2's leaning targets are right in intent but
their stated angles/bases do not reach the wall/post; the purlin revision left
two lantern anchors unsupported; remaining items are details.

## Round-1 findings — status

| R1 finding | Verdict | Check |
| --- | --- | --- |
| **B1** Stage steps | **Fixed** | S17: two flights each ~1.1 m wide, 2 treads, 3 risers ~0.183, depth ~0.6, left x +1.2..+2.3, right -2.3..-1.2, plain skirt between, no cheek blocks. Matches gh/ac/ev stage fronts (two flights, 2 treads + top landing, centre skirt). Minor: verify width/offset (minor 2). |
| **B2** Side drapes + valance | **Fixed** | S19: gathered legs at x ±3.25, y -10.1, z 0.55-5.0, tie-back z ~2.15 with gold cord/tassel, gathered 0.6-1.0 m profile; S18 pelmet 0.72 tall scalloped swags + pale fringe. Matches gh_drape, ev, swl. |
| **M1** Purlin across windows | **Fixed** | S12 purlins s = 0.9 (z 5.60), 4.4 (z 7.64), 6.2 (z 8.68), formula correct, clear of window band 1.45-3.65; S15 s origin stated (eaves, slope 8.6 m); S13 4-5 rafters per bay. Side effect: hanging_lantern_work anchor now invalid (M2 below). |
| **M2** Leaning support claims | **Partially fixed (MAJOR-1)** | Rows now state lean angles and contact targets (good), ladders/poles redesigned, right ladder is an A-frame step-ladder with box (good). But the stated angles from the stated bases do not reach wall/post (see MAJOR-1). |
| **M3** Birdcage anchoring | **Fixed** | Row convention: anchors on tie beam underside z 4.95, chain top at 4.95, cage top at 4.95 - drop, cage hangs below; resting cage base z 0.50 on trunk_g top 0.50. Consistent. |
| **M4** Camera recovery, sections, conflicts | **Fixed** | Concept-camera table per picture (eye height, lens/FOV, heading, horizon/depth), mock-up cameras listed separately, picture-section table for all six, view-conflict table with 8 conflicts and governing views, painted-perspective cheats recorded (vb rearrangement, swl staging). Minor: swl heading wording (minor 10), fortune-table distance estimate (minor 15). |
| **M5** Evening lantern evidence | **Mostly fixed (anchor in MAJOR-2)** | Three lanterns `seen ev`, fourth (`aisle_b`) and door lanterns `inferred plan` citing lighting-plan.md; table oil lantern lit cited ev only. But `aisle_a` was moved to a coordinate with no supporting member (MAJOR-2). |
| **M6** Lighting tables | **Fixed** | A1-A4 and E1-E11 tables with kind, place/aim, cone/relative power, colour temp, shadows yes/no/soft, pools and evidence, plus outside-glass (A2, E2), bounce (A3, E11), mist, dark gaps, reflections. Afternoon patch range now consistent (-2.5 to -0.2). |
| Minors 1-22 | **All addressed** | Load path corrected (brick walls -> wall plates; posts -> tie beams; king post hangs from ridge/apex and carries tie beam; struts brace; purlins -> rafters; deck -> rafters). Cape count 3 garments; trunk colours leather brown/dark; shelf levels 3-4 with trunks/cases/boxes; arch lantern at table centre boxes clear; workbench lamp z 0.92 clear of boxes; post_rope_left has iron hook; crate_right_1 room side (-4.2, 2.3); side_table at -6.55 against wall; entrance chest merge decision + Q5; pier lantern moved to left mid cluster; door swing fixed/closed outward with inward reserve note; sightlines reworded; materials aligned (wood stools, scenic canvas, leather trunks); clutter rows added (rolled_poles_left, tub_left, stool_left_2, bench_jug_left); provenance pier_lantern added, duplicate floor_lantern removed, model cells filled, door lanterns cite lighting-plan, hall dims cite owner decision; numbered author questions Q1-Q6 + hidden-sides paragraph; slope origin given; cluster order/occlusion notes added. Remaining details in minors 1-15. |

---

## MAJOR

### MAJOR-1. Stated lean angles do not reach the wall/post (M2 fix incomplete)
- **Pictures / region:** gh right mid (`gh_post_right`), swr middle (`swr_b`,
  `swr_c`), swl middle (`swl_b`), gh far left/swl left (frames).
- **Contradiction:** The plan now gives base coordinates and lean angles, but
  the numbers are inconsistent with wall/post contact:
  - `frames_left` / `frames_left_b`: bases x = 6.55 / 6.45, wall inner face
    x = 7.0 (gaps 0.45 / 0.55 m), heights 1.15 / 1.05 m, stated lean ~8 deg ->
    top moves only 1.15*tan8 = 0.16 m (1.05*tan8 = 0.15 m): tops land at
    x ~ 6.71 / 6.60, still 0.29 / 0.40 m short of the wall. Needed lean from
    those bases: ~21 deg / ~28 deg, or move bases to x ~ 6.82-6.85.
  - `frames_right_b` / `frames_right`: bases x = -6.55 (gap 0.45 m), heights
    1.1 / 1.25 m, 8 deg -> tops 0.15-0.18 m off base, still 0.27-0.30 m from
    wall -7.0. Needed ~22 / ~20 deg, or base x ~ -6.82.
  - `backdrops_bundle`: centre (-5.45, 2.25), roll bases ~x -5.5, stated
    "top contact on post face at ~6 deg". 6 deg over 2.7 m moves the top
    0.28 m -> x ~ -5.22, still ~0.24 m short of post face x = -4.98; needed
    ~11 deg (or base centre x ~ -5.27). Also the bundle spans y 1.82-2.67 while
    the post face spans y 2.62-2.98: only the outermost 5 cm of one roll
    touches the post corner, so it cannot lean on it. Shift bundle centre y to
    ~2.5 (spread ~2.08-2.93) so several rolls bear on the post face.
  - `ladder_left` is consistent (base x 6.55, 10 deg over 2.5 m = 0.44 m ->
    top x ~ 6.99 at wall 7.0) — keep that convention for the others.
- **Fix:** For every leaning row, state the contact height/point and a
  consistent (base x, lean angle) pair: frames bases at x = ±6.82-6.85 with
  8 deg, or keep bases and give lean 20-28 deg; backdrops base x ~ -5.27 at
  6 deg (or -5.45 at ~11 deg) with centre y ~ 2.5 and top contact on the post
  face at z ~ 2.6; confirm roll tops stop below post-rail/brace zone.

### MAJOR-2. Two lantern anchors no longer exist after the purlin/lantern revisions
- **Pictures / region:** ev upper half (`ev_top`, `ev_wide`): left-of-stage
  lantern and right-workbench lantern.
- **Contradiction:**
  - `hanging_lantern_aisle_a` row: target (0.9, -6.5, 5.05), support "hung from
    y=-8.4? nearest tie beam y=-8.4 with arm/hook". At y = -6.5 there is no
    beam above (trusses at y = -8.4 and -2.8; revised purlins run along y at
    x = ±6.27, -3.42, -1.96, not x = 0.9). The row itself contains a question
    mark and invents a 1.9 m bracket arm; E4 repeats the same position. A
    signed plan must give a real support.
  - `hanging_lantern_work` row: position (-4.72, 0.2, 6.83), "hung from purlin
    s=2.8". S12 no longer has a purlin at s = 2.8 (now s = 0.9, 4.4, 6.2 ->
    x = ±6.27, ±3.42, ±1.96). No member exists at x = -4.72, z 6.83. E4 repeats
    the same (-4.72, 0.2, ~3.3) light position.
- **Fix:**
  - `aisle_a`: choose one anchor and make position match it. From `ev_top` the
    lantern sits left of stage centre and appears slightly larger/lower than
    the stage-apron lantern, consistent with either the y=-8.4 tie beam at
    x ~ +1.5 (if same depth) or the y=-2.8 tie beam at x ~ +1.0-1.3 (if
    nearer); put the anchor coordinate exactly on the chosen tie beam
    (y = -8.4 or -2.8, z underside 4.95), drop ~1.0/0.8, remove the "?" and
    the arm/hook, and update E4.
  - `hanging_lantern_work`: hang it from the y = 2.8 tie beam at x ~ -4.7
    (anchor z 4.95, drop ~1.2 to the same ~3.3 m lantern height), or move it to
    the s = 4.4 purlin at x = -3.42, y ~ 0.2, z 7.64 with drop ~4.3 (that x is
    also closer to the lantern's screen position in `ev_top` than -4.72).
    Update row, support text and E4.

---

## MINOR

1. **Section evidence/confidence lines.** Sections 3, 5 and 7 still lack the
   closing "seen / inferred / unknown" evidence statement required by the
   method (section 2 now has it; sections 1, 4, 6 are covered inline/tables).
2. **Stair flight width/offset.** S17 gives flights x ±1.2..±2.3 (1.1 wide,
   centre gap 2.4 m). Picture estimates from `gh_stagefront` (~±1.4..±2.35,
   ~0.95-1.0 m wide) and `ev_stagefront` (~±1.8..±3.0, ~1.2 m wide) bracket
   this but suggest the flights may sit slightly wider apart (gap ~2.8-3.4 m)
   and ~1.0-1.2 m wide; measure once against the armchair 0.95 m width at the
   same depth and record the chosen width/offset.
3. **`crate_right_1` target (-4.2, 2.3) clips the post base corner.** With yaw
   18 and size 0.65 x 0.5 the crate footprint reaches about x -4.59..-3.81,
   y 1.96..2.64; post base block is x -5.05..-4.55, y 2.55..3.05 -> overlap
   ~0.04 x 0.09 m at the corner (post column itself is clear by 0.03 m).
   Shift to about (-4.15, 2.05) to answer Q6 "clear of post base" cleanly.
4. **`stool_left_2` row is unresolved.** The position cell has two numbers
   "(2.9, -7.9, 0)? ... x 4.6" plus "position to verify", and the type is
   "chair/stool" while size is a 0.5 m stool. `swl` right third shows a second
   wooden chair with a back near the ladder/frames (similar to chair_left).
   Give a single coordinate in the left stage bay near ladder/frames (e.g.
   around x 5.4-6.0, y ~ -7.5, clear of frames_left_b and the aisle), name it
   chair or stool, and mark it seen.
5. **`bench_jug_left` in wrong cluster/provenance row.** It rests on
   `workbench_left` (left mid cluster, y ~ 1.0) but is listed in section 5 and
   section 9 under "left stage bay". Move it to left mid and give a position
   on the bench top (z 0.92, clear of boxes/chain coil).
6. **`rolled_poles_left` and `tub_left` contact details.** Poles at (5.9, -7.0)
   with height 2.2-2.6 m: state the contact (tops on left wall at ~25-27 deg
   lean, or on the prop-table end/arch frame); `swl` middle shows the curved
   wooden item leaning by the post/table as a half-barrel/coop — say whether
   `tub_left` is a standing stave tub on the floor or a leaning half-barrel,
   and give its lean/contact if it leans.
7. **`ladder_right` view conflict not recorded.** `swr` middle shows an
   A-frame/step ladder with a box left of the right workbench near the cabinet
   (y ~ -1 to -2), while `gh` far right shows the A-frame near the right
   entrance (y ~ 10). The plan records only the entrance position. Add a
   view-conflict row and decide: one ladder governed by gh, or add a second
   step-ladder at the workbench/cabinet bay with the box on its step.
8. **`aisle_a` confidence label.** After fixing the anchor, replace "target
   ... position approx" with the chosen coordinate and drop; confidence stays
   `seen ev` for the fixture presence, with the anchor inferred from the
   chosen truss line — state that split.
9. **`backdrops_bundle` contact numbers** (see MAJOR-1) — also state the rolls'
   painted pattern names per roll if they read at camera (scenic sky/rose/cream
   /blue-green confirmed in `gh_post_right`, `swr_c`).
10. **Camera-table wording.** `swl`: stage appears at the right edge in the
    midground, not "far right foreground"; heading is toward the left wall
    (+x) from a stand near the stage-right side, not "toward ... stage-right
    corner". Rephrase. Typo "stage gable and plus both side wall bays" ->
    "stage gable and both side wall bays".
11. **`entrance_chest_table` wording.** "square wood box ... on same stand"
    should read "on the same table" (merge decision Q5).
12. **`prop_table` boxes.** "small boxes clear of lantern at table centre" —
    fix positions in the table's coordinates so no box sits under the lantern
    base footprint (0.4 x 0.3 m at y = -5.8); e.g. boxes toward y = -5.35 and
    -6.25.
13. **`wall_shelf_left_a` contents.** Drop "jars" from the shelf list unless
    seen; `swl` middle shows boxes/trunks/cases on 3-4 levels.
14. **Fortune-table distance estimate in section 1.** "~2.5-3 m right
    foreground" under-estimates: table at (-2.75, 10.3) from a camera at
    y ~ 12.5-13.5 is ~3.5-4.5 m away; adjust range.
15. **Minor typos/consistency.** `hanging_lantern_stage/aisle_a/work` anchors
    use z 5.05 (inside the beam) while birdcage rows use beam underside
    4.95 — pick 4.95 for all hanging anchors; S17 "y -9.6 to -9.0" is the
    flight footprint depth 0.6 m matching 2 treads x 0.3; Q2/Q3/Q5 current
    choices are clear.

---

## Summary of judgement

- Round-1 B1, B2, M1, M3, M4, M5, M6 and all 22 minors are substantively fixed;
  the plan now reads as a genuine picture-derived decomposition with camera
  recovery, section tables, conflict decisions, measured lighting and
  provenance.
- Two self-consistency errors remain before signing: the leaning support
  numbers (MAJOR-1) and two lantern anchors left floating by the purlin and
  lantern revisions (MAJOR-2). Both are arithmetic/coordinate fixes, not a
  change of design; once corrected the remaining findings are detail-level.
