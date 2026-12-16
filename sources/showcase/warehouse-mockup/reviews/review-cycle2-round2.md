# Mock-up fidelity review — cycle 2, round 2 (independent adversarial)

Inputs inspected: all 14 refreshed renders in `mockup/renders/` (1280x720,
Dec 17 05:52-05:54), the updated signed plan, `layout.json`,
`build_mockup.py`, `mockup/README.md` and the six accepted concepts.
Pixel coordinates are in the 1280x720 renders; geometry was checked by
projecting plan coordinates through the new camera definitions.

Verdict: **not passed — 1 MAJOR, 4 MINOR.** No BLOCKER.
Every round-1 MAJOR is fixed except that the new `side_right` camera still
leaves the whole entrance cluster of the right wall (the concept `swr` right
third) outside the frame. The rest are documentation/crop items and accepted
flat stand-in limits.

---

## Verified fixed from round 1 (numbers / pixels)

- **M1 eaves sky slit.** Closure strip present (box x ±7.00, z 2.86..3.00;
  plan S14 updated to match). Scans of `afternoon_side_left.png` and
  `afternoon_side_right.png` find no near-white row in the wall-top band
  (previously a full-width 1-3 px line at y=341); `afternoon_hero.png` has
  1 near-white pixel in the wall band (previously many dashes). Evening sides
  show no sky line. Fixed.
- **M2 afternoon sun.** Builder direction (-0.82, +0.15, -0.51), 10.0.
  `afternoon_hero.png` bright floor patches now span x 673-991 px and
  1060-1096 px (right half of frame; previously 320-650 left), matching the
  `afternoon-clear.png` patch columns (709-959) and updated plan A1
  (x -3.1..-1.6, sweeping +y; right-wall patches attributed to sky fill).
  `afternoon_grey_hero.png` confirms the same patch position without albedo.
  Fixed.
- **M3 workbench lamp.** Light moved to a point at (-6.05, 0.24, 1.02), just
  below the shade rim (1.08), 30 W; clutter bay cleared. `evening_side_right.png`
  now shows the warm pool on the bench and boxes (bench pixels (90,89,64),
  lamp (202,160,134); previously ~10); `evening_hero.png` right bench area
  warm (72,35,0) with lamp highlight (240,204,196). Fixed.
- **M4 stage spots.** Aim points (±1.1, -13.0, 1.45), cone 32 deg, 800 W;
  apron lantern 240 W. `evening_hero.png`: gable flanks dark —
  (29,6,0) and (14,1,0) vs concept (36,22,12)/(21,18,15), previously
  (180,130,98)/(198,154,124); curtain pool peak (252,181,173) as planned,
  chest warm (169,108,37); only the stage-apron lantern core clips white
  (90 px around x 630, y 318 — the emissive lantern itself, as in the
  concept's lamp cores). Fixed.
- **M5 hero framing / foreground clusters.** Hero now 23 mm, half field
  38.0 deg. `afternoon_hero.png` and `evening_hero.png` show the left trunk
  stack + suitcase bottom-left (x 0-240 px) and the fortune table with
  crystal ball, three candles and oil lantern bottom-right (x 1090-1280 px),
  both cut by the frame edge as in the concepts; evening table candles and
  lantern glow (E6 now verifiable in hero). Curtain ~240 px wide (19%) as in
  the concept. Plan rows updated (table y 9.5, items y 9.18-9.72, trunks
  y 9.0, suitcase y 8.55; lights moved to match; aisle still clear: table
  inner edge -2.275 outside x -2). Fixed.
- **M5 side_left.** New camera (-4, 8, 1.6) -> (5, -2, 2.4) 24 mm gives the
  `swl` oblique 3/4: entrance items left (trunk_g 52 px, frames_left 126,
  cape rack 271), bench/shelf centre (444/414), ladder, frames_left_b, prop
  table, rolled poles, tub, crate, spot, armchair and stage at the right edge
  (669-1200 px). Good match to `side-wall-left-v2.png`. Fixed.
- **M5 back.** Back 24 mm, no grey figure. `afternoon_back.png` /
  `evening_back.png` match `view-back.png` framing: doors centre (~200 px),
  both entrance clusters, backdrops at left, table and trunk stack visible;
  evening door lanterns, table candles/lantern, truss lanterns glowing.
  Fixed.
- **Minors:** `afternoon_top_plan.png` now rotated 90 deg, full 28 m hall in
  frame (stage left, entrance right), trusses hidden; exposure 3.55/2.55
  lifts means to afternoon 54.6-60.4 (concept 60), evening hero 31.6
  (concept 33.4), evening sides 19-22 (previously 7-10), p50 16-22;
  grey figure hidden in all colour renders and only in the grey pass;
  floor lantern 70 W point at (-6.05, 2.95, 0.25) added and plan E12 added
  (`evening_side_right.png` shows its glow and pool at the post); backdrops
  lean now `top y - h*sin(11 deg)` per roll — outer roll surface at
  -5.59 + 2.62*0.191 + 0.11 = -4.98 on the post face, inner rolls stop
  0.07-0.12 short as planned (matches updated plan row). Fixed.

---

## MAJOR (remaining)

### M1. `side_right` still frames out the entire right-wall entrance cluster (concept `swr` right third)
- **File / region:** `afternoon_side_right.png` and `evening_side_right.png`,
  right side x 1000-1280 px: only `wall_shelf_right_a` (x~1070 px), the
  floor lantern (x~977 px) and bare wall appear; beyond that the frame ends.
- **Contradiction:** the accepted `side-wall-right.png` right third shows the
  entrance cluster: wall chain/hook rails, leaning frames, trunk stack,
  step-ladder, birdcage, hoop and the entrance chest table. With the new
  camera (4.0, 8.0, 1.6) -> (-5.0, -2.0, 2.4) 24 mm (half field 36.9 deg),
  projection puts those items far outside the frame: `birdcage_right_b`
  x 1657, `hooks_wall_right` 1760, `trunk_h` 1915, `hoop_entrance` 2108,
  `ladder_right` 2166, `frames_right` 2453, `entrance_chest_table` 3023 px
  (all > 1280). The camera stands at the entrance end (y 8.0), so items at
  y 8.4-12.3 are beside/behind it, and the view instead runs from the stage
  corner (armchair 77 px) through cabinet (569), bench (792), backdrops (921)
  to shelf_right_a (1070). The round-1 finding "side_right misses the
  entrance cluster" is therefore only partly fixed.
- **Fix:** move the side_right camera toward the stage half of the hall and
  widen slightly, e.g. camera (5.0, 1.5, 1.6) target (-6.8, 2.5, 2.4) at
  22 mm (half field 39.3 deg) — verified projection: cabinet x 50 px,
  bench 479, backdrops 648, shelf_right_a 716, birdcage_right_b 1018,
  trunk_h 1106, entrance_chest_table 1258, so the left-to-right order becomes
  cabinet, bench, backdrops, shelf, entrance cluster (matching `swr`);
  or shift target y to ~+2.5 with the camera at (4.8, 2.0, 1.6) 21 mm.
  Check the camera position (x 5.0, y 1.5) is clear of the left bench
  (x 5.95, y 1.0) — it is 0.95 m away, behind the view direction — and that
  the wall rails/chains at y 8.65-9.15, trunks, frames, ladder, hoop and
  entrance chest are all inside the frame in both states.

---

## MINOR

1. **`mockup/README.md` is not updated** despite the round-1 note. It still
   lists "hero (18 mm), back (22 mm), side_right (19 mm) and side_left
   (19 mm)", "top_plan: orthographic plan, roof hidden" (now also trusses
   hidden and rotated 90 deg), and an evening light list with no floor
   lantern (E12) and no workbench point at (-6.05, 0.24, 1.02), and does not
   state that the figure is hidden in colour renders. Update the camera
   block, top_plan note and light list to match `layout.json` and
   `build_mockup.py`.
2. **Plan E3 mock-up power.** Plan E3 says "~1000 W each in mock-up";
   `build_mockup.py` uses 800 W per stage spot. Change one to match the
   other (cosmetic; pixels already in range).
3. **`side_left` left-edge crop.** With the new camera `shelf_left_b`
   projects to x -127 px and `crate_left_1` to -47 px (cut off at the left
   edge), while `trunk_g` (52), `frames_left` (126) and the cape rack are in
   frame. The concept `swl` left third includes the entrance shelf and
   chains. Nudge the target y from -2.0 to about -1.5 or use 23 mm to pull
   the entrance shelf into frame (optional; trunk/cape cluster already
   reads).
4. **Flat-albedo stand-in limits (accepted).** Walls are flat salmon with no
   brick courses and the S21 blind arch behind the right workbench is not
   readable; trunks render bright red-orange and the tablecloth pale cream
   rather than brown leather / dark tan cloth; rolled backdrops read as
   flat leaning coloured boards, not five painted cylinders; no volumetric
   shafts/dust haze (A-mist, E11). These are the agreed low-fidelity
   stand-ins, not geometry/lighting faults.

---

## No regressions / other checks

- Structure and contacts still render correctly in the new views: low brick
  walls, 46.2 deg roof, posts, post-to-post ties, post-line plates, eaves
  girder chords + king struts + Y braces, wall plate, purlins, common rafters
  flanking clean 3x3 roof windows (no member crossing glazing), ladder and
  poles and frames leaning to the wall, backdrops against the post, shelves
  flush, hoops below the plate, all four hanging cages on rafter chains,
  pulley on the post-line plate, pier lantern on the left post, spotlight
  tripods on stage clear of steps and drapes, table items inside the top
  radius, entrance clusters and backdrops in the back view.
- Lighting: afternoon patches right half, fill through windows only; evening
  has no constant ambient, 4 hanging lanterns, pier, floor and door lanterns,
  table candles/lantern, warm workbench pool and stage pools all visible,
  gable flanks dark, dusk-blue panes.
- Top plan (both states) shows the complete 28 x 14 m hall, all clusters and
  the clear aisle; cutaway inspection views unchanged.
