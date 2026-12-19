# Scene plan review — cycle 5, round 1

Reviewer: independent adversarial reviewer (did not write the plan).
Date: 2026-12-17.
Artifacts reviewed (mtime):
- `/Users/ram/dev/tandoor/local/concepts/warehouse/scene-plan.md` (678 lines, 11:27) — includes the new "Cycle 5 amendment" and the rewritten `truss_joint_straps` row.
- `/Users/ram/dev/tandoor/local/warehouse/layout.json` (11:20, 108 items, `hall.x_scale = 0.78`).
- `/Users/ram/dev/tandoor/local/warehouse/build_mockup.py` (11:24, 1178 lines).
- Renders: `afternoon_hero.png` (11:24) and `evening_hero.png` (11:21) are current; `afternoon_back/side_left/side_right/cutaway/top_plan/grey_hero` and `evening_*` except `evening_hero` are 11:13–11:14, i.e. one layout/builder revision behind. Side and back views are therefore not used as evidence for this round except where stated.
- Concept crops made from `a-golden-hour.png` (2720×1530) with PIL. Concept pixels below are full-res (2720×1530) unless marked "1280"; 1280 = full / 2.125. Projections use the plan's hero camera (pos [0,13.45,1.65], target [0,−9,2.5], 28 mm, sensor 36 mm, 1280×720) and layout `x_scale` 0.78.

## Round gates (skill: "Adversarial review of the plan")

- Inventory diff: `/Users/ram/dev/tandoor/local/warehouse/inventory/inventory-diff.md` reports **findings: 1460** (72 cells checked). The skill requires the re-run to confirm zero diff findings before a pass; this gate is not met. The audit note (`inventory/audit-report.md`) reconciles 6 added props by hand, but the report itself still lists the raw 1,460 findings.
- Projection tool: `/Users/ram/dev/tandoor/local/warehouse/inventory/projection-report.md` has **concept y = None for every landmark** (x only): no horizon, no floor share, no tie-beam height, no curtain top. The plan has no "Item box check" table (grep "item box": 0 hits). Both are required; see B3 and F-findings.
- The plan's review log table ends at round 9 (cycle 3 reopened); cycle 4 and cycle 5 rounds are not recorded.

---

## 0. What is missing from the plan (fresh sweep, all six pictures)

Direct question: what is in the pictures and the scene that the plan does not list yet?
Sweep angle: this pass re-read the six accepted pictures for members, joint hardware, openings, props, contents, surfaces, display details and light sources against the plan's item table, structural rows, census and provenance; crops were taken fresh from `a-golden-hour.png` (hero stage-left 900–1200 × 760–1060, hero stage-right 2150–2500 × 700–1060, hero right edge 2400–2720 × 740–1250), `side-wall-left-v2.png` (left 0–1100 × 700–1400, mid 900–1900 × 650–1350), `side-wall-right.png` (left 0–900 × 550–1350, mid 800–1900 × 550–1350, right 1700–2720 × 550–1350), `view-back.png` (doors 900–1650 × 600–1000, left 0–700 × 650–1200, right 1300–2200 × 600–1200), `evening-practicals-a2.png` and `afternoon-clear.png` (full frames).

**Missing count: 25 rows / at least 163 missing pieces or details.** Any missing item fails the round.

### Structural members, joint hardware, openings and surfaces

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M-01 | Diagonal iron strap across the tie-beam face near each post, ≈65–70°, ≈0.5–0.6 m, 5–6 bolt heads | 12 (6 trusses × 2 posts; +y face) | gh `win_zoom_L` full 600–690×190–290; `tie_end_R_zoom` 2050–2130×190–310; `C_left_posthead`; swl/swr/vb tops repeat it | every tie beam at both posts | shell |
| M-02 | Bent wrap/hook strap at the tie-beam end turning onto the post face, 1–2 bolts | 12 | gh `tie_end_R_zoom` post edge; `C_left_posthead` 520–600×240–300 | tie/post joint, +y face | shell |
| M-03 | Triangular iron gusset/bracket under the tie beam at the post | 12 | gh `tie_end_R_zoom` 2190–2235×290–330; `C_left_posthead` | tie/post underside corner | shell |
| M-04 | Iron strap/plate with bolt on the principal rafter at the post head | 12 | gh `tie_end_R_zoom` upper right; `D_right_posthead` | rafter at each post head | shell |
| M-05 | Pegs/bolts at the strut feet on the tie-beam face | 12 (2 per truss) | gh `centre_truss_zoom` (tie beams of y=−2.8, −8.4, −14) | tie beam, strut feet | shell |
| M-06 | Roof underside down-slope boarding pattern (≈0.2–0.25 m boards with visible joints over both slopes) | 2 slope fields | gh `bay_rafters` 1480–2000×0–360; `roofL_bright` 650–1400×0–400; `roofR_bright` 1350–2150×0–400; swl top; swr top | both roof slopes | shell |
| M-07 | Roof window moulded arched frame | 10 (5 per slope) | gh `win_zoom_L` 520–780×0–300; `win_zoom_R` 1850–2130×0–320 | each S15 opening | shell |
| M-08 | Roof window central vertical mullion (two-light split) | 10 | same crops | centre of each S15 opening | shell |
| M-09 | Roof window horizontal glazing bars (≈4 rows per window) | 40 | same crops | each S15 opening | shell |
| M-10 | Brick pilaster projecting cap/ledge at the wall plate (S25 records no cap and stops the pier at 2.46 m, below the wall top 2.91 m) | 12 (6 truss lines × 2 walls) | gh `F_left_eaves` / `G_right_eaves` full x≈330–380 and 2355–2400, y 600–900; swl/swr wall tops | wall at each truss line | shell |
| M-11 | Glazed/lit rectangular slots in the loading-door leaves (dark day, faintly lit in vb) | 7 (vb: 4 in the left opening, 3 in the right) | vb `vb_doors` crop, left opening ≈ full 1180–1530×825–900; right opening ≈ full 1600–1780×840–900 | S20 door leaves | background (emissive display detail) |
| M-12 | Door leaf split: each arched opening is a pair of leaves (4 leaves total) with a centre seam and small handles; S20 records one "leaf" 2.2 m wide per opening | 4 leaves / 2 openings | vb `vb_doors` full 1140–1530 and 1590–1900, 720–1000 | S20 openings | background (display detail) |

### Props, contents and clutter

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M-13 | Dark leather/blue-green chest with brass corners and a front patch, standing on the stage | 1 | gh `hero_stageL` full 1047–1100 × 903–955 (stage front-left corner, just inside the left drape) | stage top z 0.55, front-left corner near (−1.9, −10.0) | standard |
| M-14 | Small dark metal pail/bucket | 1 | swl `swl_mid` full ≈1800–1890 × 1180–1300 | floor under/behind left prop table | background |
| M-15 | Small slatted wooden crate | 1 | gh `hero_rightedge` full 2420–2465 × 1180–1250 (1280 1139–1160, 555–588) beside/under the right-edge chest table | right aisle next to the chest table | background |
| M-16 | Square black box with brass/gold panel on a small wooden stand | 1 set | swr `swr_mid` full ≈1120–1235 × 990–1140 (beside the leaning ladder behind the right bench) | right wall mid, near the workbench | background |
| M-17 | Open wooden case/casket with red velvet lining | 1 | swr `swr_right` full ≈2653–2720 × 1017–1163 | right aisle entrance | background |
| M-18 | Resting birdcage on a steel-frame shelf/console behind the fortune table | 1 | vb `vb_left` full ≈215–295 × 890–1010 | vb foreground (view conflict; needs a recorded decision or row) | background |
| M-19 | Brass horn/bugle, flat iron and small iron weights on the right workbench top | 3 | swr `swr_mid` full ≈1100–1250 × 1000–1060 | workbench_right top (not in its clutter list) | blender |
| M-20 | Dark wooden box with curved handle/lid on the side table | 1 | swr `swr_left` full ≈440–580 × 1100–1190 | side_table top beside chest/papers | background |
| M-21 | Plain leaning wooden board/plank between the left shelf and cape rack | 1 | swl `swl_left` full ≈1020–1100 × 780–1050 | left wall, room-side end of shelf | background |
| M-22 | Dark rope/strap heap on the floor at the right workbench foot | 1 heap | swr `swr_mid` full ≈820–1160 × 1250–1350; gh full ≈1700–1830 × 1080–1180 | right bench foot on the floor | blender |
| M-23 | Short hanging chain ending in a large iron hook, hung from a tie beam/rafter with no cage or rope attached | 1 | swl `swl_mid` top-left full ≈1020–1055 × 650–760 | left bay rafter/beam near y≈−2.8 | blender |
| M-24 | Painted two-tone banded finish on the wall hoops (red/yellow/blue bands; plan says plain iron ring) | 2 hoops (display detail) | gh `hero_rightedge` full 2530–2660 × 790–990; swr `swr_mid` hoop | hoop_right, hoop_entrance | blender |
| M-25 | Grey steel angle-iron open shelf frames with wooden boards (plan calls all three "dark wood 4 levels"; pictures show steel frames with wood shelves) | 3 shelf units (construction/material class) | swl `swl_left` left and right units; swr `swr_right` behind the post; gh `fg_L` behind cape rack | wall_shelf_left_a, left_b, right_a | background |

Notes:
- Light fixtures: the evening frame adds no unlisted fixture beyond the existing five truss-hung lanterns, pier lanterns, workbench lamp, floor lantern, fortune-table flames/lantern and stage spots; the only unlisted light display is M-11 (lit door slots in vb).
- Recorded view-conflict decisions that are not counted as missing: the swl wall lantern above shelf_left_a (folded into pier_lantern by decision); the vb cluster rearrangements.
- Items recorded only as parent counts with no placement are covered by T-01/T-02, not repeated here.

---

## 1. Roof and structure

### Concept reading (hero `a-golden-hour.png`)

Crops used: `roof_L` (0,0,1400,720), `roof_R` (1320,0,2720,720), `roof_C` (850,0,1900,700), `C_left_posthead` (450,80,1050,560 ×2), `D_right_posthead` (1700,80,2300,560 ×2), `E_apex` (1100,0,1650,520 ×2), `L_post_brace` (380,180,700,640 ×3), `R_post_brace` (2100,150,2420,640 ×3), `tie_end_R_zoom` (1980,60,2300,420 ×4), `win_zoom_L` (520,0,780,300 ×4), `win_zoom_R` (1850,0,2130,320 ×4), `centre_truss_zoom` (1150,300,1600,680 ×3), `L_aisle_roof` (0,180,600,680 ×2.4), `R_aisle_roof` (2180,100,2720,680 ×2.4), `bay_rafters` (1480,0,2000,360 ×3, brightened), `roofL_bright` (650,0,1400,400 ×2), `roofR_bright` (1350,0,2150,400 ×2), `G_right_eaves` (2100,420,2720,900 ×2).

Inventory by member family (visible in hero):
- Truss lines: 4 tie beams in view (y = +2.8, −2.8, −8.4, −14). Tie beam post-to-post: seen. Section in image: near tie beam full y 200–300 (1280 y 94–141); near posts full x 485–555 (left, 1280 228–261) and 2145–2227 (right, 1280 1009–1048).
- King posts: vertical at centre x≈1340–1385 full; iron strap across the tie beam on the +y (entrance-facing) face, two bolt heads visible on the near and second trusses.
- Struts: V pair per truss, **short and narrow**: measured on the y=−2.8 truss (full x 1223 and 1493 at tie top full y 443, meeting king post at full x 1350, y 367) and on the y=−8.4 truss (full x 1230 and 1483 at tie y≈550, meeting king post at y≈487). In final-frame metres: feet at ±1.0–1.35 m from centre, top about 0.6–0.7 m above the tie top (z≈5.8–5.9), not ±2.34 m and z 8.1.
- Principal rafters: visible at each truss passing through the post head; the near-truss rafters exit the top edge at full x≈650 (left) and ≈2000 (right).
- Common rafters and roof deck: the underside shows a dense pattern of narrow down-slope boarding (plank joints about 0.2–0.25 m apart at mid-depth) with thicker rafters. In `bay_rafters` (full 1480–2000, 0–360) and `roofR_bright` the down-slope strips are far more numerous than four per bay; only one clearly thicker common rafter is visible inside the crop. The plan's 4 per bay (offsets ±0.90/±1.75 m, 0.85–1.05 m apart) reads far sparser than the concept.
- Purlins: the only clear longitudinal roof members in the hero are the thick beams with chamfered ends over each aisle at z≈3.1–3.6 (left aisle `L_aisle_roof` full (0,305)→(220,450); right aisle `R_aisle_roof` full (2518,371)→(2720,475)), i.e. the S23 upper chord housed at the principal rafters. No two clearly separate nave purlin rows at the plan's S12 positions can be confirmed in the crops; the plan gives no screen evidence for them.
- S23: upper chord with bevelled ends over each aisle + lower chord/wall plate at brick top; a rope hook hangs on the right-side upper chord (`G_right_eaves` full 2100–2720, 420–900).
- Wall plates (S04): continuous timber along the brick top on both walls; recedes to the vanishing point (`F_left_eaves` full 0–650, 420–900).
- Pilasters (S25): brick piers with a projecting cap on both walls at truss lines, rising from the floor to the wall plate (left: full x≈330–380, y 600–900; right: full x≈2355–2400, y 600–900). They are full wall height, not 2.46 m.
- Roof windows: 5 per slope, bay centres; each is a tall round-arched window with a moulded frame, **one central vertical mullion (two lights)** and about four horizontal glazing bars; seen clearly in `win_zoom_L` (full 520–780, 0–300: large arched window at full x≈540–675 with centre mullion and horizontal bars) and `win_zoom_R` (full 1850–2130, 0–320). The plan only records "tall round-arched twin lights; flat pass rectangular stand-in".
- Joint hardware (all clearly visible, blackened iron with round-headed studs):
  1. Diagonal strap across the tie beam face near each post, inclined ≈65–70°, length ≈0.5–0.6 m, **5–6 bolt heads** in a row (`win_zoom_L` full 600–690, 190–290; `tie_end_R_zoom` full 2050–2130, 190–310; `C_left_posthead`).
  2. A bent wrap/hook strap at the tie-beam end turning onto the post face, 1–2 bolts (`tie_end_R_zoom` left edge of post; `C_left_posthead` full 520–600, 240–300).
  3. A triangular gusset/bracket under the tie beam at the post plus a vertical plate on the post face below the tie with **4 bolts in 2×2** (`tie_end_R_zoom` full 2225–2270, 300–380; `C_left_posthead` full 555–580, 300–360).
  4. A strap/plate on the principal rafter at the post head, with a bolt (`tie_end_R_zoom` upper right; `D_right_posthead`).
  5. King-post strap crossing the tie beam on the +y face, about 1.3 m long, 2 visible bolts (`centre_truss_zoom` full 1330–1385, 380–570 and 620–700).
  6. Small pegs/bolts at the strut feet on the tie beam (`centre_truss_zoom`).
- Post braces (S06): tall Y branches. Inward branch from the post at about z 3.7 up to the tie-beam underside; outward branch from the post at about z 3.6 up-outboard to the roof slope/purlin near the post line (`L_post_brace` full 393,203→497,523 and full 480,555→700,385; `R_post_brace` full 2230,510→2420,233). The plan's outward brace is a shallow 18° stub ending at base x 6.10, z 3.66.

### Findings

**R-01 — BLOCKER — stale 0.85 "Final-frame structure reference" contradicts the 0.78 builder and registry.**
Plan lines 76–102 ("Final-frame structure reference (cycle 3, S = 0.85; use these numbers to build)") and §1 lines 119–133 still state the cycle-3 frame: hall 11.9 m, walls ±5.95, posts ±4.08, pitch 50.8°, slope 9.41 m; amendment 2 (lines 5–16) sets `x_scale = 0.78`: hall 10.92 m, walls ±5.46, posts ±3.744, pitch 53.2°, slope 9.11 m. `layout.json` has `width 14.0`, `x_scale 0.78`, `post_x 4.8`; `build_mockup.py` builds base values and calls `apply_x_scale(0.78)`.
Derived values that disagree with the builder:
- S04 wall plate: reference "x 5.84..6.06 (0.221 wide)"; builder: base 7.00 x 0.26 × 0.78 = centre 5.46, width 0.203.
- S08 rafter: reference "final +/‑5.95", underside plane 10.012−1.2252|x_f|; builder plane 10.2−1.3352|x_f| (final), wall foot 5.46.
- S22 post-line plate: reference "x ±4.08 (0.221 wide)"; builder 4.8×0.78 = ±3.744, width 0.203.
- S23: reference "upper chord ±5.457, lower ±5.95, strut run 0.493, 41.1°"; row S23 still says "base x values scale by 0.85"; builder: upper 6.42×0.78 = 5.008, lower 5.46, run 0.452, rise 0.43 → 43.6°.
- S12 purlins: reference "x ±3.360/±2.301, s = 4.10/5.77, z 5.914/7.212"; row says "s 4.4/6.2 along 9.41 m slope, z 5.894/7.288"; builder computes s 4.4/6.2 along base slope hypot(7,7.29)=10.107 → final x 5.46×(1−s/10.107) = ±3.084 and ±2.111, z 5.913 and 7.211. Three different answers.
- S15 windows: reference "final x 3.81..5.10"; builder final x 3.49..4.68, z 3.96..5.54.
- S16 stage: row/reference "final 6.29 wide, ±3.145"; builder 7.4×0.78 = 5.772, ±2.886 (amendment 2 agrees; row is stale). S17 steps reference ±1.2325..±2.0825; builder ±1.131..±1.911. S18 curtain reference ±3.026; builder pleats span about ±2.71 (base ±3.48); S19 reference ±2.7625; builder ±2.535. S20 doors reference centres ±1.19, leaf 1.87, arch 0.935; builder centres ±1.092, leaf 1.716, arch 0.858. S21 recess 1.275 vs 1.5×0.78=1.17. S25 0.297×0.1275 vs 0.273×0.117.
- Angles for braces/S03/S13/S14 still 46.2° or 50.8° where the built roof is 53.2°; leans note (lines 98–101) uses atan(0.85 tan θ) not 0.78; clear aisle "final ±1.4 (base ±1.647)" is 0.85-derived (0.78 gives ±1.285); side aisles 3.57..5.78 is 0.85-derived; Q0 still gives the 0.85 envelope.
- Fix: delete the 0.85 reference table, recompute every derived number at 0.78 (or express everything as base values with one stated scale), and regenerate the table from the builder's own base numbers.

**R-02 — BLOCKER — joint hardware is one parent row with a bare count; no child rows, wrong count, faces/patterns differ from the concept and the builder.**
Plan row `truss_joint_straps` (line 433): one row, count column **18**, text says "(child rows: king_strap x6, tie_end_strap x12, post_bracket x12, plate_strap x12, girder_strap x20)" = **62 units**. No child rows exist anywhere in the plan, `layout.json` has no `truss_joint_straps` ids, and the hardware is hard-coded in `build_shell` (build_mockup.py lines 308–323, 346–350). The skill states: "'Joint straps' as a bare count with no joint, face or pattern is not a row", and every counted piece needs a place row.
The built rows that do exist also disagree with the concept:
- tie_end_strap: builder = vertical 0.10×0.44 plate at x post−sx·0.30, 2 bolts (z 4.98, 5.22). Concept = diagonal strap ≈65–70° across the tie face, ≈0.5–0.6 m long, **5–6 bolts** (`win_zoom_L`, `tie_end_R_zoom`).
- Missing in plan and builder: the bent wrap/hook strap at the tie end onto the post (1–2 bolts); the triangular gusset under the tie at the post; the strap on the principal rafter at the post head.
- post_bracket: builder 0.13×0.46 with 2 bolts in a vertical line; concept shows **4 bolts in a 2×2 grid** (full 2225–2270, 300–380 right; 555–580, 300–360 left).
- girder_strap: builder places chunky 0.30×0.32×0.30 and 0.28×0.30×0.28 iron blocks at the S23 strut joints; the plan calls them straps 0.30×0.32×0.30; only a rope hook is clearly seen on the right S23 chord in the hero; no such blocks are evidenced.
- Material/stud form: plan says "square bolt heads"; concept shows round-headed studs.
- Fix: create one row per child (ids `king_strap_<truss>`, `tie_end_strap_<post>`, `post_bracket_<post>`, `plate_strap_<post>`, `girder_strap_<bay>_<side>`, plus the missing wrap/gusset/rafter-strap rows), each with joint, face (+y floor-plan face and height), length, width, bolt count and bolt layout; set the count to the real total; add them to `layout.json` with a builder handler; rebuild the strap shapes and bolt patterns to match the crops; make unknown ids fail the build.

**R-03 — BLOCKER — hero camera vertical framing is unchecked and does not match the concept; the near-truss hardware is clipped.**
`projection-report.md` records concept y as `None` for every landmark; the plan's camera section claims "pitched up 2.2 deg so the horizon sits at 55%" with no vertical landmark. Projected near tie beam (base x ±4.8, y 2.8, z 4.95..5.25): left end px 294, **y 64.9–92.4**; right end px 986, y 64.9–92.4. Concept near tie beam: full y 200–300 → 1280 y 94–141 (top residual ≈29 px, bottom ≈49 px). Concept top-hats / post head / king strap sit fully inside frame; in the current render `afternoon_hero.png` (11:24) the near tie beam and its straps are at the top edge (y≈65–92), partly cut, and the second truss sits higher than the concept's.
Fix: re-fit the hero camera (pitch/target/eye) so the near tie beam lands at 1280 y≈94–141 and the horizon matches the concept; add vertical landmarks (tie beam top/bottom, eave line, stage top, floor line, horizon, floor share) to `project_landmarks.py` and paste the regenerated table; add the full item-box table.

**R-04 — MAJOR — S10 struts are twice too wide and three times too tall versus the concept.**
Plan S10: feet on tie beam at base x ±3.0 (final ±2.34), top at king post z 8.1. Builder lines 298–299 identical. Measured concept V struts on two trusses: feet ±1.0–1.35 m final from centre, top ≈0.6–0.7 m above tie top (z≈5.8–5.9) (full coords in the concept reading above). Fix: re-measure on trusses y=−2.8 and −8.4 with a projected overlay, set feet/top accordingly (base ≈ ±1.3–1.7, top z≈5.9), update S10 and builder.

**R-05 — MAJOR — S06 post braces do not match the concept's tall Y branches.**
Concept: outward branch rises steeply from the post at z≈3.6–3.7 to the roof slope/purlin near the post line (full 2230,510→2420,233 right; 480,555→700,385 left); inward branch from about z 3.7 to the tie underside. Plan S06: inward z 4.15→5.12 (34.7°), outward z 3.30→z 3.66 at base x 6.10 (18°, 1.1 m run). Plan Q3 defers the curved branches; the skill forbids deferral and requires angles/spans that match the view. Fix: record the concept branch spring points, rise and meeting members (in base frame), and build straight stand-ins at those endpoints if curved profile is deferred to shell refinement.

**R-06 — MAJOR — S15 roof windows lack arch geometry, light split and glazing-bar record; width disagrees with estimate.**
Skill: "roof openings record their arch, light split and glazing bars". Plan S15/§3 say only "tall round-arched twin lights; flat pass rectangular stand-in". Crops `win_zoom_L` (full 520–780, 0–300) and `win_zoom_R` (1850–2130, 0–320) show a moulded round-arched frame, **one central vertical mullion (two lights)** and about four horizontal glazing bars. Builder (`shell_roof`, lines 273–281) cuts rectangular holes and draws two vertical bars at fy ±0.2 (three columns) and four horizontal bars; no arched head/frame. Window width: the near full window spans full x≈540–675 at the y≈0 bay (d≈13.4 m) → about 1.6 m wide, versus plan 1.2 m (verify by projection). Fix: record arch radius/spring height, frame width, mullion count and glazing-bar rows in S15; correct width; update builder (arched header + two lights + four bars).

**R-07 — MAJOR — roof underside boarding and common-rafter density understated.**
Concept `bay_rafters` (full 1480–2000, 0–360) and `roofL_bright`/`roofR_bright`: roof underside shows dense down-slope boarding (~0.2–0.25 m board joints) with thicker common rafters; plan S13 has 4 rafters per bay per slope (offsets ±0.90/±1.75) and S14 says only "dark planks, soot, 0.18 thick" with no board direction or width; builder builds a smooth single-sided quad deck with 4 rafters. Fix: recount rafters per bay from the crops, record deck board direction/width/visible gaps in S13/S14, and add boarding lines/geometry to `shell_roof` or record the shell-refinement item with a matching builder plan.

**R-08 — MAJOR — S25 pilasters are recorded 0.45 m too short and omitted from the mock-up.**
Plan S25 height 2.46 (stops under the S04 lower chord) and "omitted from flat mock-up (shell refinement)"; concept shows brick pilasters with a projecting cap rising the full wall to the wall plate (left full 330–380, 600–900; right 2355–2400, 600–900). `build_shell` builds no pilasters. Fix: record true height (~to plate underside, z≈2.72–2.9) and cap; add to `shell_walls` in this pass.

**R-09 — MINOR — purlin rows lack screen evidence and three inconsistent definitions.**
S12 numbers disagree across table, reference and builder (see R-01). The only clear longitudinal roof members in the hero are the S23 upper chords over the aisles; no clear pair of nave purlins at s 4.4/6.2 is visible in `bay_rafters`/`roof_C`. Fix: give the purlin rows a projected overlay and evidence, or align S12 with what the crops show.

**R-10 — MINOR — strut pegs/bolts and rafter-strap fixings are not recorded in the plan.**
Concept shows small pegs on the tie beam near the strut feet and a fixing on the rafter at the post head (`centre_truss_zoom`; `tie_end_R_zoom`). Add to the joint rows with R-02.

---

## 2. Foreground clusters in the hero

Projection method: axis-aligned boxes from `layout.json` (base x × 0.78) through the hero camera; concept boxes measured on grids (`fgL_grid` 0..1000 × 700..1530, `fgR_grid` 1700..2720 × 1000..1530, full-res coordinates divided by 2.125 for 1280). Tolerance per skill: 25 px at 1280.

### Left foreground

Concept inventory (full coords): three-high stack top suitcase (2–320, 1138–1245), middle trunk (2–380, 1235–1360), bottom dark trunk (0–410, 1355–1530 cut); upright suitcase (300–500, 1370–1530 cut); cape rack with two side-by-side top hats and three garments (430–640, 760–1320); resting cage on dark labelled trunk (190–300, 895–1000 and 150–350, 1000–1180); metal-frame shelf with trunks/boxes (340–640, 830–1080); leaning black frames/panels (180–330, 1000–1180); tall dark trunk at far left edge (0–140, 990–1300); wall chain rail with 6 chains/padlocks (10–190, 760–940); hanging cage top-left (220–330, 620–790); workbench with chain drapes and floor coils (640–970, 930–1290); kettle/jug on bench (760–790, 930–965); wooden crate by bench entrance end (600–720, 1140–1290); prop table with boxes and arch lantern at right of bench (~880–1000, 900–1100).

| id | projected 1280 box (x0,y0,x1,y1) | concept 1280 box | residual | verdict |
| --- | --- | --- | --- | --- |
| trunk stack (a/b/c at 3.15, 9.0) | c −9..174, 520..580; b −22..181, 562..683; a −35..187, 651..798 | c 1..151, 536..586; b 1..179, 581..640; a 0..193, 638..720+ | c right +23, top −16; b bottom +43 | **F-01 MAJOR** |
| suitcase_a (2.41, 9.25) | 134..240, 631..806 | 141..235, 645..720+ | top −14, width +12 | box within tolerance; **F-01** notes render/material |
| cape_rack (3.88, 5.73) | 169..317, 363..627 | 202..301, 358..621 | base cross matches (±48 px), box wide because of unyawed 0.95 corners | PASS |
| birdcage_resting / trunk_g | 84..151, 410..488 / 52..175, 483..614 | 89..141, 421..470 / 66..165, 485..555 | ≤15 px top; trunk bottom hidden | PASS |
| birdcage_hanging_left_entrance (anchor 5.71,4.75,3.15 drop 0.69) | cage body 102..165, 305..376 | 104..155, 329..372 | top −24 | edge; contact-schedule anchor differs **F-08** |
| workbench_left (3.72, 3.0) | 293..418, 461..575 | 301..428, 456..593 | ≤12 px top | PASS |
| bench chains (3 runs) | x ≈ 378, 395, 410; y 489..588 | 358–376, 395–414, 409–424; y 489–590 | ~10–20 px | PASS on screen; path record missing (F-12) |
| workbench_kettle_left (5.85, 0.55) | 278..296, 435..455 | kettle on bench 358..372, 438..454 | x −75 | **F-06 BLOCKER** (off bench) |
| bench_jug_left (5.65, 0.05) | 304..319, 432..452 | on bench (concept jug near full 760–790 → 1280 358–372, 438–454) | not on bench | **F-06** |
| bench_tools_left (5.85, −0.25) | 299..316, 448..451 | not on bench | off bench | **F-06** |
| rope_floor_left (5.05, 0.15) | 330..357, 513..524 | coil at bench foot 414..452, 541..574 | ~90 px, 1.75 m beyond bench stage end | **F-06** |
| wall_shelf_left_a (6.985, 1.6) | 139..218, 371..545 (79 px wide) | 160..300, 390..510 (140 px wide) | centre +45 px, width 79 vs 140 px | **F-05 MAJOR** |
| frames_left (5.2, 5.15) | 119..181, 481..599 | 85..155, 480..555 | collides with trunk_g in 3D (see F-07) | **F-07 MAJOR** |
| chains_left / hooks_wall_left rails | 0..116, 370..474 (drawn) | 5..89, 358..442 | ≤32 px bottom; rails overlap each other in 3D | minor |

**F-01 — MAJOR — left foreground stack proportions/colours do not match the concept.**
`trunk_a/b/c` sizes (0.85×0.55×0.46; 0.78×0.50×0.42; 0.72×0.44×0.20) put the middle trunk at 121 px tall (box 562–683) against the concept's ~59 px (581–640); measured middle trunk in the concept is about 0.26 m tall, not 0.42. Top suitcase projected right edge 174 vs concept 151 (width 0.72 vs ≈0.62 m). Builder colours trunk_a, trunk_d, trunk_g, trunk_h, trunk_i with `trunk_teal` (0.055, 0.15, 0.16); the plan calls them dark green-black / dark brown-black / dark leather and the concept bottom trunk is near-black with brass bands (full 0–410, 1355–1530); the render (afternoon_hero bottom-left) shows bright teal boxes. Fix: correct sizes and yaws to the measured box; add a dark leather/black-green material class distinct from teal; record child rows for trunk_a/b/c and suitcase_a (the item row has no ids; see T-04).

**F-02 — MAJOR — right backdrop bundle is 50–60 px high and 60 px too narrow; it sits on the wrong side of the post.**
`backdrops_bundle` (-5.59, 2.5): projected box 1280 995..1081, 300..553. Concept roll bundle (painted rolls, full 2040–2350, 745–1300): 1280 **960..1106, 351..612** — width 146 px (≈1.3 m at that depth), base on the floor at y≈612. Solving for the concept box gives base centre ≈(-4.65, 4.2) (post is at x=-4.8 base, y=2.8), leaning on the post's entrance-side face and slightly room-side, hiding the lower post as the concept shows. The plan places the bundle aisle-side (x -5.59) and stage-side (y 2.5), so in the render the post is beside the rolls, not behind them. Fix: move/re-size to the concept box; update the contact schedule (rolls against post entrance face, not "toward post face x=-4.98").

**F-03 — MAJOR — `crate_right_1` is 50–75 px too low (too close to camera); row contradicts itself.**
Projected (-2.15, 7.4): 1280 867..975, 581..684. Concept crate with rope (full 1825–2050, 1125–1320): 1280 **859..965, 529..621**. Base ≈(-2.8, 4.8). Row line 354 also contradicts the view-conflict table (line 177: "plan row sets -4.15, 2.05") and Q6 (line 631: "(-4.15, 2.05), final x -3.53"); layout uses (-2.15, 7.4). Its clearance claim "inner edge x -1.426 clear of aisle x -1.4" uses the stale 0.85 aisle (see P-05); at 0.78 the inner edge is −1.424 final against a scaled aisle of ±1.285, i.e. 0.14 m inside the reserved aisle. Fix: one position, reconciled with the concept box and the scaled aisle; update row, view conflict, Q6, layout, contact row.

**F-04 — BLOCKER — `entrance_chest_table` is off-frame in the hero while the concept shows it at the right edge.**
Row 389 / layout (-6.55, 12.25) project to px ≈ 4,900 (behind the camera's right side). Concept right edge (full 2570–2720, 780–1230 → 1280 **1209–1280, 367–579**) shows the table with open leather chest and the square box/stand. On the right wall (x pre-scale −7.0) that is base y≈4.5–5.0. The plan Q5/Q2 ("visible in back view; keep") knowingly leaves a visible hero prop off-frame; the skill makes an off-frame item/cluster a blocker. Fix: place at the right wall base y≈4.5–5.0 (and adjust the right-edge cluster: hoop, ladder, shelf — F-05); keep back-view check.

**F-05 — MAJOR — right-wall bay y≈2.5–5 is populated with the wrong items (hoop, ladder, shelf, entrance chest table).**
- `hoop_right` (-6.9, 0.5, 2.15): projected px **1053**, y 359. Concept hoop: 1280 **1191–1256** (centre 1223), y≈358–433 → on the wall at base y≈4.1 (a hoop at y 4.1 projects to px 1221). Residual ≈170 px. `hoop_entrance` (y 10.3) projects off-frame right (px 2238 at base y=10.3).
- `ladder_right` (-6.35, 10.3) projects to px 2238 (off-frame); `ladder_right_b` (-5.3, -1.9) projects to px 909 (nave). Concept A-frame step-ladder: 1280 **1129–1181**, base y≈569 → right wall/aisle at base y≈2.9 (a ladder at (-6.3, 2.9) projects to px≈1107, base y 554). So the ladder the plan attributes to "gh far right / right entrance" is in the hero beside the right post, and the workbench-side ladder and the entrance ladder are not what the hero shows.
- `wall_shelf_right_a` (-6.985, 3.7): projected 1130..1262, 337..580 — exactly the bay where the concept shows the ladder, hoop and chest table. The concept shelf with cases/boxes behind the rope coil/rolls is at 1280 ≈899–960, 376–480, which on the right wall is base y≈−4.5 (near the cabinet/side table), not y=3.7. Residual ≈8 m.
- Fix: move hoop_right to the wall at base y≈4.1; move the hero ladder to base (-6.3, 2.9) (update ladder_right/ladder_right_b roles and the view-conflict decision); move wall_shelf_right_a to the wall bay around y≈−4.5; re-check `hoop_entrance`/`ladder_right` against `view-back`/`side-wall-right` and record which view governs.

**F-06 — BLOCKER — left-bench accessories and rope coil are positioned for an old bench location: they float 1.6–1.9 m from `workbench_left`.**
`workbench_left` is at (3.72, 3.0), occupying x 3.295..4.145 and y 1.9..4.1 (base). Plan rows and layout place:
- `workbench_kettles` left at (5.8/5.85, 0.65/0.55, z 0.92) — 1.7 m in x and 1.4 m in y from the bench; box projects 278..296, 435..455, floating against the wall shelf, not on the bench; concept kettle is on the bench top (1280 ≈358–372, 438–454).
- `bench_jug_left` (5.65, 0.05, z 0.92) — off the bench; contradicts its own contact "base underside -> left bench top z=0.92".
- `bench_tools` left (layout 5.85, −0.25, z 0.92) — off the bench.
- `rope_floor_left` (5.05, 0.15, 0) — 1.75 m beyond the bench's stage end; "rope coil at left bench foot" in the plan; concept coil is at the bench foot (1280 ≈414–452, 541–574 → base ≈(3.1, 1.9–2.2)).
- Fix: move all four onto/against the current bench (bench top local z=0.92, y 2.25..3.75, x 3.30..4.14; coil at the room-side stage-end foot); add them to the bench handler or keep separate with matching ids; re-check the right-bench equivalents (on bench — OK).

**F-07 — MAJOR — `frames_left` is buried inside `trunk_g` and cannot touch the stated face.**
`trunk_g` at (5.33, 5.5) with size 0.85 (x) × 0.55 (y) occupies base x 4.905..5.755, y 5.225..5.775. `frames_left` base datum (5.2, 5.15) with yaw 90, thickness and 8.5° lean puts the panels at world x ≈5.11..5.27 and y ≈4.93..5.65 — inside the trunk volume. Leaning toward +x from x=5.2 also moves away from the trunk's room face (x=4.905). Contact row ("top back edge on trunk_g face at z~0.9") is unachievable. Fix: base x ≈4.75 so the top back edge reaches x=4.905 at z≈0.95 (or set lean to contact the top edge at z 0.95); shift y clear of the trunk side; verify in 3D.

**F-08 — MAJOR — hanging birdcage anchors disagree in three places and the left-mid anchor is not on a member.**
- `birdcage_hanging_left_entrance`: item row and layout anchor (5.71, 4.75, 3.15) drop 0.69 (dome top 2.46, bottom 1.84) vs contact schedule (6.30, 6.9, 3.15) drop 0.35. Concept cage: 1280 104..155, 329..372 → dome top ≈z 2.8, bottom ≈2.2, base y≈5.2, x_f≈+4.2 (base ≈5.4), i.e. between the two; pick one anchor on a named member (S23 upper chord hook arm) and reconcile the drop.
- `birdcage_hanging_left_mid`: item row anchor (6.62, -2.8, 3.118) drop 0.30 on the outer principal rafter at truss y=−2.8 vs layout [4.84, 0.6, 3.1] drop 0.8. The layout position is not on a truss line, and the nearest common rafter is at bay-centre offset ±0.90 (y=0.9), 0.30 m away — the built cage has nothing to hang from. The layout box happens to land near the concept's left-mid cage in the hero (concept 1280 325..367, 329..372; built cage ≈332..364, 347..395), which hides the 3.6 m error in 3D.
- Fix: one anchor/drop per cage, matching in item row, pose schedule and layout, anchored to a member that exists at that point; re-project and check the projected cage box.

**F-09 — MAJOR — `pulley_right` hangs 2 m too high at the post line instead of in the right aisle from the S23 chord.**
Plan/layout anchor (-4.8, 3.15, 4.69) on S22 underside; block z 3.43..3.75, wheel z 3.59 → projected wheel px (1000, 211). Concept `G_right_eaves` (full 2100–2720, 420–900): rope hook over the beam at full ≈(2265, 560–640), wheel at full 2265–2305, 720–760 → 1280 **1066–1084, 339–357**, i.e. wheel z≈2.1–2.2, hanging from the beam at z≈2.9–3.0 near base x≈-5.3 (right aisle, right of the post), hook below at z≈1.8–1.9. Residual ≈70 px in x and ≈130 px in y. Fix: anchor on the right-side beam at (base x≈-5.3, y≈2.9–3.0, z≈3.0) with the rope/block/hook chain re-derived; update row, schedule and layout.

**F-10 — MAJOR — fortune-table cluster is shifted 40–70 px left, and the oil lantern is on the wrong side.**
Projected vs concept (1280): table rim left edge ≈969 vs **1007** (+38 needed); crystal ball 1047..1135 (centre 1091) vs **1104–1165** (centre 1134, −43 px); left two candlesticks 972..1011 vs **1038–1078** (−60 px); right candlestick 1103..1143 vs **1183–1195** (−55 px); table lantern 988..1085 vs **1195–1271** (−190 px). Layout order: candlestick_b (-1.82) and c (-1.9) and lantern (-1.88) on the room side, candlestick_a (-2.50) wall side. Concept order left→right: candle, candle, crystal ball, candle, oil lantern (full 2205–2230, 2265–2290, 2345–2475, 2515–2540, 2540–2700). The plan row calls the lantern "gh table right" but its coordinates put it left of the ball. Also §5 says the cluster is at (-2.75, 9.5) while the row/layout say (-2.15, 9.5). Fix: move the table to about base (-2.6, 9.8), place lantern at x≈-2.65 (wall side, beyond candlestick_a), candles at x≈-1.95 and -2.25, ball ≈-2.45; re-check radius contacts; update §5.

**F-11 — MAJOR — two overlapping roll bundles where the concept shows one; `backdrops_room_bundle` numbers do not close.**
`backdrops_room_bundle` (-3.6, 5.9) projects 1280 971..1056, 351..625 — almost exactly the concept's single roll bundle box (960–1106, 351–612). Together with `backdrops_bundle` (995..1081, 300..553) both bundles occupy the same screen region; the concept has one bundle. Amendment 2 says base x −4.05 with top reaching post face −4.62: 2.0 m × sin 11° = 0.38 m → top centre −4.43, with radius ≈ −4.53, not −4.62. Row says heights 1.85–2.0, layout size z 2.0, builder rolls 2.25/2.50/2.35 m. Fix: merge with F-02 (one bundle at the post) or move the owner addition clear and record it as an addition outside the accepted picture; reconcile x/tilt/top contact and heights in amendment, row, layout and builder.

**F-12 — BLOCKER — draped and trailing assemblies have no recorded path (points with heights and floor ends).**
Skill: "Draped, hanging and trailing assemblies record a path... 'Chains draped to the floor' is a theme, not a path, and the stand-in must build every segment the plan names."
- `workbench_left`/`workbench_right` row 334 gives local labels ("three chains (11, 10 and 9 links) each with a 4-link heap on the top ... at y -0.62, 0.05, 0.7, over the edge at x -0.435, down the room-side face to floor coils and padlocks at the foot") but no world-space path points, no heights at the heap/edge/floor coil/padlock, no child ids, and the floor coil/padlock positions are not stated. `build_mockup.py` lines 538–557 hard-codes three drapes with look-alike node counts and three floor coil rings.
- `chains_left`, `chains_left_b`, `chains_right_b` (6 chains + padlocks/rings each) and `hooks_wall_*` (4 hooks, hook_rail_chains_*_pieces 6 each) have no per-piece path, length, end weight or anchor position; builder makes 6 random-length chains on `chains_*` (no padlocks/rings) and 4 random chains/2 rings on `hooks_wall_*`.
- Hanging chains for the three birdcages and five truss lanterns, `beam_rope_left/right`, `post_rope*`, `post_chain_ring_right` and `pulley_right` give an anchor and drop only; no point list (anchor, crossing/edge, hanging run, end point/height), and `pulley_right` ropes are hard-coded in the handler.
- The tarot/backdrop/rope trail items (`rope_coil_*` tails, `crate_right_1` trailing rope) have no tail path.
Fix: add point paths (x, y, z at heap/anchor, edge crossing, hanging segments, floor coil/padlock or hook end) with sizes and link counts, one row per chain/drape; make the builder build from those paths.

---

## 3. Plan-to-registry-to-builder trace

### Plan ids with no `layout.json` entry and no builder handler id (14)
`wall_shelf_left_a_contents` (6), `wall_shelf_left_b_contents` (7), `wall_shelf_right_a_contents` (6), `workbench_left_top_clutter` (10), `workbench_left_lower_contents` (5), `workbench_right_top_clutter` (10), `workbench_right_lower_contents` (5), `vanishing_cabinet_curios` (8), `prop_table_boxes` (2), `entrance_chest_contents` (3), `hook_rail_chains_left_a_pieces` (6), `hook_rail_chains_left_b_pieces` (6), `hook_rail_chains_right_b_pieces` (6), `truss_joint_straps` (18). The builder draws stand-ins inside parent handlers (workbench, shelves, cabinet, prop_table, hooks_wall) with fixed or random counts.

**T-01 — BLOCKER — parent-only cluster rows violate "every counted piece has a place row".**
Counts have no child rows and no positions: 98 counted cluster pieces (19 shelf + 30 bench clutter + 8 cabinet + 2 prop boxes + 3 chest + 18 hook-chain pieces + 18 straps, the last really 62). The plan says cluster contents "stay as rows", but a count is not a placement. Fix: expand each cluster into child rows with id, position on its shelf/bench/hook, support, size, colour/material class, tier; add matching `layout.json` entries and builder handlers (or explicit instanced batches addressed by id).

**T-02 — BLOCKER — plan counts vs built counts disagree.**
| cluster | plan | builder / layout |
| --- | --- | --- |
| workbench top clutter | 10 per bench | 8 geometry items per bench (3 boxes + 4 bottles + 1 chain coil; no cups) |
| workbench lower shelf | 5 per bench | 5 (boxes/bottles) ✓ |
| wall shelves | 4 levels, 6/7/6 contents | 5 levels, random box loop per level (count varies) |
| vanishing cabinet curios | 8 (+clock row) | 6 items (`vanishing_cabinet` loop) + separate `cabinet_clock` = 7 |
| prop table boxes | 2 | 2 built inside `prop_table` ✓ |
| entrance chest contents | 3 | 0 |
| hook-rail chains | 6 per rail | 4 hooks, 4 chains, 2 rings per rail; plan row also says "4 hooks" |
| chains_left/_b, chains_right_b | 6 chains + padlocks/rings | 6 chains, random length, no padlocks/rings |
| truss straps | count 18 (text: 62) | 62 plates built in `build_shell` (12×3 post/tie/plate + 6 king + 20 girder) |
| workbench kettles / bench tools / beads-key | 2 / 2 sets (5 tools) / 2 | split layout ids: kettle_left/right (2 ✓), bench_tools_left/right (3 tools each drawn = 6, plan 5), table_beads + table_key (2 ✓) |
Fix: make plan counts, layout child rows and builder geometry agree; delete or correct the random loops.

**T-03 — BLOCKER — unknown ids vanish silently; hardware and chain geometry live outside the registry.**
`build_items()` calls `build_item(it)` and ignores its return; `build_item` returns `None` for unknown ids (lines 958–959, 961–966). The skill requires unknown ids to fail the build. Truss straps, bench chains, shelf contents, cabinet curios and hook chains have no registry ids at all — they are hard-coded in `build_shell`/handlers, so they cannot be traced or counted. Fix: raise on unknown id; move all strapped/chain/clutter pieces to registry ids with handlers.

**T-04 — MAJOR — id mismatches between plan and registry.**
- Plan item-table rows `leather trunks, 3-high left foreground stack (...)` and `upright leather suitcase right of stack` have prose in the id column; pose schedule, provenance and layout use `trunk_a/b/c` and `suitcase_a`. Census refers to `trunk_a/b/c`. Fix: split into four rows with ids `trunk_a`, `trunk_b`, `trunk_c`, `suitcase_a`.
- Combined-slash ids vs split registry ids: `workbench_kettles` → `workbench_kettle_left/right`; `bench_tools` → `bench_tools_left/right`; `table_beads_key` → `table_beads`, `table_key`; `candlestick_a/b/c`; `trunk_e/f`, `trunk_h/i`; `stage_spotlight_left/right`; `door_lantern_left/right`. Fix: list explicit child ids in the plan table, matching layout exactly.
- Builder matches by `startswith` prefixes (`trunk_`, `suitcase_`, `crate`, `ladder`, `frames`, `chains`, `hoop`, `birdcage`, `pier_lantern`, `wall_shelf`, `rope_coil/rope_floor`, `hooks_wall`, `chair_left`, `stool`, `post_rope`, `post_chain`, `beam_rope`, `workbench_kettle`, `bench_tools`, `table_beads`, `table_key`), so new ids can be silently mis-handled; make dispatch exact-id.

**T-05 — MINOR — provenance and census omissions for the new rows.**
Provenance (lines 645–678) has no entry for `trunk_d`, `backdrops_room_bundle`, `workbench_kettles`/`bench_tools`, `table_beads_key`, `cabinet_clock`, `side_table_book`, `hatbox_left_entrance`; the left-ground census row (line 313) omits `trunk_d`. Add them.

---

## 4. Plan inconsistencies

**P-01 — BLOCKER — see R-01** (0.85 reference vs 0.78 amendment vs builder/layout).

**P-02 — BLOCKER — `truss_joint_straps` row contradicts itself (count 18 vs child total 62) and the Cycle 5 amendment claims "expanded into child rows" that do not exist.** See R-02.

**P-03 — MAJOR — `backdrops_bundle`/`crate_right_1` target coordinates conflict across sections.**
View-conflict table line 177 and Q6 line 631: crate on the room side of the rolls at base (-4.15, 2.05), final x -3.53 (0.85-derived; 0.78 gives -3.237). Item row 354 and layout: (-2.15, 7.4). §5 line 497: "crate_right_1 with rope on room side of rolls". Pick one target, update all sections.

**P-04 — MAJOR — `backdrops_room_bundle` position/height/tilt conflict.** See F-11. Also amendment says "leaning on the room side of the right y2.8 post" while the row places it at y=5.9 (3.1 m away) and says "clear of post at y 2.8".

**P-05 — MAJOR — reserved aisle and clearances use the stale 0.85 scale.**
§3 line 283 and §5 line 528: "clear central aisle final x [-1.4,+1.4] (base ±1.647)" — 1.647×0.78 = 1.285, not 1.4. Side aisles final 3.57..5.78, human_scale_figure overlap 0.175, crate_right_1 inner edge −1.426, backdrops_room_bundle "aisle edge x -1.4", and "final x -1.83" for the fortune table (base −2.15×0.78 = −1.677) are all 0.85-derived. `layout.json` `clear_aisle.x` is still [-1.4, 1.4]. Fix: recompute all final-frame clearance numbers at 0.78.

**P-06 — MAJOR — `fortune_table` cluster position contradiction** (§5 line 525: (-2.75, 9.5) vs row/layout (-2.15, 9.5)); plus lantern side error F-10.

**P-07 — MAJOR — `frames_left` contact coordinates disagree with geometry** (F-07).

**P-08 — MAJOR — hanging birdcage anchor contradictions** (F-08): left entrance row (5.71,4.75) vs schedule (6.30,6.9); left mid row (6.62,-2.8) vs layout (4.84,0.6); left-mid drop 0.30 vs 0.8. The census line 311 also says "left entrance y6.9" and "left mid y-2.8".

**P-09 — MINOR — stale cluster prose in §5.**
"cape rack in front of y=2.8 post" (cape rack is at y=5.73, 2.9 m entrance-side); "left workbench behind post line" (it is on the room side at y=3.0, straddling the post line); "Fortune table cluster (-2.75, 9.5)"; "wall_shelf_left_a ... y 1.0..2.2" vs concept shelf y≈0..1.7 (F-05/F-06).

**P-10 — MINOR — item table id column malformed for the stack rows; human_scale_figure x 2.1 note stale** (Final x of 2.1 is 1.638, aisle ±1.285 → overlap 0.35, not 0.175).

**P-11 — MINOR — `layout.json` `hanging_lantern_entrance` has `size` with only two components [0.35, 0.35]** (no z); handler ignores size but the registry row is malformed.

**P-12 — MINOR — Version header still says "cycle 3" and the review log table stops at round 9**; add cycle 4 and cycle 5 rows.

**P-13 — MINOR — `chains_left` rail (6.92, 4.3, rail y 3.6..5.0) overlaps `hooks_wall_left` rail (6.88, 4.85, y 4.6..5.1)** on the same wall segment; separate them or merge into one rail with the recorded chain count.

**P-14 — MINOR — Q0 and Q6 remain worded at 0.85** (11.9 m / ±5.95 / 50.8° / final x −3.53); Q2/Q5's "keep off-frame" decision is contradicted by F-04.

**P-15 — MINOR — render set is stale for side/back/cutaway/top/grey views** (11:13–11:14 vs layout 11:20 and builder 11:24); only `afternoon_hero` and `evening_hero` are current. Re-render before any item-box check on the other views.

---

## Verdict

**FAIL — round 1 of cycle 5 is not closed.** Open findings: **11 BLOCKER, 21 MAJOR, 10 MINOR** (9 distinct blockers after deduplicating P-01 with R-01 and P-02 with R-02), **plus 25 missing rows / at least 163 missing pieces or details** from the section 0 sweep (M-01 to M-25); any missing item alone fails the round. Blocker entries: R-01, R-02, R-03, F-04, F-06, F-12, T-01, T-02, T-03, P-01, P-02. The inventory diff also reports 1460 unresolved raw findings, and the projection report checks no vertical landmark or item box.

Missing-item sweep summary: 60 truss hardware pieces (M-01 to M-05), 60 roof-window frame/mullion/bar pieces (M-07 to M-09), 12 pilaster caps (M-10), 7 door glazed slots + 4 leaves (M-11, M-12), 2 roof boarding fields (M-06), 13 foreground/midground props and heaps (M-13 to M-23), 2 hoop finishes (M-24), 3 steel shelf frames (M-25). Fix order: add every missing row with count, place and tier first; the structural and foreground findings below then hang on those rows.

Top blockers, in fix order:
1. Recompute and reconcile the whole frame at `x_scale` 0.78 (delete the 0.85 structure reference; every derived coordinate/angle/slope matches the builder and layout) — R-01/P-01.
2. Re-fit the hero camera vertically and regenerate the projection table with vertical landmarks plus a full item-box table — R-03.
3. Record joint hardware as per-joint child rows (joint, face, size, bolt count/pattern), add them to the registry with a builder handler, and fix the strap shapes and counts to match the concept crops — R-02/P-02.
4. Expand every cluster count into placed child rows with counts/ids; make plan, layout and builder counts equal; make unknown ids fail the build — T-01/T-02/T-03.
5. Fix the hero-visible right-edge cluster (entrance chest table, hoop, ladder, shelf, pulley, rolls, crate, fortune table) and the off-bench left-bench accessories to the concept boxes — F-04, F-05, F-06, F-02, F-03, F-09, F-10, F-11.
6. Record path lists (points with heights) for the three bench chains per bench and the wall/hook rail chains; reconcile birdcage anchor/drop across row, schedule and layout — F-12, F-08.
