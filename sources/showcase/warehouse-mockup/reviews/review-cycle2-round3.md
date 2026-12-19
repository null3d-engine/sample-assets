# Mock-up fidelity review — cycle 2, round 3 (independent adversarial)

Inputs inspected: all 14 refreshed renders in `mockup/renders/` (1280x720,
Dec 17 05:57-05:58), the updated plan, `layout.json`, `build_mockup.py`, both
README files and the six accepted concepts. Coordinates are 1280x720 render
pixels; positions were checked by projecting layout coordinates through the
camera definitions in `layout.json`.

Verdict: **no BLOCKER, no MAJOR; 1 MINOR remains.** The renders are faithful
in structure, contacts, lighting and cluster content. One claim from the
round-2 fix does not hold numerically: the `side_left` target nudge still
leaves the entrance shelf `wall_shelf_left_b` (and the entrance-corner wall
rails) outside the frame — only a ~14 px sliver shows. Fix that one camera
setting and the mock-up passes.

---

## Verified fixed from round 2

- **M1 `side_right` entrance cluster.** Camera now (5.0, 1.5, 1.6) target
  (-6.8, 2.5, 2.4) 22 mm. Projection: cabinet x 50 px, bench 479, backdrops
  648, shelf_right_a 716, floor_lantern 676, birdcage_right_b 1018,
  hooks_wall_right 1040, trunk_h 1106, hoop_entrance 1122, ladder_right 1150,
  frames_right 1182, entrance_chest_table 1258 — all inside the frame in
  left-to-right concept `swr` order. `afternoon_side_right.png` and
  `evening_side_right.png` confirm: cabinet, post, ladder_right_b, bench with
  hoop/backdrops against the post, shelf, hook rails, cage, trunk stack,
  frames, ladder and chest all visible; evening shows the workbench pool,
  shelf, floor lantern and door-lantern-lit entrance cluster. Fixed.
- **Minor 1 README/docs.** `mockup/README.md` and
  `sample-assets-warehouse/sources/showcase/warehouse-mockup/README.md`
  list hero 23 mm, back 24 mm, side_right 22 mm, side_left 24 mm, the
  rotated top plan with roof and trusses hidden, the workbench point and
  floor lantern in the evening list, and the figure as grey-pass only. Fixed.
- **Minor 2 plan E3.** Now "~800 W each in mock-up", matching
  `build_mockup.py` (800 W, 32 deg, aim ±1.1,-13.0,1.45). Plan camera note
  also matches `layout.json` (23/24/22/24 mm). Fixed.
- **No regressions (pixels).** Eaves slit: 0 near-white pixels in the wall
  band of `afternoon_side_right.png`; the 51 near-white pixels in
  `afternoon_side_left.png` are the bright roof-window pane at x 726-918,
  y 280-315, not the wall top. Afternoon hero patches remain x 673-1091 px
  (right half). Evening hero gable flanks (29,6,0)/(14,1,0), curtain pool
  peak (251,181,174), chest warm, workbench pool visible (side_right bench
  ~90). Exposure means: afternoon 54.7-60.7, evening hero 31.7, back 30.5,
  sides 19-26 (concepts 60/60/33). Hero (`afternoon_hero.png`,
  `evening_hero.png`, grey pass), back (24 mm, no figure) and both top plans
  unchanged from the verified round-2 build; cutaways unchanged.

---

## MINOR

### 1. `side_left` still crops the entrance shelf and entrance-corner rails
- **Files / region:** `afternoon_side_left.png` and `evening_side_left.png`,
  left edge x 0-20 px.
- **Contradiction:** the round-2 fix ("target y nudged to -1.5 at 24 mm so
  the entrance shelf/crate are in frame") does not do so. With camera
  (-4, 8, 1.6) -> (5.0, -1.5, 2.4) 24 mm: `wall_shelf_left_b` (x 6.985,
  y 6.1..7.5) projects to x -191..+4 px (centre -89) — only a ~14 px side
  sliver shows at the far left (visible in the crop as the edge of the
  shelving); `chains_left_b` (y 8.6) projects to -248 px and
  `hooks_wall_left_b` (y 9.45) to -539 px — fully out; `crate_left_1` centre
  -12 px, partly visible. The concept `side-wall-left-v2.png` left third
  shows that entrance shelf with boxes and the chain rail clearly. All other
  left-wall clusters (trunk_g + resting cage, frames, cape rack, bench,
  shelf_left_a, ladder, prop table, rolled poles, tub, crate, spotlight,
  armchair and stage) are correctly in frame (x 40-1200 px).
- **Fix:** widen `side_left` to 22 mm and aim slightly more toward the
  entrance: camera (-4.0, 8.0, 1.6) target (5.5, -0.5, 2.4) 22 mm. Verified
  projection with that setting: shelf_left_b centre 77 px (near edge 148),
  cape rack 398, bench 548, ladder 753, prop table 831, rolled poles ~850,
  spotlight 1064, armchair 1153 — entrance shelf and stage both inside the
  1280 frame (curtain right edge cut at the frame edge as in the concept);
  `chains_left_b` rail (y 7.9-9.3) enters at the left edge around x 0-30.
  Update `layout.json`, plan camera note and both READMEs to the new values,
  re-render.
- **Accepted stand-in limits unchanged:** flat salmon walls without brick
  courses or readable blind arch; red-orange trunks and pale tablecloth;
  backdrop rolls as flat coloured boards; no volumetric shafts/haze; roof
  windows rectangular. These are recorded and not counted as faults.
