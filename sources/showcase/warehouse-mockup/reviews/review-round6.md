# Review round 6 — verdict

Checked `layout.json` (82 items), `build_mockup.py`, and fresh renders
(`afternoon_*` and `evening_*`, with zooms on side-right, back and hero around
the right wall and benches).

## Verdict: PASS — no BLOCKER or MAJOR remains.

## Round-5 MAJOR — fixed

- **Pulley / birdcage overlap:** `birdcage_right_a` is now at
  [-6.3, 2.8, 4.95] and `pulley_right` at [-6.8, 2.8, 5.05].
  - Geometry: cage spans x -6.50..-6.10; pulley block x -6.90..-6.70, main
    rope x -6.8, ropes/torus at x -6.94 and -6.66..-6.60 (closest gap 0.10 m
    between pulley torus and cage edge). Full item-vs-item overlap scan (AABB +
    exact SAT) reports no intersection between them or with any other item.
  - Brace/wall clearance: cage at |x| = 6.3 sits below the outward brace
    (brace z 5.03 there vs cage top 4.59 and chain top 4.64); pulley at
    |x| = 6.8 is outside the brace end at 6.45; pulley rope min x -6.94 stays
    clear of the wall at -7.0.
  - Renders: `afternoon_back.png` (zoomed crop) shows the gold birdcage and
    the pulley block with its two ropes and hook clearly separated side by
    side, as the concepts draw them either side of the post; `evening_back.png`
    matches. `afternoon_side_right.png` / `evening_side_right.png` show the
    pulley behind the cage with no rope through the cage (only expected depth
    alignment in the side projection — pulley is 0.5 m nearer the wall).

## Round-5 minor — fixed

- **Bench chain drapes:** link counts are now 10/10/9. The two padded drapes
  reach z ~ 0.075, meeting the floor padlocks (z 0.01-0.11); visible in
  `afternoon_side_left.png` bench crop and `evening_side_left.png` — chains run
  from the room-facing bench edge down to the padlocks and floor chain pile.

## Other checks

- Overlap scan across all 82 items plus the 12 inboard posts: only intended
  mounts remain (`pier_lantern` on post, `post_rope` / `post_rope_left` wrapped
  on posts) and the known `trunk_a`/`suitcase_a` AABB false positive (exact
  rotated boxes clear).
- Clear aisle x [-2, 2], y [-9, 12.5] has no intrusions.
- No regressions in hero, side-left, top plan, cutaway or grey renders.

Accepted stand-ins unchanged: rectangular roof windows, straight/shorter
braces, backdrops resting 0.17 m short of the post. Earlier reviews (round 3–5)
cover the fixed BLOCKER/MAJOR history.
