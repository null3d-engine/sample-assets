# Review round 4 — inboard posts and added clutter

Checked `layout.json` (76 items), `build_mockup.py`, fresh renders (afternoon
hero/back/side_left/side_right/top_plan/cutaway/grey_hero, evening
hero/back/side_left/side_right) against `a-golden-hour.png`,
`afternoon-clear.png`, `evening-practicals-a2.png`, `side-wall-right.png`,
`side-wall-left-v2.png`, `view-back.png`.
Axes: +x = left of hero picture, -x = right, -y = stage, +y = entrance.

## Verdict

- **No BLOCKER.**
- **4 MAJOR:** one new accidental overlap created by the inboard post
  (`crate_right_1` impaled on the right post), one new item built backwards
  (`hooks_wall_right`), and two concept clutter groups still missing/too sparse
  (workbench chains and bench-foot piles; left entrance wall hook rail).
- The inboard posts themselves are faithful in count, spacing, braces and
  side-aisle relation; aisle is clear; remaining items are minor.

---

## BLOCKER

None.

## MAJOR

### M1. Right post at (-4.8, +2.8) passes through `crate_right_1` and `rope_coil_right`
- **Concept:** The crate with rope sits on the floor in front of the rolled
  backdrops, clear of the big post (`a-golden-hour.png` right mid, `gh_post_right`;
  `side-wall-right.png` middle).
- **Mock-up:** After the posts moved inboard, the y = +2.8 right post
  (column x -4.98..-4.62, base block x -5.05..-4.55, y 2.55..3.05) sits on top
  of `crate_right_1` [-4.9, 2.6] and `rope_coil_right` [-4.9, 2.6, 0.5]:
  exact intersection 0.36 x 0.32 x 0.50 m with the column and 0.50 x 0.39 with
  the base. Visible in `afternoon_side_right.png` (white crate wrapped around
  the post base), `afternoon_hero.png` (`h_cratepost` crop), `evening_side_right.png`,
  `afternoon_back.png` (left foreground).
- **Fix:** Move `crate_right_1` and `rope_coil_right` to about [-5.5, 3.7, 0]
  and [-5.5, 3.7, 0.5] (stage-side of the post and clear of it: crate footprint
  x -5.89..-5.11, y 3.36..4.04; post base ends y 3.05, backdrops end y 2.63,
  shelf_right_a starts x -6.61, floor_lantern [-6.05, 2.95] clear). Alternative
  in-room spot: [-4.4, 3.6, 0] (room-side of the post line, clear of base y 3.05).

### M2. Workbench clutter still far too sparse (chains, padlocks, floor piles, bench tops)
- **Concept:** Both workbenches are the densest clutter points in the hall:
  heavy chains hang in long loops from the front edge of the bench to the floor
  with padlocks and a chain pile at the foot; tops are crowded with vice,
  bottles, jars, cups, boxes; lower shelves are crammed with cases, bottles and
  cartons. See `a-golden-hour.png` (`gh_post_left`, `gh_posts_wide`),
  `side-wall-left-v2.png` middle (`swl_b`), `side-wall-right.png` middle
  (`swr_b`), `view-back.png`.
- **Mock-up:** `build_item()` for `workbench*` builds only 2-3 boxes on top, one
  lower-shelf board, two thin 0.5 m iron strips at the front, and one torus.
  Renders (`afternoon_side_left.png` `sl_bench` crop, `afternoon_side_right.png`
  `sr_bench` crop, `evening_side_left.png`) show nearly bare tables with no
  hanging chain loops, no padlocks and no floor pile. The only floor items are
  small rope coils away from the benches: Rope_floor_left [4.45, 0.9] is 1.1 m
  in front of the left bench front (x = 5.525); `rope_floor_right` [-4.35,
  -4.9] is 1.2 m room-side of the cabinet and ~5 m from the right bench
  (y = 0.2).
- **Fix:** In the workbench builder add: 2-3 chain loops with padlocks hanging
  from the bench top front edge down to the floor (left bench room-facing face
  x ~ 5.5, y ~ 0.1..1.8; right bench room-facing face x ~ -5.55, y ~ -0.4..0.9)
  and a chain/rope pile with padlock on the floor at each bench foot, about
  [5.05, 0.2, 0] and [-5.1, 0.2, 0]. Move `rope_floor_left` to about
  [5.05, 0.15, 0]; move `rope_floor_right` to the cabinet foot at about
  [-5.45, -5.15, 0] (clear of cabinet front x -6.075, stool [-6.15, -4.4],
  post lines). Add 3-4 more small boxes/bottles/jars on each bench top and lower
  shelf.

### M3. Left wall entrance-end hook rail with chains/padlocks/rings is missing
- **Concept:** `a-golden-hour.png` far left wall (`gh_farleft`; entrance side of
  the metal shelf, above the foreground trunk stack) shows a long wall rail of
  hooks with heavy chains, padlocks and iron rings; the same wall rail appears
  at the right edge of `view-back.png`.
- **Mock-up:** Left-wall wall clutter stops at y = 4.1: `chains_left` spans
  y 2.5-3.9 and `hooks_wall_left` spans y 1.65-2.15. There is no hook/chain rail
  at the left entrance end (y 7.8-10); `afternoon_hero.png` and
  `afternoon_side_left.png` show bare brick behind the foreground trunk stack
  and entrance-left shelf.
- **Fix:** Add a left-wall entrance rail, e.g. `chains_left_b` at [6.92, 8.6,
  1.75] yaw 90 (1.4 x 0.06 x 0.9) plus `hooks_wall_left_b` at [6.88, 9.4, 1.95]
  yaw 90 (with 1-2 padlocks/rings on the hooks). Clear of `wall_shelf_left_b`
  (ends y 7.5), `trunk_g` and the foreground stack; wall area y 7.8-9.8 is free.

### M4. `hooks_wall_right` is built backwards — hooks and rings point into the wall
- **Concept:** `side-wall-right.png` right third (`swr_c`) and
  `a-golden-hour.png` far right show the right entrance wall hook rail with
  iron hooks and rings projecting into the room above the stacked trunks.
- **Mock-up:** `hooks_wall_right` is at [-6.88, 7.6, 2.0] with `yaw: 90`. The
  `hooks_wall` builder protrudes along local +y, which yaw +90 maps to world
  -x (into the wall at x = -7.0): hook tips land at x ~ -7.01 and the ring
  centres at x ~ -6.99, buried in the brick. Only the rail plate is visible;
  the hooks/rings do not read in `afternoon_back.png` / `evening_back.png`.
- **Fix:** Set `yaw: -90` on `hooks_wall_right` (mirror of the correctly
  oriented `hooks_wall_left` at yaw 90). Hooks and rings then sit at
  x -6.86..-6.75 facing the room; keep [-6.88, 7.6, 2.0] or nudge to y 8.9 to
  sit with `chains_right_b` (y 8.15-9.45).

---

## MINOR

1. **All four hanging birdcage chains now pass through the outward brace.**
   The braces run from each post (x = +/-4.8, z = 4.15) up to the tie beam at
   x = +/-6.45, z = 5.12. `birdcage_left_a` +/-5.9 y 2.8, `birdcage_left_b`
   +/-5.6 y -2.8, `birdcage_right_a` -5.9 y 2.8 and `birdcage_right_b` -5.9
   y 8.4 hang from the same truss lines with chain bottoms at z 3.92-4.42;
   the brace at those x is z 4.62-4.86, so every chain cuts the brace.
   Fix: hang the four cages from the tie beam at x = +/-6.6 (outside the brace
   end at 6.45, still 0.4 m off the wall), or inward at x = +/-3.0, or shorten
   the outward brace to x = +/-5.3.
2. **Backdrops no longer lean on a post.** `backdrops_bundle` [-6.2, 2.2] now
   stands free ~1.4 m wall-side of the (-4.8, 2.8) post; the concept rolls rest
   against the big post (`swr_c`, `gh_post_right`). Optional: after moving
   the crate (M1), lean the bundle against the post's stage-side face around
   [-5.5, 2.2, 0] (keeps the wall-side gap clear).
3. **Floor clutter positions.** `rope_floor_left` [4.45, 0.9] floats mid-floor
   between post line and bench (concept pile is at the bench foot) — see M2.
   `rope_floor_right` [-4.35, -4.9] floats ~0.85 m room-side of the post line
   and ~1.2 m in front of the cabinet; concept dark rope/chain pile lies at the
   cabinet/stool base — move to about [-5.45, -5.15, 0]. `chains_floor_right`
   [-5.25, 8.2] comes within 1 cm of the y = 8.4 post base (x -5.05..-4.55,
   y 8.15..8.65) — nudge to [-5.5, 8.1, 0]. `chains_floor_left` [4.9, 6.3] is
   clear (0.4 m from crate_left_1, 0.4 m from post line) — OK.
4. **`hooks_wall_left` [6.88, 1.9] sits between two rails** (`wall_shelf_left_a`
   ends y 1.55; `chains_left` starts y 2.5) with 0.35 m gaps. Optional: run it
   continuous (shift `chains_left` to y 2.9 or widen hooks).
5. **Missing smaller concept clutter (place explicitly if adding):**
   - Hanging wooden pulley/tackle block with rope from the tie beam above the
     right backdrops/post (`gh_post_right`, `swr_c`): add `pulley_right` from
     the y = 2.8 tie beam at about [-6.6, 2.8, 4.0] (clear of the outward
     brace end at 6.45; pulley and rope hang to ~3.0 m, clear of
     `wall_shelf_right_a` top 2.2).
   - Rope coil + iron hook on the left post y = -2.8 (`swl_b` middle shows the
     coil on the post between workbench and prop table): add `post_rope_left`
     at [4.62, -2.8, 1.55] (mirror of right `post_rope`; wraps the room-side
     face x = 4.62).
   - Rope-tied wooden box on the floor beside the left workbench entrance end
     / right of the cape rack (`gh_post_left`, `view-back`): add
     `crate_left_3` at about [5.3, 2.05, 0] (clear of the post base, which
     starts y 2.55).
   - Small chest on the floor at the stage-left corner (`side-wall-left-v2`
     right third): add `stage_box_left` at about [4.4, -9.4, 0] (stage edge
     x 3.7; post base y -8.65..-8.15, clear).
   - Bottles/jars/cups/vice clutter on bench tops/lower shelves and a few
     extra cartons/boxes around the left entrance trunk stack and under the
     benches (see M2).
6. **Braces shorter/flatter than concept** (optional). Mock-up braces run from
   z = 4.15 to 5.12 (0.97 m rise over 1.65 m run); concept branches are taller
   (about 1.5 m rise) with a slight curve. Acceptable crude geometry; start
   branches at z ~ 3.7 if a stronger Y read is wanted.
7. **Metadata/spec leftovers.** `layout.json` hall `post_inset` is still 0.3
   while posts are at x = +/-4.8 (2.2 m inset); update to 2.2 or add
   `post_x: 4.8`. `spec.md` was not updated for round 4: room table still says
   "wall posts" (describe inboard posts, base blocks, branched braces); item 30
   rope coils says 3 (now 5 with the two floor ropes); item 23 hooks/hoops
   count 4 (now 2 hoops + 2 wall hook rails); add rows for floor chains and
   wall hook rails.
8. **Intended contacts (no action).** `pier_lantern` [4.55, 2.8, 2.55] overlaps
   the post face by ~0.07 m (mounted on bracket; nudge x to 4.47 for exact
   clearance if desired); `post_rope` [-4.62, -2.8, 1.55] wraps the post face by
   0.03 m (intended).

---

## Answers to the three questions

1. **Inboard posts, count, spacing, braces, side aisles — faithful overall.**
   6 truss lines, 1 post per side per line (2 per line, 12 posts), at
   x = +/-4.8 = 2.2 m from the brick walls, 0.36 m square, 5.2 m tall, with
   0.5 m base blocks and a pair of straight braces branching from the post
   (z 4.15) to the tie beam at x = +/-3.15 and +/-6.45. This creates the ~2 m
   side aisles that the concepts use for shelves, cape rack, backdrops, trunks
   and benches, with the central aisle (x +/-2) and stage front left clear
   (`afternoon_top_plan.png`, `afternoon_back.png`, `afternoon_side_left.png`,
   `afternoon_hero.png`, `evening_grey_hero`-class views). Gable-line posts at
   y = +/-14 stand beside the stage and entrance doors as in `view-back.png`
   and `golden-hour`. Defects: M1 collision with the crate; minor 1 brace/cage
   chains; minor 2 backdrops no longer touch the post; minor 6 brace shape.

2. **New floor ropes/chains and wall hook rails — mostly right, with one
   overlap and one orientation bug.** `hooks_wall_left` is correct and reads as
   a 4-hook rail with rings on the left wall behind the workbench entrance end
   (visible in `afternoon_side_left.png` and `evening_side_left.png`), though
   slightly short of both neighbours (minor 4). `hooks_wall_right` is backwards
   (M4). `chains_floor_left` [4.9, 6.3] sits sensibly beside the entrance-left
   crate/trunk cluster; `chains_floor_right` [-5.25, 8.2] is next to the
   entrance-right cluster but nearly touches the y = 8.4 post base (minor 3).
   `rope_floor_left` and `rope_floor_right` are placed in open side-aisle floor
   away from the furniture they belong to (M2 / minor 3). No aisle intrusion:
   the nearest new floor items are at |x| = 4.18-4.28, well outside the 4 m
   clear aisle. No item-item overlaps besides the pre-existing intended stack
   contacts; the only new overlap from round 4 is the post/crate collision
   (M1).

3. **Still missing or too sparse vs the concepts (in priority order):**
   - Workbench chain drapes with padlocks and floor chain piles at both bench
     feet, plus crowded bench tops/lower shelves (M2) — the largest gap.
   - Left wall entrance-end hook/chain/padlock rail above the trunk stack (M3).
   - Ceiling pulley/tackle with rope over the right backdrops post (minor 5).
   - Rope coil and hook on the left post at y = -2.8 (minor 5).
   - Rope-tied wooden box at the left bench entrance end / right of cape rack
     (minor 5).
   - Small chest on the floor at the stage-left corner (minor 5).
   - Bottles/jars/cups/vice on bench tops and more cartons/boxes around the
     benches and left entrance stack (minor 5 / M2).
   - Trailing rope from the right crate on the floor and a few scattered chain
     links/padlocks at bench feet (fold into M2).
