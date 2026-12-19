# Scene plan review — cycle 2, round 4 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle-2 round-4 revision), checked
against the six accepted pictures, the concept crops, and the mock-up
(`layout.json`, `build_mockup.py`).

Verdict: **not signed — 1 MAJOR, 2 MINOR.**
All c2r3 findings are fixed as written and verified by computation (rafter
spacing now flanks every window; birdcage_right_a and the builder cage datum
agree with the plan; wording, pilaster, recess, layout and provenance items
are corrected). One support contact remains wrong by the plan's own numbers:
the purlins sit 4.9 cm below the common rafters they are said to carry.

---

## Verified fixed from c2r3 (numbers recomputed)

- **M1 (c2r3) — common rafters vs roof windows.** Offsets ±0.90 and ±1.75
  from bay centre -> fractions (2.8-1.75)/5.6 = 0.1875, (2.8-0.90)/5.6 =
  0.3393, 0.6607, 0.8125, matching S13 and `build_mockup.py`. Inner rafter
  face 0.90-0.055 = 0.845 -> 0.245 clear of the ±0.6 window opening; outer
  face 2.8-1.75-0.055 = 0.995 clear of the truss line. Y braces at bay
  centre ±0.70 (face ±0.78) leave 0.065 to the inner rafter face 0.845.
  No rafter crosses glazing. Fixed.
- **Minor 1 — birdcage_right_a.** Moved to (-6.62, 2.8, 3.118), drop 0.30;
  all four cages at |x| 6.62, extremes |x| ≤ 6.83 clear of the S04 inner face
  6.87 by 0.04 and of the S23 chord face 6.55 (chain) by 0.07; wall gap 0.17;
  right_a vs wall_shelf_right_a y gap 0.04; right_b vs hooks_wall_right y gap
  0.04; plan tops/bottoms unchanged (2.878-2.258, 2.818-2.198). Fixed.
- **Minor 2 — spotlight stair corner.** Row and pose schedule now state 0.03
  foot-edge clearance, 0.45 centre to corner (matches sqrt(0.05^2+0.45^2) -
  0.42 = 0.033). Fixed.
- **Minor 3 — S25 pilasters.** Interruptions at chains_left (y 2.8 crossing),
  chains_left_b and chains_right_b (y 8.4 crossing) and wall_shelf_left_a
  corner (y 0.05..0.175), with peg extension 0.16 or depth 0.07 option; still
  omitted from the flat mock-up. Fixed.
- **Minor 4 — builder hanging-cage datum.** `cage_top = -drop - 0.26`, dome
  top = cage_top + 0.26 = -drop; chain spans 0 to -(drop+0.24) ending at the
  hanging ring torus cage_top + 0.02; bottom ring at cage_top - 0.36 =
  -drop - 0.62. For left_a (anchor 3.118, drop 0.24): dome top 2.878, bottom
  2.258, no rafter penetration. Builder and plan contacts now match. Fixed.
- **Minor 5:** `layout.json` `hall.eaves` removed; `wall_top` 2.91 remains.
- **Minor 6:** S23 "vertical centre spacing 0.69 m (centre-to-centre 0.90 m)"
  (sqrt(0.58^2+0.69^2) = 0.90). Fixed.
- **Minor 7:** pulley wording now 0.20 clear of brace face y 2.88 and 0.17
  clear of post face y 2.98 (3.15 - 2.98 = 0.17). Fixed.
- **Minor 8:** S21 recess depth 0.14 (>= rebate 0.13), rebate in solid brick
  only, S04 continuous and bridging recess openings at y -11.2 and y 0.2.
  Fixed.
- **Minor 9:** provenance split: S01-S03 -> shell_floor, shell_walls; S04 ->
  shell_trusses. Fixed.

---

## MAJOR

### M1. Purlins sit 4.9 cm below the common rafters they are stated to carry (S12 vs S13 and section 2)
- **Pictures / regions:** roof slope underside in `a-golden-hour.png` and
  `side-wall-left-v2.png` (`swl_beams2`), `view-back.png` upper: common
  rafters rest directly on the purlins and ridge.
- **Contradiction:**
  - Section 2 line "common rafters bear on purlins and ridge" and S13 support
    column "on purlins and ridge".
  - S12 places purlins at centre z = 2.91 + 0.7215 s - 0.22, 0.14 deep:
    top = roof plane - 0.15. Common rafters S13 are 0.11 x 0.14, vertical
    depth 0.20, underside = roof plane - 0.101. Gap = 0.049 m at both
    purlins (s 4.4, z 5.86 and s 6.2, z 7.16): S12 itself says "0.049 clear
    below common rafter undersides". The purlins are housed 0.038 into the
    principal rafters at truss lines but touch no common rafter anywhere;
    each common rafter has mid-span bearing only at the ridge and at the
    eaves (S23 upper chord top 3.41 flush under rafter underside 3.412), not
    on the purlins. `build_mockup.py` uses the same -0.22 offset.
- **Fix:** Lower the purlins so their top is flush with the common rafter
  underside: purlin top = roof plane - 0.101 -> centre = roof plane - 0.171
  (change the formula offset from -0.22 to -0.171). Then:
  - s = 4.4: centre z = 5.914 (spans 5.844..5.984); s = 6.2: centre z =
    7.212 (spans 7.142..7.282);
  - purlin top plane -0.101 = common rafter underside -> bears on both
    common and principal rafters;
  - housing into principal rafters = 0.188 - 0.101 = 0.087 (23% of the 0.375
    depth, comparable to the S23 upper-chord housing 0.085); update the
    "housed 0.038 / 0.049 clear" wording in S12 to "top flush under common
    rafters (plane - 0.101) and housed 0.087 into principal rafters";
  - update the builder purlin z formula (`- 0.22` -> `- 0.171`);
  - window clearance unchanged (purlins at x 3.95 and 2.71, outside the
    window band x 4.48..6.00).
  If instead the 0.049 clear gap is intended (purlins as truss braces only),
  then S13/section 2 must say common rafters are carried by the S23 upper
  chord and the ridge only and the purlins carry nothing; the first fix is
  the cleaner one.

---

## MINOR

1. **S13 underside height at x 6.42.** S13 says "underside plane - 0.101
   (3.43 at x 6.42)". Roof plane at x 6.42 is 10.20 - 1.0414*6.42 = 3.514;
   underside = 3.514 - 0.101 = **3.413** (S23 row already says 3.412). Change
   3.43 to 3.41.
2. **S23 row birdcage top range.** After moving birdcage_right_a, cage tops
   are 2.818-2.878, not "2.76-2.88"; update the range in S23 (cosmetic, other
   statements in S23 remain correct: clear of hoops 2.425, shelves 2.2, hook
   rails 2.4, frames 1.24, windows x 4.48..6.00).

---

## Notes

- No BLOCKER. Structure, openings, contacts and the mock-up now agree except
  the purlin bearing height above. Roof windows are clear of rafters, the
  eaves girder and purlins; hanging cages, pulley, hoops, wall plate, post
  seats, spotlights and frames all check out numerically against the plan
  rows and `build_mockup.py` / `layout.json`.
- Once the S12 offset is changed to -0.171 in plan and builder, re-check the
  purlin-to-window and purlin-to-principal-rafter figures above; no other
  member needs to move. Then this cycle can be signed.
