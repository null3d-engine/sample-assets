# Review round 5 — verdict

Checked `layout.json` (82 items, hall `post_inset` 2.2, `post_x` 4.8),
`build_mockup.py`, updated `spec.md`, and fresh renders (`afternoon_*` and
`evening_*`).

## Verdict

- **No BLOCKER.**
- **1 remaining MAJOR (new accidental overlap):** the added ceiling pulley
  `pulley_right` hangs at the same point on the y = 2.8 tie beam as
  `birdcage_right_a`, so its rope passes through the cage.
- All four round-4 MAJOR findings (M1–M4) are fixed; aisle is clear and no
  other item/post overlaps exist.

## Round-4 findings — fix/verdict

| Round-4 finding | Verdict | Evidence |
| --- | --- | --- |
| **M1** Post impaled `crate_right_1` + `rope_coil_right` | **Fixed** | Both at [-5.5, 3.7, 0] / z 0.5. Exact overlap check clear of post column/base (y 2.55-3.05), backdrops (y 1.82-2.67), shelf_right_a and floor_lantern. Renders `afternoon_side_right.png`, `afternoon_hero.png`, `evening_hero.png` show the crate with rope sitting clear in front-right of the rolls. |
| **M2** Workbench clutter too sparse | **Fixed** | Workbench builder adds three hanging chain drapes with padlocks on the room-facing edge (`room_side` derived from bench x), bottles/jars/cups on top, three lower-shelf boxes, bench-foot chain pile and trailing rope. Visible in `afternoon_side_left.png` (`sl_bench`), `afternoon_side_right.png` (`sr_bench`), `evening_hero.png`. `rope_floor_left` moved to [5.05, 0.15] (left bench foot, clear of pile and crate_left_3); `rope_floor_right` to [-5.45, -5.15] (cabinet foot, clear of cabinet/stool). |
| **M3** Missing left entrance hook rail | **Fixed** | `chains_left_b` [6.92, 8.6, 1.75] yaw 90 + `hooks_wall_left_b` [6.88, 9.45, 1.95] yaw 90. Visible as horizontal chain rail + hook rail on the left entrance wall beside `wall_shelf_left_b` in `afternoon_side_left.png` (`sl_left`) and `afternoon_hero.png`. Clear of shelf (ends y 7.5) and trunk stack. |
| **M4** `hooks_wall_right` backwards | **Fixed** | `yaw: -90` at [-6.88, 8.9, 2.0]; hooks/rings now project from x -6.86 to -6.75 into the room, aligned with `chains_right_b` (y 8.15-9.45). Visible on the right wall in `afternoon_back.png` (`b_left`). |
| Minors 1–5 (braces/cage chains, backdrops at post, floor clutter spots, hook-rail gaps, missing small props) | **Fixed / addressed** | Cages moved to x +/-6.5-6.55, outside the brace span (brace ends at 6.45; at x 6.3-6.45 brace z >= 5.03, above chain tops 4.95) — clear. `backdrops_bundle` [-5.45, 2.25] yaw 90 leans toward the post (0.17 m gap, no overlap). `chains_floor_right` [-5.5, 8.1] now 0.24 m clear of the y = 8.4 post base. `hooks_wall_left` moved to y 2.05 (0.2-0.25 m gaps to shelf and chains). `pulley_right`, `post_rope_left` [4.62, -2.8, 1.55], `crate_left_3` [4.75, 1.95], `crate_stage_left` [4.4, -9.4] all added; crate_left_3 clear of post base (y gap 0.34) and bench; crate_stage_left clear of stage edge (x 3.7) and post base. |
| Minor 6 braces, minor 7 metadata/spec | **Addressed** | Braces unchanged (acceptable crude); `layout.json` `post_inset` 2.2 + `post_x` 4.8; `spec.md` updated (inboard posts, rows 23/30/34–37). |

## Remaining BLOCKER / MAJOR

### MAJOR-1. `pulley_right` overlaps `birdcage_right_a` on the y = 2.8 tie beam
- **Mock-up:** `birdcage_right_a` at [-6.55, 2.8, 4.95] (cage x -6.75..-6.35,
  z 3.98-4.37, chain z 4.22-4.95) and `pulley_right` at [-6.6, 2.8, 5.05]
  (block x -6.7..-6.5, z 3.67-3.99; main rope at x -6.6, z 3.95-5.05; side
  ropes/torus to x -6.74/-6.46, z down to 2.79). AABB overlap
  0.20 x 0.20 x 1.95 m (exact SAT true); in 3D the pulley's main rope runs
  down through the cage interior and the block touches the cage bottom. Visible
  in `afternoon_side_right.png` (`sr_pulley`: white pulley ropes sitting in /
  behind the golden hanging cage beside the post) and in the back view.
- **Concept:** `side-wall-right.png` middle and `a-golden-hour.png`
  (`gh_post_right`) show the birdcage hanging above the backdrops on one side
  of the big post and the pulley/tackle block on the other side of the post —
  they do not share a hanging point.
- **Fix:** Separate them on the near-wall clear span of the tie beam (clear of
  the outward brace at x = 6.45): move `birdcage_right_a` to about
  [-6.3, 2.8, 4.95] (chain at x 6.3 stays below the brace, which is at z 5.03
  there) and move `pulley_right` to about [-6.8, 2.8, 5.05] (ropes x -6.94 to
  -6.66, clear of wall at -7.0; gap to cage 0.16 m). Or pull `pulley_right`
  inward to x ~ -3.0 (inward of the brace end at 3.15), though the near-wall
  option keeps it beside the backdrops post as the concept draws it.

## Remaining minor notes

1. Workbench chain link stacks end at z ~ 0.24-0.42 while the padlock boxes sit
   at z = 0.06 — a small gap between chain bottom and padlock on the floor.
   Acceptable flat stand-in, or add one or two more links per drape to close it.
2. `backdrops_bundle` leans toward the post but stops ~0.17 m short of touching
   it; cosmetic.
3. Outward braces remain straight and a little shorter/lower than the concept's
   taller Y branches; accepted crude geometry.
4. Intended mount contacts only: `pier_lantern` touches the post face (~0.07 m),
   `post_rope` / `post_rope_left` wrap post faces (~0.03 m); `trunk_a` /
   `suitcase_a` AABB touch is a false positive (exact rotated boxes clear).
5. No aisle intrusions: clear zone x [-2, 2], y [-9, 12.5] has no floor items;
   all new floor clutter sits in the side aisles (|x| >= 4.06). Top plan shows
   balanced side-aisle clutter with the centre clear.
