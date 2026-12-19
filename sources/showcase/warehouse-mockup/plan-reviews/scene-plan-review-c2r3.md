# Scene plan review — cycle 2, round 3 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle-2 round-3 revision), checked
against the six accepted pictures, the concept crops, and the mock-up
(`layout.json`, `build_mockup.py`; fresh renders in `mockup/renders`).

Verdict: **not signed — 1 MAJOR, 9 MINOR.**
All c2r2 findings are fixed as written and verified by computation. One
remaining opening/structure clash was found in the roof: the common-rafter
spacing implied by S13 and used in the mock-up builder puts two rafters inside
every roof window opening. The rest are small contacts/wording items.

---

## Verified fixed from c2r2 (numbers recomputed)

- **B1 (c2r2) — birdcage and pulley anchors.**
  - Rafter underside `z_u(x) = 10.012 - 1.0414|x|`: 3.118 at x 6.62, 3.035 at
    x 6.70 — matches S08's formula (rafter centre line 10.20 - 1.0414|x| minus
    half vertical depth 0.188).
  - Drops give plan cage tops/bottoms exactly: left_a 3.118-0.24 = 2.878
    (bottom 2.258); left_b/right_b 2.818/2.198; right_a 2.755/2.135.
  - Chains at x 6.62/-6.70/-6.62 clear the S23 upper chord face ±6.55 by
    0.07/0.15/0.07; cage tops clear chord bottom 3.15 by ≥ 0.27; y gaps to
    hooks_wall_right (8.65..9.15) and wall_shelf_right_a (3.05..4.35) are
    0.04; cape rack top 1.9 clear below cage bottoms ≥ 2.13; clear of the
    outward brace (min brace z 3.30, cage x ≥ 6.41 exceeds brace end 6.10).
  - `pulley_right` at (-4.8, 3.15, 4.69) sits on the S22 underside (S22 spans
    4.69..4.95); block y 3.08..3.22 is 0.10 clear of post face y 2.98, 0.15
    clear of roll bundle y ≤ 2.93, 0.20 clear of brace face y 2.88, block
    x -4.9..-4.7 inside S22 x -4.93..-4.67; hooked at z 2.61 clear of crate
    top 0.50 and post base. Fixed.
- **M1 (c2r2) — S23 / purlin / rafter clash.** s = 0.9 purlin removed. Upper
  chord x ±6.42 (6.29..6.55), z 3.28 (3.15..3.41); roof plane at x 6.42 is
  3.514, common-rafter underside 3.413 = chord top 3.41 (flush), principal
  rafter underside 3.325 (housed 0.085). Strut: 0.58 run, 0.43 rise, length
  0.722, 36.6 deg — correct. Purlins s 4.4/6.2 centre z 5.865/7.163 (spans
  5.79..5.93 / 7.09..7.23); top at plane -0.15, 0.038 housed into principal
  rafter underside (-0.188) and 0.049 clear of common underside (-0.101) —
  consistent. Outward brace end (6.10, 3.66) = roof plane 3.85 minus 0.188,
  0.19 clear of chord face 6.29; rise 0.36/1.30 = 15.5 deg — fixed.
- **M2 (c2r2) — wall plate seating.** Rebate x 7.0..7.13, z 2.46..2.72;
  plate x 6.87..7.13, z 2.46..2.72, top 2.72; rafter underside at x 7.0 is
  2.722 (flush); birdsmouth depth 2.858-2.72 = 0.138 = 36% of 0.375; post
  seat 5.20 at x 4.62 (underside 5.201) to 4.83 at x 4.98 (underside 4.826).
  Fixed.
- **M3 (c2r2) — clashes.** Hoops z 2.15 -> top 2.425, 0.035 below chord
  bottom 2.46; S25 pilasters stopped at z 2.46; pulley ropes clear. Fixed
  (pilaster-to-fixture detail remains as minor 3 below).
- **Minors (c2r2):** E3 (tripods ±2.5,-10.05; heads ±2.23,-10.18,1.97
  consistent with 0.3 m offset toward aim) and E8 (4.47) updated; S22 z 4.82
  (4.69..4.95 flush under tie beam 4.95); backdrops per-roll contact wording
  corrected (outer roll touches, inner 0.02-0.12 short); `frames_right` base
  -6.825 -> top reach 6.825 + 1.25 sin 8.5 = 7.010 (within ±0.02); spotlights
  y -10.05 -> feet y -10.47..-9.63 (0.03 clear of stage front; see minor 2);
  `pier_lantern` arm 0.15; provenance rows added for S18 rail and S22/S23/S25;
  Q6 shows (-4.15, 2.05); `spec.md` synced to wall top 2.91, plate top 2.72,
  post heads 5.2, pitch 46.2 and slope 10.11; S02/S03 gable wording fixed.
- **Mock-up sync:** `build_mockup.py` builds S04 at x ±7.00 z 2.59, S22 at
  z 4.82, S23 upper chord x ±6.42 z 3.28, struts (7.00,2.72)->(6.42,3.15),
  Y braces, purlins only s 4.4/6.2, hoops at 2.15, pulley at (-4.8,3.15,4.69)
  and spotlights at ±2.5,-10.05; `layout.json` carries matching positions
  (cage anchors/drops, frames_right -6.825, pulley, hoops, shelves, hoops,
  lamp, pier lantern). Envelope variables use `wall_top` 2.91.

---

## MAJOR

### M1. Common rafters intrude into every roof window opening (S13/S15 and mock-up builder)
- **Pictures / regions:** roof slope in `a-golden-hour.png` and
  `side-wall-left-v2.png` (`swl_beams2`) and `view-back.png` upper: each roof
  window sits between rafters; no rafter crosses the glazing.
- **Contradiction:** S15 places 5 windows per slope, 1.2 m wide, centred at
  bay centres y = -11.2, -5.6, 0, +5.6, +11.2 (y span bay centre ± 0.6). S13
  says "4-5 per bay per slope" with no positions, and `build_mockup.py`
  (common rafters loop) puts 4 per bay at fractions 0.2, 0.4, 0.6, 0.8 of
  the 5.6 m bay — y offsets ±0.56 and ±1.68 from the bay centre. The rafters
  at ±0.56 (width 0.11 -> faces at 0.505..0.615) overlap each window opening
  (±0.6) by **0.095 m on both sides** across the full window height
  (s 1.45..3.65, x 6.00..4.48). Result: every 1.2 m opening is narrowed to
  1.01 m, an 11 cm rafter cuts into the window frame/glazing unit on both
  sides, and the 5 windows x 2 slopes x 2 rafters = 20 intrusions are visible
  in the fresh hero render (bright openings clipped at the long edges).
  S12's note "no member crosses window glazing" therefore fails for S13 and
  the mock-up.
- **Fix:** Specify rafter y positions in S13 clear of the window band
  (bay-centre |offset| >= 0.75 including half width), e.g. 4 per bay at
  bay-centre offsets ±0.90 and ±1.75 (fractions 0.161, 0.313, 0.687, 0.839 of
  the bay) or 5 at ±0.85, ±1.65 and one at ±2.5; change the builder's
  common-rafter fractions to match; add to S13 "clear of roof window openings
  (bay centre ±0.6), frame clearance >= 0.10". Check ridge end and purlins
  unchanged (purlins already sit at s 4.4/6.2, clear in x of the window band).

---

## MINOR

1. **`birdcage_right_a` wall-side bar grazes the S04 plate.** At x -6.70
   the cage extremes reach x -6.885 (bars r 0.185) / -6.90 (rings r 0.20),
   while the S04 inner face is x -6.87 over z 2.46..2.72. Wall clearance is
   0.09 as stated, but the wall-side bar sits 1.5 cm inside the plate face
   (ring envelope 4 cm) over the plate height. Move right_a to x -6.62
   (anchor z_u 3.118, drop 0.30 -> top 2.818, bottom 2.198) or x -6.64
   (z_u 3.097, drop 0.28 -> 2.817/2.197): then cage extreme is 0.04 clear of
   the plate face and the chain stays 0.07/0.09 clear of the S23 chord face
   6.55. (Not readable at judged cameras, but the contact statement is
   wrong.)
2. **Spotlight stair-corner clearance wording.** Tripod centre (+/-2.5,
   -10.05), foot radius 0.42; nearest stair corner (2.45, -9.6) is 0.453 m
   from the centre, so foot-edge clearance is **0.033 m**, not ">0.3 clear of
   the stair upper block corner". Geometric clearance is positive (feet do
   not touch the stair); correct the wording to "0.03 clear of the stair
   upper block corner (0.45 centre to corner)" in row and pose schedule.
3. **S25 pilasters vs wall fixtures when built in shell refinement.**
   Pilasters (0.15 proud to x ±6.85, z 0..2.46) at every truss line would
   intersect: `chains_left` rail y 2.5..3.9 (crosses y 2.8), `chains_left_b`
   y 7.9..9.3 (crosses y 8.4), `chains_right_b` y 8.15..9.45 (crosses
   y 8.4) — rails at x ±6.89..6.95, z 1.25..2.2 are inside the pilaster
   projection; and `wall_shelf_left_a` (y 0.05..1.55, x 6.55..7.0) overlaps
   the y = 0 pilaster region y 0.05..0.175. They are omitted from the flat
   mock-up, so nothing shows now; add a note to skip pilasters locally at
   shelves and rail crossings (extend the rail pegs to 0.16 proud there), or
   narrow the pilaster depth to 0.07.
4. **Mock-up hanging-cage builder datum differs from plan contacts.**
   `build_mockup.py` sets `cage_top = -drop` and draws the dome up to
   `cage_top + 0.26`: cages render 0.26 m higher than the plan's contact
   numbers (e.g., left_a bottom 2.523 vs plan 2.258), the dome overlaps the
   chain bottom, and for left_a (anchor 3.118, drop 0.24) the dome top
   reaches 3.118 - 0.24 + 0.26 = **3.138**, 0.02 m above the anchor
   (into the principal rafter underside 3.118; up to ~4 cm toward the wall
   side). Set `cage_top = -drop - 0.26` (dome top = anchor - drop, bottom
   -drop - 0.615 ~ plan bottom) or reduce drops by 0.26; then builder and
   plan agree and no rafter penetration occurs.
5. **`layout.json` legacy `hall.eaves = 5.2`.** Unused by the builder (which
   reads `wall_top` 2.91), but stale against the synced envelope; set to
   2.91 or remove.
6. **S23 spacing wording.** "centre spacing 0.69 m" is the vertical centre
   spacing (3.28 - 2.59); straight centre-to-centre distance is
   sqrt(0.58^2 + 0.69^2) = 0.90 m. Write "vertical centre spacing 0.69 m
   (centre-to-centre 0.90 m)".
7. **Pulley "hung 0.20 off the truss plane" wording.** y 3.15 is 0.35 from
   the truss centreline y 2.8 and 0.17 from the post face y 2.98; the 0.20
   figure is the clear gap to the brace face y 2.88. Say "0.20 clear of the
   brace face, 0.17 clear of the post face".
8. **Recess vs rebate at S21.** The S04 plate (z 2.46..2.72, x 6.87..7.13)
   passes across the top of the 2.9 m wall recesses (stage flanks y -11.2
   and right wall y 0.2) where the 0.13-deep rebate meets the recess cut.
   State the recess depth (>= 0.13) and that the rebate is cut in solid brick
   only, or that S04 bridges the recess opening in front of it.
9. **Provenance mock-up registry for S04.** S04 is built in `shell_trusses`
   (`build_mockup.py`: "wall plates ... post-line plates"), but the row
   "S01-S04 shell" lists `shell_floor, shell_walls`. Split S01-S03
   (`shell_floor`, `shell_walls`) from S04 (`shell_trusses`).

---

## Notes

- No BLOCKER remains. Structure both directions and every level is now
  complete and seated: rafters through notched post heads, tie beams
  post-to-post with the post-line plates, wall plate in the brick rebate,
  upper chord flush under common rafters and housed into principal rafters,
  purlins housed at the truss and clear of common rafters and windows, eaves
  girder struts/Y braces per bay, all four hanging cages and the pulley on
  real members with computed clearances.
- After M1 and minor 4 are fixed, re-render the two roof-side views and the
  hero top crop to confirm the rafters flank the windows.
