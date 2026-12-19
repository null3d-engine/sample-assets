# Scene plan review — cycle 5, round 3

Reviewer: independent adversarial reviewer (did not write the plan, layout, builder or renders).
Date: 2026-12-17.
Artifacts reviewed (mtime):
- `/Users/ram/dev/tandoor/local/concepts/warehouse/scene-plan.md` (759 lines, 13:59) — edited after layout 13:44 and builder 13:54.
- `/Users/ram/dev/tandoor/local/warehouse/layout.json` (107 items, `hall.x_scale = 0.78`, 13:44).
- `/Users/ram/dev/tandoor/local/warehouse/build_mockup.py` (1203 lines, 13:54).
- Renders: all 14 files in `/Users/ram/dev/tandoor/local/warehouse/mockup/renders/` are fresh (14:04–14:05), so the side/back/top/cutaway/grey views are current with the layout and builder.
- Concept pictures: accepted `a-golden-hour.png` (gh), `afternoon-clear.png` (ac), `evening-practicals-a2.png` (ev), `view-back.png` (vb), `side-wall-left-v2.png` (swl), `side-wall-right.png` (swr). Pixels below are 1280-space (full 2720×1530 divided by 2.125) unless marked full.
- Fresh crops, overlays and scripts: `/Users/ram/dev/tandoor/local/warehouse/review_c5r3_crops/` (`gh1280.png`, `ah1280.png`, `eh1280.png`, `ov3_gc_*`/`ov3_rc_*` projected-box overlays, `cmp_*` side-by-side panels, `gridc_*` gridded concept zooms, `z_*` zooms, `proj3.py`).
- Round-2 report: `/Users/ram/dev/tandoor/local/warehouse/scene-plan-review-c5r2.md`; cycle-5 audits: `/Users/ram/dev/tandoor/local/warehouse/audit-cycle5/`.
- Projection: hero camera pos [0, 13.45, 1.65], target [0, −9, 2.5], 28 mm, sensor 36 mm, 1280×720; layout `x_scale` 0.78; hanging items projected downward from their anchor as the builder builds them. Tolerance 25 px at 1280 (task rule and skill default).

## Round gates (skill: "Adversarial review of the plan")

- **Inventory diff:** `/Users/ram/dev/tandoor/local/warehouse/inventory/inventory-diff.md` (still 10:51) reports **findings: 1460**. Planner and reviewer inventories unchanged since 10:49–10:51. **Not met.**
- **Projection tool / report:** `/Users/ram/dev/tandoor/local/warehouse/inventory/projection-report.md` (still 10:52) still records **concept y = None for every landmark** and was not regenerated after the 0.78 frame. The plan's projection table (lines 185–204) is hand-entered, x-only, and its text claims regeneration by `tools/project_landmarks.py` into that file — the file does not contain those numbers. **Not met.**
- **Item-box table:** the plan now has a "hero camera" table (lines 719–759), but it is copied from `audit-cycle5/hero-audit.md` §6 (the pre-fix snapshot) and still lists crate_left_2, crate_left_3, crate_right_1, candlestick_c, table_lantern, hoop_right and birdcage_hanging_right as FAIL although the current layout projects most of them within tolerance (section 5 below). It is not tool output, has no side/back table, and line 201 still calls 45 px "the declared 45 px tolerance" while lines 188 and 719 say 25 px. **Not met.**
- **Round history:** plan review log has rows 0–12 (row 12 = cycle 5 round 2 FAIL); round 3 is this file; the plan still carries "Version: cycle 3" (line 3).
- **Render set:** all 14 renders fresh at 14:04–14:05. Good; the side/back views are usable for the first time in cycle 5, but the plan still has no side/back box check and no formal governing decision that the back view uses hero-layout positions.

---

## 0. What is missing from the plan (fresh sweep, all six accepted pictures)

Direct question at the start of the round: what is in the pictures and the scene that the plan does not list yet?
Sweep angle for round 3: fresh 1280 crops of all six pictures, close zooms on the hero right wall, left wall and stage-left bay, the swr right wall and right bench, the swl floor and upper wall, and the vb doors; re-read independently, then reconciled against the 13:59 plan rows, census, schedule and provenance. The round-2 missing table (35 rows / 129 pieces) was re-checked item by item for what the 13:59 edit absorbed: `crate_stage_left` now describes the stage-top grey-green chest with pale metal straps (row 375), the wall shelves now describe grey steel frame and 4 boards (rows 376–378), and `hoop_right` now describes banded nested rings (row 392). Everything else in that table is still absent or unchanged.

**Missing count: 35 rows / 127 missing pieces or details.** Any missing item fails the round.

### Structural members, joint hardware, openings and surfaces

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M2-01 | Triangular iron gusset/bracket under the tie beam at each post (r1 M-03) | 12 | gh `tie_end_R_zoom` full 2190–2235 × 290–330; `C_left_posthead` | tie/post underside corner | shell |
| M2-02 | Iron strap/plate with bolt on the principal rafter at the post head (r1 M-04) | 12 | gh `tie_end_R_zoom` upper right; `D_right_posthead` | rafter at each post head | shell |
| M2-03 | Pegs/bolts at the V-strut feet on the tie-beam face (r1 M-05) | 12 | gh `gh_truss2` full 900–1800 × 250–700 (tie beams y −2.8, −8.4, −14) | tie beam at strut feet | shell |
| M2-04 | Roof underside down-slope boarding pattern, board width/direction/joints (r1 M-06, H-20, B-7e) | 2 slope fields | gh `gh_roof_left` 300–900 × 250–750, `bay_rafters`; `z_left_top` (300–900 full 0–600) | both roof slopes | shell |
| M2-05 | Roof window moulded arched frame and reveal (r1 M-07, R-06) | 10 | gh `win_zoom_L` 520–780 × 0–300, `win_zoom_R` 1850–2130 × 0–320; swl top | each S15 opening | shell |
| M2-06 | Loading-door leaf split: each opening is a pair of leaves with centre seam, mid/base rails, paper labels and handles (r1 M-12, B-7b) | 4 leaves / 2 openings | `vb_doors` full 1140–1530 and 1590–1900, 720–1000; `vb_doors_zoom` | S20 openings | background |
| M2-07 | Glazed/lit rectangular slots in the loading-door leaves (r1 M-11, B-7b) | 7 | `vb_doors` left full 1180–1530 × 825–900; right 1600–1780 × 840–900 | S20 door leaves | background (emissive detail) |
| M2-08 | Door opening true outline: shallow segmental brick arch over a straight timber lintel, not semicircular (r1 S20; B-7b) | 2 openings | `vb_doors` full 1080–1410 and 1480–1700, 600–760 | S20 openings | shell |
| M2-09 | Longitudinal knee braces along S22, both sides of each post (H-15, M-11) | 4 visible / 2 per post | gh `G_roof_left_joint` 300–780 × 40–520; `L_left_below_joint` 420–720 × 270–640; `H_right_post_tall` 1900–2320 × 60–1000; `z_left_top` | post to S22 underside, +y and −y | shell |
| M2-10 | Post upper extensions above the tie beam in front of the roof windows, or a recorded picture-cheat decision (H-14, M-12) | 2 visible | gh `I_top_left_post` 400–760 × 0–300; `I_top_right_post` 1950–2320 × 0–300 | above z 5.2 | shell / decision |
| M2-11 | S22 face row of square pockets/mortises and bolt/peg heads (H-16, M-13) | ~5 per near bay, 10 visible | gh `H_left_plate_zoom` 300–560 × 40–300; `G_roof_right_joint` 1950–2400 × 30–520 | S22 +y face | shell |
| M2-12 | Upper king-post-to-rafter struts (inverted V above the tie) (H-18, `gh_truss2`) | 2 per truss, 12 | `gh_truss2` full 900–1800 × 250–700; `z_left_top` | king post to principal rafters | shell |
| M2-13 | Dense common-rafter / purlin / slat array on roof underside (H-20, B-7e) | 2 slope fields | gh `J_roof_plain` 880–1300 × 60–340; `gh_roof_left`; `z_left_top` | both slopes | shell |

### Props, contents and small fittings

| id | missing item / detail | count | place seen (picture, region) | place in scene | tier |
| --- | --- | --- | --- | --- | --- |
| M2-14 | Small dark metal pail/bucket (r1 M-14) | 1 | swl `swl_mid` full 1800–1890 × 1180–1300 | floor under/behind left prop table | background |
| M2-15 | Small slatted wooden crate beside/under the right-edge chest table (r1 M-15, hero M-05) | 1 | gh 1280 1120–1160 × 513–548 (`S_far_right`); ac 2415–2470 × 1100–1145 | right wall bay under the entrance chest table | background |
| M2-16 | Square black box with brass/gold framed panel on a tall four-legged stand (r1 M-16, H-06, M-02) — still merged into `entrance_chest_table` with no placement of its own; in the render the ladder occupies its screen area | 1 | gh 1280 (1090–1158, 436–533); full 2317–2461 × 927–1132; `z_right_hoop_ladder` | right wall base ≈ (−5.7, 2.6), separate from the chest table | standard |
| M2-17 | Open wooden case/casket with red velvet lining (r1 M-17) | 1 | swr `swr_right` full 2653–2720 × 1017–1163; `z_swr_right` right edge | right aisle entrance | background |
| M2-18 | Brass horn/bugle, flat iron and small iron weights on the right workbench top (r1 M-19) | 3 | swr `swr_mid` full 1100–1250 × 1000–1060; `z_swr_bench` | workbench_right top, not named in its clutter row | blender |
| M2-19 | Dark wooden box with curved handle/lid on the side table (r1 M-20) | 1 | swr `swr_left` full 440–580 × 1100–1190 | side_table top beside chest/papers | background |
| M2-20 | Plain leaning wooden board/plank between left shelf and cape rack (r1 M-21) | 1 | swl `swl_left` full 1020–1100 × 780–1050 | left wall, room-side end of shelf | background |
| M2-21 | Dark rope/strap heap on floor at right workbench foot (r1 M-22) plus the rope trail the builder draws (lines 573–576) with no row | 1 heap | swr `swr_mid` full 820–1160 × 1250–1350; `z_swr_bench` bottom left; gh 1700–1830 × 1080–1180 | floor at workbench_right room-side foot | blender |
| M2-22 | Floor strap/harness heap between the cabinet and crate_right_1 (ac B-3a) | 1 heap | ac 1678–1838 × 1143–1185; vb 842–1010 × 1175–1225 | right mid floor | background/blender |
| M2-23 | Crumpled dark cloth/tarp heap beside the fortune table in vb (ac B-3b) | 1 heap | vb 1280 219–339 × 635–706 (`vb_cloth_heaps`) | right foreground (vb) | background/blender |
| M2-24 | Short hanging chain ending in a large iron hook, from a beam/rafter in the left bay (r1 M-23) | 1 | swl `swl_mid` full 1020–1055 × 650–760; `side_left_upper` | left bay beam/rafter near y ≈ −2.8 | blender |
| M2-25 | Light wooden crate with strap/buckle, brown leather suitcase on it, calipers/tongs and floor rope loop beside crate_left_2 (H-08, B-2, hero M-07) | 4 | ac 872–1070 × 1055–1158; gh 1280 (447–499, 489–534) | floor beside the dark chest at workbench_left far end | standard/background |
| M2-26 | Wooden two-drawer side chest / nightstand with round knobs beside trunk_g/blackboard (hero M-01, ac B-3) | 1 | gh 1280 (165–205, 492–548); full 355–435 × 1045–1160; `gridc_left_rack` | floor, left entrance bay | background |
| M2-27 | Rope tie cord with knot around the backdrops bundle (hero M-08, H-23) | 1 | gh 1280 1003–1063 × 496–503; swr `z_swr_bench` | wrapped on the roll bundle | blender |
| M2-28 | Rope draped on the right A-frame step-ladder (hero M-09, H-04) | 1 | gh 1280 1127–1143 × 424–475 (`R_right_wall_mid`) | hung over ladder rung, path to floor | blender |
| M2-29 | Two iron plumb-bob/teardrop weights and one flat iron trowel/spatula on the left chain/hook rail (hero M-10, H-22) | 3 | gh full 55–75 / 95–120 / 119–200 × 836–985 (1280 26–94 × 393–464); `P_left_wall_entrance` | hung on left wall rail | blender |
| M2-31 | Resting birdcage on a steel-frame shelf behind the fortune table in vb (r1 M-18) — no row and no governing view-conflict decision | 1 | vb `vb_left` full 215–295 × 890–1010 | vb foreground (record decision or row) | background |
| M2-33 | Banded two-tone detail on `hoop_entrance` (the sister hoop): row 393 still says plain iron 0.5 dia, layout size 0.55, builder draws the same 0.76 m iron+brass banded ring as hoop_right | 1 detail | gh far right; swr right third | hoop_entrance | blender |
| M2-34 | Open-chest contents on the entrance table: black studded leather case, crate under/behind the table, glass/stone sphere and pewter goblet, lid raised (H-06, M-03…M-05) | 4 | gh 1280 1160–1280 × 425–560; full 2465–2720 × 900–1190; `S_far_right` | on/under entrance_chest_table | background |
| M2-35 | Cabinet parts: glazed narrow side, carved broken-pediment crest, two solid panelled lower doors, long diagonal brass blade/telescope inside (H-09, H-30) | 4 parts | gh `T_cabinet_area` 1750–1960 × 780–1120; swr left | vanishing_cabinet | hero/standard |
| N3-01 | Hook/bracket arms carrying the two left hanging cages (swl shows the chains meeting curved iron arms on the eaves girder/S22 side, not open rafters) | 2 | swl 1280 (170–215, 290–370) and (595–640, 290–430); `side_left_upper` | S23/S22 at y 4.75 and 0.9 | shell/blender |
| N3-02 | Dark leather strap/harness heap on the floor in the swl foreground (distinct from the vb cloth heap M2-23) | 1 heap | swl 1280 1060–1240 × 650–708; `z_swl_floor` | swl foreground floor, stage-left bay | background/blender |

Notes on what the 13:59 edit absorbed (not counted as missing, tracked in sections 1–3 instead):
- M2-30 `crate_stage_left`: row 375 now describes the stage-top grey-green/black chest with pale metal corner straps and brass latch at (3.35, −10.0, 0.55); layout z is 0.55 (support field still "floor"); builder still draws the pale `canvas` crate with `wood_furn` frame.
- M2-32 steel shelves: rows 376–378 now say grey steel frame and 4 boards; builder has 4 boards, but uses near-black `iron` and random counts 12/15/14 against the rows' 6/7/6.
- M2-33 hoop_right: row 392 now says banded nested 0.78 dia; the sister hoop_entrance row is not updated.
- Light fixtures: the evening frame adds no unlisted fixture beyond the existing five truss lanterns, pier lanterns, workbench lamp, floor lantern, fortune-table flames/lantern and stage spots. The golden-hour hero picture's light is a missing *state* (B3-12).

---

## 1. Round-2 fix verification

Status: **fixed** = every part closed in plan, layout, builder and current render; **partly** = some parts landed, contradictions or geometry remain; **open** = unchanged or wrong.

| Round-3 task item | Status | Evidence in 13:59 plan / 13:44 layout / 13:54 builder / 14:04–05 renders |
| --- | --- | --- |
| S23 is now the double-chord girder with 11 spacer blocks per bay | **partly** | Builder lines 349–363 build S04 lower chord, upper chord at x ±6.42 z 3.28 and 11 blocks per bay per side (55/side), each from (7.00, 2.72) to (6.42, 3.15) plus a strap at x ±6.55. Plan S23 row (line 289) rewritten as 7 cells with id; S10/S12/S25 rows also 7 cells. Still: S04 row line 270 says "S23 king struts and Y braces spring from plate top z 2.72"; row 451 declares girder_strap ×20 / total 62 against 110 girder straps built; girder straps are not distinguishable in any picture; no child rows or layout ids; straps sit on the +y face only (ac/vb show both faces). |
| Joint straps rebuilt (diagonal 5-bolt tie strap, wrap strap, 2×2 post bracket, plate strap, block straps) | **partly** | Builder lines 316–339 + 363: diagonal tie-end strap 0.03×0.09 with 5 bolts; wrap strap 2 boxes; post bracket 0.20×0.34 with 4 bolts 2×2; plate strap 0.10×0.38 with 2 bolts; king strap 0.10×1.55 with 3 bolts; girder strap 0.10×0.18 at every block. Plan row 451 prose matches shapes. Still: no child rows in plan, no layout entries, no exact-id handler (hard-coded inside `shell_trusses`); count 62 vs 176 geometry pieces (+150 bolts); +y face only; missing gusset (12), rafter strap (12), strut pegs (12); amendment line 42 "expanded into child rows" is false (plan lines 714–716 admit open). |
| Structural rows repaired (S10/S12/S23/S25) and stale width values replaced | **partly** | S10 (line 276) now "±1.5 base (final ±1.17), z 5.05 to 5.85" matching builder; S12, S16, S18, S19, S23, S25 rows now have 7 cells and 0.78 final values. Still: S08 line 274 keeps 0.85 final values "final ±4.08", "2.722 at x_f 5.95", "z_u = 10.012 − 1.2252|x_f|" (reference 0.78: ±3.744, ±5.46, 1.3352); S08 row is split into 9 cells by the pipe characters in `|x_f|`; S06 angle cell is empty (span cell repeats the angles); §3 line 302 and §5 line 546 still "final x [−1.4,+1.4]"; §3 line 308 "side aisles final 3.57..5.78"; layout `clear_aisle ±1.4`; human-scale overlap 0.175 (line 310) vs 0.35; Q0 line 635 still the 0.85 envelope; Q6 line 649–650 still (−4.15, 2.05), final −3.53; reference line 99 S25 "0.273 wide" vs row 290 0.35. |
| Right crate moved to (−2.8, 4.8) | **partly** | Layout/row 372 moved; fresh projection box 855–933 × 526–597 against concept 857–950 × 528–605 (`gridc_crate_r1`) → residuals −2, −2, −17, −8 px, pass; render crate visible at 855–933 with rope coil. Still: row says yaw 15 vs layout yaw 18; row claims concept box "859..965, 529..621"; conflict table line 224 and Q6 still target (−4.15, 2.05); §5 line 515 still says "crate on room side of rolls"; builder body is pale `canvas` vs plan "dark wood slatted". |
| Left crates moved | **partly** | `crate_left_3` (3.30, 5.30) projects 286–359 × 541–608 vs concept 296–346 × 552–601 (≤13 px); `crate_left_2` (2.82, 2.52) projects 408–468 × 500–554 vs concept 413–466 × 506–548 and rope_coil_left 422–455 × 490–505 vs 421–456 × 494–503 → all within tolerance in box. Still: builder body pale canvas vs plan dark wood; schedule row 477 still puts rope_coil_left on "crate_left_2 top at (5.9, −4.7)"; crate_left_3 footprint overlaps the cape_rack cross-base by 0.20 × 0.31 m. |
| Candlestick_c and table lantern moved | **partly** | candlestick_c (−1.97, 9.85) projects 1048–1090, stem ≈1069 vs concept stem ≈1064 (+5); table_lantern (−2.95, 9.5) renders ≈1180–1250 × 512–628 vs concept 1197–1256 × 508–625 (centre −12), overhang declared in row 360. Still: schedule row 470 has table centre (−2.15, 9.5) and "lantern r 0.35+0.12=0.47" inside the 0.475 rim; §5 line 543 still "(−2.75, 9.5)"; row 454 table_beads_key coords disagree with layout; layout size z 0.4 vs concept lantern ≈0.5. |
| Right hanging cage lowered | **partly** | Layout drop 2.45 → body projects 956–999 × 344–399 vs concept 950–991 × 351–390 (≤10 px), render cage at that height. Still: in the render the cage is almost entirely hidden by the y=2.8 post (projects 983–995) and the backdrops boards (975–1060, nearer at y 3.78–4.62); concept shows it fully visible left of the post. Schedule row 491 still drop 1.35 and old anchors (6.30/6.62); row 396 text "bottom 2.72 clears post face y by 0.03" is wrong (cage bottom z 1.62); census row 330 "x −4.08 final" stale; member choice H-01 still open. |
| Right hoop lowered/enlarged/banded | **partly** | Layout hoop_right (−6.9, 4.1, 1.55) size 0.78; builder builds two concentric bands (iron r 0.38 + brass r 0.30); actual ring projects 1190–1240 × 365–451 vs concept 1183–1240 × 360–437 (≤14 px) — fixed visually. Still: registry/plan convention mismatch — layout `pos.z 1.55` is the ring centre in the builder but a base in layout projectors (my first box read 322–409); row 392 still says "ring top 2.425, 0.035 clear below S04 chord bottom 2.46"; schedule row 490 still "centre z 2.15, top 2.425"; no wall pegs built (ring 0.078 m off the wall); `hoop_entrance` builder draws the same 0.76 dia two-band ring against plan 0.55 single iron ring. |
| Entrance chest table moved | **partly** | Layout/row 407 at (−6.7, 4.25); projects 1160–1263 × 480–588 vs concept table 1160–1280+ × 475–590 — box roughly fixed; clear of ladder. Still: conflict table line 226 "placed at right wall y 12.0–12.25, visible in back view"; Q2 line 640 "keep at right wall y 12.25"; Q5 merge kept; §5 line 524 "at 12.25"; row 447 contents "y 12.0..12.5" and papers/ledger instead of the leather case, crate, sphere, goblet; box-on-stand still merged (M2-16). |
| Right bench not moved | **open** | `workbench_right` still (−6.0, 0.2) → 942–1053 × 449–534 vs concept 898–993 × 481–532 (left +44, top −32, right +60) in `ov3_rc_right.png`; render bench sits right of concept and its right end runs into the roll/hoop area. |
| Shelves rebuilt as grey steel with 4 boards | **partly** | Builder lines 778–797: steel uprights, 4 boards at z 0.12/0.55/0.98/1.41, deterministic seed; plan rows 376–378 updated to grey steel and 4 boards; render shelves now show 4 boards with contents. Still: builder material is near-black `iron` (0.055) not grey steel; contents counts 12/15/14 built vs plan 6/7/6; boards built in `iron` not wood; no child rows/ids; wall_shelf_right_a top projects 366 vs concept visible top 395 (−29). |
| Curtains heading and tiebacks corrected | **partly** | Builder lines 399–410: gathered heading strip 0.16 tall at z 3.14–3.30 under rail z 3.42, no swagged pelmet, tieback z 1.72, tassel 1.52; S18/S19 rows updated. Still: builder side drape cylinder spans z 0.25–3.25 (centre 1.75, h 3.0) while reference line 97 and S19 give z 0.55–3.35 — the drape sinks 0.30 m into the stage deck and stops 0.10 m short at the top; census row 334 still says "swagged valance with fringe"; provenance line 671 still "curtains + valance + tie-backs". |
| Stage-left chest on stage deck | **partly** | Layout `crate_stage_left` (3.35, −10.0, 0.55) is on the stage deck; projection 517–540 × 423–445 vs concept 494–516 × 424–447 (+23 px right, inside tolerance); row 375 rewritten as grey-green/black chest with pale metal corner straps and brass latch. Still: builder handler is the generic `crate` (pale `canvas` body + `wood_furn` frame) — wrong material class and colour; layout `support` field says "floor". |
| Levitation box rebuilt as tall sideboard console | **fixed** | Builder lines 452–470: six-leg console with lower shelf, top 0.85, brass-trimmed sideboard to 1.22 m; row 350 matches; render `z_stage_center.png` shows the sideboard on a console beside the armchair. |
| Shelf seeds deterministic | **fixed** | Builder lines 701, 790, 811 replace Python `hash()` with `sum((i+1)*ord(ch)…)` — repeatable across processes. (Counts still open, see above.) |
| Hero item-box table added to plan | **partly** | Table present at lines 719–759 and is honest that FAIL rows stay open; but it is the pre-fix audit snapshot (stale rows for crate_left_2/3, crate_right_1, candlestick_c, table_lantern, hoop_right, birdcage right), not generated by the projection tool, has no y landmarks and no side/back table; 45 px tolerance still quoted on line 201. |
| Camera vertical-fit finding recorded as open | **fixed (record)** | Lines 143–155 record the near tie beam 65..92 vs concept 96..142, the tried fits and the open trade-off. The finding itself stays open (B3-02). |

---

## 2. Round-3 blockers

Each line gives the picture and crop, pixel coordinates (1280 unless marked full), plan ids, the contradiction and the fix.

### B3-01 — BLOCKER — required review gates still fail: inventory diff 1460 findings, projection report still has concept y = None, item-box table stale.
`inventory/inventory-diff.md` (10:51) reports findings 1460 over 72 cells; `inventory/projection-report.md` (10:52) still has concept y = None for all six landmarks. Plan lines 185–204 claim the table was "regenerated by tools/project_landmarks.py after the cycle-4 0.78 width compression … report at `local/warehouse/inventory/projection-report.md`, tolerance 25 px", but that file contains x-only numbers and no concept y; line 201 still says "within the declared 45 px tolerance". The hero item-box table lines 719–759 is copied from `hero-audit.md` §6 with the old pre-move boxes (section 1, row 16). No side/back item-box table and no recorded governing decision that the back view uses hero-layout positions (B-6). Fix: re-run `inventory_grid.py` and `compare_inventory.py` to zero findings or reconcile the inventories, rerun `project_landmarks.py` with y landmarks (near tie top/bottom, eave, stage top, floor line, horizon), paste the tool's table into §1, regenerate the item-box table from the current layout at 25 px, and add the side/back check (or the formal back-view decision).

### B3-02 — BLOCKER — hero camera vertical framing still clips the near truss (recorded open, unchanged).
Crop `ov3_rc_right.png`, `z_left_top.png`, `ah1280.png`. Camera unchanged (0, 13.45, 1.65 → 0, −9, 2.5, 28 mm); near tie beam projects 1280 y 65–92 against concept y ≈ 96–142 (pixel scan at x = 700; `gridc_truss` equivalent). Residual ≈ −46 top / −50 bottom px, past 25 px. Render `afternoon_hero.png` and `evening_hero.png` cut the near beam at the top edge and lose the post-head straps; concept keeps the full beam, post heads and straps inside frame. Plan lines 143–155 state the proportions "do not close" on the 0.78 hall at 28 mm. Recorded as open is not enough: either change geometry (post head / roof heights or eye) or obtain an explicit owner-signed landmark trade-off; until then the hero camera fails the projection rule.

### B3-03 — BLOCKER — 0.85-era values still contradict the 0.78 frame across plan, layout and questions.
- S08 line 274: "passing through post heads (base ±4.8, final ±4.08, z 5.2) … z_u(x_f) = 10.012 − 1.2252|x_f| (2.722 at x_f 5.95, 5.012 at x_f 4.08, 3.40 at x_f 5.396)" vs reference lines 81–84: final ±3.744, z_u = 10.012 − 1.3352|x_f| (2.722 at 5.46, 5.012 at 3.744). The S08 row is also split into 9 cells by the `|x_f|` pipes.
- §3 line 302 and §5 line 546: "Clear central aisle final x [−1.4, +1.4]"; contact line 468 "none in reserved aisle final x [−1.4,1.4]"; Q6 line 650 same; reference line 106 and `layout.json` model: final ±1.285 (layout `clear_aisle.x` is still [−1.4, 1.4]).
- §3 line 308: "Side aisles final x [3.57, 5.78] and [−5.78, −3.57]" vs reference line 106: 3.276..5.304.
- Line 310: grey figure "overlaps the reserved aisle edge by 0.175 m"; at 0.78 it is 2.1×0.78 − 1.285 = 0.353 m.
- Q0 line 635 still states the cycle-3 0.85 envelope (11.9 m, walls ±5.95, posts ±4.08, 50.8°, 9.41 m) as "the final built frame".
- Reference line 99 S25 "0.273 wide x 0.117 deep" vs row 290 "0.35 wide x 0.15 deep" and builder (0.15, 0.35).
- S06 line 272 has an empty angle/geometry cell; S10/S12/S23/S25 are repaired.
Fix: one consistency pass deleting the 0.85 values from S08, §3, §5, contact schedule, Q0, Q6, reference S25; set `layout.clear_aisle.x` to [−1.285, 1.285]; escape or reword the `|x_f|` formula in S08 so the table row has 7 cells; fill S06's angle cell.

### B3-04 — BLOCKER — joint hardware still has no place rows, wrong totals, one face and missing fittings.
Plan row 451 is one row: child list "king_strap ×6, tie_end_strap ×12, post_bracket ×12, plate_strap ×12, girder_strap ×20; total 62". Builder `shell_trusses` lines 316–339 and 363 build per truss: 12 tie-end beams with 5 bolts each (60 bolts), 24 wrap boxes, 12 post brackets with 4 bolts each (48), 12 plate straps with 2 bolts each (24), 6 king straps with 3 bolts each (18), and 110 girder straps (2 sides × 5 bays × 11) = 176 strap/bracket boxes + 150 bolts = 326 geometry pieces. No child rows exist in the plan; no layout ids; builder hard-codes them inside the shell instead of `build_items`; amendment line 42 claims "expanded into child rows" but lines 714–716 admit open. All straps are on the +y face only, while ac/vb show the same strap/bolt set on the face turned to the camera from the other side (both faces). Missing fittings: triangular gusset ×12, rafter strap ×12, strut pegs ×12 (M2-01…03). S04 line 270 still says "S23 king struts and Y braces spring from plate top z 2.72". Fix: one row per fitting instance (or indexed child row) with joint, face, length, width, bolt count/pattern; build both faces; reconcile the total with the builder (girder straps ×110 or remove the unsupported ones); add gusset, rafter strap and strut pegs; add layout ids with exact-id handlers; correct amendment line 42 and S04.

### B3-05 — BLOCKER — cluster rows still have no child rows and plan/layout/builder counts disagree.
14 plan rows have no layout id and no child row: `wall_shelf_left_a_contents`, `wall_shelf_left_b_contents`, `wall_shelf_right_a_contents`, `workbench_left_top_clutter`, `workbench_left_lower_contents`, `workbench_right_top_clutter`, `workbench_right_lower_contents`, `vanishing_cabinet_curios`, `prop_table_boxes`, `entrance_chest_contents`, `hook_rail_chains_left_a_pieces`, `hook_rail_chains_left_b_pieces`, `hook_rail_chains_right_b_pieces`, `truss_joint_straps`. Counts after the 13:54 builder:
- Shelf contents: plan 6 / 7 / 6 = 19; builder deterministic loops produce 12 / 15 / 14 = 41 boxes (seeds computed from the same ord-sum).
- Bench top clutter: plan 10 (3 boxes, 4 bottles/jars, 2 cups, 1 chain coil); builder builds 3 boxes + 4 cylinders + 1 torus = 8, no cups.
- Lower shelf contents: plan 5; builder builds 3 boxes + 2 cylinders = 5, but no ids and positions are handler-local.
- Cabinet curios: plan 8 (+ clock); builder builds 6 (2 per shelf) + clock = 7.
- Entrance chest contents: plan 3; builder builds 0 named contents (the merged table handler draws only the chest lid/box and the box-on-stand).
- Hook rails: plan rows 448–450 count 6 pieces per rail; builder `hooks_wall*` builds 4 hooks, 4 chains of random 3–6 links, 2 rings = 10 pieces.
- Truss straps: 62 declared vs 176+ built (B3-04).
- Shelf/bench contents y-ranges in rows 438–443 are stale against the moved shelves/benches (e.g. row 439 "y 6.1..7.5" shelf at 6.8 ± 0.7 ✓, row 442/444 "y −0.75..0.6" fine; row 440 still y −5.0..−3.8 with "shelf moved to y −4.4").
Fix: expand every counted row into child rows (id, support, position on the support, size, material class, tier); put them in `layout.json`; let the builder read positions/counts from the registry instead of random loops and hard-coded boxes; reconcile every count.

### B3-06 — BLOCKER — draped and hanging assemblies are still themes, not paths.
Skill: "Any flexible piece that is attached, hung, draped or trailed gives its full path as points and sizes … State the height at each point." Only the two bench chain sets now have world path points (plan rows 353–354; builder lines 557–576). No path points, heights, end weights or per-piece ids for: `chains_left`, `chains_left_b`, `chains_right_b` (6 chains + padlocks/rings each), `hooks_wall_left/left_b/right` (4 hooks + chains + rings), `pulley_right` ropes (anchor → block → hook), the three `birdcage_hanging_*` chains and N3-01 hook arms, `beam_rope_left/right`, `post_rope*`, `post_chain_ring_right` (5 links → oval ring at z 1.95), `post_ladle_left`, `rope_coil_right`/`rope_coil_left`/`rope_floor_*` tails, `crate_right_1` trailing rope (visible in swr `z_swr_bench`), `rolled_poles_left`, `backdrops_bundle` tie cord (M2-27), ladder rope (M2-28). Builder `chains_left*` (lines 698–708) uses random lengths and builds no padlocks/rings; `hooks_wall*` (lines 808–822) uses random 3–6 link counts and no padlocks. Fix: one row per hanging piece/run with points (x, y, z) at anchor/heap, edge crossing, hang length/direction and end coil/padlock/hook/ring, sizes and link counts; layout ids; builder builds the points.

### B3-07 — BLOCKER — missing-from-plan sweep: 35 rows / 127 pieces (section 0).
Any missing item fails the round. Highest impact for the judged hero view: M2-16 box-on-stand (1090–1158 × 436–533), M2-34 entrance chest contents, M2-25 crate + suitcase + tongs, M2-26 drawer chest, M2-29 rail weights/trowel, M2-27 tie cord, M2-28 ladder rope, M2-01…03 hardware, M2-04/05/06/07/08 roof boarding, window arches and doors, M2-09/10/11/12/13 structural members, M2-33 hoop_entrance band detail, N3-01/02 swl hook arms and strap heap. Fix: add each as a row with count, place, support, size, material class and tier, plus registry id and builder handler where drawn.

### B3-08 — BLOCKER — hero item boxes and depth order still fail the 25 px rule on the right, left wall and stage-left bay.
Measured fresh through the current layout (yaw-aware boxes; hanging bodies from anchors) on `ov3_gc_left/right.png`, `ov3_rc_left/right.png`, `gridc_crate_r1.png`, `gridc_left_rack.png`, `gridc_trunk_d.png`, `gridc_hoop.png`, `gridc_side_table.png`, `z_left_stage_props.png`, `zoom_render_cage_bundle.png`:

| item | projected 1280 box | concept 1280 box | residual px | verdict |
| --- | --- | --- | --- | --- |
| workbench_right | 942–1053 × 449–534 | 898–993 × 481–532 | left +44, top −32, right +60 | FAIL (not moved) |
| vanishing_cabinet | 881–918 × 376–487 | 832–906 × 365–518 | left +49, width 37 vs 74, bottom −31 | FAIL |
| frames_right_b | 968–994 × 432–506 | 1038–1085 × 370–500 (and 811–838 × 381–470) | wrong place | FAIL |
| ladder_right_b | 1070–1144 × 402–560 | 1129–1190 × 372–~555 | left −59, top +30 | FAIL; footprint overlaps floor_lantern at (−6.05, 2.95) |
| frames_left | 184–226 × 477–597 | ≈98–162 × 455–560 (`gridc_left_rack`) | left +60…+85 | FAIL; also leans on air |
| trunk_d | −49–107 × 478–667 | 0–70 × 488–612 | right +37, bottom +55 | FAIL |
| rolled_poles_left | base 405–428, leaning tops ≈379 | ≈444–470 × 383–499 (`z_left_stage_props`) | ≈ −40…−60 | FAIL (axis box hides the lean) |
| post_ladle_left | 417–424 × 359–378 | 365–376 × 374–417 | +52 x | FAIL |
| post_rope_left | 411–430 × 385–404 | 381–400 × 372–426 | +30 x | FAIL/border |
| side_table | 851–884 × 435–473 | 790–852 × 455–520 (`gridc_side_table`) | left +52, top −20…−47 | FAIL; hidden behind cabinet |
| cape_rack | 169–317 × 363–627 | 195–298 × 360–625 | left −26, width 148 vs 103 | FAIL; covers shelf left_a |
| wall_shelf_right_a | 924–967 × 366–494 | 941–988 × 395–452 visible | top −29 | FAIL/edge |
| wall_shelf_left_a | 139–218 × 371–545 | ≈112–205 × 385–545 | left +27 | edge |
| rope_coil_right | 872–915 × 515–534 | 872–947 × 522–552 | right −32, bottom −18 | edge (coil 0.36 dia vs ≈0.5) |
| chair_left | 441–470 × 432–482 | 471–505 × 452–507 | left −30, right −35 | edge FAIL |
| birdcage_hanging_right | 956–999 × 344–399 | 950–991 × 351–390 | box ≤10 px | box PASS but hidden in render behind post (983–995) and backdrops boards (975–1060) |
| floor_lantern | 1072–1108 × 513–558 | beside the post foot | inside ladder box 1070–1144 × 402–560 | wrong overlap order/collision |
| box_on_stand (M2-16) | no row | 1090–1158 × 436–533 | missing | FAIL (area occupied by ladder) |
| pulley_right | anchor (1030, 270), block 1031–1033 × 340–370, hook (1032, 407) | block 1060–1085 × 332–374 | block x −30…−52 | FAIL; anchor on no member (B3-15) |
| crate_right_1 | 855–933 × 526–597 | 857–950 × 528–605 | ≤17 px | pass (fixed) |
| crate_left_3 | 286–359 × 541–608 | 296–346 × 552–601 | ≤13 px | pass (fixed) |
| crate_left_2 + rope_coil_left | 408–468 × 500–554; 422–455 × 490–505 | 413–466 × 506–548; 421–456 × 494–503 | ≤6 px | pass (fixed) |
| candlestick_c | 1048–1090 (stem ≈1069) | stem ≈1064 | +5 | pass (fixed) |
| table_lantern | render ≈1180–1250 × 512–628 | 1197–1256 × 508–625 | centre −12 | pass (fixed) |
| hoop_right (built ring) | 1190–1240 × 365–451 | 1183–1240 × 360–437 | ≤14 px | pass (fixed); registry z convention wrong |
| crate_stage_left | 517–540 × 423–445 | 494–516 × 424–447 | +23 right | pass (edge) |
| diamond_box | 784–804 × 404–471 | 763–806 × 431–466 | top −27 | edge |
| trunk_a/b/c, suitcase_a | −37–185 × 525–806; 134–239 × 629–810 | 0–195 × 536–720; 141–238 × 639–720 | ≤18 top | pass |
| workbench_left | 293–418 × 461–575 | 310–424 × 452–586 | ≤17 | pass |
| prop_table / arch_lantern | 396–437 × 438–487; 408–428 × 411–440 | 413–461 × 447–520; 416–442 × 407–447 | ≤33 / ≤14 | pass/edge |
| birdcage_hanging_left_entrance / left_mid | 99–162 × 303–375; 322–359 × 345–394 | 104–155 × 303–374; 325–362 × 341–395 | ≤12 | box pass (anchors see B3-06/N3-01) |

Depth-order failures: `floor_lantern` sits inside the `ladder_right_b` footprint in 3D and shows between its legs in the render (`zoom_render_pulley_ladder.png`); `birdcage_hanging_right` is hidden behind the post and the backdrops boards while the concept shows it fully; `side_table` is hidden behind `vanishing_cabinet`; `cape_rack` (too wide) covers `wall_shelf_left_a`; `rolls` occupy the concept's box-on-stand/cage area. Fix: re-place the failing items to their concept boxes, update every repeated coordinate, split the box-on-stand, move the ladder/hoop/cage/rolls so the depth order matches the picture, re-render, and re-measure with the tool.

### B3-09 — BLOCKER — backdrops_bundle still contradicts itself and leans on air; not cylinders.
Plan row 356: base centre (−4.65, 4.2), 5 rolls 1.95–2.10 tall… parts "heights 2.45–2.72"; contact text "roll base axes x −5.67..−5.59 … outer roll reaches post face x=−4.98 at z 2.4–2.7 … bundle y span 2.08–2.93". Schedule row 482: base centre (−5.59, 2.5), radii 0.09–0.115. Amendments lines 14–16 and 39–40 keep `backdrops_room_bundle` at (−3.6, 5.9, 0) "moved"; builder keeps a dead `backdrops_room_bundle` handler (line 894); layout has one `backdrops_bundle` at (−4.65, 4.2) yaw 90, size 0.9×0.6×2.1. Builder lines 593–600 build 5 square-section beams (beam() with square section, not cylinders) whose tops move +0.40 m in +x (roomward, away from the post) at y 3.78–4.62; the y = 2.8 post spans y 2.62–2.98, so no roll touches it; no tie cord (M2-27). Crops: `z_right_cage_bundle.png`, `side_right_mid.png`, `ov3_rc_right.png`; render shows flat cream/blue/green boards leaning left over the cage area; concept shows round painted rolls leaning against the post with a cord. Fix: one governing position on the right post's entrance side (contact at post face), one roll list (count, radii, heights, colours, lean plane), cylinders, tie-cord path, update row 356, schedule 482, §5, amendments (delete the stale `backdrops_room_bundle` id and handler), layout and builder; re-render.

### B3-10 — BLOCKER — loading doors, roof underside and roof windows still contradict the pictures.
- S20 row 286 and builder `shell_doors` lines 412–421: single slab 2.2 wide + semicircular head radius 1.1 + vertical iron strap + 3 horizontal bands, spring z 2.3. `vb` (`vb_doors.png` full 1080–1720 × 560–1080, `c_side-wall-right`/`c_view-back`) shows two openings with shallow **segmental brick arches over straight timber lintels**, each with **a pair of leaves** (centre seam, mid/base rails, handles, pale paper labels) and several **glazed/lit rectangular slots**; no 3 horizontal iron bands. Missing rows M2-06/07/08. Fix: rewrite S20 and rebuild `shell_doors` to the segmental opening outline, double leaves, rails, handles, labels and slots.
- S15 row 281 defers the arched frame and reveal ("arch profile deferred to shell refinement"); builder cuts rectangular holes with one central mullion and 4 bars, no frame/reveal. Concept gh/swl/swr: tall round-arched twin lights with moulded frames. Missing M2-05. Fix: record and build the arch header/frame/reveal.
- S13 row 279 (4 common rafters per bay per slope) and S14 row 280 ("dark planks, soot", no board direction/width) against concept dense down-slope boards/slats and 7–9 longitudinal purlin/batten bands (`gh_roof_left.png`, `z_left_top.png`); builder `shell_roof` smooth deck + 4 rafters per bay + 2 purlins + ridge. Missing M2-04/13. Fix: record board direction/width and the true rafter/purlin array in S12–S14 and build them (or tier explicitly as deck pattern with the required geometry).

### B3-11 — BLOCKER — structural members, bearings and wall-top contradictions remain.
- Missing members/fittings M2-09 longitudinal knee braces (4 visible/2 per post), M2-10 post upper extensions above the tie (or picture-cheat decision), M2-11 S22 pocket/peg row, M2-12 upper king-post-to-rafter struts.
- S06 line 272 and builder line 312: inward brace runs from post (4.8, z 4.15) to (3.15, z 5.05); the tie beam spans z 4.95–5.25 (centre 5.1, depth 0.3 → underside 4.95), so the brace end stops 0.10 m inside the tie instead of meeting its underside. Fix endpoint to z 4.95 (or record the mortise).
- S04 line 270 still says "S23 king struts and Y braces spring from plate top z 2.72" against S23 row 289 / builder blocks.
- S02/S04: brick wall top z 2.91 vs plate top 2.72 leaves a 0.19 m brick strip above the plate face, while ac/vb show the eaves beam seated on the brick top; builder walls are plain boxes to 2.91 with no rebate and no bridging of the recess at S21. Fix the wall-top/plate level or record the decision.
- S06 empty angle cell; S08 broken row (B3-03); S25 skip zones not honoured.
- N3-01: the two left hanging cages' hook arms have no row and are not built; `birdcage_hanging_left_entrance` anchor (5.71, 4.75, 3.15) is 0.58 m inboard of the S23 upper chord face (base x 6.29) and hangs on air; `birdcage_hanging_left_mid` anchor (4.84, 0.9, 4.97) is on a real rafter (built at y = 0.9 ± bay centre 0; underside 4.97 ✓) but swl shows the eaves girder/hook-arm side; schedule row 491 and census rows 330/315 still carry old anchors (6.30, 6.9, 3.15 drop 0.35; 6.62, −2.8, 3.118 drop 0.30).
Fix: add the four missing member families/decisions, fix the brace and wall-top geometry, add hook-arm rows, and reconcile item/schedule/census/layout/builder anchors.

### B3-12 — BLOCKER — the lighting plan has no golden-hour state for the accepted hero picture.
Section 6 (lines 552–591) has Afternoon (A1–A4) and Evening (E1–E16) only. The accepted hero `a-golden-hour.png` shows a strong low warm sun from hero-right (−x) through the right roof-slope windows, a visible shaft across the stage and large warm pools on the left-centre floor and stage steps, with all practicals dark; A1 puts the afternoon sun from +x through the left windows onto the right half floor, and E1 is a weak 0.2 sunset. Builder `STATES` defaults to `["afternoon", "evening"]` only; no golden-hour state or render exists. The conflict table also lacks the lantern-presence row (gh/ac show no truss-hung lanterns in the near framing; ev does). Fix: add a golden-hour state (sun direction from −x, warm ~3000–3500 K, shaft through right stage-bay roof windows, left-centre floor pools, sky fill, dust, practicals off), state which render targets the hero concept, and record the lantern conflict.

### B3-13 — BLOCKER — builder geometry/material classes contradict the plan and contacts fail.
- Crates `crate_left_1/2/3`, `crate_right_1/2`, `crate_stage_left` are plan "dark wood slatted crate" (and the stage chest "grey-green/black with pale metal corner straps") but builder `crate` (lines 661–671) fills the body with `canvas` (0.52, 0.43, 0.30 pale cream) and `wood_furn` frame; renders show white/cream crates at 286–359, 408–468, 855–933 and the stage chest. `z_right_cage_bundle.png`, `ov3_rc_left/right.png`.
- `trunk_d` row 365 "dark brown-black leather", builder line 639 uses `trunk_dark` (0.026, 0.05, 0.045 green-black); render bottom-left trunks read teal. `trunk_e/f` built `trunk_red` against rows "dark leather / smaller brown".
- Wall shelves builder uses `iron` (0.055 near-black) against plan "grey steel" and concept steel frame + wooden boards.
- `hoop_entrance`: plan 0.55 single iron ring, layout size 0.55, builder builds the same iron 0.38 + brass 0.30 (0.76 dia) double ring as hoop_right.
- Side drape cylinders `shell_curtains` lines 407–409 span z 0.25–3.25 vs reference z 0.55–3.35 (sinks 0.30 m into the stage deck, short 0.10 m at top).
- `crate_stage_left` layout support field "floor" while z = 0.55 on the stage.
- Contacts: `frames_left` row 483 and layout y span 4.575–5.125 vs `trunk_g` y span 5.182–5.818 (0.057 m gap) — the frames lean on air, not on trunk_g's face; `crate_left_3` footprint overlaps the `cape_rack` 4-foot cross base by 0.20 × 0.31 m; bench accessories still collide with the builder's hard-coded clutter (kettle_left local (0.14, 0.45) and kettle_right (0.15, 0.30) inside box 2 x −0.28..0.12; jug (0.23, 0.75) inside box 3 x −0.04..0.28; tools_left (0.08, −0.70) and tools_right (0.15, −0.65) inside box 1; workbench_lamp base over the rope ring torus) — unchanged from round 2.
Fix: builder takes material class and size from plan/layout; fix contacts/collisions; fix side drape height; set `support` correctly.

### B3-14 — BLOCKER — plan self-contradictions, stale schedule/§5/census/provenance remain.
A single pass is still owed. Confirmed by grep in the 13:59 plan:
- Schedule row 470: fortune_table centre (−2.15, 9.5) and all items "inside top radius 0.475" incl. lantern "r 0.35+0.12=0.47" — item row/layout (−2.32, 9.6), lantern overhangs by 0.16 m (row 360).
- Schedule row 477: `rope_coil_left` -> crate_left_2 top at (5.9, −4.7) vs layout (2.82, 2.52).
- Schedule row 480: `bench_jug_left` at (5.65, 0.05) vs row 434/layout (3.95, 3.75).
- Schedule row 482: backdrops base (−5.59, 2.5) vs row/layout (−4.65, 4.2).
- Schedule row 483: frames_left top contact on trunk_g (impossible in y, B3-13).
- Schedule row 489: "left_a front x 6.55 clears bench back 6.375 by 0.175" — bench is at (3.72, 3.0), back x 4.145.
- Schedule row 490: hoops "centre z 2.15, top 2.425" stale for hoop_right (centre 1.55).
- Schedule row 491: birdcage anchors (6.30, 6.9, 3.15) drop 0.35; (6.62, −2.8, 3.118) drop 0.30; right drop 1.35 vs rows/layout (5.71, 4.75, 3.15) drop 0.69; (4.84, 0.9, 4.97) drop 2.67; (−4.8, 2.38, 4.69) drop 2.45.
- Schedule row 493: pulley "S22 underside 4.69 … block z 3.43..3.75 … hook z 2.61" vs row 413/layout/builder (anchor z 3.0, block 1.94–2.26, hook 1.55).
- Conflict table line 223 hoop_right y 0.5 (actual 4.1); line 226 chest table y 12.0–12.25 (actual 4.25); line 230 ladder_right_b (−5.3, −1.9) (actual (−6.3, 2.9)); line 224/Q6 crate (−4.15, 2.05) (actual (−2.8, 4.8)).
- §5: line 513–521 "backdrops lean on post stage side", "birdcage right_a near wall above rolls", ladder at (−5.3, −1.9); line 524 chest table "at 12.25"; line 531–536 "cape rack in front of y=2.8 post" (actual 5.73), "left workbench behind post line"; line 543 fortune (−2.75, 9.5).
- Item rows: 396 "bottom 2.72 clears post face"; 407 "visible in back view"; 447 and row text y 12.0..12.5; 454 table_beads_key around (−2.0, 9.3)/(−2.35, 9.25) vs layout (−2.2, 9.5)/(−2.5, 9.4); 356 heights 1.95–2.10 vs parts 2.45–2.72; 372 yaw 15 vs 18; 438–443 stale ranges.
- Census row 334 "swagged valance with fringe" vs S18 "no swagged pelmet"; census row 330 "x −4.08 final"; census omits `trunk_d` and `hatbox_left_entrance`; provenance omits `trunk_d`, `workbench_kettles`, `bench_tools`, `table_beads_key`, `cabinet_clock`, `side_table_book`, `hatbox_left_entrance`; provenance line 671 "curtains + valance".
- Q0 (0.85), Q2/Q5 (12.25), Q6 (−4.15, 2.05); header line 3 "Version: cycle 3".
- Layout sizes that are not built extents: `hanging_lantern_work` size z 3.85 / support "purlin" vs row 422 (y = 2.8 tie beam); `birdcage_hanging_left_entrance/left_mid/right` size z 0.97/0.92/1.97 vs built chain+body 1.31/3.29/3.07; `hoop_right` pos z centre convention.
Fix: one consistency pass with one value per item across item table, schedule, §5, conflict table, Q list, census, provenance, layout and builder; add the missing provenance/census entries; update the version header and review log row 13.

### B3-15 — BLOCKER — pulley_right still hangs on no structural member and its block is off by 30–52 px.
Row 413: anchor (−5.3, 2.95, 3.0) "on S23 upper chord underside"; layout support "plate"; schedule row 493 says rope top on S22 underside z 4.69. Built members: S22 post-line plate base x 4.8 ± 0.13 (centre z 4.82, underside 4.69); S23 upper chord base x 6.42 ± 0.13 (z 3.15–3.41). Base x −5.3 is 0.63 m roomward of the S23 chord and 0.37 m wall-ward of S22; nothing is at that point. Builder `pulley_right` (lines 885–893) builds downward from the layout point: rope 3.0→2.34, block 1.94–2.26, ropes to 1.44–1.46, hook 1.55. Projected: anchor (1030, 270), block 1031–1033 × 340–370, hook (1032, 407); concept block 1060–1085 × 332–374 → x residual −30…−52 px. Render `zoom_render_cage_bundle.png` shows the rope top in mid-air below the roof, and the backdrops boards cover its lower part. Fix: anchor on the S23 upper chord (base x ≈ −6.42, z 3.15) or a rowed hook arm, reconcile row 413, schedule 493, layout support and builder, and re-project.

---

## 3. Round-3 majors

- **M3-1 — Builder ignores layout sizes for hoops and cage registry sizes are not built extents.** `hoop` handler (line 709) builds radii 0.38/0.30 regardless of `it["size"]`; hoop_entrance renders 0.76 dia against 0.55; `birdcage_hanging_*` size z values (0.97/0.92/1.97) are not the built extents (1.31/3.29/3.07), so layout-based projectors mis-place those boxes; fix sizes or document anchor/drop convention consistently.
- **M3-2 — Dispatch still prefix-based and dead handlers remain.** `build_item` matches ~25 families with `startswith`; `backdrops_room_bundle` (line 894) and `post_ring` (line 930) handlers are dead (no layout id); cluster geometry, straps, chains and shelf contents live outside the registry. Fix: exact-id dispatch, remove dead handlers, derive stand-ins from layout rows (feeds B3-04/B3-05/B3-06).
- **M3-3 — Scene items visible in side/back views lack any box check and the vr rearrangement has no formal governing decision.** Fresh `afternoon_back/side_left/side_right.png` (14:04) are now current, but the plan only says in prose that vb rearranges the foreground clusters; B-6 stays open. Side-right render shows the rolls as upright slabs and the right hanging cage absent (hidden), while swr places the cage above the rolls and the rolls on the post; side-left render lacks the beam hook-chain (M2-24) and the two hook arms (N3-01); back render keeps the hero-layout side clusters with the entrance chest table now mid-hall (y 4.25), contradicting "visible in back view at y 12.0–12.25". Fix: record the governing decision and add a back/side check table against the layout.
- **M3-4 — Pendant anchor text and birdcage_left_entrance anchor.** The left-entrance cage anchor (5.71, 4.75, 3.15) floats 0.58 m from S23 with no hook arm; row 394, census 330, schedule 491 disagree on member and drop. Fix per B3-11 (see also N3-01).
- **M3-5 — `table_lantern` size/overhang and `table_beads_key`.** Layout lantern size z 0.4 against concept ≈0.5; row 454 coordinates disagree with layout; schedule row 470 keeps the lantern inside the 0.475 rim. Fix one set of coordinates and the overhang declaration.
- **M3-6 — `workbench_right` top accessories and placement.** Bench not moved (B3-08); top clutter hard-coded with collisions (B3-13); M2-18 horn/flat iron/weights unrowed; plan says "brass/teal props" without naming pieces.
- **M3-7 — `wall_shelf_right_a` and `frames_right_b` cluster in the right wall bay.** shelf top −29 px; frames_right_b 156 px left of the concept boards; both hidden/misplaced against the roll bundle and ladder. Fix with the right-wall re-layout (B3-08/B3-09).
- **M3-8 — Shelf content material/colour.** Concept shelves carry muted wood/leather trunks and boxes; builder fills random slots with saturating `trunk_red`/`trunk_teal`/`canvas`/`leather`/`wood_furn` boxes (render `side_right_mid.png`, `z_left_cape_rack.png`). Fix the material classes in the planned child rows and have the builder take them from the registry.

---

## 4. Round-3 minors

- Reference line 99 S25 "0.273 wide x 0.117 deep" should be 0.35 along y × 0.15 deep; S25 skip-list ranges stale; builder does not honour skip zones.
- S06 line 272 angle cell empty; S08 broken row (B3-03); header line 3 "Version: cycle 3"; provenance line 671 "curtains + valance".
- `trunk_e`/`trunk_f` colour class: builder `trunk_red` vs rows "dark leather" / "brown trunk"; `trunk_g` plan "dark leather with brass bands" vs builder `trunk_dark`; `trunk_h/i` `trunk_dark` ✓.
- `hanging_lantern_work` layout support "purlin" and size z 3.85 vs row 422 y = 2.8 tie beam.
- `pier_lantern` bracket: builder beam runs from the lantern at x 4.47 toward the post face at x 4.62 (layer +0.15) and reads as a diagonal stick; it reaches the post face, so the contact holds (row 414 says arm 0.15 from the post face to the hook). No change needed beyond a visual note.
- `ladder_right_b` box on a step is a large saturated teal box (`trunk_teal`) against concept small crate; on screen `zoom_render_pulley_ladder.png`.
- `cape_rack` garment/hat count: builder has 2 hats + 2 capes + 1 robe with red lining ✓ row 352 says two hats, two capes and a robe ✓.
- `bench_tools` builder builds 3 tools per set (6 total) against row 453 "2 sets (5 tools)".
- `tarot_cards` count 9 vs ≈6–7 visible faces plus stack (unchanged).
- `birdcage_resting`/hanging cages render as brass pagoda lamps (cone dome r 0.19→0.04 over 0.2 m) rather than wire domes; acceptable as low-fidelity stand-in but note for the material stage.
- `hoop_right` floats 0.078 m off the wall with no pegs/plates built (row 490 claims pegs).
- `crate_left_3`/`cape_rack` overlap and `rope_floor_left` touching the workbench_left front leg (coil r 0.17 at (3.3, 1.9), leg at (3.37, 2.0)).
- `folder review_c5r3_crops/` holds full crops for audit: `ov3_gc_left/right`, `ov3_rc_left/right`, `cmp_*` (8 panels), `gridc_crate_r1`, `gridc_left_rack`, `gridc_trunk_d`, `gridc_hoop`, `gridc_side_table`, `z_left_top`, `z_left_stage_props`, `z_right_cage_bundle`, `z_right_hoop_ladder`, `z_stage_center`, `z_left_cape_rack`, `side_left_upper`, `side_right_mid`, `zoom_render_cage_bundle`, `zoom_render_pulley_ladder`, `z_swr_right`, `z_swr_bench`, `z_swl_floor`.

---

## 5. Hero item-box check at the current layout (1280, tolerance 25 px)

Projected from the current layout (yaw-aware boxes; hanging bodies from their anchors; hoop ring from the builder centre) through the hero camera; concept boxes measured on the fresh crops named above. Only the rows that changed or carry findings are repeated from the section 1/2 tables.

| item | projected 1280 box | concept 1280 box | residual px | verdict |
| --- | --- | --- | --- | --- |
| near tie beam | 294–986 × 65–92 | 255–1015 × 96–142 | bottom −50 | FAIL B3-02 |
| crate_right_1 | 855–933 × 526–597 | 857–950 × 528–605 | ≤17 | pass |
| rope_coil_right | 872–915 × 515–534 | 872–947 × 522–552 | right −32, bottom −18 | edge |
| backdrops_bundle (layout) | 988–1080 × 347–586 | 958–1096 × 346–611 | left +30 | FAIL B3-09 (built geometry 975–1060, flat boards) |
| crate_left_3 | 286–359 × 541–608 | 296–346 × 552–601 | ≤13 | pass |
| crate_left_2 | 408–468 × 500–554 | 413–466 × 506–548 | ≤6 | pass |
| rope_coil_left | 422–455 × 490–505 | 421–456 × 494–503 | ≤4 | pass |
| candlestick_a / b / c | 1039–1079; 1168–1214; 1048–1090 | 1041/1048; 1189; 1064 stems | ≤11 | pass |
| crystal_ball | 1095–1165 (centre 1130) | 1104–1165 | ≤9 | pass |
| table_lantern | ≈1180–1250 × 512–628 | 1197–1256 × 508–625 | centre −12 | pass |
| hoop_right (built ring) | 1190–1240 × 365–451 | 1183–1240 × 360–437 | ≤14 | pass |
| birdcage_hanging_right | 956–999 × 344–399 | 950–991 × 351–390 | ≤10 | box pass, hidden in render |
| crate_stage_left | 517–540 × 423–445 | 494–516 × 424–447 | +23 right | pass edge |
| pulley_right | block 1031–1033 × 340–370 | 1060–1085 × 332–374 | −30…−52 | FAIL B3-15 |
| floor_lantern | 1072–1108 × 513–558 | separate by post | inside ladder | FAIL B3-08 |
| box_on_stand | none | 1090–1158 × 436–533 | missing | FAIL M2-16 |
| workbench_right | 942–1053 × 449–534 | 898–993 × 481–532 | +44/−32/+60 | FAIL B3-08 |
| vanishing_cabinet | 881–918 × 376–487 | 832–906 × 365–518 | +49; width 37 vs 74 | FAIL B3-08 |
| ladder_right_b | 1070–1144 × 402–560 | 1129–1190 × 372–555 | −59/+30 | FAIL B3-08 |
| frames_right_b | 968–994 × 432–506 | 1038–1085 × 370–500 | wrong place | FAIL B3-08 |
| side_table | 851–884 × 435–473 | 790–852 × 455–520 | +52 left | FAIL B3-08 |
| frames_left | 184–226 × 477–597 | ≈98–162 × 455–560 | +60…+85 | FAIL B3-08 |
| trunk_d | −49–107 × 478–667 | 0–70 × 488–612 | +37/+55 | FAIL B3-08 |
| rolled_poles_left | 379–428 × 361–479 | ≈444–470 × 383–499 | ≈−40…−60 | FAIL B3-08 |
| post_ladle_left | 417–424 × 359–378 | 365–376 × 374–417 | +52 | FAIL B3-08 |
| post_rope_left | 411–430 × 385–404 | 381–400 × 372–426 | +30 | FAIL/edge |
| cape_rack | 169–317 × 363–627 | 195–298 × 360–625 | left −26; width 148 vs 103 | FAIL B3-08 |
| wall_shelf_right_a | 924–967 × 366–494 | 941–988 × 395–452 | top −29 | edge FAIL |
| wall_shelf_left_a | 139–218 × 371–545 | ≈112–205 × 385–545 | left +27 | edge |
| chair_left | 441–470 × 432–482 | 471–505 × 452–507 | left −30 | edge FAIL |
| workbench_left | 293–418 × 461–575 | 310–424 × 452–586 | ≤17 | pass |
| trunk stack a/b/c, suitcase_a | see section 2 | 0–195 × 536–720; 141–238 × 639–720 | ≤18 top | pass |
| prop_table / arch_lantern | 396–437 × 438–487; 408–428 × 411–440 | 413–461 × 447–520; 416–442 × 407–447 | ≤33 / ≤14 | pass |
| diamond_box | 784–804 × 404–471 | 763–806 × 431–466 | top −27 | edge |
| entrance_chest_table | 1160–1263 × 480–588 | 1160–1280+ × 475–590 | ≤15 | pass box; contents/merge open |
| birdcage_hanging_left_entrance / left_mid | 99–162 × 303–375; 322–359 × 345–394 | ≈104–155 × 303–374; 325–362 × 341–395 | ≤12 | box pass |

---

## 6. Trace check — plan ids → layout ids → builder handlers

- Layout: 107 items; builder builds all 107 (assert in `build_items` passes; 14 renders exist) and raises on an unknown layout id.
- Plan item table: 110 rows; 9 combined rows expand correctly through the expansion table to layout ids (`stage_spotlight_left/right`, `candlestick_a/b/c`, `trunk_a/b/c`, `trunk_e/f`, `trunk_h/i`, `door_lantern_left/right`, `workbench_left/right` kettles via `workbench_kettles`, `bench_tools_left/right`, `table_beads`/`table_key`). **14 plan ids have no layout entry and no layout-driven handler** (list in B3-05). No layout-only ids. Dead builder handlers: `backdrops_room_bundle`, `post_ring`.
- Structural ids: S01–S23, S25 present (24 rows; no S24 by design); S06 has an empty cell; S08 is broken into 9 cells by pipe characters. Joint straps, girder blocks/straps have no ids in the plan registry.
- Handler vs plan contradictions: `crate*` body `canvas` vs dark wood / grey-green chest; `trunk_d` `trunk_dark` vs dark brown-black; `trunk_e/f` `trunk_red` vs dark/brown; `wall_shelf*` `iron` vs grey steel and 12/15/14 random contents vs 6/7/6; `workbench_*` hard-coded clutter 8 vs 10 and collisions; `vanishing_cabinet` 6 curios vs 8; `entrance_chest_table` merged, 0 contents; `chains_left*`/`hooks_wall*` random chains, no padlocks; `hoop*` ignores layout size; `birdcage_hanging_*` follows drop from layout but sizes are not built extents; `backdrops_bundle` builds square beams leaning away from the post; `shell_doors` single slab + semicircle + 3 bands; `shell_roof` rectangular holes + 4 rafters; `shell_curtains` side drape z 0.25–3.25; `crate_stage_left` built by `crate` handler; `pier_lantern` bracket arm direction.

---

## Verdict

**FAIL — cycle 5, round 3 is not closed.** Open findings: **15 BLOCKER entries**, **8 MAJOR groups**, **17 MINOR groups**; plus the section-0 sweep: **35 missing rows / 127 missing pieces or details**. Round gates still fail: inventory diff 1460 findings (unchanged 10:51); projection report still has concept y = None (unchanged 10:52); the plan's hero item-box table is a stale pre-fix snapshot; the hero camera still clips the near truss (recorded open is not a pass); no golden-hour state.

What round 3 did land (verified on the fresh 14:04–15 renders): the double-chord S23 girder with 11 spacer blocks per bay per side and the rebuilt diagonal 5-bolt tie strap, wrap strap, 2×2 post bracket, plate strap, king strap and block straps; repaired S10/S12/S23/S25 rows; moved right crate (855–933 × 526–597 vs concept 857–950 × 528–605), left crates (crate_left_2/3 within 13 px), candlestick_c (+5), table_lantern (−12), right hoop ring (≤14 px, banded), stage-top chest position (+23), levitation box as a six-leg console sideboard; grey steel 4-board shelf geometry with deterministic seeds; curtain heading strip and tiebacks at z 1.72/1.52; right cage body lowered to its concept box (but hidden in the render); camera vertical-fit finding recorded; all 14 renders regenerated and current.

Top remaining blockers: the unrun review gates and stale tool tables (B3-01), the clipped hero camera vertical framing (B3-02), remaining 0.85-era contradictions (B3-03), joint hardware place rows/counts/faces/fittings (B3-04), cluster child rows and counts 19 vs 41 etc. (B3-05), draped paths (B3-06), the 35-row missing sweep (B3-07), the right/left-wall item-box and depth-order failures (B3-08), the backdrops bundle leaning on air (B3-09), doors/roof/arches (B3-10), missing structural members and brace/wall-top errors (B3-11), the absent golden-hour state (B3-12), builder material-class and contact failures (B3-13), plan self-contradictions (B3-14) and the floating pulley (B3-15). The review continues to round 4 with a changed angle (inventory diff re-run and projection tool report as the entry gate, per-cell census against the full six-picture set, and a back/side box check).
