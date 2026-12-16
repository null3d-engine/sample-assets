# Scene plan review — round 1 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (builder draft, round 0), checked
against the six accepted pictures (`a-golden-hour.png` = gh,
`afternoon-clear.png` = ac, `evening-practicals-a2.png` = ev,
`view-back.png` = vb, `side-wall-left-v2.png` = swl,
`side-wall-right.png` = swr), `layout.json`, `build_mockup.py`, and the method
in `references/scene-plan.md`.

Verdict: **not ready to sign.** 2 BLOCKER, 6 MAJOR, ~20 MINOR findings.
Axes as in the plan: +x = left of hero picture, -x = right, -y = stage,
+y = entrance, z up.

---

## BLOCKER

### B1. Stage steps: plan draws one centre stair with cheek blocks; concepts show two flanking stair flights
- **Pictures / region:** `a-golden-hour.png` stage front
  (`gh_stagefront`), `afternoon-clear.png` stage front (`ac_stagefront`),
  `evening-practicals-a2.png` stage front (`ev_stagefront`),
  `side-wall-left-v2.png` right third (`swl_table`); stage front skirt.
- **Contradiction:** Plan S17 says "1.9 wide, 3 treads... centre front, y
  -9.6 to -8.7... cheek blocks at x = +/-1.25" (that is the mock-up's single
  centre stair). All four pictures show **two separate stair flights**, one
  left and one right of the centre front (roughly symmetric, about 1.0-1.2 m
  wide each), with 2-3 treads/3 risers, and a **plain skirt panel between
  them** under the armchair/chest centre line. There is no centre stair and no
  cheek block at x = +/-1.25. In `swl_table` only the left flight is visible,
  left of the armchair, confirming it is off-centre.
- **Fix:** Rewrite S17: two flights at the stage front, e.g. left flight
  x +1.2 to +2.3, right flight x -2.3 to -1.2 (verify exact width and tread
  count from `ev_stagefront`/`gh_stagefront`: looks like 2 treads + top
  landing, 3 risers of ~0.18 m), full-depth footprint ~0.6-0.9 m, plain skirt
  between and outside, delete the cheek blocks; update section 3/5 mentions
  and the mock-up registry.

### B2. Side drapes and valance: form and position wrong
- **Pictures / region:** `a-golden-hour.png` stage (`gh_drape`,
  `gh_stagefront`), `evening-practicals-a2.png` stage (`ev_stagefront`),
  `side-wall-left-v2.png` stage right foreground; stage opening edges and top.
- **Contradiction:** Plan S19 describes "side drapes 0.18 x 2.7 x 4.7, x =
  +/-3.15, y -12.2, vertical" — a flat 2.7 m-deep vertical slab parked 1.6 m
  behind the stage front. The concepts show **gathered crimson drapes at the
  front corners of the stage opening (y near the stage front, about -10.0 to
  -10.4)**, pulled aside and **tied back at mid height with a gold cord and
  tassel**, the lower cloth falling to the stage floor; the valance (S18) is a
  **scalloped/swagged dark-red pelmet with a pale fringe**, not a plain 0.72 m
  box. The plan records none of the tie-backs, tassels or pelmet shape.
- **Fix:** S19: place two gathered leg drapes at x ~ +/-3.2-3.4, y ~ -10.1,
  z 0.55-5.0, tie-back cords + gold tassels at z ~ 2.0-2.3, gathered profile
  (narrow at tie-back, spreading to floor); S18 valance: swagged/pelmet panel
  with pale fringe along the lower edge. Update section 3 and provenance.

---

## MAJOR

### M1. Roof purlin runs through every roof window opening
- **Pictures / region:** `a-golden-hour.png` roof slopes (`gh_roof_hi`),
  `side-wall-left-v2.png` roof (`swl_roof`); roof slope glazing and purlins.
- **Contradiction:** Plan S15 sets the windows at slope s = 1.45 to 3.65 m
  (roof slope length 8.6 m; x from 5.82 to 4.03 m). Plan S12 puts a purlin at
  s = 2.8 (x = +/-4.72, z = 6.71), which lies **inside the window band**:
  the 0.14 m beam crosses every window opening on both slopes (visible as a
  dark beam across the skylights in the mock-up roof renders, e.g.
  `afternoon_hero.png` roof crop `mh_roof2`). Concepts show no member crossing
  the glass; longitudinal purlins run below the sills and above the window
  heads. Also S12 gives purlin heights z = 6.83 and 8.46; the built geometry
  is z = 6.71 and 8.34 (the 0.12 offset was dropped).
- **Fix:** Move S12 purlins clear of the window band (e.g. s ~ 1.0 below the
  sills and s ~ 4.2 / 5.6 above the heads, plus ridge; recount levels from
  `swl_roof`), state that purlins are cut/ledged around the window bays, and
  correct the z values (z = 5.2 + 5*(s/8.602) - 0.12). Recount common rafters
  (S13): `gh_roof_hi` shows denser spacing than "2 per bay / concept ~3-4" —
  about 4-6 per bay.

### M2. "Leaning" support claims are false for backdrops, ladders and frames
- **Pictures / region:** `a-golden-hour.png` right mid (`gh_post_right`),
  `side-wall-right.png` middle (`swr_b`, `swr_c`), `side-wall-left-v2.png`
  middle/right (`swl_b`, `swl_c`), `a-golden-hour.png` far right
  (`gh_farright`).
- **Contradiction:** The plan states "leaning against wall" / "leaning against
  post" for `backdrops_bundle`, `ladder_left`, `ladder_right`, `frames_left`,
  `frames_left_b`, `frames_right_b`, `frames_right`. In `layout.json` /
  `build_mockup.py` all of these are built **vertical with no tilt and no
  contact**: backdrops top reaches x ~ -5.15 against post face x = -4.98 (0.17 m
  gap); ladders stand at x = 6.55 (wall 7.0) and -6.35 (wall -7.0), 0.24-0.44 m
  clear; frames stand 0.45-0.54 m off the walls, upright. A plan that says
  "leaning against the post/wall" must produce top contact; otherwise record
  them as freestanding upright stand-ins.
- **Fix:** Either tilt each item so its top rests on the named member/wall
  (backdrops top on the post face, ladders resting on wall top rail, frames
  tops on wall) and record the lean angle, or change the plan's support text
  to "freestanding upright stand-in on floor, 0.2-0.5 m in front of wall".
  Also record `ladder_right` as the A-frame step-ladder seen in
  `a-golden-hour.png` far right / `side-wall-right.png` middle (with a box on
  its step) rather than a straight leaning ladder.

### M3. Hanging birdcages are not anchored to the tie beams
- **Pictures / region:** `a-golden-hour.png` upper left, `side-wall-left-v2.png`
  upper middle, `side-wall-right.png` upper middle; all four hanging cages.
- **Contradiction:** Plan rows say "anchor (x, y, 4.95) on tie beam, drop 1.45
  ... hung by chain from y=2.8 truss". Tie beam spans z 4.95-5.25. The
  builder's chain runs from local z -drop+0.31 to -0.31, i.e. world z
  = (4.95 - drop + 0.31) to 4.64 — its top stops **0.31 m below the beam
  bottom (4.95)** and it passes through the cage; the cage top sits at
  4.33-4.59. The cages therefore float 0.3-0.4 m under the beams with no
  connecting chain (visible gap in the side render crop). "Drop" lengthens
  the chain through the cage instead of lowering the cage.
- **Fix:** Correct the builder and plan convention: chain from beam underside
  z = 4.95 down to cage top, cage suspended below it (cage top at
  z ~ 4.95 - drop + 0.62 or equivalent); state anchor z = 4.95 for all four
  cages and the resting cage on trunk_g (5.85, 5.6, base z 0.5).

### M4. Camera recovery, picture sectioning and view-conflict table are missing
- **Pictures / region:** all six.
- **Contradiction:** Section 1 lists the **mock-up** cameras (18 mm hero,
  22 mm back, 19 mm sides) as "camera paths reserved" but never recovers the
  concept cameras (eye height, horizontal FOV, horizon, vanishing points,
  heading, foreground/midground/background per picture) as the method requires.
  The concept set uses a wide ~35 mm hero lens per the brief, with rotated
  side views and a back view whose foreground clusters are rearranged (vb puts
  the fortune table/backdrops near the camera and is not a literal layout).
  Section 8 item 3 says "Recorded in table above" — there is **no
  reconciliation table anywhere in the plan**. There is also no picture-section
  breakdown (floor, walls, roof, openings, bays, clusters with depth per
  picture), and no recorded painted-perspective cheats (vb cluster order,
  swl stage at right foreground, gh vs swr hoop positions resolved as two
  hoops).
- **Fix:** Add a camera-recovery table per picture (eye height estimate, FOV,
  heading, horizon, depths), a picture-section list per picture, and a
  view-conflict table with the governing view for each conflict (vb cluster
  order, door/entrance items, hoop duplicates, entrance chest frame issue,
  diamond box facing). Keep mock-up cameras separately labelled as render
  cameras.

### M5. Evening hanging-lantern positions/evidence do not match `evening-practicals-a2.png`
- **Pictures / region:** `evening-practicals-a2.png` full upper half
  (`ev_top`, `ev_wide`), hanging lanterns.
- **Contradiction:** Plan lists four truss-hung lanterns with `seen ev` for
  `hanging_lantern_stage`, `aisle_a` and `aisle_b`, including
  `hanging_lantern_aisle_b` at (-0.9, +2.8). `ev-a2` shows only **three**
  truss-hung lit lanterns — one left of stage centre, one above the stage
  apron centre, one over the right workbench — plus the left pier lantern. No
  lit lantern appears near the right aisle toward the audience
  (-0.9, +2.8). The four-lantern set ("stage apron, 2 aisle, workbench side")
  comes from `lighting-plan.md`/owner decision, not from the picture.
- **Fix:** Cite `lighting-plan.md` as the source for the four truss-hung
  lanterns and mark `aisle_b` (and the exact aisle_a position) `inferred from
  lighting plan`, not `seen ev`; or reposition the two near-stage lanterns to
  match ev-a2 (left of stage centre and stage centre). Also in section 6
  remove the claim that the table oil lantern lit is `seen gh` (golden-hour
  shows it unlit; cite ev-a2 only).

### M6. Lighting section lacks required per-source data
- **Pictures / region:** `afternoon-clear.png`, `evening-practicals-a2.png`.
- **Contradiction:** Method section 6 requires per source: kind, position or
  direction, aim and cone, relative power, colour temperature, **whether it
  casts a shadow**, pools/falloff/dark gaps, **what the windows show
  outside**, bounce/reflection and mist/dust in beams. The plan is bullet
  prose: no per-source power, no cone angles for the stage spots, no
  shadow-casting yes/no for any source, no sky colour seen through the glazing
  (bright white-blue in ac, deep blue in ev), no bounce/reflection notes
  (sun patch bounce off floor, brass/lens specular), no explicit dark gaps per
  state beyond one sentence. The afternoon patch range "x negative around -2
  to +1" is self-contradictory (the patches sit right of the centre line in
  `ac_half`, and on the right wall).
- **Fix:** Replace the prose with a per-state source table (source id, kind,
  position/aim, cone/power relative, colour temp, shadows yes/no, pools
  evidence, dark gaps), add outdoors-through-glass and bounce/mist rows, and
  state afternoon floor patch bounds as a consistent interval on the -x half
  (from `ac_half`/`ac_stagefront`).

---

## MINOR

1. **Load path/roles inverted (section 2, S04/S07/S09/S10).** "Wall plates ...
   carried by inboard posts via tie beams" is wrong: brick walls carry the
   wall plates; inboard posts carry the tie beams. "Tie beams and principal
   rafters -> king posts, struts, braces" and S09 "king post on tie beam;
   carries ridge and rafters" invert a king-post truss: principal rafters bear
   on wall plates and ridge/king post; the king post hangs from the ridge/rafter
   apex and supports the tie beam mid-span; struts brace tie beam to king
   post/rafters. State each member's bearings truthfully.
2. **Section 2 lacks confidence and template columns.** No `bears on` column
   and no per-section evidence/confidence statements (method requires each
   section to end with evidence and confidence; only section 4 has a
   confidence column).
3. **Hanging birdcage count/positions (already in M3)** and **resting cage row**
   says "1.1 top"; record base z = 0.52 on trunk_g top 0.5 (consistent) —
   fine, just verify after M3 rework.
4. **`cape_rack` garment count.** gh (`gh_post_left`, `gh_cape`) shows **three**
   garments — two black capes and a dark robe/coat with red-purple lining —
   plus two top hats. Plan says two capes. Add the third garment.
5. **Left foreground trunks material/colour.** Concepts show brown leather and
   dark (black-green) leather trunks with brass corners (`ac_half` bottom
   left, `gh_posts_wide`), not "teal and red painted trunks". Correct item
   rows and section 7.
6. **Wall shelves parts.** Concepts show 2-3 shelf levels holding trunks,
   cases and boxes (`swl_a`, `swl_b`, `swr_c`); plan's "5 shelves with boxes,
   jars, books/cases" is copied from the stand-in builder, not seen. Correct
   to 3-4 levels with trunks/cases/boxes.
7. **`prop_table` / `arch_lantern` intersection.** Table builder places a
   clutter box at local (0.02, 0.35) that overlaps `arch_lantern` at
   (5.5, -5.4) (box spans x 5.37-5.67, y -5.62..-5.28, z 0.85-1.03; lantern
   body z 0.93-1.37). Place the lantern at the table centre (y ~ -5.8) or move
   the boxes clear.
8. **`workbench_lamp` floats 8 cm.** Bench top is z = 0.92; lamp pos z = 1.0
   (base bottom at 1.0) and it also clips the top box at local (0.12, 0.82).
   Set z = 0.92 and move clear of the box (plane y ~ 0.55 or move box).
9. **`post_rope_left` claims "rope coil and hook".** Builder `post_rope`
   makes two rope rings and a tail only, no hook (`swl_b` does show an iron
   hook on that post). Add hook geometry or drop "hook" from the parts.
10. **`crate_left_3` confidence.** Marked `inferred`, but the rope-tied box is
    visible in gh (`gh_cape`, right of cape rack) and vb. Mark `seen` and
    check its position (gh places it right beside the cape rack/post foot,
    x ~5.1-5.3, y ~2.0-2.4; layout 4.75, 1.95 is slightly out toward aisle).
11. **`side_table` "against right wall".** Layout x = -5.9, depth 0.6 -> back
    at -6.2, which is 0.8 m clear of the wall (-7.0). State the gap or move to
    x ~ -6.55.
12. **`crate_right_1` relation to backdrops.** Plan says "on floor in front of
    backdrops" at (-5.5, 3.7), which is 1.1 m entrance-side of the roll bundle
    (y 1.82-2.67) beside the post/shelf, not between the rolls and the aisle
    as gh (`gh_post_right`) and swr (`swr_c`) draw it (crate on the room side
    of the rolls). Either put the crate on the aisle side of the post line
    (e.g. x ~ -4.2, y 2.2-2.8, clear of the y=2.8 post base) or record the
    compromise as a view conflict.
13. **`entrance_chest_table` merges two concept pieces.** gh far right shows an
    open chest on a wooden table AND a separate square-front box on a tall
    dark stand beside the A-frame ladder (`gh_farright`). Plan text says
    "square wood box on stand" but the builder puts it on the same table top.
    Record the merge as a decision in section 8 or split into two rows with
    two positions (and keep the out-of-hero-frame note).
14. **`pier_lantern` placed in wrong cluster (section 5).** Listed under
    "Left stage-left bay (y -8.4 to -2.8)" but positioned on the y = +2.8 post
    — belongs to the left mid cluster (cape rack/hats).
15. **Section 3 reserved zones.** Door swing zone "y in [13.4, 14.0]" is only
    0.6 m deep; a 2.2 m inward-opening leaf sweeps ~2.2 m into the hall. State
    that the doors are fixed/outward-opening, or set the inward swing zone to
    about y 11.8-14, x -3.6..+3.6 (clear of aisle/fortune table but note the
    overlap with the entrance chest table row). "Clear sightline from entrance
    camera to ... both gables" is impossible for the entrance gable; split
    into hero camera -> stage gable and back camera -> entrance gable.
16. **Section 7 material contradictions.** "iron (... stools)" contradicts the
    item rows (stools are wooden, `swr_a`/`swr_b`); "canvas backdrops with
    painted horizontal bands" — concept rolls carry scenic painted canvases
    (sky/rose/cream patterns, `gh_post_right`), not plain horizontal bands;
    trunks teal/red as item 5. Align wording with the pictures.
17. **Missing small concept clutter (add rows or record cuts in section 8):**
    rolled poles/canvases leaning by the prop table and stage-left
    (`gh_cape`, `swl_b`), half-barrel/tub near the second table (`swl_b`),
    second chair/stool near the ladder/leaning frames (`swl_c`), metal jug/
    canister/tool on left bench top (`gh_cape`).
18. **`ladder_right` type** (see M2): A-frame step-ladder in concepts, with a
    box resting on a step (`swr_b`), not a straight rail ladder.
19. **Provenance gaps (section 9).** `pier_lantern` is missing from the
    provenance table; `floor_lantern` appears twice in the right mid row;
    several rows have blank model cells; rows are groups rather than per-item
    plan-id links; door lanterns cite a non-existent "evening back view" —
    cite `lighting-plan.md` / owner decision; hall dimensions are attributed
    to "scale anchors" when they are the owner-scaled 14 x 28 decision
    (`spec.md` owner decision 1) — cite that.
20. **Section 8 author questions.** Present as a numbered question list with
    the decision needed (roof windows arched vs rectangular; entrance chest
    placement/hero frame; braces curved vs straight; fourth aisle lantern vs
    ev-a2 evidence; crate/backdrops relation; side-drape upgrade), and record
    all hidden-side inventions (cabinet interior, shelf contents, stage backs).
21. **S15 slope origin.** State that s is measured from the eaves along the
    slope and give the slope length (8.6 m) so the 1.45-3.65 band is
    reproducible.
22. **Section 5 density/occlusion.** Add front-to-back order and occlusion
    for each cluster (what hides what: e.g., stage-right post hides shelf;
    crate hides roll bases; bench hides shelf bottom; post hides wall rails)
    and the calm gaps, as the method asks.

---

## Section-by-section check summary

| Section | State |
| --- | --- |
| 1 Frame, cameras, dimensions | Room frame and owner-scaled dimensions OK (cite owner decision); concept camera recovery, per-picture sectioning missing (M4). |
| 2 Structure | Members complete and mostly well-jointed; purlin crosses windows (M1); load path inverted (minor 1); confidence column missing (minor 2); rafter/purlin count and z values need correction. |
| 3 Openings, fixed surfaces, reserves | Gables plain brick, roof windows, doors OK; door swing zone and sightline wording wrong (minor 15); stage steps wrong (B1). |
| 4 Items | All 82 registry items present with positions matching layout; several gravity/mount claims false (M2, M3, minors 7-8), cape/trunk/shelf/backdrop/chest descriptions optimistic or invented (minors 4-6, 11-13, 17-18). |
| 5 Clusters and density | Groups broadly right; pier lantern in wrong cluster (minor 14); missing order/occlusion notes (minor 22); missing small clutter pieces (minor 17). |
| 6 Lighting and shadows | Afternoon sun side and patch evidence broadly right; lantern evidence contradicts ev-a2 (M5); required per-source power/cone/shadow/outdoors data missing (M6); minor wording errors (typo "hatch", gh table-lantern lit). |
| 7 Materials, use and wear | Good general read; contradicts concepts on trunk colour, stools material, backdrop paintings (minor 16). |
| 8 Ambiguities and decisions | Good list of decisions; missing the view-conflict table it refers to (M4), no numbered author questions (minor 20), hidden-side list thin. |
| 9 Provenance | Grouped table present; pier lantern missing, duplicates/blanks, non-existent picture citation for door lanterns (minor 19). |
