# Scene plan review — cycle 3, round 3 (independent adversarial)

Target: cycle-3 round-3 revision of
`concepts/warehouse/scene-plan.md`, synced `spec.md`, updated `layout.json`
/ `build_mockup.py`, and the 14 refreshed renders (`mockup/renders/`, built
Dec 17 08:01-08:03, hero 28 mm target z 2.5). Checked against the accepted
concepts and the updated skill rules (one frame/plane formula, census per
support, inventory before tier, projection check, strict early stop).

Verdict: **not signed — 1 MAJOR, 4 MINOR.** No BLOCKER.
The frame reference, hero camera/projection, post dressing, birdcages rows,
cluster inventories, right-post lantern and entrance lantern are all fixed
and verified. One mock-up contact fault from round 2 remains: the left
resting birdcage still floats 0.60 m above trunk_g because `layout.json`
still has z 1.1 after the builder was re-based to put the cage base at local
z 0. The rest are small numeric/lighting/doc items.

---

## Verified fixed in this revision

- **B1 (round 2): final-frame reference and section 1.**
  - Reference S12: x +/-3.360/2.301, z 5.914/7.212 (plane minus 0.171)
    matches `build_mockup.py` (base geometry + x_scale 0.85; z unchanged)
    and the final plane formula 10.20 - 1.2252|x| (6.084 at 3.360 ->
    5.913; 7.381 at 2.301 -> 7.210). (The parenthetical s values are wrong
    - see minor 3.)
  - Reference S13: y offsets kept +/-0.90/1.75 (fractions unchanged); y is
    not compressed. S15 z 3.96..5.54. Section 1 envelope/posts/stage now
    final-frame (11.9 m, walls +/-5.95, posts +/-4.08, 50.8 deg, 9.41 m,
    clear wall-to-post-face 2.02 m); Q0 rewritten; header aisle 2.02 m.
    `spec.md` synced. Good.
- **M1 (round 2): hero camera and projection.** `layout.json` hero lens 28,
  target (0,-9,2.5); README and plan camera note updated. Projection
  reproduces the table: posts 263.0..1017.0 px = 58.9% (concept 59.4%);
  horizon y 398 = 55% (concept ~395); curtain L/R 528.9..751.1 = 17.4%
  (concept 17.6%); curtain top/bottom 337/438 (concept ~325/442); trunk
  inner 167 (near edge ~203), suitcase inner 310, table inner 1002.
  `afternoon_hero.png` confirms: posts at ~263/1017, curtain ~525-755,
  top ~330/bottom ~437, gable visible above curtain, trunk stack/suitcase
  bottom-left, table with crystal ball, three candles and lantern
  bottom-right; stage size and vertical placement now close to
  `a-golden-hour.png`. Round-2 M1 fixed.
- **M2 (round 2): resting cage builder.** Builder resting branch now uses
  the hanging body (base ring underside local z 0, dome top 0.62). Right
  cage `birdcage_resting_right` at z 0.88 sits on trunk_i top z 0.88 -
  verified in `afternoon_back.png` (crop 300-500, 330-500: brass cage on top
  of the top trunk box, no gap/penetration); pose schedule has the
  `birdcage_resting_right` row (0.88..1.50). Left cage still misplaced -
  see M1 below.
- **Minors (round 2):** pose schedule stale values fixed (aisle final
  [-1.4,1.4] base +/-1.647; table centre (-2.15, 9.5); trunks (2.85, 9.0);
  entrance lantern drop 1.5; resting_right contact row); census id columns
  aligned (left cluster rows, entrance_chest_contents, right hook pieces);
  right hanging cage clearance restated as 0.03 in plan (schedule row;
  item row still has old wording - minor 4); tarot footprint 0.75 x 0.50,
  corner radius 0.45 < 0.475 (row + schedule); ridge cap lowered to
  z 10.22..10.36 overlapping deck apex 0.10-0.20 each side and contacting
  rafters; E14 drop 1.5/520 W, lantern at y~49-125 fully inside the hero
  frame in `evening_hero.png`.

---

## MAJOR

### M1. Left resting birdcage floats 0.60 m above trunk_g (`layout.json` z still 1.1)
- **Files / region:** `layout.json` `birdcage_resting` pos
  [5.85, 5.6, 1.1]; `build_mockup.py` resting branch base at local z 0;
  `afternoon_side_left.png` left third (crop 0-400, 150-650: brass cage
  hanging in mid-air above and behind the brass-banded trunk_g, clear gap
  to the trunk and wall); `afternoon_hero.png` left edge (cage at
  x 0-33, y 385-467 floating above the trunk stack/trunk_g);
  `evening_side_left.png` same.
- **Contradiction:** after the round-2 builder rewrite the resting cage
  base ring underside is at local z = 0, so its world bottom equals the
  layout z. `birdcage_resting` still has z **1.1** (round-2 value for the
  old offset geometry) while trunk_g top is z 0.50: bottom at 1.1 -> gap
  **0.60 m**; the cage top sits at 1.72 instead of the plan's 1.12. The
  plan contact row says "base ring -> trunk_g top z 0.50; cage extends
  0.50..1.12"; the round-2 note said layout z would be 0.50 for trunk_g,
  but only `birdcage_resting_right` (0.88) was changed. The right cage is
  correct; the left one visibly floats in hero, side-left and evening
  renders.
- **Fix:** set `layout.json` `birdcage_resting` pos z = **0.50**; re-render
  the 14 images and confirm the cage base sits on trunk_g top z 0.50
  (extents 0.50..1.12) in `afternoon_side_left.png`, `evening_side_left.png`
  and the left edge of the hero views. (No plan change needed.)

---

## MINOR

1. **Evening still below the evening concept brightness.** Measured on the
   rebuilt renders: `evening_hero` mean 23.8, p50 13.7, p90 56.0, dark
   pixels (<10/255) **38%**; `evening_back` mean 22.6, p50 11.3, dark 45%;
   `evening_side_left` 14.4; `evening_side_right` 19.3. Concept
   `evening-practicals-a2.png`: mean 33.4, p50 24.7, p90 74.7, dark 27%.
   Despite exposure 1.48 the mid-tones are still ~40% darker than the
   concept (the 28 mm pitch-up camera also brings more dark roof into the
   frame). Raise evening exposure to ~1.60-1.65 or lift E4/E13/E14 powers
   ~25-30% (keep highlights under clip: p99 is 190 now vs concept 127);
   target hero mean 32-35, p50 ~24, dark<10 ~25-27%.
2. **Q6 still quotes the base aisle.** Question 6 (line 572) says the moved
   crate "stays outside reserved aisle x [-2,2]"; the final reserved aisle
   is x [-1.4, 1.4] (base +/-1.647). Restate in final units (crate base
   -4.15 -> final -3.53, clear of -1.4).
3. **Final-frame reference S12 slope coordinates.** The parenthetical
   "s on 9.41 m slope = 3.88/5.55" was derived from vertical drop including
   the 0.171 offset below the roof plane. True slope coordinates (from the
   horizontal run from eaves, 5.95 - x_f): s = (5.95-3.360)/cos50.8 =
   **4.10** and (5.95-2.301)/cos50.8 = **5.77** (fractions 0.4353 and
   0.6133 of 9.41). x and z (5.914/7.212) are correct; fix the s numbers
   so the purlin row uses one consistent plane.
4. **Item row 328 still has the old clearance wording.** `birdcage_hanging_right`
   row says "bottom 2.72 clears roll tops 2.70 by 0.02"; the pose schedule
   row was updated to 0.03 in plan (tallest roll 2.72 outside cage x range),
   but the item row still states 2.70/0.02. Sync the item row to the
   schedule wording and add the same clearance note to the census row if
   desired.
---

## Other checks (no regressions)

- Structure/contacts carried from cycle 2 still hold under the affine
  compression and the lowered curtain: eaves closure, purlins flush under
  common rafters and housed into principal rafters, S23 chord under common
  rafters, rafters clear of roof windows (0.245 m half-window gap in y),
  wall plate, post-line plates, hoops below plate, shelves flush, ladder/
  poles/frames/backdrops lean contacts, birdcage hooks (left entrance on
  S23 chord at 6.30/6.9/3.15 with 0.04 shelf-face clearance; left mid on
  rafter; right on S22 at (-4.8, 2.38, 4.69) with 0.03 post-face clearance
  and roll clearance 0.03 in plan), pulley, floor lantern, pier lanterns
  (left and right meshes now present), table items inside top radius,
  stage spotlights clear of steps/drapes.
- Afternoon lighting unchanged and matches the concepts (means 53.6-60.3,
  patches on right half); all 14 renders rebuilt; side views still frame
  the wall clusters and stage/entrance ends from the compressed layout;
  top plans show the full hall with roof/trusses hidden; cutaways fine.
- Accepted flat-albedo stand-in limits unchanged (flat brick colour, block
  furniture, flat backdrop boards, rectangular roof windows, no volumetric
  shafts/haze).
