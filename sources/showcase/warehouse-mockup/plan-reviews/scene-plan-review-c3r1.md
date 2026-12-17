# Scene plan review — cycle 3, round 1 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle-3 revision: owner width
amendment S = 0.85, brighter evening, right-post lantern, entrance lantern,
post/beam dressing pass, placement census), checked against the six accepted
concepts (full-resolution crops), the mock-up (`layout.json`,
`build_mockup.py`) and the 14 renders (Dec 17 07:42-07:44), using the
updated scene-plan skill rules (independent census before rows, census per
support and zone, inventory before tier, projection check, strict early
stop).

Verdict: **not signed — 1 BLOCKER, 6 MAJOR, 6 MINOR.**
The width compression works in the registry and builder, and several new
dressing rows are real; but the plan text still mixes the old 14 m frame and
derived angles/formulas with the 0.85-compressed hall, the stage curtain/
drapes are far too tall in all concepts, the hero projection still differs
from the concepts, the post/beam census has wrong/missing/duplicated props
(and misses the right resting cage and left entrance cage), the Q7 "rows
stay in the plan" claim is not true for the small clusters, and the new
right-post lantern has no mesh in the mock-up.

---

## Independent census from the pictures (done before comparing rows)

Support/zone -> objects seen (accepted pictures only):

- **Inboard posts, left row:** y 2.8: bracket oil lantern on curved iron arm
  on room face (ev only; unlit not on the post in swl - see conflict below);
  under cape rack in gh/swl. y -2.8: rope coil on hook AND iron ladle/dipper
  beside it (gh left post crop, swl middle, ev). y -8.4: rope coil hanging
  on the post (swl stage-left post, ev/gh mid-right crop, vb); step-ladder
  leans at its foot. y 8.4 and gable posts: no post visible in gh/swl (out
  of frame); no attachment seen. y 14/entrance: plain.
- **Inboard posts, right row:** y 2.8: backdrops lean; pulley block and rope
  hang from post-line plate just entrance side; iron hook with rope/chain
  and the hanging birdcage hangs under the post-line plate at the post line
  (gh right post crop, swr middle/swr_pulley crop); no bracket lantern in
  any picture. y -2.8: rope coil on post (gh right mid post, swr). y -8.4:
  rope coil on post (swr left third, in front of cabinet). y 8.4 (entrance):
  ONE hanging assembly on a hook high on the room face - iron chain ending
  in a large oval ring/weight, hook ~z 2.6-2.7 down to ~z 1.65 (swr right
  third crop). Floor oil lantern stands at its foot.
- **Tie beams / trusses / rafters:** hanging cages (see below); hanging
  lanterns in ev: three chain-hung lanterns seen (stage apron, left of
  centre, right mid) plus the bracket lantern on the left post; rope loop
  hooks under beams near entrance/left beams (gh beam crops, vb top,
  ev top); iron joint straps and bolts at post heads, tie/king joints,
  girder joints.
- **Stage, steps, back:** armchair, brass-trimmed chest on trestle, 2
  tripod spotlights (ev), back curtain + scalloped pelmet with pale fringe,
  2 gathered side drapes with cord tie-backs and tassels, curtain rail,
  2 flanking stair flights; stage floor and steps otherwise clear; small
  chest on floor left of steps. Curtain/pelmet top sits at/below the eaves
  girder height, well below the tie beams (gh, swl stage crop, ev).
- **Floor foreground right:** draped round table, crystal ball, 3 brass
  candlesticks, brass oil lantern, 9 cards; trunk stack of 3 + suitcase at
  left foreground; no other floor items inside aisle.
- **Floor and wall clusters left (entrance + mid + stage bay):** shelf
  left_b with boxes/trunks/cases; dark trunk_g with brass resting cage on
  top; leaning boards/frames; crate_left_1; wall hook rail with chains, iron
  rings/weights; hanging brass birdcage from curved iron hook under the
  eaves plate/beam above shelf/trunk (gh far left, swl left); chain/hook
  rails; workbench with top clutter (boxes, iron jug, bottles, jars, cups),
  lower shelf cases/boxes, chain drapes with padlocks from room edge and
  floor pile; shelf left_a behind with boxes/trunks; cape rack with 2 top
  hats and 3 dark garments; hanging brass cage on chain left of mid post;
  crate_left_3, rope col, prop table with boxes and black arch-top lantern,
  chair, leaning frames_left_b, ladder_left, crate_left_2 with rope coil,
  rolled painted poles bundle (~5 rolls), tub, chair_left_2, crate_stage.
- **Floor and wall clusters right:** vanishing cabinet (glass front, velvet
  interior shelves with brass/glass curios), side table with chest and
  papers, diamond box on tall stand, stool(s), trunk_e/f + suitcase,
  frames_right_b, ladder_right_b A-frame with box, workbench_right with
  clutter (boxes, bottles, teal/brass props, iron jug, chain drapes, lower
  shelf), hoop on wall above bench, hanging brass birdcage on rope/chain
  from post-line plate above bench/rolls, backdrops 5-roll bundle leaning
  on post, crate_right_1 with rope coil/tail, rope coil floor at cabinet,
  shelf right_a with cases/boxes, floor lantern, wall chain/hook rails
  (hooks + chains + rings), trunk_h/i stack, suitcase_b, crate_right_2,
  frames_right, ladder_right A-frame with box, hoop_entrance, RESTING brass
  birdcage sitting on the right entrance trunk below the hook rail,
  entrance chest table with open chest + square box.
- **Entrance gable / doors:** two arched loading doors with iron straps and
  bands, 0.6 m brick pier, plain brick gable above, no gable windows.
- **Roof slopes/windows:** 5 tall twin-arched (flat pass rectangular)
  windows per slope with iron bars, ridge, purlins, common rafters, deck.

---

## BLOCKER

### B1. Width amendment leaves the plan rows, derived geometry, angles and formulas in the old 14 m frame; the plan no longer gives one consistent set of dimensions
- **Regions:** whole plan, sections 1-6 against the amendment header,
  `layout.json` (`x_scale`: 0.85) and `build_mockup.py` (`apply_x_scale`),
  `spec.md`.
- **Contradiction:** the amendment header states the compressed key values
  (hall 11.9 m, walls x +/-5.95, posts x +/-4.08, stage width 6.29 x
  +/-3.145, curtain 6.08, roof pitch 50.8 deg, slope 9.41 m, windows base
  x 4.48..6.00 -> 3.81..5.10), while every row below keeps the base values
  and the skill requires one shared plane formula per bearing and true
  angles/endpoints:
  - Section 1 says hall 14.0 wide, walls x +/-7, posts x +/-4.8, aisles
    2.2/9.6, pitch 46.2, slope 10.11; only the header has the amended
    numbers. Section 3 reserved aisle x [-2,2] and side aisles [4.2,6.8]
    (actual compressed +/-1.7 and 3.57..5.78); figure x 2.1 -> 1.785.
  - S01 14 x 28; S02/S04 x +/-7.0; S05 x +/-4.8; S06 inward/outward runs
    and "15.5 deg" (compressed run 1.105 over rise 0.36 -> 18.0 deg;
    inward run 1.4025 -> 34.7 deg); S08 centreline (+/-7,2.91)-(0,10.2),
    46.2 deg, slope 10.11, underside 10.012 - 1.0414|x| (true compressed
    roof plane 10.2 - 1.2252|x|, underside 10.012 - 1.2252|x|); S12 purlin
    s = 4.4/6.2 "along the 10.11 m slope" and z = 2.91 + 0.7215 s - 0.171
    (compressed sin 50.8 = 0.7747, slope 9.41; s positions change); S13
    46.2 deg; S15 x 6.00..4.48 vs header 3.81..5.10 and s 1.45..3.65;
    S16 7.4 x +/-3.7 vs header 6.29 x +/-3.145; S17 steps x +/-1.45..2.45;
    S18 x -3.56..+3.56; S19 x +/-3.25; S20 x +/-1.4, width 2.2; S22 x
    +/-4.8; S23 x +/-6.42/7.00, strut 36.6 deg; S25 positions.
  - Pose schedule: ladder lean 10 deg (effective compressed 8.5 deg),
    backdrops 11 deg (9.4 deg), rolled poles 25 deg (21.5 deg), frames
    8.5 deg (7.2 deg); all x contact coordinates are base values; clearance
    numbers ("0.03", "0.035", ">=0.245", ">=0.995") are base-frame lengths
    (they become 0.0255, 0.030, etc. for x distances in the built hall).
  - `spec.md` still records hall 14 m wide, pitch 46.2 deg, slope 10.11.
  The builder's affine x-scale keeps the mock-up contacts self-consistent,
  but a reader or later modeller using the signed rows directly builds a
  14 m hall with wrong pitch, angles and plane formulas; the skill's
  bearing/angle/one-plane-formula and projection checks fail as written.
- **Fix:** put the whole plan in one frame. Either (a) rewrite every
  coordinate, span, section, angle, lean, slope, s-position, plane formula
  and clearance in the compressed frame (x = 0.85 x base; new plane
  formulas: roof plane 2.91 + 0.7747 s or 10.20 - 1.2252|x|, rafter
  underside 10.012 - 1.2252|x|, S06 angles 18.0/34.7 deg, S23 strut etc.),
  or (b) keep a clearly labelled base-frame column plus a second column of
  final compressed values for every geometry-bearing number and angle.
  Sync `spec.md` (11.9 x 28 m, walls +/-5.95, posts +/-4.08, pitch 50.8,
  slope 9.41, x_scale 0.85). Re-derive purlin/window slope coordinates and
  all pose angles in the final frame and state the clear aisle in final
  units.

---

## MAJOR

### M1. Stage curtain, pelmet, rail and side drapes are far too tall (S18/S19 vs all pictures)
- **Pictures / region:** `a-golden-hour.png`, `evening-practicals-a2.png`
  centre stage, `side-wall-left-v2.png` right third (`swl_R`),
  `side-wall-right.png` left edge: the curtain/pelmet top and rail sit at
  or just below the side-wall eaves girder line (about z 3.0-3.4 m); the
  brick gable and roof framing are visible above the curtain. In
  `swl_R` the curtain top is clearly below the wall eaves girder; in
  `gh` the curtain top (preview y ~312) is below the eaves chord
  projection (~y 292), far below the tie beams.
- **Contradiction:** S18: back curtain z 0.56 to **5.26** (4.7 m tall),
  valance top 4.95, rail z 5.0; S19 drapes height 4.7, z 0.55 to 5.0.
  Those heights put the curtain top at tie-beam level (5.1). In
  `afternoon_hero.png` and `evening_hero.png` the red curtain spans
  y 265-435 px (170 px) with top 47 px (~1.3 m) higher than the concept
  gh curtain (top ~312 to bottom ~440, ~128 px); the mock-up curtain
  hides the gable and reaches nearly to the truss ties, changing the stage
  proportions and contributing to the hero framing mismatch (M2).
- **Fix:** lower rail and curtain top to about z 3.25-3.40 (curtain height
  ~2.7-2.85 m from z 0.55), pelmet ~0.55-0.65 tall with top ~3.3-3.4,
  side drapes from the same rail height ~2.7-2.85 m with tie-backs kept
  at z ~2.0-2.15; update S18/S19, builder `shell_curtains` (rail, pleats,
  valance, drapes) and re-render; confirm curtain top lands near concept
  y ~310-320 at the hero camera.

### M2. Hero projection check missing; measured landmarks still differ from the concepts
- **Files / region:** plan section 1 camera note; `afternoon_hero.png`,
  `evening_hero.png`; `a-golden-hour.png`, `afternoon-clear.png`.
- **Contradiction:** the plan asserts "27 mm over the 0.85-compressed hall
  gives the main cross beam ~60% of frame and the stage curtain ~19% ...
  still includes the left trunk stack bottom-left and fortune table
  bottom-right" without a predicted-pixel table (skill: projection check
  requires landmarks and fractions). Measured:
  - Near tie-beam span between y = 2.8 posts: mock 277-1003 px = **56.8%**
    (projection of layout coordinates gives the same 277/1003); concept gh
    posts span ~255-1015 px = **59.4%**.
  - Horizon: mock camera eye 1.65, target z 2.55 over 22.45 m pitches up
    2.3 deg -> horizon at y ~398 px (**55%** down frame); concept recovery
    says horizon just above mid-frame (~50%).
  - Curtain width mock 231 px = 18.1% vs concept ~225 px = 17.6% (width
    close); curtain top/height wrong (M1).
  - Foreground clusters: trunk stack inner edge projects to x ~64 px and
    renders as a narrow sliver at the left edge (concept gh stack reaches
    to x ~215 px plus suitcase to ~245); fortune table inner edge renders
    at x ~1115 px (visible width 165 px; concept table inner edge ~965 px,
    ~315 px of table top in frame with crystal ball and 3 candles spread
    across x ~1040-1240 vs mock x ~1100-1280).
  With 27 mm the foreground clusters are too far outboard: trunk stack base
  x 3.55 -> 3.02, y 9.0; table centre -2.75 -> -2.34, y 9.5. A longer
  lens (needed for the 59% beam span, ~28.5 mm) would crop them further;
  an 18-20 mm lens would show them but shrink the beam span.
- **Fix:** add the landmark table to section 1 (predicted pixel/fraction
  for: near tie-beam span, curtain left/right/top/bottom, horizon, trunk
  stack inner edge, table inner edge, crystal ball, side-view ends) and
  tune: move trunk stack/suitcase and table cluster inboard (toward the
  aisle reserve, e.g. trunk stack centre base x ~2.6-2.8, table centre
  base x ~ -2.0, respecting a re-stated compressed aisle bound), adjust
  camera position (slightly closer than y 13.45 or eye height/pitch so
  horizon sits near mid-frame) and lens (~26-28 mm) together until the
  projected landmarks land within a couple of percent of the concepts'
  measured pixels. Re-measure and record in the plan before the mock-up is
  rebuilt.

### M3. Post and beam dressing census/rows do not match the pictures (wrong posts, duplicate, missing, unsupported)
- **Pictures / region:** `a-golden-hour.png` left/right post crops;
  `side-wall-left-v2.png` middle and stage-left post; `side-wall-right.png`
  left third and right third; `evening-practicals-a2.png` left post;
  `view-back.png`.
- **Contradiction:**
  - **Left post y = -2.8:** gh and swl show a rope coil AND an iron ladle/
    dipper hanging side by side on this post (approved crops at full x
    680-900 gh, swl_M). Plan has `post_rope_left` there (correct) but puts
    `post_ladle_left` at left y = **+2.8** (4.59, 2.8, 1.98) and adds
    `post_rope_left_front` at +2.8; both are unverified there (that post
    is hidden behind the cape rack in gh/swl and carries only the lantern
    in ev). `post_ring_left` (ring 0.24 dia on bracket at z 2.35, left
    y = -2.8) has no separate object in the pictures - the round shape
    beside the hook is the ladle bowl.
  - **Left post y = -8.4:** swl (`swl_stagepost`), ev and gh show a **rope
    coil** hanging on this post; plan assigns `post_chain_left` (chain loop
    8 links) and has no rope-coil row for this post.
  - **Right post y = 8.4:** swr right third shows ONE assembly - a hook at
    about z 2.6-2.7 with an iron chain of ~4 links ending in a large oval
    ring/weight at about z 1.65-1.9. Plan lists two rows at this post:
    `post_chain_right` (hook z 1.85, links to 1.14) and `post_ring_right`
    (ring 0.24 on bracket at z 2.35, above the chain) - duplicate counting
    and wrong heights.
  - **`post_rope_left_b` (left y 8.4):** cited to gh far left/swl left,
    but that post is out of frame in gh (43.5 deg > half FOV) and not shown
    in swl (the left edge shows shelf_left_b/trunk_g/cage); no picture
    evidence. Mark inferred/owner addition or remove.
  - **Count line in census:** "rope coils on 5 posts; iron rings on 2;
    chain loops on 2" - pictures support rope coils on **4** posts (left
    -2.8, left -8.4, right -2.8, right -8.4), **1** chain+ring assembly
    (right 8.4), **1** ladle (left -2.8). `post_ring_left/right` are not
    two post rings.
  - **Lanterns:** ev shows the left bracket lantern on the left post y 2.8
    (plan pier_lantern correct), but swl shows an unlit lantern on the
    brick wall above shelf left_a (not on the post); this view conflict is
    not in the conflicts table (ev should govern, or record a second wall
    lantern). `pier_lantern_right` has no picture source - the row marks
    it inferred, but the census row cites "gh post crops, swl, swr" for
    "bracket lanterns on y=2.8 posts left and right"; cite owner addition/
    E13 instead.
  - **`beam_rope_left/right`:** hooks/rope loops under beams are visible
    (gh beams, ev top, vb top), but the plan does not cite a crop showing
    their chosen truss bays; confirm or mark inferred. Anchors x +/-2.6
    are inside the tie span (+/-4.8 base -> +/-4.08 final) - geometry OK
    once framed in final units.
- **Fix:** rewrite the post/beam census rows to the list above with final
  coordinates: move `post_ladle_left` to left y -2.8 beside the rope coil;
  delete `post_rope_left_front` (or mark owner-inferred and justify);
  delete `post_ring_left`; replace `post_chain_left` with the rope coil on
  left y -8.4; merge right y 8.4 into one `post_chain_ring_right` row
  (hook z ~2.65, chain links, ring at bottom z ~1.7-1.9); mark
  `post_rope_left_b` inferred or remove; update census counts to 4 rope
  coils, 1 chain+ring, 1 ladle, 1 seen pier lantern + 1 inferred right
  pier lantern; record the swl-wall-lantern vs ev-post-lantern conflict;
  update rows, pose schedule and builder item coordinates.

### M4. Birdcage inventory, poses and anchors are wrong: 3 hanging + 2 resting in the pictures, not 4 hanging + 1 resting
- **Pictures / region:** `a-golden-hour.png` far left (gh_leftedge), left
  mid post crop, right post crop; `side-wall-right.png` middle
  (`swr_midright`, `swr_R`) and right third; `side-wall-left-v2.png` left
  and middle; `evening-practicals-a2.png` upper left; `view-back.png`
  sides.
- **Contradiction:**
  - **Hanging, left entrance:** a brass cage hangs from a long curved iron
    hook fixed under the eaves plate/beam above shelf_left_b/trunk_g (gh
    far left, swl left; near y ~6.5-7.5, wall side, cage bottom above
    shelf top ~2.0). Plan has no row at that place; its `birdcage_left_a`
    is at y = 2.8 anchored to the outer principal rafter underside
    (z 3.118 at x 6.62), which is the wrong bay and wrong member.
  - **Hanging, left mid:** cage on chain left of post y -2.8 above the
    workbench/prop table (gh, swl middle, ev) - matches the bay of
    `birdcage_left_b` (y -2.8); verify the chain anchor on the outer rafter
    at that truss line (the picture's chain rises near the post/brace).
  - **Hanging, right:** gh right post crop shows the cage hanging on a
    curved hook/chain from the underside of the **S22 post-line plate**
    at the post line (x ~-4.8 base -> -4.08 final) just left (room side)
    of the right y 2.8 post; swr middle shows the same cage on a rope
    above the bench/rolls with the pulley nearby. Plan puts
    `birdcage_right_a` at wall-side x = -6.62 anchored to the outer
    principal rafter - ~2 m off in x and wrong carrying member.
  - **Resting, right entrance:** swr right third (`swr_cage_trunk`) and
    vb show a brass cage **sitting on the dark trunk** below the wall
    hook rail at the right entrance (no chain). Plan's `birdcage_right_b`
    hangs at wall-side x -6.62, y 8.4, z 2.818-2.198 - wrong pose, member
    and height; there is no resting-cage row on the right trunk.
  - Count: pictures support **3 hanging** (left entrance, left mid, right
    near post) + **2 resting** (trunk_g left - correct, right entrance
    trunk - missing). Plan counts 4 hanging + 1 resting.
- **Fix:** split into `birdcage_hanging_left_entrance` (y ~6.8-7.4, wall
  side, curved hook under S04/S23 eaves plate/beam, compute hook z and
  drop), `birdcage_hanging_left_mid` (y -2.8 on rafter/brace near post),
  `birdcage_hanging_right` (under S22 post-line plate at x -4.08, y ~2.5-
  2.8, hook + chain/rope; re-check clearance to pulley and backdrops),
  keep `birdcage_resting` (left trunk_g) and add
  `birdcage_resting_right` on right entrance trunk top (z ~0.88, at
  (-6.1,9.4) base -> scaled x), with contacts and clearances; update
  census row, item rows, pose schedule and builder anchors.

### M5. Inventory rows missing for clustered small props (Q7 says they stay as rows, but no rows exist)
- **Region:** whole plan section 4 item table and census table against the
  new skill rule "every prop gets a row ... inventory first, representation
  later ... a cluster of small props is not optional dressing".
- **Contradiction:** the census notes say "distant/small props such as
  roof-frame iron straps, shelf contents, smaller bottles/jars, wall hooks
  and clutter inside trays may be baked to cards/textures ... they remain
  rows here so that choice is explicit. Every row carries its tier". They
  do not: the item table has no rows, counts, positions or tiers for:
  - shelf contents on wall_shelf_left_a, left_b, right_a (boxes, trunks,
    cases per level; ~12-15 objects per shelf visible in swl_L/swr_R/gh);
  - workbench_left and workbench_right top clutter and lower-shelf
    contents (boxes, bottles, jars, cups, iron jug, teal/brass props,
    chain/padlock drapes - separate named objects with counts);
  - vanishing_cabinet interior curios on glass shelves;
  - prop_table boxes and chest contents, tray/box contents on floor
    crates/trunks, entrance chest table open-chest contents;
  - wall hook-rail chains/rings/padlocks (hooks_wall_* / chains_* rows
    cover the rails as single items, not the 4-6 hanging pieces each);
  - truss/king-post joint iron straps and bolts (only S23 girder straps
    exist; S05/S07/S08/S09/S10 joints have none).
  These items are described in prose inside furniture rows or omitted;
  they have no ids, counts, support coordinates, sizes or tier
  (card/texture/instanced) to be reversible later.
- **Fix:** add a row per small-prop cluster or per piece with: id(s),
  count, support/zone (shelf level, bench top, cabinet glass shelf, tray,
  post/beam joint), position range, size, tier = card/texture/instanced,
  and picture source; update the census table counts per support to match
  (e.g. shelf left_b: boxes/trunks count per level; bench top: n boxes,
  n bottles...; hook rail: n chains + rings). Only then decide tiers.

### M6. Mock-up: `pier_lantern_right` has no mesh (builder name mismatch); evening shows an unembodied light on the right post
- **Files / region:** `build_mockup.py` line ~682 `elif name ==
  "pier_lantern":` (only exact match); `layout.json` id
  `pier_lantern_right`; `afternoon_hero.png` right post (x ~940-1070,
  y 280-540: bare post face); `evening_hero.png` same area (bright
  warm hotspot on the post face at ~(994,356), no lantern body, bracket
  or hook), `evening_side_right.png`.
- **Contradiction:** the plan row and layout add `pier_lantern_right`
  (-4.47, 2.8, 2.55, body spans -4.61..-4.33) and light E13
  (`lamp_pier_right`, 360 W), but `build_item()` does not match the id
  (`pier_lantern_right` falls through to `return None`), so no mesh is
  built. The light floats at the post face: day renders show a plain
  post, evening renders a glowing patch with no fixture; concept and plan
  require a bracket lantern body.
- **Fix:** change the branch to `elif name.startswith("pier_lantern"):`
  (or add `"pier_lantern_right"`), re-render both states and confirm the
  lantern body/hanger appears on the right post at z 2.55, clear of the
  post face and the backdrops, with its pool in evening.

---

## MINOR

1. **Evening now above the concept brightness, losing the dark gaps.**
   Renders: `evening_hero.png` mean 42.1, p50 28, p90 100, p99 193, dark
   pixels (<10/255) 15%; concept `evening-practicals-a2.png` mean 33.4,
   p50 24.7, p90 74.7, p99 127, dark 27%. `evening_side_right.png` p50 40,
   `evening_back.png` mean 43.1. Plan E11 still requires "dark gaps
   between every pool". The owner asked for a brighter evening than the
   previous build (mean 31.7) but this overshoots; trim exposure (1.55 ->
   ~1.35-1.40) or lower E14 700 -> ~500 W and E4 aisle 800/700 -> ~600 W,
   target mean ~33-36 and dark fraction ~25%, keeping E13/E14 pools so the
   entrance and benches read. Also plan E7 says "~30 W in mock-up";
   builder uses 45 W at (-6.05,0.24,1.02) - sync one.
2. **E14 entrance lantern is cut by the top edge of the hero frame.**
   Lantern at (0.5, 8.4, z ~4.05): camera at y 13.45, 5.05 m ahead,
   elevation atan(2.4/5.05) = 25.4 deg, camera pitched 2.3 deg up ->
   23.1 deg above optical axis vs vertical half-FOV atan(10.125/27) =
   20.6 deg: its centre is above frame, only the lower body shows at
   y 0-45 px in `afternoon_hero.png` / bright core (563,27) in
   `evening_hero.png`. It reads fully in the back view. Lower the drop to
   ~1.4-1.55 m (lantern z ~3.4-3.55) or move it to a bay where it sits
   inside the hero frame; re-check projected y.
3. **`spec.md` out of sync** (part of B1): still 14 m x 28 m, pitch 46.2,
   slope 10.11, post heads; update to the owner's 0.85 compression.
4. **Provenance table not updated for cycle-3 rows.** Missing mappings
   for hanging_lantern_entrance, pier_lantern_right, post_rope_left_front,
   post_rope_left_b, post_rope_right_b, post_chain_left/right,
   post_ring_left/right, post_ladle_left, beam_rope_left/right, any new
   resting cage and all Q7 card/texture cluster rows; add rows with
   picture region, registry id and tier.
5. **Lighting table counts/wording.** E4 title "(4, 3 seen + stage apron)"
   and evidence "four lit hanging lanterns visible in ev" blur seen vs
   inferred: accepted ev shows 3 chain-hung lanterns + the bracket pier
   lantern; the 4th (aisle_b, E5), 5th hanging (entrance, E14) and right
   pier (E13) are lighting-plan/owner additions. Separate seen/inferred/
   owner columns or text; total hanging = 5, pier = 2.
6. **Side-aisle clearance figure in the amendment header ("1.69 m")**
   does not match a clear definition in compressed units: wall inner face
   5.95 minus scaled post face (4.08 - 0.153) = 2.02 m clear; post centre
   to wall 1.87 m; 1.69 is neither (if post half-width were unscaled 0.18,
   5.95-4.08-0.18 = 1.69). Restate which quantity is meant after fixing
   B1.

---

## Verified in this revision (not repeated as findings)

- `layout.json` carries `hall.x_scale = 0.85`; `build_mockup.py`
  compresses all mesh vertices in world x, light positions and spot/sun
  directions, and camera positions/targets: the mock-up hall is 11.9 m
  wide with posts at +/-4.08, stage 6.29 wide, and the renders show the
  narrower hall as requested.
- Afternoon sun direction (-0.82, +0.15, -0.51) (x-scaled by the transform)
  keeps floor patches on the right half; eaves closure, clean roof windows,
  purlin/rafter bearings, ladder/pole/frame/backdrop contacts still hold
  under the affine x-compression (contacts preserved by construction);
  afternoon means 55.5-60.5 match the concepts (60).
- New mock-up dressing meshes appear for post ropes coils (startswith
  branch), chains, rings, ladle and beam rope hooks; the floor lantern
  point (110 W) and entrance lantern light (700 W) are present; E13 light
  is present but its fixture mesh is missing (M6). Hero/back/side cameras
  in `layout.json` match the plan camera note (23->27, 24, 20, 22 mm).
- No regression in the shell checks carried from cycle 2 (eaves slit
  closed, purlins flush under common rafters, S23 chord under common
  rafters and housed 0.085 into principal rafters, hoops below plate,
  shelves flush, tabletop items inside radius, spotlights clear of stairs
  and drapes).
