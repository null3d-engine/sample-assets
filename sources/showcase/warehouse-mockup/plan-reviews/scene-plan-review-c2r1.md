# Scene plan review — cycle 2, round 1 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle 2 revision), checked against
the six accepted pictures (`a-golden-hour.png` = gh, `afternoon-clear.png` =
ac, `evening-practicals-a2.png` = ev, `view-back.png` = vb,
`side-wall-left-v2.png` = swl, `side-wall-right.png` = swr) with brightened,
grid-annotated crops, and against the updated method in
`references/scene-plan.md` (whole-to-parts reading, structure in both
directions and at every level, pose/contact by body part with computed
geometry).

Verdict: **not signed — 1 BLOCKER, 4 MAJOR, ~14 MINOR.**
The two owner items are partly done: `ladder_left` pose is now correct (width
along wall, both upper rail ends flush at x = 7.0), and S22 adds one
longitudinal post-line plate — but the pictures show a second, lower
longitudinal braced assembly along both side walls, and the brick side walls in
the pictures end well below the post heads/tie beams, which contradicts the
whole structural profile (walls, wall plates, tie-beam span, rafter feet, roof
pitch, window slope).

---

## BLOCKER

### B1. Side-wall height, eaves, tie-beam span, rafter feet and roof pitch contradict the pictures
- **Pictures / regions:** `side-wall-right.png` upper/mid (`swr_zoomcol`,
  `swr_vbrace`), `side-wall-left-v2.png` (`swl_zoomcol`, `swl_posthead`),
  `a-golden-hour.png` left and right posts (`gh_leftfull`, `gh_leftwalltop`,
  `gh_rightfull`), `evening-practicals-a2.png` top (`ev_top_b`).
- **Evidence and measurements (same-depth anchors):**
  - `side-wall-right.png` around the workbench (same image x as the 0.92 m
    workbench, top at orig y ~1015, floor at feet y ~1300 -> ~310 px/m): the
    brick wall top/eaves girder sits at orig y ~240-520 -> **z ~2.6-3.4 m**,
    NOT 5.2 m. Above it the roof slope/glazing starts immediately; there is no
    brick above.
  - `side-wall-left-v2.png` around the cape rack (1.9 m tall = ~546 px ->
    ~287 px/m): the brick wall top beam behind the rack is at orig y ~600-650
    -> **~2.7-3.1 m**, while the big post beside it measures ~5 m (top at orig
    y ~150, floor ~1410).
  - `a-golden-hour.png` left (`gh_leftwalltop`): brick wall top with its beam
    at orig y ~560-640, brick below, roof rafters/planks immediately above;
    the big post at the same cluster rises far above to its tie beam at orig
    y ~200-270. Ratio wall top / post height ≈ 0.6.
  - Tie beams in the hero pictures run **between the inboard post heads**
    (x -4.8..+4.8, z ~5.1); they do not continue past the posts to the side
    walls (`gh_leftfull`, `gh_rightfull`: left of the left post at tie-beam
    height there are rafters, not a tie-beam extension). The roof plane passes
    through the post heads at x = +/-4.8, z ~5.2 and continues down outside
    the posts to the low wall plate at x = +/-7, z ~2.9-3.0.
  - With the owner ridge 10.2 m and post head 5.2 m this gives wall top
    z ~2.9-3.0 m and roof pitch atan((10.2-2.9)/7) ~ 46 deg (slope length
    ~10.1 m), not 35.5 deg / 8.6 m. Roof windows in the pictures sit in that
    outer slope band above the low wall and around the post-head level
    (`swl_posthead`: sill/arches around the post-head brackets; mock-up z-band
    for s 1.45-3.65 at 35.5 deg is 6.04-7.32, far above post head 5.2).
- **Contradiction in the plan:** S02 side walls "z 0 to 5.2"; S04 wall plates
  "z 5.2, principal rafter feet land here"; S06 outward braces "post z 4.15 to
  x +/-6.45, z 5.12" (that point would float above the lower roof slope);
  S07 tie beams "x -7 to +7 ... bears on inboard posts and wall plates";
  S08 principal rafters "eaves (+/-7, 5.2) to ridge (0, 10.2)" with pitch
  35.5 deg; S15 windows measured on an 8.6 m slope from eaves 5.2; S12
  purlins z computed on that slope; S22 post-line plate at z 5.08. The plan
  presents all this as `seen` from gh/swl/swr/vb.
- **Fix:** Re-derive the section from the pictures (or obtain an owner ruling
  that the 14 x 28 / eaves 5.2 / pitch 35.5 envelope overrides the pictures):
  S02 side walls to the eaves girder top (~3.0-3.4 m); S04 wall plate at that
  low eaves level along brick wall tops; S07 tie beams span post-to-post
  (x -4.8..+4.8, z ~5.1) and bear on the inboard posts; S08 principal rafters
  from ridge (0, 10.2) through the post line (~4.8, 5.2) down to eaves feet
  at (+/-7, ~3.0), pitch ~46 deg; S06 outward branches meet the lower rafter
  or eaves girder at the correct height (not z 5.12 at x 6.45); recompute S12
  purlin positions and S15 window band/z on the revised slope (keep
  windows clear of purlins); S22 z/position on post heads justified against
  the pictures; update section 1 envelope note and record the conflict with
  the owner's scaled eaves/pitch as an author question.

---

## MAJOR

### M1. Missing longitudinal eaves girder/truss along both side walls (two chords with king stud and Y braces per bay)
- **Pictures / regions:** `side-wall-right.png` upper/mid (`swr_vbrace`,
  `swr_zoomcol`, `swr_beams`): two continuous horizontal (along-y) chords at
  orig y ~230-300 (upper) and ~440-520 (lower), ~0.5-0.7 m apart, running in
  front of the brick wall; a vertical member at bay centre (orig x ~1340)
  spanning between them with metal straps, and diagonal Y braces from its
  lower part up to the upper chord left and right (orig x ~1170 and ~1520);
  brick visible behind between the chords; roof above the upper chord.
  `side-wall-left-v2.png` (`swl_beams`, `swl_wide_beams`, `swl_zoomcol`) shows
  the corresponding continuous horizontal member along the wall top with
  braces behind the post heads. `a-golden-hour.png` left wall
  (`gh_leftwalltop`) shows the wall-top beam at the same lower level.
- **Contradiction:** The plan has only S04 wall plate (0.26 x 0.26, z 5.2) and
  S22 post-line plate (0.26 x 0.26, z 5.08); it has no wall-top/eaves
  longitudinal girder or its web (king stud + Y braces) in any bay. A single
  0.26 m plate cannot represent the deep braced pair visible in `swr_vbrace`.
- **Fix:** Add a member family (e.g., S23 eaves/aisle longitudinal girder: two
  chords ~0.26 x 0.26, ~0.6 m apart at the wall top, z ~2.9 and ~3.5
  following B1), continuous along each side wall, plus a short king stud and
  two Y braces per bay (13 bays? 5 bays per side) with joints to the chords,
  and tie it to the post/rafter ends; correct S04/S22 to match and list it in
  provenance ("swr top/mid, swl top, gh left wall").

### M2. Fortune-table set: candlestick, lantern and cards lie outside the tabletop circle
- **Pictures / region:** `a-golden-hour.png` right foreground and `vb`
  left foreground: all table items rest on the 0.95 m round tabletop.
- **Contradiction (computed against table centre (-2.75, 10.3), top radius
  0.475 m; z 0.78):**
  - `candlestick_a` (-3.32, 10.02): offset (-0.57, -0.28), r = 0.635 m ->
    base centre 0.16 m beyond the table rim (unsupported, floating).
  - `table_lantern` (-2.3, 10.62): offset (+0.45, +0.32), r = 0.552 m; with
    base radius ~0.11-0.15 m it overhangs the rim by ~0.09-0.13 m.
  - `candlestick_b` (-2.36, 10.08): r = 0.448 m; base edge 0.448 + 0.055 =
    0.503 m, 2.8 cm over the edge.
  - `tarot_cards` centred (-2.75, 9.95), scatter x +/-0.27, y -0.14..+0.16 ->
    cards reach r = sqrt(0.27^2 + 0.49^2) = 0.559 m, up to 8 cm off the top.
  - Pose schedule's "within 0.45 m table radius; lantern near cloth edge
    within top" is therefore false.
- **Fix:** Keep every item's full footprint inside r <= 0.475 (or state a
  deliberate rim overhang with support): move candlestick_a to e.g.
  (-3.10, 10.20) (r 0.365); candlestick_b to (-2.42, 10.22) (r 0.35);
  table_lantern to (-2.48, 10.52) (r 0.35 + 0.12 = 0.47); scatter cards
  around the table centre (-2.75, 10.25) within radius 0.40 m; keep
  candlestick_c (-2.5, 9.98, r 0.406 + 0.055 = 0.461, OK) and crystal ball
  (r 0.158, OK). Update pose schedule to show the contact r for each piece.

### M3. Backdrops lean contact uses the roll axis instead of the roll surface — rolls penetrate the post by ~radius
- **Pictures / region:** `a-golden-hour.png` right mid (`gh_rightfull`),
  `side-wall-right.png` middle (`swr_post1`, rolls against the post).
- **Contradiction:** Plan states "roll tops x ~ -4.985 -> post face x = -4.98"
  with base centre (-5.45, 2.5), lean 11 deg. For a cylinder the contact is
  roll outer surface -> post face, not roll centreline. With base roll axis
  near x -5.50, the top axis at h ~2.6 is x = -5.50 + 2.6*tan11 = -4.994;
  adding roll radius 0.09-0.115 puts the surface at x ~ -4.88..-4.90, i.e.
  **0.08-0.10 m inside the post face** (worse at the top, z 2.7:
  -5.50 + 2.7*tan11 = -4.975, surface -4.87..-4.86, 0.11-0.13 m inside).
- **Fix:** Define contact as outer roll surface -> post face x = -4.98 at
  z ~2.4-2.7: either move base centre to x ~ -5.58 with 11 deg (top surface
  ~ -4.975), or keep base (-5.45, 2.5) and reduce lean to ~8 deg (axis top
  -5.07, surface -4.97); state each roll's radius and contact z/gap (+/-0.01
  tolerance); confirm base roll edges clear post base block (x -5.05..-4.55,
  y 2.55..3.05) and shelf_right_a.

### M4. Wall shelves are not flush to the wall as the pose schedule claims
- **Pictures / region:** `side-wall-left-v2.png` left/middle brackets,
  `side-wall-right.png` right third; shelves stand against the brick wall.
- **Contradiction:** Pose schedule: "wall shelves left_a/left_b/right_a:
  back face flush to wall face x = +/-7.0". Rows give `wall_shelf_left_a`
  (6.72, 0.8), `wall_shelf_left_b` (6.74, 6.8), depth 0.45, and
  `wall_shelf_right_a` (-6.95, 3.7) yaw 180:
  - Left shelves: back panel plane at x 6.72/6.74 leaves **0.26-0.28 m gap**
    to the wall at x = 7.0 (if position is a centre datum the gap is worse).
  - Right shelf: back panel at -6.95 is 5 cm off the wall while the unit's
    depth either leaves a gap or extends 6 cm into the brick depending on the
    datum (builder local frame has back panel at local x = 0 with side boards
    to local -0.3375/+0.1125).
- **Fix:** Use back-face datum: set left shelf back faces at x = +7.0
  (units occupy x 6.55..7.0) and right shelf back face at x = -7.0 (unit
  occupies -7.0..-6.55); check clearances (left_a front 6.55 vs bench back
  6.375 gap 0.175; right_a front -6.55 vs backdrops/post clear). Update the
  pose schedule and item rows.

---

## MINOR

1. **Spotlight tripods vs side drapes.** Schedule says "clear of curtain legs
   x +/-3.25" but spotlights at (+/-3.0, -10.2, 0.55) have tripod feet radius
   0.42 -> reach x +/-3.42, while S19 side drape floor spread (1.0 m wide at
   x +/-3.25) spans x 2.75..3.75 at y = -10.1: overlap in x 2.75..3.42 at
   nearly the same y (-10.2 vs -10.1). Fix: recompute e.g. narrow the floor
   spread to ~0.6 m against the side (x 2.95..3.55) and move spotlights to
   x +/-2.5, y -10.0 (feet outer x 2.92, gap 0.03), or separate in y with
   drapes further back (y -10.35) and spots y -9.85; state computed gaps.
2. **`workbench_lamp` coordinate conflict and box overlap.** Item row
   (-6.05, 0.85, 0.92); pose schedule (-6.05, 0.35, 0.92); E7 (-6.05, 0.85,
   ~1.1). Right-bench clutter boxes occupy local y -0.58 (world -0.38 span
   ~-0.72..-0.03), +0.28 (0.005..0.555) and +0.82 (0.68..0.96): neither
   schedule y (local 0.15, inside the middle box) nor row y (local 0.65,
   lamp base radius 0.09 spans 0.56..0.74, touching both middle and end box)
   is clear. Put the lamp in the free gap at local y ~ -0.16 (world y ~0.04;
   gap -0.33..0.005, width 0.335 > base diameter 0.18) and use one coordinate
   in row, schedule and E7.
3. **`pier_lantern` overlaps post face.** Centre (4.55, 2.8, 2.55) with width
   0.28 spans x 4.41..4.69; post aisle face x = 4.62 -> 7 cm of lantern inside
   the post while the schedule says bracket end at 4.62. Move lantern centre
   to x ~4.47 (0.15 clear) and state actual body radius/bracket length.
4. **`post_rope` / `post_rope_left` loop plane.** Loops centred on the post
   face plane x = +/-4.62 with 0.06 thickness bury half the ring 3 cm in the
   post; either shift centres 3 cm out (x = +/-4.59 left/right: note signs:
   left post room face is +4.62, outside is < 4.62 -> centre ~4.59; right post
   room face -4.62, outside > -4.62 -> centre ~ -4.59) or declare 0.03
   tolerance; give `post_rope_left` hook geometry/contact coordinates.
5. **Wall rails plate/wall gap.** Schedule says "plate back -> wall
   x = +/-7.0"; coordinates place plates at 6.90-6.94 / -6.90..-6.94, i.e.,
   6-10 cm proud. Either state standoff pegs/proud distance for every rail or
   move plates to +/-6.97-6.99; hoop 0.075 proud matches its coordinates.
6. **Frames contact tolerance.** With base +/-6.83 and 8.5 deg: wall-side top
   edge reaches 6.987 (1.05 m frame, 1.3 cm short), 6.994 (1.1 m), 7.000
   (1.15 m), 7.017 (1.25 m, 1.7 cm past). Declare tolerance +/-0.02 and state
   which edge is the datum (wall-side bottom edge at +/-6.83; stack extends
   room-side; only the wall-most panel touches); optionally tune the 1.05 m
   frame base to 6.84.
7. **Fortune cards details** (with M2): scatter extent (0.75 x 0.5 at y 9.95)
   reaches r 0.71 at corners; centre the scatter on the tabletop.
8. **Floor clutter bound text.** "x >= 4.9 left, <= -5.3 right" contradicts
   coordinates: `chains_floor_left` x 4.69..5.11 (min 4.69), `rope_floor_left`
   min 4.88, `chains_floor_right` max -5.29, `rope_floor_right` max -5.28.
   Correct the bound to x >= 4.69 / x <= -5.29 (all clear of post bases by y)
   or nudge the items inward.
9. **S22 joint and brace statement.** S22 centred z 5.08 (0.26 -> 4.95-5.21)
   occupies the same z band as tie beams (4.95-5.25) at every truss node:
   specify a half-lap/notch joint (or sit S22 under the tie beams, top at
   4.95, z = 4.82). "Braces bear under tie beam and plate" is wrong: S06
   brace ends at x = +/-3.15 and +/-6.45 do not reach S22 at x = +/-4.8.
   Also add the template's `spans along` / `bears on` split if keeping the
   new method's column layout.
10. **S18 curtain rail.** S18 hangs from an "overhead rail" but no member,
    section, ends or support is given; add it (e.g., timber/iron rail spanning
    x -3.56..+3.56 at z ~5.0 fixed to the stage posts/gable) or fold the rail
    into the shell rows.
11. **Pulley clearance wording.** "clear of birdcage_right_a at x=-6.3 (0.5
    gap)" is centre-to-centre; edge gap is 0.10 m (pulley rope torus at
    x -6.66..-6.60 vs cage edge -6.50). State edge gap.
12. **Mock-up aid in reserved aisle.** `human_scale_figure` footprint
    x 1.825..2.375 overlaps reserved aisle x [-2, 2] by 0.175 m; allowed as a
    mock-up aid, but either shift to x 2.4 or note the exception in section 3.
13. **Missing aisle/floor/breastsummer members checked and not found.**
    Confirmed from crops: no visible transverse aisle tie beams post-to-wall,
    no visible floor beams/sleepers (joists hidden under boards as stated),
    no stage breastsummer beyond the truss tie beams and curtain rail. State
    this negative finding in section 2 so the check is recorded.
14. **Wall brick piers.** `side-wall-right.png` (`swr_zoomcol`) and
    `swl_zoomcol` show shallow engaged brick pilasters/piers at some truss
    lines on the inner wall face; optional decoration row (minor).

---

## Items verified correct in this cycle

- **`ladder_left` pose fixed:** base (6.53, -4.55), yaw 90 (rails at
  y -4.76 and -4.34, width along wall), lean 10 deg in the xz plane: top rail
  ends at z ~2.46, wall-side outer corner x = 6.53 + 2.5*sin10 +
  0.035*cos10 = 7.00 and the second rail ends at the same x — both upper ends
  lie flush on the wall with no penetration; feet on floor.
- **S22 added** as a continuous post-line member; keep after B1/M1/P9
  corrections.
- **`rolled_poles_left`** top contact is consistent (2.4 m pole: top centre
  x 6.914 + r 0.085 = 6.999 = wall at z 2.18; shorter poles 4-9 cm off wall,
  resting on bundle as stated).
- **Hanging cages / lanterns / pulley anchors** are all on real members at
  z 4.95 underside, clear of posts and braces; `hanging_lantern_work` at
  (-2.8, 2.8, 4.95) is inside the brace-free span |x| < 3.15.
- **Ladder_right / ladder_right_b, chair_left_2, tub, poles, crates**
  footprints clear of each other and of post bases; aisle clear apart from the
  mock-up figure (minor 12); table/trunk stack supports consistent.
- **Crate_right_1 (-4.15, 2.05)** clears post base; rope coil aligns.
