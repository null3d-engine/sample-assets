# Review round 2 — revised mock-up against accepted concepts

Reviewer: independent. Checked `layout.json`, `build_mockup.py`, and all 14 fresh
renders (`afternoon_*` and `evening_*`: hero, back, side_left, side_right,
top_plan, cutaway, grey_hero), against `a-golden-hour.png`,
`afternoon-clear.png`, `evening-practicals-a2.png`, `side-wall-right.png`,
`side-wall-left-v2.png`, `view-back.png`, `spec.md`.
Axes: +x = left of hero picture, -x = right, -y = stage, +y = entrance, z up.

## Verdict

- **No BLOCKER remains.** B1 and B2 are fully fixed in layout, builder and
  renders.
- **M1–M6, M8, M9, M11 are fully fixed** (layout, geometry and visible in
  renders).
- **Two MAJOR residuals remain**, both geometry-orientation bugs that leave the
  M7 and M10 fixes incomplete: wall chain rails run across the side walls
  instead of along them, and wall hoops are turned perpendicular to the side
  walls (half buried) with the workbench hoop hidden behind the backdrops.
- New items all exist and sit in the concept-correct spots, with two small
  interpenetrations (crate_left_1 with trunk_g; frames_left with
  wall_shelf_left_b) and a few minor gaps listed below.

---

## Prior findings — fix/remaining verdict

| Prior finding | Verdict | Evidence |
| --- | --- | --- |
| **B1** Stage armchair/box swapped | **Fixed** | `armchair` [+1.1, -11.0, 0.55], `levitation_box` [-0.9, -11.3, 0.55]. Renders: red armchair left of centre, chest right in `afternoon_hero.png`, `evening_hero.png`, `afternoon_grey_hero.png`, `evening_grey_hero.png`; cheek blocks and spots on stage also visible in stage crops. |
| **B2** 10 dark wall arches | **Fixed** | `build_shell()` now builds only: stage-flank recess left [x=+7, y=-11.2], stage-flank recess right [x=-7, y=-11.2], shallow blind arch right [x=-7, y=+0.2] with `brick_blind` colour. `afternoon_side_left.png`, `afternoon_side_right.png`, `afternoon_hero.png`, `evening_side_*` show plain brick walls elsewhere; blind arch is faint above right workbench. |
| **M1** Missing diamond box + side table | **Fixed** | `diamond_box` [-4.5, -9.3, 0] (tall stand + box with diamond on +y face); `side_table` [-5.9, -9.0, 0] with chest and paper. Visible right of stage steps in `afternoon_hero.png`, `evening_hero.png`, `afternoon_grey_hero.png` (diamond window visible); side table visible left edge of `afternoon_side_right.png` next to stage-flank recess and trunk_e/f. |
| **M2** Missing second left prop table | **Fixed** | Added `prop_table` [5.5, -5.8, 0], `arch_lantern` [5.5, -5.4, 0.85], `chair_left` [4.7, -6.4, 0]. Visible left of stage in `afternoon_hero.png` and `afternoon_side_left.png` (table with dark arch-top object and gold panel, chair, ladder, crate_left_2 with `rope_coil_left` now on top at z=0.5). |
| **M3** Cape rack misplaced | **Fixed** | `cape_rack` [6.0, 3.4, 0] directly in front of the y=2.8 post, entrance side; `workbench_left` [5.95, 1.0, 0]; `birdcage_left_a` [5.9, 2.8]. Hero order now shelf -> cage trunk -> cape rack -> workbench (correct, concept order); `afternoon_side_left.png` shows rack in front of post with pier lantern, workbench and `wall_shelf_left_a` to its right. |
| **M4** Backdrops/crate not grouped at post | **Fixed** | `backdrops_bundle` [-6.2, 2.2, 0] leaning bundle beside/at the y=2.8 post; `crate_right_1` [-4.9, 2.6, 0] with `rope_coil_right` on top in front of the rolls. Visible grouped in `afternoon_side_right.png`, `evening_side_right.png`, `afternoon_hero.png`. |
| **M5** Wall shelves wrong count/place | **Fixed** | `wall_shelf_left_a` [6.72, 0.8] behind workbench_left; `wall_shelf_left_b` [6.74, 6.8] entrance-left; `wall_shelf_right_a` [-6.74, 3.7] just entrance-side of backdrops/post; `wall_shelf_right_b` removed. Matches the three shelves in the concepts. (Minor handedness note below.) |
| **M6** Birdcages inboard + resting cage missing | **Fixed** | All four hanging cages moved to x = +/-5.6..5.9; `trunk_g` [5.85, 5.6, 0] with `birdcage_resting` on top (cage base at z=0.52 on 0.5 m trunk). Visible at left entrance in `afternoon_hero.png` and `afternoon_side_left.png`; no cage lours in the hero top-right any more. |
| **M7** Chains misplaced | **Placement fixed; geometry defect remains (MAJOR-2)** | `chains_right` and `chains_left_b` removed; `chains_right_b` moved to y=8.6 (entrance end), `chains_left` to y=3.4 (behind cape rack). However both chain panels are built spread along local x with yaw 0, i.e. across/through the side wall (half the columns inside the wall), and they collapse to a single hidden spot in side views — see MAJOR-2. |
| **M8** Trunks: extra left stack, right stack missing, count | **Fixed in layout; count note** | `trunk_c` now third piece on left foreground stack [3.55, 10.0, 0.9] on trunk_b; `trunk_d` removed; `trunk_h/i` added at [-6.1, 9.4] (right entrance stack) under the entrance hook rail; `trunk_e/f` + `suitcase_c` stay at stage-right. Total 11 pieces vs `spec.md` 7 copies (minor inventory update needed). |
| **M9** Spotlights off stage | **Fixed** | Both at [3.0, -10.2, 0.55] and [-3.0, -10.2, 0.55], support `stage`, aim [0.5, -11.0, 1.6] / [-0.5, -11.0, 1.6]. Visible standing on the stage floor at the front corners in `afternoon_hero.png` stage crop, `evening_hero.png`, `afternoon_grey_hero.png`; lamp objects in `build_lights()` moved to (±2.72, -10.29, 2.0). |
| **M10** Hoop left extra; entrance hoop missing | **Placement fixed; geometry/occlusion defect remains (MAJOR-1)** | `hoop_left` removed; `hoop_entrance` added at [-6.88, 10.3, 2.6]; `hoop_right` kept at [-6.88, 2.0, 2.6]. Ring orientation is still perpendicular to the side wall (axis='y') and half embedded; `hoop_right` is hidden behind the moved backdrops in `afternoon_side_right.png` — see MAJOR-1. |
| **M11** Frames misplaced/duplicated | **Placement fixed; orientation minor** | `frames_left` [6.45, 7.4], `frames_right` [-6.55, 11.5], `frames_right_b` [-6.55, -2.2], `frames_left_b` [6.45, -6.15] — four groups in the four concept bays, no duplicate. But all frames still yaw 0 (panels face +/-y, broad side along x), so they read as thin slats in side views — see minor list. |
| **m1** Gables cleared | **Done** | `shell_gable_windows` loop is empty; hero and back renders show solid brick gables as in the concepts. `spec.md` still lists 3+2 gable windows — update spec or record owner decision. |
| **m2** Roof windows arched | **Not yet (accepted pending minor)** | Still rectangular 2x3 flat skylights; count (5/side), slopes and bay centres still correct. |
| **m3** Step side blocks | **Done** | Two cheek blocks at x = +/-1.25, y = -9.25, 0.35 x 0.6 x 0.3 in `build_shell()`; visible flanking the centre steps in `afternoon_grey_hero.png` stage crop. |
| **m6** Door spacing | **Done** | Door centres +/-1.4 -> 0.6 m brick pier; visible in `afternoon_back.png` and `evening_back.png`; lanterns at +/-3.3 still outside the leaves. |
| **m4–m5** Missing small props | **Done** | Added stools, floor lantern, entrance chest table with chest and square-front box, post rope, chairs. All present. |
| **m7** Roof rafters | Unchanged, correct | Still 2 per bay per side plus purlins; placement matches concept. |

---

## Remaining BLOCKER / MAJOR

### MAJOR-1. Wall hoops are perpendicular to the side walls and partly buried; the workbench hoop is hidden behind the backdrops (M10 fix incomplete)
- **Concept:** `side-wall-right.png` middle (`swr_b`) shows a large iron hoop hanging flat on the right wall directly above the right workbench (well stage-side of the backdrops). `a-golden-hour.png` far right (`gh_farright`) shows a second hoop flat on the right wall near the entrance, above/beside the A-frame ladder and chest table.
- **Mock-up:** `layout.json` puts `hoop_right` at [-6.88, 2.0, 2.6] and `hoop_entrance` at [-6.88, 10.3, 2.6], yaw 0. `build_item()` builds every hoop with `torus(..., axis='y')`, so the ring lies in the world XZ plane (facing +/-y, perpendicular to the side wall). With radius 0.25 at x = -6.88, the outer 0.13 m of the ring is inside the wall (x < -7.0). Result: in `afternoon_hero.png`, `evening_back.png`, `afternoon_side_right.png` the hoops read as a "C" / hook arc. Worse, `backdrops_bundle` at [-6.2, 2.2] now occupies y 1.78-2.63 at 2.7 m height, so `hoop_right` (y = 2.0, x = -6.88) is almost entirely hidden behind the roll bundle in `afternoon_side_right.png` / `evening_side_right.png` (only a black hook tip shows above the rolls). `hoop_left` was correctly removed.
- **Fix:** Build the ring in the wall plane: change the hoop builder to `axis='x'` (or give both hoops `yaw: 90` in `layout.json`), and mount at x = +/-6.94. Move `hoop_right` to about [-6.9, 0.5, 2.6] (directly above the right workbench centre, clear of the backdrops which end at y = 2.63). Keep `hoop_entrance` around [-6.9, 10.3, 2.6] (above the ladder / right entrance stack).

### MAJOR-2. Wall chain panels are built across the side wall instead of along it (M7 fix incomplete)
- **Concept:** `side-wall-left-v2.png` left third (`swl_a`) shows a continuous horizontal hook rail with 5-6 hanging chains/padlocks behind the cape rack, running along the wall toward the workbench. `side-wall-right.png` right third (`swr_c`) shows the matching horizontal hook rail with chains and padlocks at the right entrance end above the stacked trunks. Both are broad wall rails ~1.3-2 m wide along y.
- **Mock-up:** `build_item()` for `chains*` places the six chain columns along local x (`x = -sx/2 ... +sx/2`) with yaw 0, so in world space the panel runs along **x** (through the wall) and all six chains hang at one y. `chains_left` [6.86, 3.4, 1.7] spans x 6.16-7.56 (0.56 m beyond the wall face at x = 7.0, half embedded) and sits at y = 3.4 exactly behind `cape_rack` [6.0, 3.4]; in `afternoon_side_left.png` and `evening_side_left.png` the wall behind the rack is blank (chains fully hidden behind rack/post), and in `afternoon_hero.png` they show only as two tiny dark columns with no rail. `chains_right_b` [-6.86, 8.6, 1.7] spans x -7.51 to -6.21 (half inside the wall) and renders as a narrow clump on the wall in `evening_back.png` instead of the wide rail at the entrance cluster.
- **Fix:** In the chains builder spread the columns along local y instead of x (e.g. `mb.torus((0, yy, ...))` with a rail along y at the top), or set `yaw: 90` on both `chains_left` and `chains_right_b` in `layout.json`, and place at x = +/-6.92 so the links hang just off the wall. Keep `chains_left` at y ~ 3.2 (width 1.4-2.0 m spans behind the cape rack toward the workbench), `chains_right_b` at y ~ 8.6-9.0 (above `trunk_h/i` [y 9.4] and under/near `birdcage_right_b` [y 8.4]).

---

## New items — placement and verdict

| New item | Concept source | Mock-up position | Verdict |
| --- | --- | --- | --- |
| `diamond_box` | gh (right of stage steps), swr_a left, swl_c right foreground, v-b, ev | [-4.5, -9.3, 0], diamond on +y face | Correct spot, visible right of stage steps in hero renders; slightly closer to stages front than the side table as drawn. OK. |
| `side_table` | swr_a left edge (table with chest/papers beside diamond box), ev | [-5.9, -9.0, 0], 0.6 x 1.2 x 0.85 | Correct cluster; 0.8 m off the right wall (concept hugs wall) — acceptable, optionally shift x to -6.3. |
| `prop_table` | gh, swl_b/c (second left table), ev | [5.5, -5.8, 0] | Correct bay (between posts -2.8 and -8.4), long side along wall, aisle side chair. OK. |
| `arch_lantern` | gh, swl_b/c, ev (arch-top cage/lantern on table) | [5.5, -5.4, 0.85] on prop_table | Correct; base sits on table top, visible in `afternoon_side_left.png`. OK. |
| `chair_left` | swl_b/c (wooden chair at second table) | [4.7, -6.4, 0], yaw -35 facing table | Correct relation to table (aisle side). OK. |
| `trunk_g` + `birdcage_resting` | gh lower left, swl_a (cage resting on dark trunk in front of entrance-left shelf, left of cape rack) | trunk_g [5.85, 5.6, 0], cage [5.85, 5.6, 1.1] (cage base z=0.52 on 0.5 m trunk) | Correct cluster and height; visible in hero and `afternoon_side_left.png`. **But crate_left_1 [5.85, 5.3] intersects trunk_g** — see minor 2. |
| `trunk_c` | gh, swl_a (left foreground stack ~3 high) | [3.55, 10.0, 0.9] on trunk_b | Correct third piece of left stack; now 3 high + suitcase_a. OK. |
| `trunk_h` / `trunk_i` | swr_c (stacked leather trunks at right entrance under hooks) | [-6.1, 9.4, 0] / z 0.48 | Correct spot under the entrance hook rail/ladder/birdcage_right_b. OK. |
| `hoop_entrance` | gh_farright (right wall near entrance) | [-6.88, 10.3, 2.6] | Right position; orientation bug (MAJOR-1). Chest table sits further along at y=12.65 (minor 7). |
| `stool_right_a` | swr_a (stool next to right of cabinet) | [-6.15, -4.4, 0] | Correct, between cabinet and mid-wall frames. OK. |
| `stool_right_b` | swr_b left (stool/seat stage-side of right workbench) | [-5.2, -1.35, 0] | Correct, beside workbench_right stage end. OK. |
| `floor_lantern` | swr_c (oil lantern on floor at base of post by backdrops) | [-6.05, 2.95, 0] | Correct cluster (0.3 m from post base); visible hero and `afternoon_side_right.png`. OK. |
| `entrance_chest_table` | gh_farright (open chest on wooden table plus square-front box on stand, right entrance wall) | [-6.55, 12.65, 0] | Plausible stand-in combining both, but sits beside the hero camera (outside the hero frame in `afternoon_hero.png`/`evening_hero.png`); concept golden-hour shows it inside the hero frame. Visible only in back view. Minor 7. |
| `post_rope` | swr_a (rope coil hanging on post beside cabinet) | [-6.48, -2.8, 1.55] on y=-2.8 post | Correct post and height; renders as two stacked rings on the post in `afternoon_side_right.png` / `evening_side_right.png`. OK. |
| `stools/extra` (verify no wrong spots) | — | all checked against neighbour collisions | Only overlaps found: Intended supports plus minor 2-4 below. |

---

## Remaining minor gaps

1. **Leaning frames are rotated 90 degrees relative to the side walls.** All
   `frames_*` items have yaw 0 while the builder makes width along local x and
   thickness 0.05 along local y, so every group extends into the room (x) with
   its broad face pointing along the hall (+/-y). In `afternoon_side_left.png`
   and `afternoon_side_right.png` they read as thin vertical slats
   (`frames_right_b` next to the post; `frames_left` at the shelf; white sliver
   behind `prop_table`), and they are barely visible in the hero view.
   **Fix:** give all four `frames_*` items `yaw: 90` (or rebuild with width
   along y) so the panels face the room and spread along the wall.
2. **`crate_left_1` [5.85, 5.3] intersects `trunk_g` [5.85, 5.6]** by
   0.65 x 0.23 x 0.50 m (visible as a cream box fused into the dark trunk's side
   in `afternoon_side_left.png`, sl_a crop). **Fix:** move `crate_left_1` to
   about [5.55, 6.4, 0] (in front of `wall_shelf_left_b`'s entrance half, clear
   of trunk_g at y >= 5.33 and shelf front at x = 6.38).
3. **`frames_left` [6.45, 7.4] intersects `wall_shelf_left_b` [6.74, 6.8]**
   (shelf spans y 6.1-7.5; frames 6.23-6.75 in x). With the yaw-90 fix it still
   overlaps the shelf end. **Fix:** move `frames_left` to about [6.55, 4.7, 0]
   with yaw 90 (leaning panels between the dark trunk and the cape rack, as
   `gh_farleft` draws them), or to y ~ 8.3 clear on the entrance side of the
   shelf.
4. **Small pre-existing clipping:** `ladder_left` [6.25, -4.9] clips
   `crate_left_2` corner and `rope_coil_left` by ~0.2 m; `suitcase_a` [2.95,
   9.8] clips `trunk_a` [3.55, 10.0] corner by ~0.14 x 0.28 m. Nudge
   `ladder_left` to ~[6.35, -4.55] and `suitcase_a` to ~[2.75, 9.55].
5. **Roof windows still rectangular flat skylights.** Count (5 per side),
   slopes and bay centres are right; shape is a 1.2 m x 2.2 m 2x3-pane flat
   opening instead of the tall twin round-arched windows with iron glazing
   bars in the concepts. Acknowledged as pending.
6. **Right-wall shelves are built left-handed.** The shelf builder puts the
   back panel at local x = 0 and contents/sides toward local -x; placed on the
   right wall with yaw 0 (x = -6.74), the back panel floats 0.26 m off the wall,
   the side panels extend 0.34 m into the room, and the contents boxes sit
   wall-side behind the back panel (x -7.01 to -6.69, poking 4 cm through).
   Reads acceptably in the flat-colour renders, but mirror local x or set
   `yaw: 180` with x ~ -6.88 for the right-wall shelves.
7. **`entrance_chest_table` [−6.55, 12.65] is outside the hero frame** (it sits
   beside the hero camera at y = 13.45; only the back view shows it). The concept
   `a-golden-hour.png` (`gh_farright`) shows the open chest table and square box
   inside the hero view at the right wall behind the fortune table. If wanted in
   the hero composition, move the entrance-right cluster (chest table, frames,
   ladder, hoop) ~1 m hall-ward, e.g. chest table to y ~ 12.0 and
   `frames_right` to y ~ 11.1.
8. **Inventory counts vs `spec.md`:** trunks/suitcases are now 11 instances
   (trunk_a, b, c, e, f, g, h, i + suitcase_a, b, c) against "2 designs, 7
   copies"; birdcages are 5 (4 hanging + 1 resting) against 4 copies; gable
   windows were removed from the shell while `spec.md` still lists 3 stage + 2
   entrance round-arched gable windows. Update `spec.md` (or get owner sign-off)
   so the approved inventory matches what was built.
9. **Optional:** `diamond_box` faces +y (audience/hero view). In
   `side-wall-right.png` the diamond faces the room (+x). Not visible in either
   mock-up side view (out of frame); fine for the hero, mention only if an
   angled yaw (~ -30) is preferred.
