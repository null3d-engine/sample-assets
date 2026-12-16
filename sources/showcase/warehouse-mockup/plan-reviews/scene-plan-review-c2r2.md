# Scene plan review — cycle 2, round 2 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle-2 round-2 revision), checked
against the six accepted pictures with blue-brightened, grid-annotated crops
and computed geometry.

Verdict: **not signed — 1 BLOCKER, 3 MAJOR, ~14 MINOR.**
The c2r1 BLOCKER (low walls / 46.2° roof / post-to-post ties) and the four
c2r1 MAJORs (S23 girder, tabletop items, backdrop roll radii, shelf flushness)
are fixed in themselves — but the new post-to-post tie-beam span left four
hanging birdcages and the pulley anchored to a tie beam that no longer exists
at their x positions, and the new S23 upper chord collides with the s = 0.9
purlin and sits above the outer rafter underside.

---

## BLOCKER

### B1. Birdcage and pulley anchors refer to tie beams that no longer exist at x ±6.3..6.8 (anchors now float above the roof plane)
- **Pictures / regions:** `a-golden-hour.png` upper left/right and
  `side-wall-right.png` / `side-wall-left-v2.png` upper (cages and pulley hang
  from roof timbers near the walls / post).
- **Contradiction:** B1 of c2r1 revised S07 to **post-to-post only x -4.8 to
  +4.8**, and the roof now descends to z 2.91 at x ±7. The plan still keeps:
  - `birdcage_left_a/b/right_a/right_b`: anchors "on tie beam underside z
    4.95" at (6.55, 2.8), (6.5, -2.8), (-6.3, 2.8), (-6.5, 8.4) — all outside
    x ±4.8. At those x the roof plane is z = 2.91 + (7 - |x|)/7 * 7.29 =
    **3.38 m at x 6.55, 3.43 at 6.5, 3.64 at 6.3**; the stated anchor z 4.95 is
    1.3-1.6 m **above the roof surface**, attached to nothing. Drops 1.15-1.65
    also put cage tops at 3.3-3.8, above the available rafter underside, and
    three of the cages (left_a at x 6.35-6.75, left_b at 6.3-6.7, right_a at
    -6.5..-6.1) overlap the new S23 upper chord zone (x ±6.35, z 3.42-3.68).
  - `pulley_right`: (-6.8, 2.8, 4.95) "from tie beam underside, block z~3.7,
    hook z~2.7" — roof at x=-6.8 is z 3.12, so the rope top (4.95) and the
    block (z~3.57-3.89) sit 0.5-1.8 m above the roof plane, outside the
    building, attached to nothing (the stated rope x -6.66..-6.60 sits in the
    free channel between the S04 lower chord x <= -6.72 and the S23 upper
    chord x >= -6.48, so the rope line itself is clear; the anchor and block
    are not).
- **Fix:** Re-anchor all five items to real members with recomputed drops:
  cages at y = ±2.8 and 8.4 are on truss lines -> hang from the underside of
  the **outer principal rafter** overhead (roof plane minus ~0.19 m half
  rafter depth: z ~3.19 at x 6.55, ~3.24 at x 6.5, ~3.45 at x 6.3), e.g.
  left_a anchor (6.55, 2.8, 3.19) drop ~0.24 (cage top 2.95, bottom 2.33,
  above cape rack 1.9); left_b (6.5, -2.8, 3.24) drop ~0.35; right_a
  (-6.3, 2.8, 3.45) drop ~0.40 (top 3.05, clear below S23 chord 3.42);
  right_b (-6.5, 8.4, 3.24) drop ~0.30 (top 2.94, bottom 2.32, clear of hooks
  z 2.0); or hang from S23 upper chord at x ±6.35 if x moved to match.
  `pulley_right`: hang from a real member under the roof and clear of post
  (-4.98..-4.62), roll bundle (tops reach x ~-5.0 at z 2.4-2.7) and cage
  right_a, e.g., from the outer principal rafter at y = 2.8 at x ~-5.6 (roof
  plane z 4.37, rafter underside ~4.18), block z ~3.3-3.5, hook z ~2.5-2.7
  with rope drops clear of the roll surfaces (or shift to y = 3.2 beside the
  rolls / a bracket off the post), recompute block/hook z and the rope x;
  verify rope clearance to S04/S23 chords and the birdcage. Update item rows,
  pose schedule and any lighting refs.

---

## MAJOR

### M1. S23 upper chord collides with purlin s = 0.9 and sits above the outer rafter underside
- **Pictures / regions:** `side-wall-right.png` (`swr_vbrace`,
  `swr_zoomcol`), `side-wall-left-v2.png` (`swl_beams`), roof slope above the
  low wall.
- **Contradiction:** S23 puts the upper chord at x = ±6.35, z 3.55 (spans
  3.42-3.68), full length y -14..+14. S12 puts a purlin at s = 0.9 ->
  x = 6.377, z = 3.44 (spans 3.37-3.51), full length y -14..+14: the two
  members occupy the same line (x 6.31-6.45 vs 6.22-6.48; z overlap
  3.42-3.51) along the whole hall. Also the roof plane at x = 6.35 is
  z = 2.91 + (0.65/7)*7.29 = 3.587; the outer principal rafter (0.22 x 0.26)
  underside is ~3.40 there, so chord top 3.68 pokes ~0.28 m through the
  rafter and roof deck. S12's -0.12 offset is also too small for 46.2 deg
  rafters (principal rafter vertical depth ~0.38, common ~0.20), so purlins
  cut into rafters.
- **Fix:** Drop the s = 0.9 purlin (let the S23 upper chord be the lowest
  outer longitudinal member bearing the roof) or separate them vertically;
  set S23 upper chord centre below the outer rafter underside (z ~3.20-3.27
  at x 6.35, section 0.26 -> top ~3.33-3.40), re-derive the king stud / Y
  brace heights between lower chord (S04 top) and the upper chord underside;
  re-seat purlins under rafters (centre ~roof plane minus 0.20-0.27 for
  common/principal rafters) at s 4.4 and 6.2 and check against the window
  band (still clear).

### M2. S04 / S23 lower chord seating contradicts wall top and wall face; rafter feet miss the plate
- **Pictures / regions:** `side-wall-right.png` (`swr_vbrace`: chords sit on
  the wall top/in front of the brick face), `gh_leftwalltop`.
- **Contradiction:** S02 walls end at z 2.91; S04/S23 lower chord is 0.26 m
  deep centred at z 2.91 -> spans 2.78-3.04, i.e. half let into the wall top
  (not "borne by brick wall tops"); at x = ±6.85 it spans 6.72-6.98, leaving
  a 2 cm open gap to the inner wall face x = 7.0 and not overhanging the wall
  top (wall body is 7.0-7.5) — with no corbel/bracket stated it floats. S08
  rafter feet at (±7, 2.91) sit just past the plate edge (6.98) and at plate
  mid-depth; S23 stud bottom "z 2.91" is inside the chord not on its top
  (3.04); Y brace top "upper chord" endpoints should quote underside.
- **Fix:** State one consistent seating: either wall top at 2.91 with plate
  sitting ON it (centre z 3.04, spans x 6.90..7.16 over the wall top, inner
  face 10 cm overhanging into the room as in `swr_vbrace`) or plate let into
  a wall-top notch (state notch depth) with its inner face flush to x 7.0
  (centre 6.87); align rafter feet to bear on the plate top, stud bottom on
  chord top, Y-brace ends under upper chord; update S02/S04/S08/S23 z/x
  values and recheck clearance to wall shelves (top 2.2) and frames
  (top 1.24).

### M3. New S23/S04 members clash with existing wall-mounted items
- **Pictures / regions:** `side-wall-right.png` middle (hoop above bench),
  `gh far right` (entrance hoop), wall pilasters.
- **Contradiction:**
  - `hoop_right` and `hoop_entrance` at z 2.6, diameter 0.55 -> top z 2.875;
    the new lower chord (S04/S23) occupies z 2.78-3.04 at x ±6.72-6.98, y full
    length: hoop tops overlap the chord by ~0.10 m.
  - S25 pilasters (height 2.91, 0.15 deep to x ±6.85) overlap the plate zone
    (z 2.78-2.91) at every truss line.
- **Fix:** Lower `hoop_right` and `hoop_entrance` to z ~2.40-2.45 (top
  2.675-2.725, clear of chord bottom 2.78) — keep above bench/crates — or
  move chord placement per M2; stop S25 pilasters at z 2.78 (under the chord)
  or notch the chord around them; clear pulley per B1.

---

## MINOR

1. **Stale lighting-table coordinates.** E3 still gives stage spotlights at
   (3.0, -10.2, 2.0)/(-3.0, -10.2, 2.0); item rows and pose schedule now put
   the tripods at (+/-2.5, -10.0, 0.55). E8 (pier lantern) still says
   (4.55, 2.8, 2.55) while the item row is (4.47, 2.8, 2.55). Update E3/E8 to
   match the item rows and pose schedule.
2. **Outward brace angle and end height (S06).** Endpoints post z 3.30 ->
   (x +/-6.10, z 3.85): rise 0.55 over run 1.30 = 22.9 deg, not "13.5 deg";
   and z 3.85 is the roof plane/rafter centre line at x 6.10 (roof plane
   3.85) — the rafter underside there is ~3.66. Set the end on the rafter
   underside (z ~3.66, rise 0.36, ~15.5 deg) and correct the angle note;
   confirm clear of S23 upper chord in x (end 6.10 vs chord face 6.22).
3. **S22 top vs tie beam underside.** S22 centred z 4.80 with 0.26 section
   spans 4.67-4.93, i.e. 2 cm gap to tie beam bottom 4.95 though the row says
   "top 4.95". Use z 4.82 or state a 2 cm shim/packing.
4. **Post head vs principal rafter.** Post top is z 5.2 while the rafter
   centre line passes through (±4.8, 5.2); the square post head (0.36) and
   the 0.22 x 0.26 rafter overlap unless notched. State a seat/lap cut (post
   top cut to rafter underside ~5.07 or rafter notched over post head).
5. **Backdrops per-roll contact claim optimistic.** With base axes
   x -5.67..-5.59, heights 2.45-2.72 and radii 0.09-0.115 at 11 deg, only the
   outer/room-most roll(s) reach x ~ -4.98 (+/-0.02); the other rolls' outer
   surfaces stop 0.02-0.12 m short of the post face and rest on each other.
   State per-roll contacts (outer roll -> post face; inner rolls -> next roll)
   rather than "outer roll surfaces reach post face at z 2.4-2.7" for the
   whole bundle.
6. **Frames tolerance slightly exceeded.** `frames_right` (1.25 m) at base
   -6.84 and 8.5 deg reaches x -7.025..-7.027, i.e. 2.5-2.7 cm past the wall
   (0.5-0.7 cm beyond the declared +/-0.02 tolerance). Use 8.25 deg or base
   -6.825 for the 1.25 m frame; others are within tolerance (1.05 m reaches
   6.995, 1.10 m 7.003, 1.15 m 7.010).
7. **Spotlight foot front overhang.** Tripods at (+/-2.5, -10.0, 0.55) radius
   0.42 reach y -9.58, 2 cm past the stage front edge (y -9.6) and graze the
   stair upper block corner (x 2.08-2.45, y -9.6..-9.58) by ~2 cm; nudge y to
   -10.05 (feet y -10.47..-9.63) and state the 0.03+ clearance.
8. **S12 purlin offset.** With 46.2 deg pitch, -0.12 below the roof plane
   leaves purlins inside common/principal rafters (vertical depths ~0.20 and
   ~0.38); seat purlins under rafters (offset ~0.20-0.27) and recheck top of
   purlin vs deck.
9. **`pier_lantern` bracket length.** Bracket length 0.26 from the post face
   x 4.62 ends at x 4.36, while the lantern top ring/centre is at x 4.47 (the
   arm extends 0.11 m beyond the hanging point). State the hook position at
   x 4.47 or shorten the arm to 0.15.
10. **S18 curtain rail provenance.** Rail is now described in S18, but the
    provenance table still lists only curtains/valance/tie-backs; add the rail
    and new members S22, S23, S25 to provenance rows with registry/model ids.
11. **Q6 / conflict-table crate coordinate.** Q6 still reads "(-4.2,2.3)";
    row, conflict table and rope coil use (-4.15, 2.05). Wording only.
12. **`spec.md` envelope sync.** Once Q0 is ruled, `spec.md` still states
    eaves 5.2 / pitch 35.5; update it after the owner answers Q0.
13. **`S02`/`S03` gable height wording.** S03 "rectangular z 0 to 2.91 plus
    triangular 2.91 to 10.2" is consistent; note the side-wall top (2.91)
    continues under the gable corners.
14. **S23 chord section vs picture.** In `swr_vbrace` the two chords appear
    ~0.5-0.7 m apart with one king stud + Y braces per bay, matching S23;
    record that S23 upper/lower chord spacing 0.64 matches.

---

## Verified correct in this revision

- **B1 (c2r1) geometry:** walls z 0-2.91; roof through post heads (±4.8, 5.2)
  to low eaves (±7, 2.91), pitch 46.2 deg, slope 10.11; tie beams post-to-post
  (-4.8..4.8); S15 windows s 1.45-3.65 -> z 3.96-5.54, x 6.00-4.48 straddling
  the post head; S12 purlins s 4.4/6.2 z 5.97/7.27 correct formula (s 0.9
  clashes as M1); Q0 records the envelope conflict with the owner's old
  spec.
- **M1 (c2r1):** S23 braced eaves girder added (two chords, king stud + two Y
  braces per bay at y -11.2..+11.2, 5 panels per side); fixes needed in M1-M3
  above.
- **M2 (c2r1):** all fortune-table items now inside r <= 0.475: candle a
  r 0.365+0.055=0.42; candle b 0.34+0.055=0.40; candle c 0.406+0.055=0.461;
  lantern 0.35+0.12=0.47; cards centred (-2.75, 10.25) within 0.40; crystal
  0.158. No overlaps among them (nearest: crystal-candle a 0.206 > 0.195).
- **M3 (c2r1):** backdrops base (-5.59, 2.5), radii 0.09-0.115: outer roll
  surface reaches -4.98 at z ~2.4-2.7 without post penetration, base edges
  clear post base block by >0.4 (minor 5 on per-roll claim).
- **M4 (c2r1):** shelf positions 6.985/-6.985 with back faces flush at
  +/-7.0 (occupancy 6.55..7.0 / -7.0..-6.55); left_a clears bench back 6.375
  by 0.175; right shelf clears backdrops/lantern.
- **Minors (c2r1) fixed:** spotlight positions and drape clearance 0.03;
  workbench_lamp unified at (-6.05, 0.04, 0.92) in clear gap; pier lantern
  x 4.47 with 0.01 gap; post_rope loops 3 cm proud (±4.59); rail standoff
  wording; frames base ±6.84 tolerance ±0.02; floor clutter bounds
  4.69/-5.29; S18 curtain rail member; pulley edge gap 0.10; figure exception
  noted; S25 pilasters; negative findings recorded.
- **`ladder_left` pose** remains correct (width along wall, both upper rail
  ends flush at x 7.0 z 2.46, y -4.76/-4.34).
