# Adversarial review — warehouse mock-up against accepted concepts

Reviewer: independent (did not build the mock-up).
Sources: `a-golden-hour.png`, `afternoon-clear.png`, `evening-practicals-a2.png`,
`side-wall-right.png`, `side-wall-left-v2.png`, `view-back.png`; mock-up renders
`afternoon_hero.png`, `evening_hero.png`, `afternoon_back.png`,
`afternoon_side_right.png`, `afternoon_side_left.png`, `afternoon_top_plan.png`,
`afternoon_cutaway.png`, `afternoon_grey_hero.png`; `layout.json`;
`spec.md`; `build_mockup.py`.

Axes: +x = left of hero picture, -x = right, -y = stage, +y = entrance, z up.
Not faulted: flat colours, crude stand-in geometry, missing haze/dust shafts,
missing textures, the grey 1.8 m figure.

---

## BLOCKER

### B1. Stage armchair and levitation box are on the wrong sides
- **Concept:** In every hero-view picture (`a-golden-hour.png` centre of stage,
  `afternoon-clear.png`, `evening-practicals-a2.png`, `side-wall-left-v2.png`
  stage right foreground) the red tufted armchair is **left of centre** and the
  brass-trimmed levitation chest on its trestle is **right of centre**.
- **Mock-up:** Swapped. In `afternoon_hero.png`, `evening_hero.png`,
  `afternoon_grey_hero.png`, `afternoon_cutaway.png` and `evening_cutaway.png`
  the pale box stands left of centre and the red armchair right of centre.
  `layout.json`: `armchair` pos [-1.1, -11.0, 0.55] (right of centre, since -x
  is picture-right); `levitation_box` pos [0.9, -11.3, 0.55] (left of centre).
- **Fix:** Swap the x signs: `armchair` -> [+1.1, -11.0, 0.55] (yaw near 0, a
  few degrees toward the audience); `levitation_box` -> [-0.9, -11.3, 0.55].
  Keep the armchair about 1.2 m left of the box and both inside the curtain
  opening (curtain at x = +/-3.15).

### B2. Dark wall arches repeated in every bay on both side walls
- **Concept:** Side walls are continuous brick for most of their length
  (`side-wall-left-v2.png`, `side-wall-right.png`, `a-golden-hour.png` left and
  right walls). There is one dark arched recess at the **stage flank** on the
  left (just before the stage-left corner: `side-wall-left-v2.png`, right
  third, dark arch behind the chair/ladder cluster) and the matching one at the
  right stage flank (`a-golden-hour.png` right of stage behind the magic box,
  `side-wall-left-v2.png` right foreground). Behind the right workbench there is
  only a shallow blinded brick arch, same brick colour, not a dark opening
  (`side-wall-right.png` centre). There are **no** floor-to-2.9 m dark arches
  behind the entrance-left trunks, behind the cape rack, behind the backdrops,
  or at the entrance-right wall.
- **Mock-up:** `build_mockup.py` builds a 1.5 m x 2.9 m dark arch panel
  (`brick_recess`) at `yc = -14 + 5.6*(k+0.5)` for `k = 0..4` on **both** walls:
  10 dark arches at y = -11.2, -5.6, 0.0, +5.6, +11.2 on each side. Visible in
  every render: `afternoon_hero.png` (both walls near and far),
  `afternoon_side_left.png`, `afternoon_side_right.png`, `afternoon_back.png`,
  `afternoon_cutaway.png`. They dominate the walls and read as deep doorways.
- **Fix:** In `build_shell()` keep only the stage-flank recess per side (bay 1
  of the drawing, i.e. the centre nearest the stage, around y = -11.2), make it
  shallow and brick-toned, not a dark flat panel. Delete the arches at
  y = -5.6, 0.0, +2.8/+5.6, +11.2 (all bays that hold the cape rack, workbench,
  backdrops and entrance clusters). Optionally add one shallow blind brick arch
  at the right workbench bay (y ~ 0, right wall) as in `side-wall-right.png`.

---

## MAJOR

### M1. Missing diamond-window "magic box" on a tall stand at stage-right, and its side table
- **Concept:** A small dark wooden box with a gold-framed diamond opening in its
  front panel stands on a tall four-legged stand in the stage-right corner:
  `a-golden-hour.png` (right of the stage steps, next to the steps, base on
  floor), `evening-practicals-a2.png` (right foreground, with a red strap),
  `side-wall-right.png` left third (far left), `side-wall-left-v2.png` right
  foreground, `view-back.png` left of the doors. A low wooden side table with
  papers/small chest stands beside it (`side-wall-right.png` left edge).
  `side-wall-left-v2.png` also shows a dark leather trunk and a brown suitcase
  at its base (mock-up already has `trunk_e/f` and `suitcase_c` nearby at
  [-5.75, -7.9]).
- **Mock-up:** No such box or side table anywhere in `layout.json`; the stage
  right strip is empty floor between the stage edge and the vanishing cabinet
  (`afternoon_hero.png`, `afternoon_side_left.png` right foreground,
  `afternoon_side_right.png` left third).
- **Fix:** Add `diamond_box` (0.5 x 0.4 x 1.5 m including stand) at about
  [-4.5, -9.3, 0] (just right of the stage front-right corner, clear of the
  4 m aisle) and a small side table (`side_table`, 1.2 x 0.6 x 0.8) at about
  [-5.9, -9.0, 0] against the right wall, plus one small chest on it. This is
  the most visible missing prop in the mock-up.

### M2. Missing second left-side prop table with arched-top object and chair (left stage-left bay)
- **Concept:** On the left wall, between the workbench and the stage, there is
  a **second table** (smaller than the workbench) carrying a black arch-topped
  cage/lantern object with gold trim, with a wooden chair beside it, leaning
  tall blank panels/frames behind it, a leaning ladder, a rolled pole and a low
  cream crate with a rope coil: `a-golden-hour.png` (left of stage, behind the
  workbench), `side-wall-left-v2.png` middle and right thirds (table with
  arched object, chair, frames, ladder, crate plus coiled rope),
  `evening-practicals-a2.png` left of the stage steps (the
  arched-top object is lit at left edge of stage), `afternoon-clear.png`.
- **Mock-up:** No second table and no chair anywhere. That bay (y -8.4 to -2.8,
  between posts) instead holds `wall_shelf_left_a` [6.74, -5.6], `trunk_c/d`
  [6.15, -7.0], `ladder_left` [6.25, -4.9], `frames_left_b` [6.45, -6.15],
  `crate_left_2` [5.9, -4.7], `rope_coil_left` [5.25, -4.15]. Visible in
  `afternoon_hero.png` left near the stage: a bookcase and stacked coloured
  trunks where the concept has the table and frames; `afternoon_side_left.png`
  right half and `afternoon_side_right.png` left.
- **Fix:** Add `prop_table` (about 1.4 x 0.6 x 0.85) at [5.5, -5.8, 0] with
  `arch_lantern` on top at [5.5, -5.4, 0.85], and a `chair` at [4.7, -6.4, 0]
  facing the table. Remove `wall_shelf_left_a` and `trunk_c/d` from this bay
  (see M5, M8). Keep `frames_left_b`, `ladder_left`, `crate_left_2` around the
  table and put `rope_coil_left` on/next to `crate_left_2` (z = 0.5 or beside
  it), matching `side-wall-left-v2.png`.

### M3. Cape rack is misplaced; in the hero view it reads on the wrong side of the workbench
- **Concept:** The cape/top-hat rack stands directly in front of the truss post,
  about 0.8-1.0 m off the left wall, immediately entrance-side of the post,
  with the left workbench immediately stage-side of the same post. The rack is
  left of the workbench in the picture, with the wall hook rail behind it:
  `a-golden-hour.png` left midground (rack in front of the big post, workbench
  to its right), `side-wall-left-v2.png` left third (rack in front of post,
  workbench to the right).
- **Mock-up:** `cape_rack` at [4.45, 2.6, 0] is 2.55 m off the left wall, and
  `workbench_left` at [5.95, 0.4, 0] is against the wall; in
  `afternoon_hero.png` the bench projects to the **left** of the cape rack
  (cape rack screen x ~378 px vs bench ~295-350 px), reversing the concept
  order, and the rack sits visually at the stage-side post line. Also
  `birdcage_left_a` [4.9, 2.8] hangs above the shifted rack.
- **Fix:** Move `cape_rack` to about [6.0, 3.4, 0] (in front of the y = 2.8 post,
  entrance side, 1 m off wall, yaw so the capes face the aisle). Move
  `workbench_left` to about [5.95, 1.0, 0] so its entrance end sits ~0.7 m
  stage-side of the post (span y -0.1 to +2.1). Move `birdcage_left_a` to
  [5.9, 2.8, 4.95] (hanging from the y = 2.8 tie beam above the rack).

### M4. Rolled backdrops and crate/rope are pulled apart and not grouped at the post
- **Concept:** The 5 rolled painted backdrops lean against the big right-hand
  post (the y = 2.8 truss line), with the wooden crate and its rope coil sitting
  directly in front of the roll bundle, almost touching, between the bundle and
  the fortune table; the rope trails on the floor:
  `a-golden-hour.png` right midground, `afternoon-clear.png`,
  `side-wall-right.png` middle third (`swr_c`: rolls lean on the post with the
  crate in front-left and rope on the floor), `view-back.png`.
- **Mock-up:** `backdrops_bundle` at [-6.15, 5.4, 0] is 2.6 m past the post at
  y = 2.8, standing flat in the middle of the next bay against the wall (inside
  a wall arch); `crate_right_1` at [-4.9, 3.3, 0] sits 2.1 m stage-ward of it.
  In `afternoon_hero.png` the crate is far to the left of the rolls with empty
  floor between them; `afternoon_side_right.png` shows the rolls leaning in an
  arch well past the post.
- **Fix:** Move `backdrops_bundle` to about [-6.2, 2.2, 0] (leaning on the
  stage-side/face of the y = 2.8 post, yaw so the rolls lean toward the post)
  and `crate_right_1` + `rope_coil_right` to about [-4.9, 2.6, 0] (in front of
  the bundle, rope trailing toward the aisle). The fortune table stays at
  [-2.75, 10.3, 0].

### M5. Wall shelves: wrong count and wrong positions
- **Concept:** Three shelving units total. Left wall: (a) near the
  entrance-left corner behind/left of the foreground trunk stack,
  `a-golden-hour.png` left edge, `side-wall-left-v2.png` far left; (b) against
  the wall directly behind the left workbench, `side-wall-left-v2.png` middle
  (shelf with boxes/trunks behind the bench), `a-golden-hour.png` behind bench.
  Right wall: one shelf unit against the wall just behind/at the backdrops post
  at the entrance end of the workbench bay, `side-wall-right.png` right third
  (`swr_c`, shelf behind the post), `a-golden-hour.png` behind the workbench /
  backdrops area. There is **no** shelf on the right wall at the entrance
  cluster (that wall has hooks, trunks, leaning frames, crates).
- **Mock-up:** Four shelves, three misplaced: `wall_shelf_left_a`
  [6.74, -5.6] sits in the left stage-left bay (should be behind the workbench);
  `wall_shelf_right_a` [-6.74, -3.9] sits between the cabinet and workbench
  (should be near the backdrops post); `wall_shelf_right_b` [-6.74, 8.8] is an
  extra at the right entrance where the concept has hooks/trunks/frames;
  `wall_shelf_left_b` [6.74, 6.8] is correct. Visible in
  `afternoon_side_left.png` (shelf beside the ladder at stage-left, shelf at
  entrance) and `afternoon_side_right.png` (shelf next to the cabinet, shelf at
  the right edge).
- **Fix:** Move `wall_shelf_left_a` to [6.72, 0.8, 0] (behind workbench_left).
  Move `wall_shelf_right_a` to [-6.74, 3.7, 0] (against the wall just
  entrance-side of the backdrops post, so the post stands in front of it).
  Remove `wall_shelf_right_b` (or, if a second right shelf is desired, put it
  at [-6.72, 9.8, 0] behind the entrance-end trunk/frame cluster — concept is
  ambiguous there, but it must not sit in the open at y = 8.8). Shelf contents
  are fine as stand-ins.

### M6. Birdcages: too far inboard, and one concept cage (resting on a dark trunk) is missing
- **Concept:** Left side shows three cages: (1) hanging from the beam above the
  entrance-left trunk/shelf cluster and slightly entrance-side of the cape rack,
  `a-golden-hour.png` upper left, `side-wall-left-v2.png` left; (2) **resting on
  top of a dark leather trunk** at about 1.1-1.2 m height in front of the
  entrance-left shelf, left of the cape rack, `a-golden-hour.png` lower left
  (`gh_farleft`), `side-wall-left-v2.png` left third; (3) hanging from the beam
  near the post between the workbench and the second table,
  `a-golden-hour.png`, `side-wall-left-v2.png` middle. Right side shows two:
  (4) hanging from the beam above the backdrops/post, `a-golden-hour.png`
  right mid, `side-wall-right.png` middle (`swr_c` top left); (5) near the
  entrance-end wall hook rail above the trunks, `side-wall-right.png` right
  third (`swr_c`). All hang close to the walls/posts (~1-1.5 m off the wall),
  not out over the aisle.
- **Mock-up:** Four cages, all hung from trusses at x = +/-4.5 to +/-5.0
  (2.0-2.5 m inboard). `birdcage_right_b` [-4.5, 8.4] lands large in the top
  right corner of `afternoon_hero.png` (not present in any concept hero view).
  No cage rests on a trunk; there is no dark trunk at the entrance-left cluster
  (only the white crate `crate_left_1` at [5.85, 5.3]).
- **Fix:** Hang cages close to the walls: `birdcage_left_a` ~[5.9, 2.8, 4.95]
  (above cape rack), `birdcage_left_b` ~[5.6, -2.8, 4.95] drop ~1.15,
  `birdcage_right_a` ~[-5.9, 2.8, 4.95] drop ~1.35 (above backdrops/post),
  `birdcage_right_b` ~[-5.9, 8.4, 4.95] drop ~1.65 (near the entrance-end hooks
  rail). Add the missing resting cage on a new dark trunk (e.g. `trunk_g`,
  0.85 x 0.55 x 0.5) at about [5.85, 5.6, 0] with a cage on top at z ~1.1 (this
  is a 5th cage; `spec.md` says 4 copies and should be corrected, or accept the
  4 hanging + 1 resting count as drawn in the concepts).

### M7. Chains and padlocks: wrong walls / extra wall panels
- **Concept:** Left wall has one continuous hook rail with chains and padlocks
  behind the cape rack and running toward the workbench (and starting near the
  trunk/cage cluster), `a-golden-hour.png` left, `side-wall-left-v2.png` left
  third. Right wall has its hook rail with chains, padlocks and a birdcage near
  the **entrance end** above the stacked trunks/leaning frames,
  `side-wall-right.png` right third (`swr_c`), `a-golden-hour.png` far right.
  The right wall between the cabinet and workbench carries leaning boards and
  a stool, not a chain panel (`side-wall-right.png` left-middle), and the wall
  behind the backdrops/post is plain brick. Chains also drape off both
  workbench fronts (mock-up has crude iron strips there — acceptable).
- **Mock-up:** `chains_right` [-6.86, -1.8] sits between the workbench and
  cabinet (not in concept); `chains_right_b` [-6.86, 4.0] sits behind the hoop
  near the backdrops (not in concept); nothing hangs at the right entrance-end
  cluster. `chains_left_b` [6.86, -3.4] sits in the left stage-left bay (not in
  concept). See `afternoon_side_right.png` (two chain panels mid-wall) and
  `afternoon_hero.png` right wall near the backdrops.
- **Fix:** Remove `chains_right` and `chains_left_b`. Move `chains_right_b` to
  about [-6.86, 8.6, 1.7] (wide rail at the entrance-end cluster, behind
  `frames_right`/trunks/`birdcage_right_b`, matching `side-wall-right.png`).
  Shift `chains_left` to [6.86, 3.4, 1.7] so it sits behind the cape rack at the
  y = 2.8 post and extends stage-ward toward the workbench. Optional: widen it
  or add a tiny second segment to reach the workbench entrance end.

### M8. Trunks: extra stack at left near stage; right entrance stack missing; count above spec
- **Concept:** Trunk/suitcase copies: (a) left foreground stack is 3 cases high
  with a suitcase in front and a separate dark trunk (with the resting cage) in
  front of the entrance-left shelf, `a-golden-hour.png` bottom left,
  `side-wall-left-v2.png` left; (b) right entrance-end stack of leather trunks
  under the wall hooks, `side-wall-right.png` right third (`swr_c`); (c) stage
  right beside the cabinet/magic box: dark leather trunk plus small brown
  suitcase, `a-golden-hour.png` right of stage, `side-wall-right.png` left
  third; (d) no stacked trunks on the left near the stage. `spec.md`: 7 copies
  of trunks and suitcases.
- **Mock-up:** `trunk_c/d` stacked at [6.15, -7.0] in the left stage-left bay
  (in a wall arch, visible in `afternoon_side_left.png` right of the ladder) —
  not in concept. `suitcase_b` [-5.65, 10.2] is the only piece at the right
  entrance cluster. Total 9 pieces (trunk_a/b/c/d/e/f + suitcase_a/b/c) vs 7 in
  spec. Left foreground stack is only 2 high (trunk_a, trunk_b + suitcase_a).
- **Fix:** Remove `trunk_c/d` from [6.15, -7.0] (this alone returns the count to
  the 7 copies of `spec.md`). Optionally add a third piece on the left
  foreground stack ([3.55, 10.0], z ~0.9) to match the 3-high stack, and use
  `suitcase_b` plus one more case at ~[-6.1, 9.4, 0] for the right
  entrance-end stack (keeping the total at 7 if the third left piece replaces
  it). Keep `trunk_e/f` [-5.75, -7.9] and `suitcase_c` [-5.2, -6.7] for the
  stage-right pair; keep `trunk_a/b` and `suitcase_a` left foreground.

### M9. Stage spotlights stand on the hall floor outside the stage instead of on the stage front corners
- **Concept:** `evening-practicals-a2.png` (zoom of stage): both tripod spots
  stand **on the stage floor** near the front-left and front-right corners,
  inside the curtain line, flanking the armchair and box and aiming across the
  stage.
- **Mock-up:** `stage_spotlight_left` [4.1, -8.75, 0.0] and
  `stage_spotlight_right` [-4.1, -8.75, 0.0]: z = 0, y = -8.75 (in front of the
  stage front at y = -9.6) and |x| = 4.1 (outside the stage half-width 3.7).
  Visible in `afternoon_hero.png`, `evening_hero.png` and
  `afternoon_cutaway.png` as tripods standing on the hall floor just outside
  the stage corners.
- **Fix:** Set support to stage and positions to about [3.0, -10.2, 0.55] and
  [-3.0, -10.2, 0.55], aiming at [0.5, -11.0, 1.6] and [-0.5, -11.0, 1.6]
  respectively. Check they do not collide with the curtains at x = +/-3.15.

### M10. Hoop on the left wall is extra; right-wall hoop at the entrance (golden-hour) is missing
- **Concept:** A large iron hoop hangs on the right wall above/right of the
  right workbench, `side-wall-right.png` middle (`swr_b`). A second large hoop
  hangs on the right wall at the entrance end behind the fortune table,
  `a-golden-hour.png` far right (`gh_farright`). No hoop appears on the left
  wall in any scale; the left wall near the stage has the second table, frames
  and ladder.
- **Mock-up:** `hoop_right` [-6.88, 2.0, 2.6] matches the workbench hoop
  (acceptable, slightly entrance-side of bench end). `hoop_left`
  [6.88, -5.2, 2.9] hangs on the left wall in the stage-left bay (visible in
  `afternoon_side_left.png` right half, C-shape above the ladder) — not in any
  concept.
- **Fix:** Remove `hoop_left` from the left wall (or relocate it to the right
  wall near the entrance, about [-6.88, 10.3, 2.6], to match
  `a-golden-hour.png`). Keep `hoop_right` around [-6.88, 2.0, 2.6].

### M11. Leaning frames: one misplaced on the left, two duplicates on the right
- **Concept:** Leaning panels/frames appear: (a) left entrance, dark panels
  against the dark trunk/shelf behind the cape rack, `a-golden-hour.png` left
  (`gh_farleft`); (b) left stage-left bay, tall blank panels behind the second
  table, `side-wall-left-v2.png` middle/right; (c) right wall between the
  cabinet and workbench (leaning boards, with stool/step-ladder),
  `side-wall-right.png` left-middle (`swr_a`, `swr_b`); (d) right entrance-end
  near the wall hooks (dark chalkboard plus boards), `side-wall-right.png`
  right third (`swr_c`), `a-golden-hour.png` far right.
- **Mock-up:** `frames_left` [6.45, -1.6] sits at the stage end of the
  workbench bay — no leaning frames there in concept. `frames_left_b`
  [6.45, -6.15] is roughly right for (b). `frames_right` [-6.55, 11.9] and
  `frames_right_b` [-6.5, 11.35] are 0.55 m apart on the same wall and
  visually overlap/duplicate at the entrance corner. Nothing at the right
  mid-wall between cabinet and workbench. See `afternoon_side_left.png` and
  `afternoon_side_right.png`.
- **Fix:** Move `frames_left` to about [6.45, 7.4, 0] (left entrance, against
  the wall behind the new dark trunk/cage, between `wall_shelf_left_b` and the
  cape rack). Keep `frames_left_b` near [6.45, -6.2, 0]. Move
  `frames_right_b` to about [-6.55, -2.2, 0] (between vanishing cabinet at
  y = -5.6 and workbench_right at y = 0.2). Keep `frames_right` at
  [-6.55, 11.5, 0] (entrance end).

---

## MINOR

### m1. Gable windows: rectangular, and the accepted concept pictures show plain brick gables
- **Concept:** Above the stage curtain the gable is solid brick with the
  truss/king post (`a-golden-hour.png` centre top, `side-wall-left-v2.png`
  right, `evening-practicals-a2.png`): no windows. Above the entrance doors the
  gable is also solid brick (`view-back.png` centre).
- **Mock-up:** `build_shell()` places 3 bright rectangular panes in the stage
  gable (x = -1.3, 0, +1.3, z ~7.5, 0.75 x 1.7 m) and 2 in the entrance gable
  (x = +/-1.3, z ~7.5, 0.75 x 1.6 m). Visible as a bright cluster above the
  curtain in `afternoon_hero.png`, `evening_hero.png`,
  `afternoon_grey_hero.png`, `evening_back.png`. `spec.md` calls for 3 + 2
  **round-arched** gable windows, so the count/placement follows the spec but
  not the concept pictures, and the shape is rectangular.
- **Fix:** Confirm with the owner. If kept per `spec.md`, give each window a
  round-arched head and slimmer proportions; if the concept pictures govern,
  remove all 5 so the gables read as brick.

### m2. Roof windows are rectangular flat skylights, not tall round-arched windows
- **Concept:** Each bay of each roof slope has a tall round-arched window unit
  (two arched lights with a central mullion and dense glazing bars), low on the
  slope just above the wall plate: `side-wall-left-v2.png` top (several units),
  `a-golden-hour.png` top left and right, `view-back.png` top.
- **Mock-up:** 5 per slope, one per bay, both slopes, at s = 1.45-3.65 m above
  the eaves, 1.2 m wide — count, sides and bay placement match. But each is a
  single flat rectangular 2x3-pane skylight lying in the roof plane
  (`build_shell()`, roof slope holes and mullions). Visible top of
  `afternoon_hero.png`, `afternoon_side_left.png`,
  `afternoon_side_right.png`, `afternoon_cutaway.png`.
- **Fix:** In the shell pass replace each rectangular hole with a tall
  round-arched opening (two arched lights with iron bars) so the silhouette
  matches; keep the existing bay centres and s-band.

### m3. Stage steps lack the flanking side blocks
- **Concept:** Wide 3-step centre stair with low cheek/newel blocks on both
  sides: `a-golden-hour.png` stage front, `side-wall-left-v2.png` stage front,
  `evening-practicals-a2.png`.
- **Mock-up:** Only the 3 centre steps (1.9 m wide) in
  `build_shell()`; no cheek blocks (`afternoon_hero.png` shows a small centre
  step block).
- **Fix:** Add two low blocks (~0.35 x 0.6 x 0.25 m) at the sides of the
  steps, x about +/-1.25, y = -9.3.

### m4. Left-hand entrance cluster missing its dark trunk and leaning dark panel
- **Concept:** `a-golden-hour.png` lower left / `gh_farleft`: a dark leather
  trunk sits in front of the entrance-left shelf with the resting birdcage on
  top and a dark panel leaning beside it; foreground stack is 3 high plus a
  suitcase in front.
- **Mock-up:** `crate_left_1` [5.85, 5.3] (a white crate) is the only low item
  there; no dark trunk; stack only 2 high. Covered partly by M6 and M8; treat
  the dark trunk from M6 as the fix.

### m5. Other concept-visible small items absent from the mock-up
- Wooden chairs and stools: beside the left second table
  (`side-wall-left-v2.png`), next to the vanishing cabinet and at the left of
  the right workbench (`side-wall-right.png`). None in `layout.json`.
- Open dark chest on a wooden table plus a square-front wooden box on a tall
  stand at the right entrance-end wall: `a-golden-hour.png` far right
  (`gh_farright`). Not present.
- Oil lantern standing on the floor at the base of the right post beside the
  backdrops: `side-wall-right.png` right third (`swr_c`). Not present (mock-up
  has only table, pier and door lanterns).
- Rope coil hanging on the post next to the vanishing cabinet:
  `side-wall-right.png` left third (`swr_a`). Not present.
- Fix: add as background-tier stand-ins at the positions above if budget
  allows; the most noticeable in the hero view are the chairs by the left
  table and the open chest/box at the right entrance wall.

### m6. Entrance door spacing and rendering
- **Concept:** `view-back.png` centre: two tall timber arched doors separated
  by a narrow brick pier (~0.5-0.6 m), iron strap hinges.
- **Mock-up:** doors at cx = +/-1.7 (1.2 m pier), rendered as dark leaves with
  a horizontal iron grid (`afternoon_back.png`, `evening_back.png`). Width
  2.2 m and height 3.4 m match spec.
- **Fix:** Optional: narrow the pier to ~0.6 m (cx = +/-1.4) and replace the
  grid bars with horizontal strap bands. Crude leaves themselves are fine.

### m7. Roof rafters: present and correctly placed; spacing coarser than concept
- `build_shell()` adds 2 common rafters per bay per side between the trusses
  plus purlins at s = 2.8, 5.6 and the ridge. The concepts show exposed rafters
  on both slopes between trusses (`a-golden-hour.png` roof crops,
  `side-wall-left-v2.png`), more densely spaced. Placement matches; no change
  required for a mock-up.

### m8. Shell structure verified correct (no action)
- 6 king-post trusses, 5 bays of 5.6 m, posts on both walls at each truss ✓
  (`afternoon_cutaway.png`, `afternoon_hero.png`).
- Roof windows 5 per side, one per bay, both slopes ✓.
- Stage 7.4 x 4.25 x 0.55 m, centred, 3 centre steps ✓.
- Curtains: back curtain, two side curtains and top valance ✓ (side curtains
  are slabs, acceptable crude shapes).
- 2 arched loading doors on entrance wall ✓, clear 4 m central aisle ✓,
  fortune table, crystal ball, 3 candlesticks, lantern and 9 cards ✓,
  vanishing cabinet with shelves/red interior against right wall near stage ✓,
  workbenches count 2 ✓, crates count 4 ✓, leaning ladders count 2 ✓,
  hanging lanterns 4 and tripod spots 2 ✓ (positions of spots fixed in M9),
  door lanterns 2 ✓.

---

## Recent additions check

| Addition | In concepts? | Placement verdict |
| --- | --- | --- |
| Wall shelves (4) | 2 left + 1 right (entrance-left, behind left workbench, right of backdrops post) | left_b OK; left_a, right_a misplaced; right_b extra (M5) |
| Rope coils | on right crate ✓; on/beside low crate near left 2nd table ✓; hanging on post by cabinet ✓ | crate coil OK once crate moves (M4); left coil on floor should sit on/next to crate_left_2 (M2); post coil missing (m5) |
| Extra trunks | none on left near stage; right entrance has a stack | trunk_c/d not in concept, remove or move to right entrance stack (M8) |
| Extra crates | 4 crates in concepts/spec | count OK (4); move crate_right_1 with backdrops (M4), crate_left_2 with second table (M2), crate_right_2 toward entrance cluster (~[-6.1, 7.0]) |
| Wall arches | only stage-flank recesses + shallow blind arch behind right bench | 10 dark arches are wrong; keep stage-flank only (B2) |
| Roof rafters | yes, both slopes between trusses | correct; spacing coarser (m7) |
| Extra frames | left entrance, left stage bay, right mid, right entrance | frames_left and frames_right_b wrong / duplicate (M11) |
| Extra chains | left behind cape rack–bench; right at entrance wall | chains_right (-1.8) and chains_left_b (-3.4) not in concept; chains_right_b misplaced (M7) |
| Extra hoops | right above workbench; right entrance (golden-hour) | hoop_right OK; hoop_left extra/misplaced (M10) |

---

## Item presence table

| Item | In concept (picture) | In mock-up |
| --- | --- | --- |
| Hall shell: floor, brick walls, trusses, roof deck | all | yes (arches B2, gable m1, roof windows m2) |
| Roof windows | gh, swl, v-b (5 per side, twin round-arched) | yes, 5/side, rectangular skylights |
| Gable windows | none visible in gh/swl/v-b (spec: 3+2 arched) | 3 stage + 2 entrance, rectangular |
| Side wall arches | stage flank left + right only (plus blind arch right bench) | 10 dark arches (5/side) |
| Stage (7.4 x 4.25 x 0.55) + 3 centre steps | gh, swl_c, ev | yes (no step side blocks) |
| Stage curtains back/sides/valance | gh, swl_c, ev | yes |
| Victorian armchair | gh, a-clear, ev, swl_c | yes, but wrong side (B1) |
| Levitation box on trestle | gh, a-clear, ev, swl_c | yes, but wrong side (B1) |
| Vanishing cabinet | gh, swr_a, v-b | yes, 1, right wall near stage |
| Stage spotlights on tripods | ev-a2 | yes, 2, but off stage (M9) |
| Truss-hung lanterns | ev-a2 (lit) | yes, 4 |
| Fortune-teller table | gh, v-b, swr? | yes, 1, right foreground |
| Crystal ball on stand | gh, v-b | yes |
| Candlesticks | gh (3), spec 2-3 | yes, 3 |
| Oil lanterns (table/pier/door/floor) | gh, swl_a, swr_c, ev | table + pier + 2 door = 4; floor lantern by right post missing |
| Workbenches | gh, swl, swr | yes, 2 |
| Second left prop table + arch-top object | gh, swl_b/c, ev | **no** (M2) |
| Cape / top-hat rack | gh, swl_a, v-b | yes, 1 (2 hats, 2 capes), misplaced (M3) |
| Rolled painted backdrops (5) | gh, swr_c, v-b | yes, 5 rolls, misplaced (M4) |
| Trunks and suitcases | gh, swl, swr | yes, 9 pieces vs spec 7; trunk_c/d extra (M8) |
| Wooden crates | gh, swr, swl | yes, 4 |
| Hanging birdcages | gh, swl, swr (3 left incl. 1 resting; 2 right) | yes, 4 hanging; 5th resting missing, too inboard (M6) |
| Dark trunk under resting cage | gh_farleft, swl_a | **no** (M6) |
| Leaning ladders | swl_b, swr_b, gh_farright | yes, 2 |
| Cabinet shelves/props inside | swr_a | yes |
| Chains and padlocks | gh, swl_a, swr_c | yes on walls (misplaced M7) + crude bench chains |
| Tarot cards | gh | yes, 9 |
| Leaning frames / blank panels | gh, swl, swr | yes, 4 groups; 2 misplaced/duplicate (M11) |
| Wall hooks / iron hoops | swr_b (right bench), gh_farright (right entrance) | yes, 2 hoops; hoop_left misplaced (M10) |
| Diamond-window magic box on stand | gh, swr_a, swl_c, v-b, ev | **no** (M1) |
| Side table + small chest beside magic box | swr_a, gh | **no** (M1) |
| Wooden chairs / stools | swl_b/c, swr_a/b | **no** (m5) |
| Open chest on table + square box on stand (right entrance) | gh_farright | **no** (m5) |
| Rope coil on right post by cabinet | swr_a | **no** (m5) |
| Light-shaft haze | gh, a-clear | not built (out of scope) |
