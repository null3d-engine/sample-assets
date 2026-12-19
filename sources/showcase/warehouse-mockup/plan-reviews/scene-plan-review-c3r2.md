# Scene plan review — cycle 3, round 2 (independent adversarial)

Target: cycle-3 round-2 revision of
`concepts/warehouse/scene-plan.md`, synced `spec.md`, updated `layout.json`
/ `build_mockup.py` and the 14 refreshed renders
(`mockup/renders/`, built Dec 17 07:55-07:56). Checked against the accepted
concepts and the updated skill rules (one plane formula/frame, census per
support, inventory before tier, projection check, strict early stop).

Verdict: **not signed — 1 BLOCKER, 2 MAJOR, 6 MINOR.**
Curtain heights (M1), post dressing (M3), pier_lantern_right (M6) and the
cluster inventory rows (M5) are fixed. The final-frame reference exists but
contains two wrong build values that contradict the built geometry (still
blocking); the hero projection table numbers do not reproduce from the
configured camera and the vertical framing is now too high; and the rebuilt
mock-up places both resting cages off their trunks.

---

## BLOCKER

### B1. Final-frame reference has wrong build values and the plan still mixes frames/stale geometry
- **Region:** plan "Final-frame structure reference" (lines 35-59), section 1
  bullets, pose schedule; against `build_mockup.py` / `layout.json`.
- **Contradiction:** the reference is titled "use these numbers to build",
  but two entries contradict the actual affine compression and the built
  mock-up:
  - **S12 purlins:** reference says "final s 4.4/6.2 on 9.41 m slope,
    centre z 5.894/7.288". The builder (base frame then `apply_x_scale`)
    keeps z and scales x: purlins sit at final x +/-3.360 and +/-2.301 with
    z **5.914** and **7.212** unchanged (plane at x 3.360 is 6.084 ->
    minus 0.171 = 5.913; at x 2.301 = 7.210). On the 9.41 m slope their
    coordinates are s = 3.88 and 5.55, not 4.4/6.2. The given z values
    (5.894/7.288) satisfy neither the builder nor the final plane formula.
  - **S13 common rafters:** reference gives "bay-centre offsets +/-0.765
    and +/-1.4875". Those offsets are in **y** (window width direction),
    which the amendment leaves unscaled; the builder keeps +/-0.90 and
    +/-1.75 (fractions 0.1875/0.3393/0.6607/0.8125 of the y bay). Scaling
    them would also narrow the clear gap to the 0.6 m half-window from 0.245
    to 0.11 m.
  - **S15 windows:** reference z 3.95..5.53 vs built 3.96..5.54 (z is
    unchanged by an x-only scale) - 0.01 rounding error.
  - **Sections still in base/mixed text:** section 1 bullets still say hall
    14.0 m wide, walls +/-7, posts +/-4.8, aisles 2.2/9.6, pitch 46.2 deg,
    slope 10.11; the amendment header still says "clear side aisle 1.69 m"
    while the final reference says "side aisles final 3.57..5.78" (2.21 m
    band; actual clear from wall 5.95 to post face 3.927 = 2.02 m); Q0 still
    says the plan follows the 46.2 deg envelope. These directly contradict
    the reference and the registry.
- **Fix:** correct the reference: S12 final x +/-3.360/2.301, z 5.914/7.212
  (plane -0.171; s on 9.41 m slope = 3.88/5.55, or state base-s values are
  not used); S13 offsets stay +/-0.90/1.75 in y (fractions unchanged); S15
  z 3.96..5.54. Rewrite the section 1 envelope/post/stage bullets and Q0 in
  final or explicitly "final (base in parentheses)" numbers, delete the
  1.69 aisle figure or define it (clear wall-to-post-face 2.02 m), and add
  the final-frame pose-schedule corrections (see minor 2). Either frame
  convention can work (base table + final reference), but every
  geometry-bearing number in the reference and all non-table text must
  agree with the built frame; currently a builder using the reference puts
  purlins and common rafters in different places from the signed mock-up.

---

## MAJOR

### M1. Hero projection table does not reproduce; camera lens/pitch still off concept framing
- **Region:** plan projection table (lines 124-135), `layout.json` cameras,
  `afternoon_hero.png` / `evening_hero.png` vs `a-golden-hour.png`.
- **Contradiction:** projecting the configured hero camera (pos 0,13.45,1.65;
  target 0,-9,1.75; lens 26 mm; x_scale 0.85) and measuring the render:
  - Near tie-beam span (y 2.8 posts, final x +/-4.08): projected and rendered
    posts at x **286.4 and 993.6 px -> 55.2%** of frame, not the table's
    **60.4%** (concept 255..1015 = 59.4%). The table value would need a
    ~28.4 mm lens (at 28 mm: 263..1017 = 58.9%; the table's 60.4% is
    consistent with ~28.5 mm, not the 26 mm in `layout.json`/builder). As
    built, the compressed hall now reads narrower on screen than concept
    gh (55.2% vs 59.4%).
  - Stage curtain width: back curtain projects 536.9..743.1 = 206 px
    (16.1%); with side drapes the red mass is ~218 px = 17.0%; table says
    18.4% (concept 17.6%).
  - Vertical framing: level target z 1.75 puts the horizon at y 364
    (50.5%); the table calls this a match to "~50% just above mid". But
    the concept's own curtain (z 0.55..3.30, eye 1.65 m) puts eye level at
    40% up the curtain; measured concept curtain top ~322-330 px and bottom
    ~440 px give the eye-level row (horizon) at **y ~ 395 (55% down)**, i.e.
    the concept camera is pitched up about 2 deg (as the earlier target
    z 2.55 gave, horizon 398). With the level camera the whole stage sits
    ~30-40 px too high: render curtain top ~302-309 px (concept ~325),
    bottom ~402 (concept ~442); curtain red height ~98 px vs concept
    ~112-117 px because the stage appears smaller/higher. The plan's
    camera-recovery claim "horizon just above mid-frame" is inconsistent
    with its own curtain height.
  - Foreground: the move of trunk stack (2.85, 9.0) and table (-2.15, 9.5)
    works well visually (render: trunk stack/suitcase enter bottom-left,
    table with crystal ball, 3 candles and lantern bottom-right, close to
    concept); projected edges at 26 mm are trunk inner ~167-203 px and
    table inner ~973 px (table says 183/1012; concept ~215/965). These now
    pass reasonably, so keep cluster positions.
- **Fix:** set hero lens to **28 mm** and target z **~2.4-2.5** (pitched up
  ~2.1-2.2 deg): projected check with pos (0,13.45,1.65), target (0,-9,2.5),
  lens 28, x_scale 0.85: posts 263.0/1017.0 = **58.9%** (concept 59.4),
  curtain top y **337** / bottom **438** (concept ~325/442), curtain L/R
  528.9/751.1 = **17.4%** (concept 17.6), horizon y **398** (55%), trunk
  inner 167 px, suitcase inner 310, table inner 1002 px - all in frame.
  Recompute the projection table from the actual camera/render (never
  hand-enter) and record the vertical landmarks (curtain top/bottom,
  horizon) too. Update `layout.json`, builder, plan camera note and table;
  re-render.
- **Related text:** projection-table curtain row has a bad phrase "z 3.30
  below eaves girder 2.91?" - curtain top 3.30 sits just below the eaves
  girder top (upper chord top 3.41), not below 2.91; fix wording.

### M2. Mock-up resting birdcages are off their trunks (left floats, right sunk) and builder heights disagree with the plan
- **Region:** `build_mockup.py` `birdcage_resting` branch (`cage_top =
  0.36`); `layout.json` `birdcage_resting` z 1.1 and `birdcage_resting_right`
  z 0.88; renders `afternoon_back.png` right entrance trunk stack (crop
  330-470, 340-490 px: brass cage bars emerge from inside the top trunk box),
  `afternoon_hero.png` left entrance edge.
- **Contradiction:** the resting-cage branch builds geometry from -0.215 to
  +0.355 relative to pos (height 0.57), so:
  - left cage bottom = 1.1 - 0.215 = **0.885**, but trunk_g top is **0.50**:
    it floats 0.385 m above the trunk (plan contact "base ring -> trunk_g
    top z 0.50; cage extends 0.50..1.12");
  - right cage bottom = 0.88 - 0.215 = **0.665**, but trunk_i top is
    **0.88**: it sinks 0.215 m into trunk_i (plan says sits z 0.88..1.50;
    render shows the cage emerging from the trunk top).
  The builder body height 0.57 also differs from the 0.62 extents in the
  plan rows.
- **Fix:** define the resting cage with its base ring underside at local
  z = 0 (height 0.62 to dome top, matching the hanging cage body), or set
  `cage_top` back so bottom = -0.575 with pos at trunk top +0.575; set
  layout z: `birdcage_resting` = 0.50 + 0.575 = 1.075 (base frame),
  `birdcage_resting_right` = 0.88 + 0.575 = 1.455. Re-render and confirm
  both cages sit on trunk_g / trunk_i with no gap or penetration; add the
  missing `birdcage_resting_right` row to the pose/contact schedule and
  state extents consistent with builder (0.62).

---

## MINOR

1. **Evening now darker than the evening concept.** Measured: `evening_hero`
   mean 26.7, p50 15.0, p90 66.0, dark pixels (<10/255) **37%**, <20 = 58%;
   `evening_back` mean 21.6; `evening_side_left` 13.6; `evening_side_right`
   18.3. Concept `evening-practicals-a2.png`: mean 33.4, p50 24.7, p90 74.7,
   dark 27%, <20 44%. Cycle-3 round-1 over-corrected to 42; this round
   over-corrected back to 26.7 (the stated "hero mean 29.9" does not match
   the rebuilt file). Raise exposure from 1.40 to ~1.48-1.50 (between
   1.40 and the earlier 1.55) or lift E4/E13/E14 powers ~15%; target hero
   mean 32-35, p50 ~24, dark<10 ~25-27%. Entrance lantern E14 is now fully
   in the hero frame (top centre, visible and lit) - fixed.
2. **Plan prose/pose-schedule stale values (also see B1).** Section 1
   envelope bullets still 14 m/46.2/slope 10.11; Q0 still says the plan
   follows the 46.2 profile; pose schedule: floor-items row says reserved
   aisle x [-2,2] (final is [-1.4,1.4]); fortune table set row says table
   centre (-2.75, 9.5) (moved to (-2.15, 9.5), items/radii match new
   centre); trunk_b/c rows say centred (3.55, 9.0) (moved to (2.85, 9.0));
   hanging lanterns row says entrance (0.5, 8.4) drop 0.9 (row/E14/builder
   use drop 1.5); birdcage_resting_right contact row missing. Update all.
3. **Census table id column incomplete.** New cluster rows exist, but the
   left-wall census row omits wall_shelf_left_a/b_contents,
   workbench_left_top_clutter, workbench_left_lower_contents,
   hook_rail_chains_left_a/b_pieces and prop_table_boxes from its plan-id
   column; the right row writes "chest_contents" where the item id is
   `entrance_chest_contents`, and omits `hook_rail_chains_right_b_pieces`;
   the entrance row omits `entrance_chest_contents`. Align the plan-id
   columns with the item table ids. Optionally break out the bench chain
   drapes/padlocks (currently only in the workbench part prose) as counted
   pieces if the card/texture split is wanted.
4. **Right hanging cage clearance numbers.** Plan row: "bottom 2.72 clears
   roll tops 2.70 by 0.02". The tallest roll is 2.72 (roll 2, h 2.72), so
   vertical clearance is 0.00; the actual separation is in plan x: cage
   wall-side edge -4.2585 vs roll 2 top surface -4.2935 = **0.035 m**
   (roll 1 top 2.62 surface -4.233 lies at cage edge x -4.2585 -> 0.026 m).
   Restate as "0.03 in plan, vertical overlap avoided by roll tops 2.62-2.72
   outside cage x range" and verify in final frame.
5. **tarot_cards row inconsistent.** Position says "all card corners within
   radius 0.40 of table centre", size column says "0.5 scatter radius",
   layout size is 0.75 x 0.5 -> corner radius 0.45; table top radius 0.475.
   State one footprint (e.g. scatter within 0.40 of centre, largest corner
   radius 0.45 < 0.475) and update size column/layout to match.
6. **Ridge cap gap not stated as bearing.** Builder ridge cap box spans
   z 10.29..10.43 (centre 10.36, 0.14 tall) while deck apex top is z
   10.2415 (deck quads end at x +/-0.043): cap bottom is 0.048 above the
   deck edge (no contact, though it covers the apex from above and no sky
   is visible). State "cap overlaps apex 0.20 each side, sits 0.05 above
   deck edge on the ridge/rafter apex" or lower it to bear on the rafters.

---

## Verified fixed in this revision

- **M1 (cycle-3 r1):** S18/S19 rows, builder and renders now have curtain
  z 0.55..3.30, pelmet top 3.40, rail 3.42, drapes 2.8 m z 0.55..3.35.
  In `afternoon_hero.png` the curtain top sits at y ~302-309 (was 265),
  bottom ~402, gable brick visible above; matches concept top ~325 much
  better once the pitch fix (M1 here) is applied.
- **M3:** post dressing corrected in plan/layout/builder: rope+ladle both on
  left y -2.8; rope coil on left y -8.4 (`post_rope_left_stage`); four rope
  coils total; one `post_chain_ring_right` (hook 2.55, 5 links, ring centre
  ~1.95) on right y 8.4; removed post_chain_left/right and post_ring_*;
  swl wall-lantern vs ev post-lantern conflict recorded; pier_lantern_right
  marked owner addition; beam ropes bay-inferred.
- **M4 (except mock-up pose bug M2 here):** birdcage rows restructured to 3
  hanging (left entrance on S23 upper chord underside at (6.30,6.9,3.15)
  with 0.04 shelf-face clearance; left mid on rafter at y -2.8; right under
  S22 plate at (-4.8,2.38,4.69) with 0.03 post-face and roll clearances) +
  2 resting (trunk_g and trunk_i); census row and provenance updated.
- **M5:** cluster inventory rows added with counts, supports, sizes and
  tiers: wall_shelf_left_a/b/right_a contents (6/7/6), workbench left/right
  top clutter (10/10) and lower contents (5/5), vanishing_cabinet_curios 8,
  prop_table_boxes 2, entrance_chest_contents 3, three hook-rail chain
  piece groups (6 each), truss_joint_straps 18 (shell/baked) - inventory
  before representation now present (census id column cleanup in minor 3).
- **M6:** builder matches pier_lantern_right (`startswith`), mesh built;
  day render shows the dark bracket lantern at the right post (crop
  900-1050, 230-430), evening render shows its lit body and pool; E13 360 W.
- **Minor fixes:** E14 drop 1.5 / 520 W, lantern at z ~3.45 fully inside
  hero frame; evening exposure 1.40 (needs raise per minor 1); E7 45 W
  synced; E4/E13/E14 wording separates seen/inferred/owner; provenance rows
  added for cycle-3 items and cluster inventories; spec.md synced
  (11.9 x 28, walls +/-5.95, posts +/-4.08, pitch 50.8, slope 9.41);
  clear aisle restated final [-1.4,1.4]; ridge cap added; foreground
  clusters moved inward (trunk stack 2.85, suitcase 2.2, table -2.15 with
  items/lights moved, radii still inside top).
- Afternoon lighting unchanged and correct (mean 54.7-60.3, patches right
  half); eaves closure and all cycle-2 bearing/clearance checks hold under
  the affine compression.
