# Scene plan review — cycle 3, round 4 (independent adversarial)

Target: cycle-3 round-4 revision of
`concepts/warehouse/scene-plan.md`, `spec.md`, `layout.json`,
`build_mockup.py`, and the 14 refreshed renders (`mockup/renders/`, Dec 17
08:05). Checked against the accepted concepts, the updated skill rules
(one frame/plane formula, census per support, inventory before tier,
projection check, strict early stop).

Verdict: **no BLOCKER, no MAJOR; 4 MINOR remain.** The left resting cage
contact is fixed and the plan is geometrically consistent; two claimed text
fixes (S12 slope coordinates, Q6 aisle) were not actually written into the
file, the lighting table misses two mock-up wattages, and evening brightness
is still below the evening concept and below the cycle-2 build the owner
already called too dark. None of these is a structural or contact fault,
but the evening brightness is visible and the owner's feedback on it is not
yet met, so I cannot sign early.

---

## Verified fixed in this round

- **M1 (round 3): left resting cage contact.** `layout.json`
  `birdcage_resting` pos z = 0.50; builder resting base ring underside at
  local z 0. Verified in `afternoon_side_left.png` (crop 0-400, 150-650:
  brass cage now sits on top of trunk_g, brass-banded trunk directly under
  it, no gap); extents 0.50..1.12 match plan; right cage
  (`birdcage_resting_right` z 0.88 on trunk_i) still sits correctly in
  `afternoon_back.png`.
- **Lighting outputs.** Builder matches plan E4 460/960/960/840/640 W,
  E13 430, E14 640, E8 430 (light exists), E9 270, E12 130, E7 55,
  E6 35/330, exposure evening 1.62, afternoon 3.55. E14 lantern (drop 1.5)
  fully inside the hero frame in `evening_hero.png` (top centre ~ (556,80)).
- **Plan row 328** `birdcage_hanging_right` clearance wording synced to
  0.03 in plan, tallest roll 2.72 outside cage x range; tarot row 0.75 x
  0.50 footprint, corner radius 0.45 < 0.475.
- **Cameras/projection** unchanged and correct: hero 28 mm, target z 2.5,
  posts 263..1017 px = 58.9% vs concept 59.4%, horizon y 398 = 55%,
  curtain 528.9..751.1 = 17.4% vs 17.6%, curtain top/bottom 337/438 vs
  concept ~325/442; foreground clusters (trunk stack + suitcase bottom-left,
  fortune table with crystal ball, 3 candles and lantern bottom-right)
  match the concept composition in `afternoon_hero.png`.
- Afternoon lighting unchanged and correct (hero mean 53.5, back 60.1,
  sides 55.9/60.3; patches on right half; eaves closure, ridge cap, all
  structural bearings and contacts hold under the affine compression).

---

## MINOR

1. **Evening still darker than the evening concept and than the cycle-2
   build the owner called too dark.** Measured on the rebuilt renders:
   `evening_hero` mean **27.9**, p50 **17.3**, p90 66.0, dark pixels
   (<10/255) **32%**, <20 = 56%; `evening_back` 26.8 / 14.7 / dark 39%;
   `evening_side_left` 17.5; `evening_side_right` 23.0. Concept
   `evening-practicals-a2.png`: mean **33.4**, p50 **24.7**, p90 74.7,
   dark **27%**, <20 44%. Cycle-2 build that drew the "too dark" comment had
   hero mean 31.7 / p50 21.7, side_left 19.2, side_right 26.4 - the current
   render is lower on every measure. In `evening_hero.png` the left benches,
   cape rack, workbench_left and rear roof are near black while the right
   shelf and stage pools read; the concept shows all clusters readable in
   warm dim light. Raise evening exposure from 1.62 to ~1.80-1.85 (or
   raise E4/E8/E13/E14 powers another ~25%); target hero mean 32-35,
   p50 ~23-25, dark <10 ~25-27%, while keeping p99 below clip (~170-190).
   Re-render and re-measure all four evening views.
2. **Final-frame reference S12 slope coordinates were not corrected.**
   Line 48 still reads "s on 9.41 m slope = 3.88/5.55". As reported in
   round 3, those came from vertical drop including the 0.171 purlin offset;
   from the horizontal run the correct slope coordinates are
   s = (5.95-3.360)/cos50.8 = **4.10** (fraction 0.4353) and
   (5.95-2.301)/cos50.8 = **5.77** (fraction 0.6133) of 9.41. The x and z
   values in the same sentence (x +/-3.360/2.301, z 5.914/7.212) are right
   and match `build_mockup.py`; only the s parenthetical needs the edit.
3. **Q6 was not restated in final units.** Lines 571-572 still say the
   moved crate "stays outside reserved aisle x [-2,2]". The reserved aisle
   in the final frame is x [-1.4, 1.4] (base +/-1.647); the crate target
   -4.15 base = -3.53 final is clear of -1.4. Replace the bracket.
4. **Lighting table mock-up wattages incomplete for E5/E8.** E4 lists
   460-960 W, E13 430 W, E14 640 W, E9 270, E12 130, E7 55, E6 35/330, but
   E8 (pier lantern, left) and E5 (aisle_b lantern) rows omit their mock-up
   wattages (builder 430 W and 960 W). Add "430 W in mock-up" to E8 and
   "960 W in mock-up" to E5 for a complete 1:1 table.

---

## Other checks (no regressions)

- All 14 renders rebuilt (08:05): afternoon hero/back/sides/top_plan/
  cutaway/grey_hero unchanged in framing and lighting; evening back/sides/
  top/cutaway/grey updated; entrance lantern, right-post bracket lantern,
  pier lantern, floor lantern, table candles/lantern (now closer to the
  camera at (-2.15, 9.5)), workbench and floor lanterns all present and lit;
  hanging birdcages at left entrance (S23 chord), left mid (rafter) and
  right post-line plate (S22) with the 0.03 clearances; resting cages on
  trunk_g and trunk_i; post dressing (4 rope coils, ladle beside rope on
  left -2.8, single chain-ring on right 8.4); beam ropes; pulley; hoops;
  shelves; spotlights; curtains at z 0.55..3.30 with rail 3.42 and gable
  visible; entrance clusters and doors in back views.
- Accepted flat-albedo stand-in limits unchanged (flat brick colour, block
  furniture, flat backdrop boards, rectangular roof windows, no volumetric
  shafts/haze, grey scale figure only in grey pass).
