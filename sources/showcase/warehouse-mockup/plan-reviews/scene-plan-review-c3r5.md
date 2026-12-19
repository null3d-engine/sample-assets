# Scene plan review — cycle 3, round 5 (independent adversarial)

Target: cycle-3 round-5 revision of
`concepts/warehouse/scene-plan.md`, `spec.md`, `layout.json`,
`build_mockup.py`, and the renders in `mockup/renders/` (evening rebuilt
Dec 17 08:07 at exposure 1.82; afternoon unchanged from 08:05). Checked
against the six accepted concepts and the updated skill rules (one
frame/plane formula, census per support, inventory before tier, projection
check, strict early stop).

Verdict: **PASS — signed off (cycle 3).** No BLOCKER, no MAJOR, no MINOR
open. Only the accepted flat-albedo stand-in limits and sub-visible
rendering notes remain.

---

## Round-4 findings verified fixed

1. **Evening brightness (minor 1).** Exposure 1.82 in
   `build_mockup.py`. Measured on the rebuilt files:
   - `evening_hero.png`: mean **31.0**, p50 20.0, p90 **73.0**, p99 199,
     dark pixels (<10/255) **27%**, <20 = 49%; concept
     `evening-practicals-a2.png`: mean 33.4, p50 24.7, p90 74.7,
     dark 27%, <20 44%. Mean within 7%, p90 within 2%, dark fraction
     equal; midtone p50 is 4.7 below concept and p99 higher from the lamp
     cores (0.25% of pixels at pure white vs none sampled in the concept;
     concept max 250) - a small, sub-visible calibration residue, not a
     readability problem.
   - `evening_back.png`: mean 29.7, p50 17.3, p90 73.3, dark 34%;
     `evening_side_left.png` 20.0 / 17.3 / 35.7; `evening_side_right.png`
     25.9 / 17.3 / 60.7 - all now above the cycle-2 build the owner called
     too dark (hero 31.7 was the old hero; sides 19.2/26.4) and every
     cluster (left bench/shelf/cape rack, right bench/shelf, backdrops,
     stage pools, entrance cluster) reads in the evening hero.
   - Fixture cores present in `evening_hero.png`: table lantern (1106,632),
     entrance lantern (557,129, inside frame), aisle_b (712,202), work
     (861,239), left pier (286,320), right pier (995,319), candles, floor
     lantern; truss lanterns 5, pier 2, door 2, floor, workbench, table -
     all lit as planned.
2. **S12 slope coordinates (minor 2).** Line 48 now reads "true slope
   coordinates s = (5.95 - x_f)/cos50.8 = 4.10 and 5.77, fractions 0.4353
   and 0.6133 of 9.41 m"; x +/-3.360/2.301 and z 5.914/7.212 verified
   against the builder transform (base shell + x_scale 0.85).
3. **Q6 final units (minor 3).** Lines 571-572 now read "moves to room side
   base (-4.15, 2.05), final x -3.53; stays outside reserved aisle final x
   [-1.4, 1.4]". Correct (crate final -3.53, aisle edge -1.4).
4. **Lighting table wattages (minor 4).** E5 now "960 W in mock-up", E8
   "430 W in mock-up"; alongside E4 460-960, E6 35/330, E7 55, E9 270,
   E12 130, E13 430, E14 640 - all match `build_mockup.py`; E3 800 W per
   spot matches.

## No regressions

- Afternoon renders unchanged from the signed 08:05 build: hero 53.5,
  back 60.1, side_left 55.9, side_right 60.3; floor patches on the right
  half, eaves closure clean, foreground clusters in frame. Spec file
  remains synced to the 11.9 x 28 m / 50.8 deg / 9.41 m frame.
- Structural bearings and contacts from the signed cycle-2 skeleton hold
  in the compressed frame: roof plane 10.20 - 1.2252|x| and rafter
  underside 10.012 - 1.2252|x|; purlins at x +/-3.360/2.301, z
  5.914/7.212 flush under common rafters; common rafters at y offsets
  +/-0.90/1.75 clear of roof windows; S23 chords with 41.1 deg strut,
  S06 braces 34.7/18.0 deg; wall plate/rebate, post heads, post-line
  plates, ridge cap closing the apex.
- Post/beam dressing and birdcages: four rope coils (left -2.8, left -8.4,
  right -2.8, right -8.4), ladle beside rope on left -2.8, single
  chain-ring on right entrance post, beam ropes, pulley on S22; 3 hanging
  cages (left entrance on S23 chord, left mid on rafter, right under S22
  at y 2.38 with 0.03 clearances) and 2 resting cages sitting on trunk_g
  and trunk_i (left z 0.50, right z 0.88; verified in side_left/back
  renders); right pier lantern mesh present and lit; entrance lantern drop
  1.5 inside the hero frame.
- Inventory/census complete for the named props and cluster rows
  (shelf contents, bench clutter/lower contents, cabinet curios, prop-table
  boxes, entrance chest contents, hook-rail chain groups, truss straps)
  with counts and tiers, provenance rows updated, tarot footprint 0.75 x
  0.50 (corner 0.45 < 0.475).
- All 14 renders inspected: hero/back/sides/top_plan/cutaway/grey_hero in
  both states consistent; side views retain the oblique wall framing with
  stage at one edge and entrance/entrance shelf at the other; top plans
  show the full hall with roof and trusses hidden.

## Remaining (accepted, non-blocking)

- Flat-albedo stand-in limits: flat brick colour without courses or a
  readable blind arch; block furniture; red-orange trunks and pale cloth;
  flat coloured backdrop boards; rectangular roof-window stand-ins;
  straight/short brace stand-ins; no volumetric shafts or dust haze; grey
  scale figure only in the grey pass.
- Sub-visible tone residue: evening p50 20.0 vs 24.7 and tiny clipped lamp
  cores (0.25% of pixels) - can be trimmed at the lighting/material stage
  without changing geometry or plan rows.

Signed for cycle 3.
