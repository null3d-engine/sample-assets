# Scene plan review — cycle 5, round 2

Reviewer: independent adversarial reviewer (did not write the plan, layout, builder or renders).
Date: 2026-12-17.
Artifacts reviewed (mtime):
- `/Users/ram/dev/tandoor/local/concepts/warehouse/scene-plan.md` (702 lines, 12:14) — edited after layout 11:39 and builder 11:59.
- `/Users/ram/dev/tandoor/local/warehouse/layout.json` (107 items, `hall.x_scale = 0.78`, 11:39).
- `/Users/ram/dev/tandoor/local/warehouse/build_mockup.py` (1196 lines, 11:59).
- Renders: `afternoon_hero.png` (12:19) and `evening_hero.png` (12:20) are current with the layout and builder. `afternoon_back/side_left/side_right/cutaway/top_plan/grey_hero` and the evening equivalents except `evening_hero` are still 11:13–11:14, one layout/builder revision behind; they are not used as evidence below.
- Concept crops made with PIL from the accepted pictures. Concept pixels below are 1280 (full 2720×1530 divided by 2.125) unless marked full. Crops and overlays are in `/Users/ram/dev/tandoor/local/warehouse/review_c5r2_crops/` (`gh_vs_afternoon.png`, `ov_concept.png`, `ov_render.png`, `grid_concept_*.png`, `grid_render_*.png`, `proj.json`).
- Round-1 findings: `/Users/ram/dev/tandoor/local/warehouse/scene-plan-review-c5r1.md`; cycle-5 audit reports: `/Users/ram/dev/tandoor/local/warehouse/audit-cycle5/` (`hero-audit.md`, `afternoon-back-audit.md`, `evening-sides-audit.md`, `re-audit-report.md`, `re-audit-report.md` copy at `concepts/warehouse/audit-cycle5-report.md`).
- Projection: plan hero camera pos [0, 13.45, 1.65], target [0, −9, 2.5], 28 mm, sensor 36 mm, 1280×720; layout `x_scale` 0.78; hanging items projected downward from their anchor (`drop + body`) as the builder builds them. Tolerance 25 px at 1280 (task rule and skill default; the plan declares 45 px).

## Round gates (skill: "Adversarial review of the plan")

- **Inventory diff:** `/Users/ram/dev/tandoor/local/warehouse/inventory/inventory-diff.md` (10:51, unchanged) still reports **findings: 1460** over 72 cells. The skill requires the re-run to confirm zero diff findings before a pass. **Not met.**
- **Projection tool / report:** `/Users/ram/dev/tandoor/local/warehouse/inventory/projection-report.md` (10:52, unchanged) still records **concept y = None for every landmark**; it was not regenerated after the 0.78 frame. The plan's projection table (lines 170–189) is hand-entered x-only with a 45 px tolerance, not the tool's table. The plan contains **no "Item box check" table** (grep "item box": 0 hits). Both required checks are absent. **Not met.**
- **Round history:** review log has rows 0–11; cycle 5 round 1 is logged FAIL (row 10) and the re-audit (row 11). Round 2 is this file.
- **Render set:** only the two hero renders are current; side, back, top, cutaway and grey views are stale (11:13–11:14 vs layout 11:39, builder 11:59), so no judged-view box check can close for the back/side cameras.

---

## 0. What is missing from the plan (fresh sweep, all six accepted pictures)

Direct question at the start of the round: what is in the pictures and the scene that the plan does not list yet?
Sweep angle for round 2: fresh crops of the hero stage/roof/foreground and the back-view doors, re-read on their own, plus a cell-by-cell reconciliation against the plan's item table, structural table, census, pose schedule and provenance; the three cycle-5 audit reports' missing lists were re-checked for what the 12:14 plan edit has or has not absorbed. Crops: `gh_truss2` (full 900–1800 × 250–700), `gh_top_center` (300–2400 × 0–600), `gh_roof_left` (300–900 × 250–750), `gh_fg_left`, `gh_left_mid`, `gh_fg_right`, `gh_right_wall`, `grid_concept_farleft`, `grid_concept_leftmid`, `grid_concept_rightmid`, `grid_concept_fortune`, `vb_doors` (full 1080–1720 × 560–1080), plus the round-1 and audit crop logs (`hero-audit.md` §7, `afternoon-back-audit.md`, `evening-sides-audit.md` §1).

**Missing count: 35 rows / 129 missing pieces or details.** Any missing item fails the round.

### Structural members, joint hardware, openings and surfaces

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M2-01 | Triangular iron gusset/bracket under the tie beam at each post (round-1 M-03) | 12 | gh `tie_end_R_zoom` 2190–2235 × 290–330; `C_left_posthead` | tie/post underside corner | shell |
| M2-02 | Iron strap/plate with bolt on the principal rafter at the post head (r1 M-04) | 12 | gh `tie_end_R_zoom` upper right; `D_right_posthead` | rafter at each post head | shell |
| M2-03 | Pegs/bolts at the V-strut feet on the tie-beam face (r1 M-05) | 12 | gh `centre_truss_zoom` / `gh_truss2` (tie beams y −2.8, −8.4, −14) | tie beam at strut feet | shell |
| M2-04 | Roof underside down-slope boarding pattern, board width/direction/joints (r1 M-06, H-20, B-7e) | 2 slope fields | gh `bay_rafters` 1480–2000 × 0–360, `gh_roof_left`, swl/swr top | both roof slopes | shell |
| M2-05 | Roof window moulded arched frame and reveal (r1 M-07, R-06) | 10 | gh `win_zoom_L` 520–780 × 0–300, `win_zoom_R` 1850–2130 × 0–320 | each S15 opening | shell |
| M2-06 | Loading-door leaf split: each arched opening is a pair of leaves with centre seam, mid/base rails, handles (r1 M-12, B-7b) | 4 leaves / 2 openings | vb `vb_doors` full 1140–1530 and 1590–1900, 720–1000 | S20 openings | background |
| M2-07 | Glazed/lit rectangular slots in the loading-door leaves (r1 M-11, B-7b) | 7 | vb `vb_doors` left 1180–1530 × 825–900; right 1600–1780 × 840–900 | S20 door leaves | background (emissive detail) |
| M2-08 | Door opening true outline: shallow segmental brick arch over a straight timber lintel (r1 S20 semicircular is wrong; B-7b) | 2 openings | vb `vb_doors` full 1080–1410 and 1480–1700, 600–760 | S20 openings | shell |
| M2-09 | Longitudinal knee braces along S22, both sides of near posts (H-15, M-11) | 4 visible / 2 per post | gh `G_roof_left_joint` 300–780 × 40–520; `L_left_below_joint` 420–720 × 270–640; `H_right_post_tall` 1900–2320 × 60–1000 | post to S22 underside, +y and −y | shell |
| M2-10 | Post upper extensions above the tie beam in front of the roof windows, or a recorded picture-cheat decision (H-14, M-12) | 2 visible | gh `I_top_left_post` 400–760 × 0–300; `I_top_right_post` 1950–2320 × 0–300 | above z 5.2 | shell / decision |
| M2-11 | S22 face row of square pockets/mortises and bolt/peg heads (H-16, M-13) | ~5 per near bay, 10 visible | gh `H_left_plate_zoom` 300–560 × 40–300; `G_roof_right_joint` 1950–2400 × 30–520 | S22 +y face | shell |
| M2-12 | Upper king-post-to-rafter struts (inverted-V above the tie) (H-18, `gh_truss2`) | 2 per truss, 12 | gh `gh_truss2` full 900–1800 × 250–700 (between tie and principal rafters) | king post to principal rafters | shell |
| M2-13 | Dense common-rafter / purlin / slat array on roof underside (H-20, B-7e) | 2 slope fields | gh `J_roof_plain` 880–1300 × 60–340; `gh_roof_left` | both slopes | shell |

### Props, contents and clutter

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M2-14 | Small dark metal pail/bucket (r1 M-14) | 1 | swl `swl_mid` full 1800–1890 × 1180–1300 | floor under/behind left prop table | background |
| M2-15 | Small slatted wooden crate beside/under the right-edge chest table (r1 M-15, hero M-05) | 1 | gh `gh_fg_right` full 2400–2465 × 1180–1250; ac 2415–2470 × 1100–1145 | right wall bay under the open-chest table | background |
| M2-16 | Square black box with brass/gold framed panel on a tall four-legged stand (r1 M-16, H-06, M-02) — currently "merged" into `entrance_chest_table` with no placement of its own | 1 | gh `grid_concept_rightmid` 1280 (1090–1158, 436–533); full 2317–2461 × 927–1132 | right wall base ≈ (−6.5, 2.6), separate from the chest table | background/standard |
| M2-17 | Open wooden case/casket with red velvet lining (r1 M-17) | 1 | swr `swr_right` full 2653–2720 × 1017–1163 | right aisle entrance | background |
| M2-18 | Brass horn/bugle, flat iron and small iron weights on the right workbench top (r1 M-19) | 3 | swr `swr_mid` full 1100–1250 × 1000–1060 | workbench_right top, not named in its clutter row | blender |
| M2-19 | Dark wooden box with curved handle/lid on the side table (r1 M-20) | 1 | swr `swr_left` full 440–580 × 1100–1190 | side_table top beside chest/papers | background |
| M2-20 | Plain leaning wooden board/plank between left shelf and cape rack (r1 M-21) | 1 | swl `swl_left` full 1020–1100 × 780–1050 | left wall, room-side end of shelf | background |
| M2-21 | Dark rope/strap heap on floor at right workbench foot (r1 M-22) plus builder's rope trail not in the row | 1 heap | swr `swr_mid` full 820–1160 × 1250–1350; gh 1700–1830 × 1080–1180 | floor at workbench_right room-side foot | blender |
| M2-22 | Floor strap/harness heap between the cabinet and crate_right_1 (ac B-3a) | 1 heap | ac 1678–1838 × 1143–1185; vb 842–1010 × 1175–1225 | right mid floor | background/blender |
| M2-23 | Crumpled dark cloth/tarp heap beside the fortune table in vb (ac B-3b) | 1 heap | vb 465–720 × 1350–1500 | right foreground, or recorded vb-only decision | background/blender |
| M2-24 | Short hanging chain ending in a large iron hook, from a beam/rafter in the left bay (r1 M-23) | 1 | swl `swl_mid` full 1020–1055 × 650–760 | left bay beam/rafter near y ≈ −2.8 | blender |
| M2-25 | Light wooden crate with strap/buckle, brown leather suitcase on it, calipers/tongs and floor rope loop beside crate_left_2 (H-08, B-2, hero M-07) | 4 | ac 872–1070 × 1055–1158; gh 1280 (447–499, 489–534) | floor beside the dark chest at workbench_left far end | standard/background |
| M2-26 | Wooden two-drawer side chest / nightstand with round knobs beside trunk_g/blackboard (hero M-01, ac B-3) | 1 | gh `grid_concept_farleft` 1280 (165–205, 492–548); full 355–435 × 1045–1160 | floor, left entrance bay | background |
| M2-27 | Rope tie cord with knot around the backdrops bundle (hero M-08, H-23) | 1 | gh full 2130–2260 × 1055–1070 (1280 1003–1063 × 496–503) | wrapped on the roll bundle | blender |
| M2-28 | Rope draped on the right A-frame step-ladder (hero M-09, H-04) | 1 | gh full 2395–2430 × 900–1010 (1280 1127–1143 × 424–475) | hung over ladder rung, path to floor | blender |
| M2-29 | Two iron plumb-bob/teardrop weights and one flat iron trowel/spatula on the left chain/hook rail (hero M-10, H-22) | 3 | gh full 55–75/95–120/119–200 × 836–985 (1280 26–94 × 393–464) | hung on left wall rail | blender |
| M2-30 | Stage-top grey-green/black chest with pale metal corner straps at the stage front-left corner (r1 M-13, B-1, H-25); `crate_stage_left` is rowed on the floor at (4.4, −9.4) — wrong support | 1 | gh 1280 (494–516, 424–447); ac 1054–1100 × 905–957 | stage top z 0.55, front-left corner | standard |
| M2-31 | Resting birdcage on a steel-frame shelf behind the fortune table in vb (r1 M-18) — no row and no governing view-conflict decision | 1 | vb `vb_left` full 215–295 × 890–1010 | vb foreground (record decision or row) | background |
| M2-32 | Steel angle-iron open shelf frames with wooden boards, not "dark wood 4 levels" (r1 M-25) | 3 units | swl `swl_left` left and right units; swr `swr_right`; gh `fg_L` | wall_shelf_left_a/b, right_a | background |
| M2-33 | Painted two-tone/banded nested hoops (gold/yellow inner band, red and blue/black bands), not plain black iron (r1 M-24, H-05) | 2 | gh `gh_right_wall` full 2480–2620 × 780–955; swr `swr_mid` hoop | hoop_right, hoop_entrance | blender |
| M2-34 | Open-chest contents on the entrance table: black studded leather case, crate under/behind the table, glass/stone sphere and pewter goblet, lid raised (H-06, M-03…M-05) | 4 | gh 1280 (1160–1280, 425–560); full 2465–2720 × 900–1190 | on/under entrance_chest_table at y ≈ 4.8 | background |
| M2-35 | Cabinet parts: glazed narrow side, carved broken-pediment crest, two solid panelled lower doors, long diagonal brass blade/telescope inside (H-09, H-30) | 4 parts | gh `T_cabinet_area` 1750–1960 × 780–1120; swr left | vanishing_cabinet | hero/standard |

Notes:
- Light fixtures: the evening frame adds no unlisted fixture beyond the existing five truss lanterns, pier lanterns, workbench lamp, floor lantern, fortune-table flames/lantern and stage spots. The golden-hour hero picture's light is a missing *state*, not a missing fixture (see B2-13).
- Recorded decisions that are not counted as missing: `backdrops_room_bundle` removed/merged (but still stale in amendments and builder, see B2-10); swl wall lantern folded into `pier_lantern`.
- Round-1 missing rows now at least named in a row (not counted as missing here, but still without place rows): diagonal tie strap and wrap strap (row 436 prose only); central mullion and four horizontal window bars (S15 and builder); pilaster caps (S25 and builder). Round-1 M-01/02/08/09/10 are therefore recorded; M-03…M-07 and M-11…M-25 remain missing or wrong (see table).

---

## 1. Round-1 and audit fix verification

Status: **fixed** = every part of the finding closed in plan, layout, builder and current render; **partly** = some parts landed, contradictions or geometry remain; **open** = unchanged or contradicted.

| Finding | Status | Evidence in 12:14 plan / 11:39 layout / 11:59 builder / 12:19–20 renders |
| --- | --- | --- |
| R-01/P-01 stale 0.85 frame | **partly** | Final-frame reference block (lines 76–106) rewritten at 0.78 and matches builder. But rows still carry 0.85-derived "final" values: S06 angle cell "inward run 1.4025 (base 1.65) rise 0.97 = 34.7°; outward run 1.105 (base 1.30) rise 0.36 = 18.0° (final frame)" (builder: 1.287/0.90/35.0° and 0.546/0.68/51.2°); S08 span "final ±5.95 / ±4.08, 50.8°, slope 9.41 m, z_u = 10.012 − 1.2252|x_f|" (builder/reference: ±5.46 / ±3.744, 53.17°, 9.11 m, 10.20 − 1.3352|x_f|); S16 "final 6.29 wide, ±3.145" (builder ±2.886); S18 "final ±3.026" (builder ±2.714); S19 "final ±2.76" (builder ±2.535); S23 "base x values … scale by 0.85 … upper chord final ±5.457, lower ±5.95, strut run 0.493, 41.1°" (builder ±5.008, 5.46, 0.452, 43.6°); S25 two heights; §3/§5 aisle final ±1.4 (base ±1.647) vs reference ±1.285; side aisles 3.57..5.78 vs reference 3.276..5.304; Q0/Q6 at 0.85; layout `clear_aisle [-1.4, 1.4]`. |
| R-02/P-02 joint hardware | **partly** | Builder now builds diagonal tie-end strap 0.55 m 5 bolts, wrap strap 2 boxes, post bracket 0.20×0.34 4 bolts 2×2, plate strap 2 bolts, king strap 3 bolts (lines 316–339). Still: no child rows anywhere; layout has no strap ids; count 62 vs builder 176 boxes (girder straps 110 not 20; wrap 24 not counted); missing gusset, rafter strap, strut pegs; all straps only on +y face while ac/vb show both faces (B-7f); S23 girder straps not distinguishable in pictures. Amendment line 42 "expanded into child rows" is false. |
| R-03 hero camera vertical framing | **open** | Camera unchanged (0, 13.45, 1.65 → 0, −9, 2.5, 28 mm). Near tie beam projected y 64.9–92.4; concept near tie beam measured y ≈ 96–142 at 1280 (pixel scan at x = 700; full-res crop confirms). Residual about −46 top / −50 bottom px, past 25 px. Projection report still has concept y = None; plan declares 45 px tolerance; no item-box table. |
| R-04 S10 struts | **fixed (body)** | Plan S10 now "tie beam x ±1.5 base (final ±1.17), z 5.05 to king post z 5.85 (0.65 above tie top)"; builder lines 303–305 match; concept `gh_truss2` shows the shallow V pair. Row is malformed (8 cells) and its span cell still reads "x 0, z 5.1 to 10.05 at each truss (king post unchanged)". Upper king-post struts still missing (M2-12). |
| R-05 S06 post braces | **partly** | Span cell and builder updated to the tall outward branch (base 5.50, z 4.28; 51.2°). Angle cell still has stale 18°/34.7° values; inward brace builder endpoint z 5.05 sits inside the tie beam (underside 4.95) instead of meeting it; longitudinal knee braces missing (M2-09). |
| R-06 S15 windows | **partly** | Mullion count corrected to one central mullion and four horizontal bars in plan S15 and builder `shell_roof` (lines 280–287). Arch profile/frame/reveal still deferred ("arch profile deferred to shell refinement"); builder cuts rectangular holes with no frame. True opening outline not built. |
| R-07 roof boarding / rafters | **open** | S13 still 4 common rafters per bay per slope; S14 still "dark planks, soot" with no board direction or width; builder still a smooth quad deck with 4 rafters per bay per slope. Concept shows the dense down-slope slat/purlin grid. |
| R-08 pilasters | **fixed (body)** | S25 height to 2.72 with projecting cap; builder `shell_walls` lines 240–245 builds 12 pilasters with caps. Residue: S25 row malformed (two section cells), skip list ranges stale, reference "0.273 wide" wrong (y is 0.35), builder does not honour the skip zones. |
| R-09 S12 purlins | **partly** | Row and reference now agree with builder (s 4.4 / 6.2 → final x ±3.083 / ±2.111, z 5.912 / 7.210). Screen evidence for two nave purlin rows still absent; concept shows 7–9 longitudinal bands. |
| R-10 strut pegs / rafter strap | **open** | Not in plan or builder (M2-02, M2-03). |
| F-01 trunk stack / suitcase | **fixed** | `trunk_a/b/c` sizes 0.85×0.55×0.55, 0.80×0.52×0.26, 0.62×0.44×0.24; z 0/0.55/0.81; `suitcase_a` 0.42×0.22×0.65 at (2.41, 9.25); builder switch to `trunk_dark` / `leather` (lines 632–638). Projected vs concept 1280: c 6–158 × 525–600 vs 1–151 × 536–586; a bottom-left matches; suitcase 136–237 × 630–720 vs 141–235 × 639–720. Render shows brown-leather b/c and dark a. Minor residue: trunk_d is `trunk_dark` green-black but plan says dark brown-black; trunk_b/c `leather` ✓. |
| F-02/F-11 backdrops bundles | **partly / open** | Layout and item row now one bundle at (−4.65, 4.2), 5 rolls, sizes 1.95–2.10 m; builder one handler. Still: schedule row 467 says base centre (−5.59, 2.5), roll axes x −5.67..−5.59, y span 2.08–2.93; row 341 parts text says heights 2.45–2.72 while source says 1.95–2.10; amendments 2 and cycle 5 still describe `backdrops_room_bundle` at (−3.6, 5.9, 0) with a dead builder handler (line 887); builder draws 5 square-section beams leaning +x away from any post (top world x ≈ −4.26 base, in mid-air 1.4 m entrance-side of the y = 2.8 post); concept bundle box 958–1080 × 352–615 vs projected 985–1083 × 347–584 (left +27, bottom −31). |
| F-03 crate_right_1 | **open** | Still (−2.15, 7.4) in row, layout and builder. Projected 860–981 × 579–688 vs concept 865–965 × 529–607 (bottom +81, top +50). Aisle claim stale: at 0.78 inner edge ≈ −1.359 against aisle −1.285 → intrudes 0.074 m into the reserved aisle. Conflicts P-03 remain (conflict table and Q6 say −4.15, 2.05). |
| F-04 entrance_chest_table | **partly / open** | Row and layout moved to (−6.6, 4.8) and it is in frame at 1183–1296 × 485–600. But top is +60 / bottom +40 px low vs concept open-chest table 1160–1280+ × 425–560; §5 line 509, conflict table line 211, Q2, Q5 and `entrance_chest_contents` ("y 12.0..12.5") still say 12.0–12.25; box-on-stand still merged instead of separate row (H-06/M2-16). |
| F-05 right-wall bay | **partly** | `hoop_right` moved to y 4.1 (x matches within ~15 px), `ladder_right_b` moved to (−6.3, 2.9), `wall_shelf_right_a` moved to (−6.985, −4.4) (projects 924–967 × 366–494 vs concept 941–988 × 395–452, within ~28 px top). Still: ladder_right_b projects 1070–1144 × 402–560 vs concept 1129–1190 × 372–~500 (−59 left, +30 top) and its footprint overlaps `floor_lantern` at (−6.05, 2.95) (ladder spans x −6.575..−6.025, y 2.55..3.25; lantern r 0.15 at (−6.05, 2.95) is inside — visible in render `grid_render_rightmid`); hoop_right is still iron 0.55 m at z 2.15 vs concept banded ~0.8 m at z ≈ 1.55 (projected 1193–1232 × 283–346 vs concept 1192–1256 × 358–432, −79 y); conflict table still says hoop y 0.5 and ladder (−5.3, −1.9). |
| F-06 bench accessories | **partly** | Left kettle (3.86, 3.45), jug (3.95, 3.75), tools (3.80, 2.30), rope_floor_left (3.3, 1.9) now on/at `workbench_left`; shadowed handlers fixed (`workbench_left/right` exact tuple, `chains_left/right` no longer catches `chains_floor`). Still: schedule row 465 says bench_jug at (5.65, 0.05); builder clutter overlaps the added items (kettle_left r 0.1 at local (0.14, 0.45) overlaps box at (−0.08, 0.43) spanning x −0.28..0.12; same for kettle_right at local (0.15, 0.30); jug at local (0.23, 0.75) overlaps box at (0.12, 0.82); tools_left/right at local (0.08, −0.70)/(0.15, −0.65) sit inside box at (0.05, −0.58) spanning y −0.83..−0.33; workbench_lamp base overlaps the bench-top rope ring at (0, −0.05)); tools count 5 vs 6 built; plan gives no right-kettle coordinates. |
| F-07 frames_left | **partly / open** | Base moved to (4.78, 4.85), y span 4.635..5.065 clear of trunk_g y ≥ 5.225; top shift 0.14 m reaches x 4.92 vs trunk_g room face 4.905 (penetration ≈ 0.015–0.04 m). On screen projected 185–225 × 477–595 vs concept blackboard 124–172 × 462–558 (`grid_concept_farleft`/`grid_concept_leftmid`) → +55 px right; moving base x from 5.2 to 4.78 moved the board the wrong way on screen (smaller final x → larger px). The concept board leans near the wall-side drawer chest, not on trunk_g from the room side. |
| F-08 birdcage anchors | **partly / open** | Item rows and layout now agree for all three cages; left-entrance body 99–163 × 306–376 vs concept ~100–150 × 305–375 ✓; left-mid body 322–361 × 341–395 vs concept 325–362 × 341–395 ✓. Still: schedule row 476 and census row 315 carry old anchors/drops (6.30, 6.9, 3.15 drop 0.35; 6.62, −2.8, 3.118 drop 0.30; "y6.9 … y−2.8"); left-entrance anchor (5.71, 4.75, 3.15) is 0.58 m inboard of the S23 chord face (base x 6.29) on an unrowed, unbuilt hook arm; left-mid anchor z 4.97 is 0.09 below the common rafter underside (5.06) and hangs on a rafter where both side views show the eaves girder/S22 with a hook arm (H-27/B-4); right cage anchor (−4.8, 2.38, 4.69) projects 953–997 × 122–303 vs concept cage 950–991 × 351–390 (−90 to −100 px; H-01/B-4 still open). |
| F-09 pulley_right | **partly / open** | Item row, layout and builder lowered the rig to anchor (−5.3, 2.95, 3.0), block ≈ 2.10, wheel 2.10, hook ≈ 1.55–1.70. Still: anchor is on no member — S23 upper chord is base x ±6.42 (final ±5.008, underside z 3.15), S22 is base x ±4.8 (final ±3.744, z 4.69); the anchor sits between them in mid-air. Layout support "plate" disagrees with the row's "S23 upper chord". Schedule row 478 still says S22 underside z 4.69, y 3.15, block 3.43–3.75, hook 2.61. Projected box 1019–1044 × 269–413 vs concept block 1060–1085 × 332–374 (−41 px x; H-02/B-9). |
| F-10 fortune table cluster | **partly / open** | Table moved to (−2.32, 9.6) — rim left ≈ 1000 vs concept 982 (+18 ✓); ball 1095–1196 centre 1145 vs concept 1104–1165 centre 1134 (+11 ✓); candlestick_a 1059 vs concept 1048 (+11 ✓); candlestick_b 1191 vs concept 1188 (+3 ✓); order left→right now candle, candle, ball, candle, lantern ✓. Still: candlestick_c box 1101–1145 (centre 1123) vs concept left-back candle centre ≈ 1064 → +59 px; table_lantern box 1113–1223 (centre ≈ 1165) vs concept lantern 1197–1256 (centre ≈ 1227) → −62 px, and in the render the lantern sits behind/over the crystal ball (`grid_render_fortune`). Schedule row 455 still at (−2.15, 9.5) with old radii; §5 still (−2.75, 9.5); `table_beads_key` row (−2.0, 9.3)/(−2.35, 9.25) vs layout (−2.2, 9.5)/(−2.5, 9.4); lantern height 0.4 vs concept ≈ 0.5; lantern at rim will overhang the 0.475 top radius and needs an explicit overhang declaration. |
| F-12 draped / hanging paths | **partly / open** | Bench chains now have world path points in plan rows 338–339 and builder lines 553–572 matches (heaps at y 2.38/3.05/3.70, over edge x 3.285, floor coils 3.145/3.105/3.065, padlocks 3.085; mirrored right bench). Still: wall rails (6 chains + padlocks/rings per rail), hook-rail pieces, pulley ropes, cage chains/hooks, beam ropes, crate/ladder ropes, backdrops tie cord and rope tails have no per-piece point path, heights or end weights, and no layout ids. Builder chains_left/left_b/right_b draws 6 random-length chains and no padlocks/rings despite the row text; hooks_wall draws 4 hooks and random 3–6-link chains. |
| T-01 cluster child rows | **open** | 13 cluster rows + `truss_joint_straps` (14 rows) still have no child rows, no layout ids and no layout-driven builder handlers; plan line 699–701 admits it. |
| T-02 plan/layout/builder counts | **open** | Bench top clutter plan 10 vs 8 built (no cups); tools 5 vs 6 built; shelves plan 6/7/6 on 4 levels vs builder 5 levels with a random count per build; cabinet curios 8 (+clock) vs 6 loop + clock = 7; hook rails 6 per rail vs 4 hooks/4 chains/2 rings; entrance chest contents 3 vs 0; truss straps 62 vs 110 girder straps / 176 boxes. |
| T-03 unknown ids fail | **partly** | `build_item` raises RuntimeError on unknown id and `build_items` asserts built ids == layout ids ✓. Prefix dispatch (`startswith`) remains for ~25 id families; hardware/chain/clutter geometry still outside the registry; `backdrops_room_bundle` handler is dead (no layout id). |
| T-04 combined ids / dispatch | **partly** | Item id expansion table added for 9 combined rows (lines 683–697) ✓. Item table id column still combined for those rows; cluster rows unresolved; dispatch not exact-id. |
| T-05 provenance / census | **open** | Provenance has no entry for trunk_d, workbench_kettles, bench_tools, table_beads_key, cabinet_clock, side_table_book, hatbox_left_entrance; census omits trunk_d and hatbox_left_entrance. |
| P-03 crate target conflicts | **open** | Conflict table line 209 (−4.15, 2.05); Q6 line 634 (−4.15, 2.05, "final x −3.53"); row 357 and layout (−2.15, 7.4). |
| P-04 backdrops_room_bundle conflicts | **open** | Amendment 2 lines 14–16 and Cycle 5 line 39–40 keep the id; item table has no such row; layout has none; builder handler exists; schedule row 467 contradicts item row 341. |
| P-05 aisle and clearance numbers | **open** | §3 line 287, §5 line 531, contact row 453, Q0, Q6, crate_right_1 row and human-scale note 0.175 all 0.85-derived; layout `clear_aisle.x` = [−1.4, 1.4]; crate_right_1 actually intrudes 0.074 m into the final ±1.285 aisle. |
| P-06 fortune position contradiction | **open** | §5 (−2.75, 9.5); item row/layout (−2.32, 9.6); schedule (−2.15, 9.5). |
| P-07 frames_left contact | **partly** | Row and schedule now both (4.78, 4.85); geometry top still penetrates trunk_g face and screen position is wrong (see F-07). |
| P-08 birdcage anchor contradictions | **open** | Schedule row 476 and census row 315 stale against item rows/layout. |
| P-09 stale §5 cluster prose | **open** | "cape rack in front of y=2.8 post" (it is at y 5.73); "left workbench behind post line"; "fortune table (−2.75, 9.5)"; "ladder_right_b at (−5.3, −1.9)"; "entrance chest table at 12.25"; "birdcage right_a near wall above rolls"; "crate_right_1 with rope on room side of rolls"; "wall_shelf_right_a behind post". |
| P-10 id column / human scale overlap | **partly** | Expansion table added; human-scale overlap still 0.175 (final x 2.1 × 0.78 = 1.638, aisle 1.285 → 0.35). |
| P-11 hanging_lantern_entrance size | **fixed** | Layout size now [0.35, 0.35, 1.55]. (Note `hanging_lantern_work` has size z 3.85 and support "purlin" while the row puts it on the y = 2.8 tie beam — minor.) |
| P-12 version header / log | **partly** | Review log rows 10–11 added; header still "Version: cycle 3" and "Base values below are cycle-2". |
| P-13 rail overlaps | **partly / open** | chains_left rail y 3.6..5.0 vs hooks_wall_left rail y 4.95..5.45 (0.05 overlap); chains_left_b 7.9..9.3 vs hooks_wall_left_b 9.2..9.7 (0.1); chains_right_b 8.15..9.45 vs hooks_wall_right 8.65..9.15 (0.5, complete overlap). |
| P-14 Q0/Q6/Q2/Q5 stale | **open** | Q0 0.85 envelope; Q2/Q5 12.25; Q6 −4.15, 2.05. |
| P-15 stale non-hero renders | **open** | Side/back/top/cutaway/grey are 11:13–11:14; only hero renders current. |
| H-01 right hanging cage | **open** | See F-08; −90 to −100 px, wrong member/side (concept: right eaves/S23 near wall, z ≈ 3.0–3.15 anchor, drop ≈ 0.6–0.7). |
| H-02 pulley | **open** | See F-09. |
| H-03 frames_right_b | **open** | Still (−6.84, −2.2) → 968–993 × 432–505; concept boards at 1038–1085 × 370–500 (behind rolls) and 811–838 × 381–470 (beside cabinet); residual +156 px; no split. |
| H-04 ladder_right_b | **open** | See F-05; concept y ≈ 4.0–4.2, rope on rung; box on step unsupported. |
| H-05 hoop_right | **open** | See F-05; z ≈ 1.55, dia ≈ 0.8 m, banded nested rings. |
| H-06 box-on-stand + chest table | **open** | Still merged; M2-16, M2-34; contents text stale. |
| H-07 crate_right_1 | **open** | See F-03/B-4; concept ≈ (−2.75, 5.5), 0.85×0.7×0.7, rope trail path. |
| H-08 crate_left_2 | **open** | Still slatted crate 0.65×0.5×0.5 at (5.9, −4.7); projects 367–406 × 460–490 vs concept 413–466 × 506–548; concept is a dark studded chest/trunk ≈ 0.9×0.7×0.8 with rope coil on top, plus the light crate + suitcase + tongs + floor rope (M2-25). |
| H-09 cabinet | **open** | Projects 880–920 × 376–486 vs concept 832–906 × 365–518: left +48, width 40 vs 74 px (2× short); parts missing (M2-35). |
| H-10 workbench_right | **open** | Still (−6.0, 0.2) → 942–1053 × 449–534 vs concept 898–993 × 481–532 (left +44, top −32, right +60); concept ≈ base x −5.0…−5.1. |
| H-11 trace / census / builder | **partly** | Shadowed handlers fixed; lights updated to layout fixture positions; unknown ids raise. Child rows, counts and random `hash()` seeds open (T-01/T-02/B2-05). |
| H-12 missing sweep | **open** | 35 rows / 129 pieces (section 0). |
| H-13 golden-hour lighting state | **open** | Section 6 still only Afternoon (A1–A4) and Evening (E1–E16); hero `a-golden-hour.png` shows a strong warm low sun from hero-right (−x) through the right roof windows, a visible stage shaft and left-centre floor pools; plan A1 puts afternoon sun from +x (hero-left) through the left windows; no lantern-presence conflict row. |
| H-14 post upper extensions | **open** | No decision or row. |
| H-15 longitudinal knee braces | **open** | No row or stand-in. |
| H-16 S22 pockets/pegs | **open** | S22 plain 0.26×0.26. |
| H-17 strap patterns | **partly** | Shapes/bolt patterns updated in builder; child rows, both faces, gusset/rafter strap/strut pegs open. |
| H-18 struts | **partly** | Lower V fixed; upper king-post-to-rafter struts missing. |
| H-19 S23 definition/evidence | **partly** | Row partially rewritten to blocked double-chord with spacer blocks, and builder builds 55 blocks/side; but span cell still lists king struts + Y braces at bay centres, geometry cell says "5 braced panels per side" and "replacing … king struts and Y braces", builder builds neither; strap count 20 vs 110; still claims visible "gh left/right wall". |
| H-20 roof density | **open** | See R-07/M2-13. |
| H-21 wall_shelf_left_a | **open** | Still 1.2 m long y 1.0..2.2, 4 dark-wood levels, 6 contents in row 423 at "y 0.1..1.5" (does not overlap shelf); concept y ≈ 1.0..3.0 (~2.0 m), steel frame + wood boards, ≈ 9–10 contents; pose note "front x 6.55 clears bench back 6.375" stale after bench move. |
| H-22 left chain rail weights/trowel | **open** | Missing (M2-29); S25 skip list still cites "chains_left y 2.5..3.9" against actual rail y 3.6..5.0. |
| H-23 backdrops contradictions | **open** | See F-02/F-11/B2-10. |
| H-24 fortune items | **partly** | Table, ball, candles a/b fixed; c and lantern remain 59–62 px off (F-10); text contradictions remain. |
| H-25 stage details | **open** | `crate_stage_left` still on floor; `levitation_box` parts unchanged (trestle + red-brown lid vs concept long low cabinet on four turned legs, two front panels, brass handles); S21 still arch recess; spotlights not marked gh-absent. |
| B-1 stage-top chest | **open** | See M2-30. |
| B-2 left-stage boxes | **open** | See H-08/M2-25. |
| B-3 floor heaps | **open** | See M2-22/M2-23. |
| B-4 crate_right_1 | **open** | See F-03. |
| B-5 fortune c/lantern | **open** | See F-10. |
| B-6 back camera/framing | **open** | No back-view item-box check; conflict table says vb used for doors/gable/rails/trunks only but does not record that the back judged render will not match vb side clusters; side/back renders stale. |
| B-7 structural reading (S10, S20, S18, S19, S13/14, hardware, S23, S04) | **partly** | S10 struts fixed; S20 doors, S18 valance, S19 tiebacks, S13/14 roof, S23 contradictions, S04/S02 wall-top brick strip open. |
| B-8 trace | **partly** | See T-01…T-05. |
| B-9 snapshot contradictions | **partly** | Many remain (P-03…P-14, F-08, F-09, B2-19). |
| B5 shadowed handlers / stale lights | **fixed** | Exact tuple for workbenches; chains_left/right prefix does not catch chains_floor; light positions for fortune table and fixtures match layout coordinates. |
| B6 S23 blocked girder | **partly** | Builder builds 11 blocks per bay per side; plan still mixes braced-panel text, king struts/Y braces and block count; straps 20 vs 110. |

---

## 2. Round-2 blockers

Each line gives: picture and crop, pixel coordinates (1280 unless marked full), plan ids, the contradiction, and the fix.

### B2-01 — BLOCKER — the two required round tools and the item-box table are still absent.
`inventory/inventory-diff.md` reports 1460 findings; `inventory/projection-report.md` still has concept y = None and predates the 0.78 change. Plan lines 170–189 claim a regenerated table with concept x values, tolerance 45 px (not 25 px), and the report file does not contain them; `grep "item box" scene-plan.md` = 0 hits. Skill: "Before any pass, the reviewer re-runs the inventory diff and the projection tool, confirms zero diff findings, and records the diff report path and projection report"; "The plan has an item box check table... paste the tool's table into the plan; never hand-enter projection numbers." Fix: re-run `inventory_grid.py` / `compare_inventory.py` to zero findings (or reconcile the planner/reviewer inventories), rerun `project_landmarks.py` with y landmarks (tie beam top/bottom, eave line, stage top, floor line, horizon, floor share) at tolerance 25 px, paste its table into §1, and add the full item-box table (section 5 below is the reviewer's).

### B2-02 — BLOCKER — hero camera vertical framing still clips the near truss (R-03).
Crop `ov_concept.png`, `ov_render.png`, `ah_top.png`; near tie beam projected 1280 y 64.9–92.4 (plan's own camera); concept near tie beam y ≈ 96–142 (pixel scan at x = 700 and full-res `gh_top_center`); residual ≈ −46/−50 px, past 25 px. Render `afternoon_hero.png` shows the near beam at the top edge with the post-head straps cut; concept shows the full beam, post heads and straps inside frame with the roof above. Fix: re-fit pitch/target/eye so the near tie beam lands at y ≈ 96–142 and the horizon matches the concept; add vertical landmarks to the projection tool; regenerate the table.

### B2-03 — BLOCKER — the 0.78 final frame is still contradicted inside the plan, registry and builder (R-01/P-01/P-05/P-14).
Plan rows S06, S08, S14, S16, S18, S19, S23, S25 and §3/§5/Q0/Q6 still print 0.85-derived final values against the reference block, builder and layout (full list in section 1, R-01). `layout.json` `clear_aisle.x = [-1.4, 1.4]` while the reference final aisle is ±1.285. `crate_right_1` inner edge at 0.78 is ≈ −1.359, i.e. 0.074 m inside the reserved aisle, while its row claims clearance from a −1.4 aisle. S23/S10/S25 table rows are malformed and S23 has no id column. Fix: delete every 0.85-derived number (express all rows in base values or all in final 0.78, one convention), repair the three malformed rows so the id column exists, fix `layout.clear_aisle` and every clearance sentence, move `crate_right_1` or restate the aisle, and regenerate every derived angle/slope/plane.

### B2-04 — BLOCKER — joint hardware still has no place rows, wrong totals and missing fittings (R-02/P-02).
Plan row `truss_joint_straps` (line 436) is one row with prose child names; amendment line 42 claims "expanded into child rows" — none exist in the plan or `layout.json`; builder hard-codes them in `shell_trusses`. Count column 62 (king 6 + tie_end 12 + post_bracket 12 + plate_strap 12 + girder_strap 20) vs builder: 6 king + 12 tie_end + 24 wrap boxes + 12 post_bracket + 12 plate_strap + 110 girder straps (2 sides × 5 bays × 11 blocks) = 176 geometry pieces; S23 row itself says one strap at each of 55 blocks per side (110). Missing: gusset (12), rafter strap (12), strut pegs (12); all straps are placed only on the +y face while ac/vb show the same straps on both faces (B-7f); girder straps are not distinguishable in any picture. Fix: create one row per fitting instance (or per named row index) with joint, face, length, width and bolt pattern; reconcile the total with the builder (girder strap ×110 or remove unsupported ones); add gusset/rafter strap/strut pegs and the −y face set; add layout entries and an exact-id builder handler; fail on unknown ids.

### B2-05 — BLOCKER — cluster contents still have no child rows; plan, registry and builder counts disagree (T-01/T-02).
14 plan rows (`wall_shelf_left_a/b/right_a_contents`, `workbench_left/right_top_clutter`, `workbench_left/right_lower_contents`, `vanishing_cabinet_curios`, `prop_table_boxes`, `entrance_chest_contents`, `hook_rail_chains_left_a/left_b/right_b_pieces`, `truss_joint_straps`) have no layout ids and no child rows; plan's own note (lines 699–701) calls T-01 open. Counts: bench top clutter 10 in plan vs 8 built (two cups absent); tools "2 sets (5 tools)" vs 6 built; shelf contents 6/7/6 on 4 levels vs builder 5 levels with a random count per build; cabinet curios 8 + clock vs 6 + clock; hook rails 6 pieces per rail vs 4 hooks/4 chains/2 rings; entrance chest contents 3 vs 0; wrap/shelf randomness uses Python `hash(name)`, which changes between processes. Fix: expand every counted row into child rows (id, position on support, size, material class, tier), mirror them in `layout.json` and builder handlers, replace random loops with deterministic placed pieces, and reconcile all counts.

### B2-06 — BLOCKER — draped and hanging assemblies are still themes, not paths (F-12).
Skill: "Any flexible piece that is attached, hung, draped or trailed gives its full path as points and sizes … State the height at each point." Only the two bench chain sets now have world path points (rows 338–339) and matching builder geometry. Missing paths and per-piece ids: `chains_left`, `chains_left_b`, `chains_right_b` (6 chains + padlocks/rings each), `hooks_wall_left/left_b/right` (hook-rail pieces), `pulley_right` ropes (anchor → block → hook), the three `birdcage_hanging_*` chains/hook arms, `beam_rope_left/right`, `post_rope*`, `post_chain_ring_right`, `post_ladle_left`, `rope_coil_right`/`rope_coil_left`/`rope_floor_*` tails, `crate_right_1` trailing rope, `rolled_poles_left`, `backdrops_bundle` tie cord, ladder rope (M2-28). Builder `chains_left*` uses random lengths and builds no padlocks/rings; `hooks_wall*` builds random 3–6-link chains. Fix: one row per hanging piece/run with points (x, y, z) at anchor/heap, edge crossing, hanging length/direction and end coil/padlock/hook, plus sizes and link counts; give them ids and build from those points.

### B2-07 — BLOCKER — missing-from-plan sweep: 35 rows / 129 pieces (section 0).
Any missing item fails the round. Highest-impact rows for the judged hero view: M2-30 stage-top chest (wrong support), M2-16 box-on-stand (merged, no placement), M2-25 light crate + suitcase + tongs, M2-26 drawer chest, M2-29 rail weights/trowel, M2-27/28 tie cord and ladder rope, M2-09/10/11/12/13 structural members, M2-04/05 roof boarding and arch frames, M2-06/07/08 door leaves/slots/arch, M2-32/33 steel shelves and banded hoops. Fix: add each as a row with count, place, support, size, material class and tier, plus registry id and builder handler where it is drawn in the mock-up.

### B2-08 — BLOCKER — hero right-foreground and right-wall item boxes exceed the 25 px tolerance (F-03/F-05/F-09/F-10/H-01/H-02/H-03/H-04/H-05/H-06/H-07/H-09/H-10).
Measured on `ov_concept.png`, `ov_render.png`, `grid_concept_rightmid.png`, `grid_render_rightmid.png`, `grid_concept_fortune.png`, `grid_render_fortune.png`:

| item | projected 1280 box | concept 1280 box | residual (px) | note |
| --- | --- | --- | --- | --- |
| candlestick_c | 1101–1145 × 532–645 | ≈1064 stem, base 1054–1076 × 596 | **+59** | move base x ≈ −1.97, y 9.85 |
| table_lantern | 1113–1223 × 512–629 | 1197–1256 × 508–625 | **−62** | move base x ≈ −2.95 (rim overhang must be declared) |
| crate_right_1 | 860–981 × 579–688 | 865–965 × 529–607 | bottom **+81**, top +50 | move ≈ (−2.75, 5.5), resize 0.85×0.7×0.7 |
| backdrops_bundle | 985–1083 × 347–584 | 958–1080 × 352–615 | left +27, bottom **−31** | at the post, taller rolls, tubular |
| ladder_right_b | 1070–1144 × 402–560 | 1129–1190 × 372–~500 | left **−59**, top +30 | move ≈ (−6.3, 4.1); collides with floor_lantern |
| hoop_right | 1193–1232 × 283–346 | 1192–1256 × 358–432 | y **−79**, size 0.55 vs ≈0.8 | centre z ≈ 1.55, banded nested rings |
| birdcage_hanging_right | 953–997 × 122–303 (cage ≈ 213–303) | 950–991 × 351–390 | **−90…−100 y** | re-anchor right eaves/S23 near wall, drop ≈0.6–0.7 |
| pulley_right | 1019–1044 × 269–413 | block 1060–1085 × 332–374 | **−41 x** | anchor on S23/eaves, not mid-air |
| entrance_chest_table | 1183–1296 × 485–600 | 1160–1280+ × 425–560 | top **+60**, bottom +40 | move/resize; split box-on-stand |
| workbench_right | 942–1053 × 449–534 | 898–993 × 481–532 | left +44, top −32, right **+60** | move base x ≈ −5.0…−5.1 |
| frames_right_b | 968–993 × 432–505 | 1038–1085 × 370–500 and 811–838 × 381–470 | **+156** | move/split |
| vanishing_cabinet | 880–920 × 376–486 | 832–906 × 365–518 | left **+48**, width 40 vs 74 | move inboard / widen |
| box_on_stand | none | 1090–1158 × 436–533 | **missing** | M2-16 |
| floor_lantern vs ladder_right_b | lantern 1072–1108 × 513–558 inside ladder 1070–1144 × 402–560 | — | wrong overlap order | move lantern or ladder |

Fix: re-place each item to its concept box, update every repeated coordinate (item row, schedule, §5, conflict table, Q, layout, builder), and re-render the hero.

### B2-09 — BLOCKER — hero left-foreground and left-mid item boxes exceed tolerance (F-05/F-06/F-07/H-08/H-12/H-21/H-33).
Measured on `grid_concept_leftmid.png`, `grid_render_leftmid.png`, `grid_concept_farleft.png`, `grid_render_farleft.png`:

| item | projected 1280 box | concept 1280 box | residual | note |
| --- | --- | --- | --- | --- |
| crate_left_3 | 232–302 × 526–584 | 296–346 × 550–603 (hero audit) | left **−63**, top −24 | move toward stage/aisle |
| crate_left_2 + rope_coil_left | 367–406 × 460–490; coil 376–397 × 454–462 | 413–466 × 506–548; coil 421–456 × 494–503 | **+45…+60 x, +46…+58 y** | move, recharacterise as dark studded chest |
| frames_left | 185–225 × 477–595 | ≈124–172 × 462–558 | **+55** | base x must move toward the wall, lean on drawer chest/shelf not trunk_g room face |
| trunk_d | −42–110 × 478–666 | ≈0–70 × 488–612 | right +44, bottom +54 | move/resize; colour class dark brown-black |
| spring shelf left_a | 139–218 × 371–545 | 120–207 × 385–545 | box ok, length 1.2 vs ≈2.0 m | extend to y ≈ 3.0, steel frame, 9–10 contents |
| cape_rack | 169–317 × 363–627 | 200–292 × 355–645 | width 148 vs 92 px | narrow to ≈0.75×0.75 |
| bench kettles/jug/tools/lamp | on bench top | on bench top | screen ok | collide in 3D with builder's clutter boxes and rope ring (B2-18) |

Fix: change positions to the concept boxes, fix the frames_left lean support, correct material classes (crate body dark wood, not canvas; trunk_d dark brown), and update all repeated text.

### B2-10 — BLOCKER — `backdrops_bundle` rows, amendments, schedule, layout and builder disagree and the rolls lean on air (F-02/F-11/P-04/H-23/B2).
Crops `grid_concept_rightmid.png` / `grid_render_rightmid.png`. Plan line 341 says one 5-roll bundle at base centre (−4.65, 4.2), rolls 1.95–2.10 tall, "visible on entrance side of right post", parts "heights 2.45–2.72"; schedule line 467 says base centre (−5.59, 2.5), axes x −5.67..−5.59, reaches post face x −4.98, y span 2.08–2.93; amendments 14–16 and 39–40 say `backdrops_room_bundle` moved to (−3.6, 5.9), 0.55×0.5×2.0; builder keeps a dead `backdrops_room_bundle` handler and builds the 5-roll bundle from (−4.65, 4.2) yaw 90 as 5 square-section beams whose tops lean +x to base x ≈ −4.26 (away from the post at x −4.98..−4.62 and 1.4 m entrance-side of it). Concept shows rolls leaning on/straddling the right y2.8 post, base y ≈ 2.7–3.3, 5–8 rolls (tallest ≈ 2.6–2.7 m), tie cord. Fix: pick one governing position at the post, one roll list (count, radii, heights, colours, lean plane, contact on post face), delete the `backdrops_room_bundle` id from amendments/builder or restore it as its own placed row, update schedule and row, build rolls as cylinders (not square beams) and add the tie cord path.

### B2-11 — BLOCKER — hanging birdcages: right cage off by ~100 px and on the wrong member; left anchors off members; schedule and census stale (F-08/P-08/H-01/B-4/H-27).
Crops `ov_concept.png`, `ov_render.png`, `grid_concept_rightmid.png`. Right cage: row 381/layout anchor (−4.8, 2.38, 4.69) on S22 at the post line, drop 1.35 → cage 953–997 × 213–303 (chain from 122); concept cage at 950–991 × 351–390 hanging near the right wall from the eaves/S23 (anchor z ≈ 3.0–3.15, drop ≈ 0.6–0.7), residual −90…−100 px. Left entrance: anchor (5.71, 4.75, 3.15) "on S23 girder hook arm inboard" — S23 upper chord face is base x 6.29, so the anchor is 0.58 m from any member and no hook arm is rowed or built. Left mid: anchor (4.84, 0.9, 4.97) "on common rafter underside" — the rafter underside at x 4.84 is 5.06 (0.09 m lower in plan), and swl/ev show the chain on the eaves girder/S22 side with a hook arm (H-27/B-4). Schedule row 476 and census row 315 still list old anchors (6.30, 6.9, 3.15 drop 0.35; 6.62, −2.8, 3.118 drop 0.30). Fix: re-anchor all three on named members that exist and are built, with the hook arm as a rowed member where used; one consistent anchor/drop in item row, schedule, census, layout and builder.

### B2-12 — BLOCKER — `pulley_right` anchor is on no structural member; three sections contradict (F-09/H-02/B-9).
Row 398: anchor (−5.3, 2.95, 3.0) "on S23 upper chord underside"; layout [−5.3, 2.95, 3.0] support "plate"; schedule row 478: rope top on S22 underside z 4.69 at y 3.15, block z 3.43–3.75, hook 2.61; builder pulley handler builds from local z = 0 down (block centre z 2.10, hook 1.55) at the layout position. S23 upper chord is base x ±6.42 (final ±5.008, underside z 3.15); S22 is base x ±4.8 (final ±3.744, z 4.69); nothing exists at base x −5.3, z 3.0. Projected box 1019–1044 × 269–413 vs concept block 1060–1085 × 332–374 (−41 px). Fix: put the rope top on the S23 upper chord or a rowed hook arm (base x ≈ −6.4, z 3.15), reconcile row, schedule, layout support and builder, and re-project.

### B2-13 — BLOCKER — the lighting plan has no state for the accepted hero picture `a-golden-hour.png` (H-13).
Section 6 lists Afternoon and Evening only. The hero picture shows a strong low warm sun from hero-right (−x) through the right roof-slope windows, a visible shaft across the stage, warm window glazing and large sun pools on the left-centre floor and stage steps; the plan's Afternoon A1 is sun from +x (hero-left) through the left windows onto the right half floor, and Evening E1 is a weak 0.2 sun. No row or render state matches the hero concept, and the conflict table does not record that gh/ac show no truss-hung lanterns in the near framing while ev shows them. Fix: add a golden-hour state to section 7 (sun direction from −x, strong warm ~3000–3500 K, shaft through the right stage-bay roof windows, floor pools, sky fill, dust, all practicals off), state the render state that targets the hero concept, and record the lantern conflict.

### B2-14 — BLOCKER — loading doors and their opening outline contradict the back view (B-7b/M-11/M-12).
Crop `vb_doors.png` (full 1080–1720 × 560–1080). Concept: two openings with shallow segmental brick arches (rise ≈ 0.3–0.45 m) over straight timber lintels; each opening has a pair of leaves (4 leaves) with a centre seam, vertical dark planks, mid and base rails, pale paper labels, small handles and several glazed/lit rectangular slots; no three horizontal iron bands. Plan S20 (line 271) says single leaf 2.2 m wide, "semicircular head radius 1.1", "iron vertical strap and 3 horizontal bands", "arch springs z 2.3"; builder `shell_doors` (lines 415–424) builds one box slab + semicircle + 3 horizontal iron bands. Fix: re-record S20 (segmental arch, spring/top, lintel, two leaves per opening with seam/rails/handles/labels/slots), update the builder to cut/draw the true outline and leaves, and add the slot and leaf rows.

### B2-15 — BLOCKER — roof underside and roof windows are still not the picture's structures (R-06/R-07/M2-04/M2-05/M2-13).
Crops `gh_roof_left.png`, `gh_truss2.png`, `gh_top_center.png`. The roof underside shows a dense grid of longitudinal purlins/battens and closely spaced slats/boards running down-slope with dark joints (≈7–9 longitudinal bands per visible slope, rafters under 0.5 m spacing); plan S13 has 4 rafters per bay per slope, S14 "dark planks, soot" with no board width/direction, builder a smooth quad deck with 4 rafters. S15 records one mullion and four horizontal bars (now built) but still defers the arched frame/reveal to "shell refinement" while builder cuts rectangular holes; the skill requires openings to give their true outline (arch, light split, bars). Fix: record board direction/width/joints and the true rafter/purlin count in S12–S14 and build the boarding/rafter lines (or explicitly tier them as a deck pattern with the geometry required); add the arched frame and reveal to S15 and build the arch header/frame.

### B2-16 — BLOCKER — structural rows still contradict the builder or miss visible member families (B-7a/B-7g/B-7h/B6/H-14…H-19/P-02).
- S23 row (line 274) has no id cell, 6 cells vs 7 columns, mixes "two chords" with stale 0.85 values, still lists an inclined king strut and two Y braces at each bay centre and "5 braced panels per side", while the geometry cell says blocks replace king struts/Y braces and the builder builds only 11 spacer blocks per bay per side (55/side) and 110 straps (not 20). S04 row line 255 still says "S23 king struts and Y braces spring from plate top".
- S22 has no pocket row/bolt pattern row (M2-11); builder plain box.
- S06: angle cell stale 0.85 values; inward brace builder endpoint z 5.05 ends 0.10 m inside the tie beam (underside 4.95); longitudinal knee braces along S22 missing (M2-09); post upper extensions have no decision (M2-10); upper king-post struts missing (M2-12).
- S02/S04: brick top 2.91 vs plate top 2.72 leaves a 0.19 m brick strip above the plate face; ac/vb show the eaves beam sitting directly on the brick top (B-7h).
- S10/S25 rows are malformed (8 and 7 cells, stale span/height text).
Fix: rewrite S23 and S04 cleanly to the blocked double-chord girder the side/evening views show (chords, blocks count/spacing/size, strap/bolt at each block face) or remove unsupported members; add pocket/peg, knee-brace and upper-strut rows; fix S06 brace endpoint and angles; resolve the wall-top/plate level; format the table rows.

### B2-17 — BLOCKER — stage-top chest support, merged box-on-stand, chest contents and curtain details (B-1/H-06/H-25/B-7c/B-7d/M-30/M-34/M-35).
Crops `gh_fg_left.png`, `gh_right_wall.png`, `grid_concept_rightmid.png`, `vb_doors.png`. `crate_stage_left` is rowed and built on the floor at (4.4, −9.4, 0) (projects 479–501 × 451–471); the concept chest sits on the stage top z 0.55 at the front-left corner (1280 494–516 × 424–447; ac full 1054–1100 × 905–957 — floor position is 27 px low). `entrance_chest_table` (merged with the square box stand) projects 1183–1296 × 485–600 and skips the separate box-on-stand at 1090–1158 × 436–533; contents row still at y 12.0..12.5 and describes papers/ledger rather than the visible black leather case, crate, sphere/goblet. S18 valance is 0.56 m tall with six 0.4-radius swag ovals; ac shows a thin ≈0.15–0.2 m fringe strip under a thin iron rod. S19 tiebacks at z 2.12; ac shows them ≈1.0–1.2 m above the stage floor (z ≈ 1.6–1.75). Fix: move `crate_stage_left` onto the stage top and describe it as the pale metal-cornered chest; split `box_on_stand` and the chest-table contents into rows/ids; correct S18/S19 and builder.

### B2-18 — BLOCKER — bench accessories collide with the builder's clutter; the schedule keeps the old jug position (F-06 residue, contact rule).
Builder `workbench_left/right` hard-codes top clutter (boxes at local (0.05, −0.58), (−0.08, 0.43), (0.12, 0.82); torus at (0, −0.05); bottles at (−0.22, 0.72), (−0.16, 0.82), (0.2, −0.12), (−0.18, −0.1)). Layout/plan items: `workbench_kettle_left` local (0.14, 0.45) overlaps box 2 (x −0.28..0.12, y 0.17..0.69, z 0.92..1.10); `workbench_kettle_right` local (0.15, 0.30) overlaps box 2; `bench_jug_left` local (0.23, 0.75) overlaps box 3 (x −0.04..0.28, y 0.68..0.96); `bench_tools_left` local (0.08, −0.70) and `bench_tools_right` local (0.15, −0.65) sit inside box 1 (y −0.83..−0.33); `workbench_lamp` base at local (−0.05, −0.16) overlaps the bench-top rope ring. Plan schedule row 465 still places `bench_jug_left` at (5.65, 0.05). Fix: derive the clutter from the plan rows (child rows), place each accessory in a free bay with stated clearances (or move the clutter), and correct row 465.

### B2-19 — BLOCKER — plan self-contradictions, stale schedule/cluster/conflict text, provenance and census omissions remain.
- Schedule row 455: fortune table at (−2.15, 9.5) with old radii vs item row/layout (−2.32, 9.6). §5 line 528: (−2.75, 9.5).
- Schedule row 465: bench_jug_left (5.65, 0.05) vs item row/layout (3.95, 3.75).
- Schedule row 467: backdrops_bundle (−5.59, 2.5) vs item row/layout (−4.65, 4.2).
- Schedule row 476: birdcage anchors old vs item rows/layout (F-08).
- Schedule row 478: pulley S22 z 4.69 / block 3.43–3.75 / hook 2.61 vs item row/layout/builder (F-09).
- `entrance_chest_contents` y 12.0..12.5 vs table y 4.8; `wall_shelf_right_a_contents` y 3.05..4.35 vs shelf y −4.4 (spans −5.05..−3.75); `wall_shelf_left_a_contents` y 0.1..1.5 vs shelf y 1.0..2.2.
- Conflict table: hoop_right y 0.5; ladder_right_b (−5.3, −1.9); entrance chest table y 12.0–12.25; crate target (−4.15, 2.05). Q2/Q5 at 12.25; Q6 at (−4.15, 2.05), final x −3.53; Q0 at 0.85.
- §5 cluster prose: cape rack "in front of y=2.8 post"; left workbench "behind post line"; ladder_right_b at (−5.3, −1.9); entrance chest table at 12.25; wall_shelf_right_a "behind post"; birdcage right "near wall above rolls".
- View-conflict decisions incomplete: vb cluster rearrangement noted in prose but no formal decision that the back judged render uses hero-layout positions and will not match vb's side clusters; no back camera item-box table (B-6).
- Provenance/census: missing entries for trunk_d, workbench_kettles, bench_tools, table_beads_key, cabinet_clock, side_table_book, hatbox_left_entrance (T-05).
- Version header still "cycle 3"; expansion table says cluster rows still open (T-01).
Fix: one consistency pass over every section (item table, schedule, §5, conflict table, Q list, provenance, census, layout, builder) with one value per item; add the back-view governing decision and projection check.

---

## 3. Round-2 majors

- **M2-M1 — Material classes in the builder disagree with the plan.** Crates `crate_left_1/2/3`, `crate_right_1/2`, `crate_stage_left` are described as dark wood slatted crates but builder fills the body with `canvas` (pale cream); render `grid_render_rightmid` shows a pale crate at 900–1010 × 600–690 against the concept's dark weathered wood at 865–965 × 529–607. `trunk_d` is plan "dark brown-black leather" but builder uses `trunk_dark` (green-black). Hoops are plan/builder black iron 0.55 m; concept banded nested rings ≈0.8 m (M2-33). Wall shelves are plan/builder dark wood 4 levels; concept steel angle frames with wood boards (M2-32). Fix: align handler materials/sizes with plan and concept.
- **M2-M2 — Dispatch is still prefix-based and dead handlers remain.** `build_item` matches ~25 families with `startswith` (a new id can be silently mis-handled); `backdrops_room_bundle` and `post_ring` handlers are dead; `entrance_chest_table` build has no contents. Fix: exact-id dispatch and remove dead code.
- **M2-M3 — Left wall shelf left_a length/contents (H-21).** 1.2 m vs ≈2.0 m, 6 contents vs ≈9–10, stale contents y range, stale bench clearance note. Fix: extend, recount, replace with steel frame.
- **M2-M4 — Wall/hook rail details and overlaps (P-13/H-22).** Rail overlaps on left (0.05/0.1 m) and right (0.5 m complete); chains_left* builder builds no padlocks/rings; hooks rows give 6 pieces but 4 hooks; builder chains use random lengths; hoops float 0.078 m off the wall with no pegs built; rails have rear plates in plan but builder hook boxes stop 0.04 m short of brick. Fix: one rail per wall segment or non-overlapping extents, per-piece paths, pegs/plates, deterministic link counts.
- **M2-M5 — Stage/curtain/steps text vs builder:** S18 pleats base ±3.48 in builder vs row ±3.56; S19 row 0.85 final; S16 row 0.85 final; levitation box parts; S21 arch recess vs concept rectangular opening with dark panel (H-25); spotlights not marked absent in gh; `hanging_lantern_work` layout support "purlin" vs row y = 2.8 tie beam.
- **M2-M6 — Foreground placement specifics:** `trunk_d` residual +44/+54; `cape_rack` width 148 vs 92 px (H-33); `workbench_kettle_left` centre 339 vs concept ≈365 (−26 px, edge); `ladder_left` projection 350–365 × 353–490 vs concept `ladder_left` behind mid cage (check against swl); `frames_right`/`entrance` cluster off-frame in hero as expected from swr, but no back/side box check.
- **M2-M7 — Side/back/top/cutaway/grey renders stale (P-15).** Re-render the full 14-view set after the plan/layout/builder settle, especially before any side/back item-box checks (B-6).

---

## 4. Round-2 minors

- Plan header still "Version: cycle 3 … Base values below are cycle-2".
- Reference S25 "0.273 wide" should be 0.35 along y (y is not compressed); S25 skip list stale ranges; builder ignores skips.
- Human-scale overlap note 0.175 should be 0.35 at 0.78.
- `trunk_b`/`trunk_c` and `suitcase_a` use brown `leather` ✓; `trunk_e` uses `trunk_red` while plan says dark leather; `trunk_g` concept flight case with pale metal edges vs "dark leather; brass bands".
- `workbench_right` row "brass/teal props" and `workbench_left_top_clutter` "cups" not individually named; `table_beads_key` row coordinates disagree with layout (H-24).
- `bench_tools` count "2 sets (5 tools)" vs 6 built; `workbench_kettles` row lacks right kettle position.
- `tarot_cards` count 9 vs ≈6–7 visible faces + a stack (H-41).
- `arch_lantern` parts close; "three arched openings/gold tracery" refine (H-38).
- `cape_rack` garment count (two capes + robe vs three garments + robe, H-39).
- `pier_lantern` / `post_rope` / `post_ladle_left` residual around ±30–50 px x inherited from the accepted 0.78 width trade-off (H-28); record as accepted trade-off in the projection table.
- `pulley_right` layout size z 2.08 vs built 1.51; `birdcage_hanging_left_entrance` layout size z 0.97 vs built extent 1.31; `birdcage_hanging_left_mid` layout size z 0.92 vs built extent 3.29; layout sizes are not the built extents (harmless to projection but registry should carry the built bounding box or drop the misleading size).

---

## 5. Item-box projection table (1280 hero, tolerance 25 px)

Projected from the current layout (base x × 0.78, hanging extents downward from anchors) through the hero camera; concept boxes measured on the crops named in section 0. Items outside the frame or hidden are marked. Depth order checked on the two overlays.

| view / item | projected 1280 box | concept 1280 box | residual px | verdict |
| --- | --- | --- | --- | --- |
| trunk_a | −30..180, 629..720+ | 0..193, 638..720+ | top +9, right +13 | pass |
| trunk_b | −26..186, 575..665 | 1..179, 581..640 | bottom +25 | edge |
| trunk_c | 6..158, 525..600 | 1..151, 536..586 | +14 bottom | pass |
| suitcase_a | 136..237, 630..720+ | 141..235, 639..720+ | ≤10 | pass |
| cape_rack | 169..317, 363..627 | 200..292, 355..645 | width 148 vs 92 | H-33 |
| workbench_left | 293..418, 461..575 | 310..424, 452..586 | ≤15 | pass |
| wall_shelf_left_a | 139..218, 371..545 | 120..207, 385..545 | left +19; length 1.2 vs ≈2.0 m | H-21 |
| birdcage_resting | 84..151, 410..488 | 95..140, 425..480 | ≤15 | pass |
| trunk_g | 54..173, 482..615 | 78..140, 478..535 visible | right +33 | minor |
| birdcage_hanging_left_entrance (body) | 99..163, 306..376 | ≈100..150, 305..375 | ≤13 | pass (anchor floats, B2-11) |
| frames_left | 185..225, 477..595 | ≈124..172, 462..558 | **+55** | FAIL B2-09 |
| trunk_d | −42..110, 478..666 | 0..70, 488..612 | **+44/+54** | FAIL B2-09 |
| crate_left_3 | 232..302, 526..584 | 296..346, 550..603 | **−63** | FAIL B2-09 |
| crate_left_2 | 367..406, 460..490 | 413..466, 506..548 | **+45..+60** | FAIL B2-09 |
| rope_coil_left | 376..397, 454..462 | 421..456, 494..503 | **+46..+58** | FAIL B2-09 |
| prop_table | 396..437, 438..487 | 413..461, 447..520 | ≤33 | pass/edge |
| arch_lantern | 408..428, 411..440 | 416..442, 407..447 | ≤14 | pass |
| chair_left | 439..472, 432..482 | 471..505, 452..507 | ≤30 | edge |
| rolled_poles_left | 405..428, 361..479 | 444..469, 383..499 | +30/+20 | edge |
| ladder_left | 350..365, 353..490 | behind mid cage | — | pass in view |
| crate_stage_left | 479..501, 451..471 | stage chest 494..516, 424..447 | wrong support | B2-17 |
| diamond_box | 784..804, 404..471 | 763..806, 431..466 | ≤35 | edge |
| side_table | 851..884, 435..473 | 807..852, 463..520 | +32..+47 | H-36 major |
| vanishing_cabinet | 880..920, 376..486 | 832..906, 365..518 | **+48 left, width 40 vs 74** | FAIL B2-08 |
| wall_shelf_right_a | 924..967, 366..494 | 941..988, 395..452 visible | ≤28 top | edge |
| backdrops_bundle | 985..1083, 347..584 | 958..1080, 352..615 | left +27, **bottom −31** | FAIL B2-08/B2-10 |
| workbench_right | 942..1053, 449..534 | 898..993, 481..532 | **+44/+60** | FAIL B2-08 |
| pulley_right | 1019..1044, 269..413 | 1060..1085, 332..374 | **−41** | FAIL B2-08/B2-12 |
| ladder_right_b | 1070..1144, 402..560 | 1129..1190, 372..~500 | **−59** | FAIL B2-08 |
| floor_lantern | 1072..1108, 513..558 | beside post | inside ladder | FAIL B2-08 |
| hoop_right | 1193..1232, 283..346 | 1192..1256, 358..432 | **−79 y** | FAIL B2-08 |
| box_on_stand | none | 1090..1158, 436..533 | missing | B2-17/M2-16 |
| entrance_chest_table | 1183..1296, 485..600 | 1160..1280+, 425..560 | **+60/+40** | FAIL B2-08 |
| birdcage_hanging_right | 953..997, 122..303 | 950..991, 351..390 | **−90..−100** | FAIL B2-11 |
| frames_right_b | 968..993, 432..505 | 1038..1085, 370..500; 811..838, 381..470 | **+156** | FAIL B2-08 |
| fortune_table rim left | 1000 | 982 | +18 | pass |
| crystal_ball | 1095..1196, 532..646 | 1104..1165, 533..625 | ≤11 centre | pass |
| candlestick_a | 1039..1079 | 1036..1058, stem 1048 | +11 | pass |
| candlestick_c | 1101..1145 | 1054..1076, stem ≈1064 | **+59** | FAIL B2-08 |
| candlestick_b | 1168..1214 | 1178..1200, stem 1188 | +3 | pass |
| table_lantern | 1113..1223 | 1197..1256 | **−62** | FAIL B2-08 |
| tarot_cards | 1012..1227, 608..641 | 1050..1160, 605..645 | pass | pass |
| post_rope_left | 411..430, 396..436 | 381..400, 372..426 | +30 x | trade-off H-28 |
| post_ladle_left | 417..424, 375..393 | 365..376, 374..417 | −50 x | trade-off H-28 |
| crate_right_1 | 860..981, 579..688 | 865..965, 529..607 | **+81 bottom** | FAIL B2-08 |
| rope_coil_right | 887..951, 564..594 | 873..941, 519..560 | **+45** | FAIL B2-08 |
| birdcage_hanging_left_mid (body) | 322..361, 341..395 | 325..362, 341..395 | ≤5 | pass (anchor H-27) |
| near tie beam | 294..986, 65..92 | 255..1015, 96..142 | **−50 bottom** | FAIL B2-02 |
| stage curtain | 538..742, 337..438 | 528..751, 337..470 | ≤10 horizontal | pass |

Depth-order notes: `floor_lantern` sits inside the `ladder_right_b` footprint in 3D and overlaps on screen (render `grid_render_rightmid`), so the ladder hides the lantern; the concept shows the lantern separate by the post and the ladder further entrance-side with a box-on-stand between them. `table_lantern` and `crystal_ball` overlap on screen in the render (lantern behind the ball) while the concept separates them by ≈70 px. `backdrops_bundle` and `crate_right_1` do not overlap on screen, but the crate's depth (y 7.4) puts it much closer than the concept (≈ y 5.5), and it stands clear of the roll bundle instead of in front of it.

---

## 6. Trace check — plan ids → layout ids → builder handlers

- Layout items: 107; builder builds all 107 (assert in `build_items` passes; current hero renders exist) and raises on an unknown layout id. Good.
- Plan item-table rows + expansion table → layout: **14 plan ids have no layout entry and no layout-driven handler**: `wall_shelf_left_a_contents`, `wall_shelf_left_b_contents`, `wall_shelf_right_a_contents`, `workbench_left_top_clutter`, `workbench_left_lower_contents`, `workbench_right_top_clutter`, `workbench_right_lower_contents`, `vanishing_cabinet_curios`, `prop_table_boxes`, `entrance_chest_contents`, `hook_rail_chains_left_a_pieces`, `hook_rail_chains_left_b_pieces`, `hook_rail_chains_right_b_pieces`, `truss_joint_straps`. All 9 combined item rows expand correctly to layout ids (`stage_spotlight_left/right`, `candlestick_a/b/c`, `trunk_a/b/c`, `trunk_e/f`, `trunk_h/i`, `door_lantern_left/right`, `workbench_kettle_left/right`, `bench_tools_left/right`, `table_beads`, `table_key`).
- Total: plan ids with registry+builder = **93 + 14 unregistered**; registry-only ids = 0; builder-only/dead handlers = `backdrops_room_bundle`, `post_ring`.
- Handler vs plan: `crate_*` body material `canvas` vs plan dark wood; `trunk_d` `trunk_dark` vs plan dark brown; `wall_shelf_*` random `hash()`-seeded contents and 5 levels vs plan 4 levels and fixed counts; `workbench_*` hard-coded clutter 8 items vs plan 10 and collisions with placed accessories; `chains_left*` random chains without padlocks/rings; `hooks_wall*` 4 hooks + random chains; `vanishing_cabinet` 6 loop items vs 8; `entrance_chest_table` no 3 contents; `truss straps` hard-coded 176 boxes vs count 62; `hoop*` no pegs; `pulley_right` geometry matches the item row but not the schedule; `birdcage_hanging_*` follows `drop` from layout; `workbench_lamp`, kettles, tools, jug, beads/key now reach their own handlers.
- Plan structural ids: S23 has no row id (malformed row); S10/S25 rows malformed; provenance/census miss 7/2 ids.

---

## Verdict

**FAIL — cycle 5, round 2 is not closed.** Open findings: **19 BLOCKER entries**, **7 MAJOR groups**, **11 MINOR groups**; plus the section-0 sweep: **35 missing rows / 129 missing pieces or details**. Round gates still fail: inventory diff 1460 findings; projection report has no concept y and was not regenerated; the plan has no item-box table and uses 45 px instead of 25 px; side/back renders are stale.

What round 1's fixes did land: the final-frame reference block, trunk stack sizes/colours, fortune table/ball/left candles, crate-left/right-bench chain world paths, pilaster bodies, lower V struts, tall outward post brace, window mullion and four bars, unknown-id failure, exact tuple for the workbench handler, light positions driven by layout, and the shadowed-handler fixes. The blockers that remain are: the unrun review gates (B2-01), hero vertical framing (B2-02), frame contradictions at 0.78 (B2-03), joint-hardware place rows/counts (B2-04), cluster child rows and counts (B2-05), draped paths (B2-06), 35 missing rows (B2-07), hero item-box residuals across the foreground and right wall (B2-08, B2-09), the backdrops bundle (B2-10), birdcage anchors (B2-11), the floating pulley anchor (B2-12), the missing golden-hour state (B2-13), the doors (B2-14), roof density and window arches (B2-15), structural rows and missing members (B2-16), stage/entrance/curtain corrections (B2-17), bench accessory collisions (B2-18), and the remaining internal contradictions/provenance/census gaps (B2-19). The review continues to round 3 with a changed attack angle (per-cell census and depth-order checks against a fresh full render set, plus the corrected projection tool report and inventory diff).
