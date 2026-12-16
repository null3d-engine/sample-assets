# Scene plan: Warehouse of Illusions

Version: round 4 signed off 2026-12-16 after independent adversarial reviews r1-r4.
Concept set (accepted): `a-golden-hour.png` (gh, hero dressed room),
`afternoon-clear.png` (ac, afternoon light), `evening-practicals-a2.png`
(ev, evening light), `view-back.png` (vb, entrance end),
`side-wall-left-v2.png` (swl, left wall), `side-wall-right.png` (swr, right
wall).
Frame: origin at floor centre of the aisle, +x = left of the hero picture,
+y = entrance end, -y = stage end, +z = up, metres.
Review log:

| Round | Date | Reviewer | Verdict | Open findings |
| --- | --- | --- | --- | --- |
| 0 | 2026-12-16 | builder draft | review r1 | r1: 2 blockers, 6 majors, 22 minors |
| 1 | 2026-12-16 | builder revision | review r2 | r2: no blockers, 2 majors (leaning numbers, two lantern anchors), 15 minors |
| 2 | 2026-12-16 | builder revision | review r3 | r3: no blockers, 1 major (lantern work anchor inside post), 9 minors |
| 3 | 2026-12-16 | builder revision | review r4 | r4: PASS, signed off; no blocker or major; 3 sub-visible notes only |
| 4 | 2026-12-16 | independent reviewer | SIGNED | plan approved; mock-up registry and builder rebuilt from this plan |

## 1. Frame, cameras and dimensions

- Owner-scaled envelope (`spec.md`, owner decision 1, not measured from the
  generated pictures): hall 14.0 m wide, 28.0 m long, eaves 5.2 m, ridge
  10.2 m, roof pitch atan(5/7) = 35.5 deg each slope, five bays of 5.6 m,
  six truss lines at y = -14.0, -8.4, -2.8, +2.8, +8.4, +14.0.
- Inboard structural posts: two per truss line at x = +/-4.8 m, 0.36 m
  square, floor to tie beam, base blocks 0.5 x 0.5 x 0.16 m. Side aisles
  between post line and brick wall about 2.2 m clear; nave between post
  lines 9.6 m. `seen` gh, swl, swr, ev.
- Stage: 7.4 m wide (x -3.7 to +3.7), 4.25 m deep (front y = -9.6, back
  y = -13.85), 0.55 m high. `seen` approximations across hero/ev/swl.
- Scale anchors (`anchors`): door arch top about 3.4 m, leaf 2.2 m wide,
  chair seat 0.45 m, tables 0.75-0.85 m, crates 0.5 m, figure 1.8 m (mock-up
  aid only), bricks and floorboards at real scale. Sizes `inferred`.

### Concept camera recovery (estimates from the pictures)

| Picture | Eye height | Lens / horizontal FOV | Heading | Horizon and depth reads |
| --- | --- | --- | --- | --- |
| gh, ac, ev (same camera family) | ~1.6 m | wide, about 35 mm full frame, ~54-62 deg across | along -y down the hall from near the entrance at y ~ +12.5 to +13.5 | horizon just above mid-frame; fortune table ~3.5-4.5 m right foreground, trunk stack ~3-4 m left foreground, stage ~19-22 m; wide foreground floor |
| swl | ~1.6 m | ~24-28 mm, ~65-75 deg | from near the stage-right side toward the left wall (+x); stage appears at the right edge in the midground | wall bays shallow angle; stage post and curtain right third |
| swr | ~1.6 m | ~24-28 mm, ~65-75 deg | from the left side looking at the right wall across the hall; entrance cluster right third, cabinet left third | wall bays at slight angle; workbench centre |
| vb | ~1.6 m | ~22-24 mm, ~75-80 deg | from stage front looking +y toward the entrance doors | doors centre horizon mid; foreground side clusters mirrored and rearranged (see conflicts) |

Painted-perspective and generation cheats recorded: vb rearranges the
foreground clusters and is not a literal reverse projection; swl shows the stage at the right edge in the midground and invents some
wall depth; the hero family is the
master for the overall balance. Mock-up render cameras (separate from concept
cameras): hero (0, 13.45, 1.65) target (0, -9.0, 2.55) 18 mm; back
(0, -8.9, 1.7) target (0, 13.5, 2.5) 22 mm; side right/left 19 mm.

### Picture sections and what they show

| Picture | Picture sections (left to right / top to bottom) and 3D reading |
| --- | --- |
| gh | top: roof slopes with arched roof windows, trusses, purlins, rafters; upper sides: brick walls and inboard posts; centre back: stage, curtains, armchair, levitation box; left: shelf, trunk stack, cape rack, bench, prop table, ladder; right: shelf/cabinet, workbench, backdrops, crate, fortune table; floor: worn planks with sun pools and clear aisle |
| ac | same framing and sections as gh under afternoon light; right half floor sun patches, right wall window patches, fixtures dark |
| ev | same framing and sections as gh under evening light; stage spotlights, three truss-hung lanterns visible plus left pier lantern, table candles/lantern, workbench lamp; dim low sunset |
| swl | left third: entrance shelf/trunk/cape rack/wall rails; middle: workbench, prop table with arch lantern, chair, frames, ladder, crate with rope, birdcages; right: inboard post, stage, armchair, curtain, prop table side; wall top: roof windows and truss braces |
| swr | left third: stage-right diamond box on stand, side table, trunk stack, cabinet; middle: workbench with chains/bottles, hoop, birdcage, backdrops with crate/rope, lantern at post; right: wall rails, trunks, frames, ladder, shelf behind post; top: rafters, purlins, braces, roof windows |
| vb | centre: plain brick gable, two arched loading doors with 0.6 m pier; left/right: entrance clusters (shelves, racks, trunks, table, crates); top: roof windows, trusses, braces |

### View conflicts and governing decisions

| Conflict | Views | Governing | Decision |
| --- | --- | --- | --- |
| Entrance cluster order and foreground placement | vb vs gh | gh for hero composition; swr/swl for wall clusters | vb used for doors, gable, entrance wall rails and trunk stacks only |
| Hoops on right wall | swr shows one above workbench; gh far right shows one near entrance | both pictures | keep two hoops: hoop_right at y 0.5, hoop_entrance at y 10.3 |
| Backdrops and crate relation | gh/swr show crate on room side of rolls; moved mock-up has crate entrance-side beside shelf | gh, swr, swl | target crate on the room side of the rolls at the post: plan row sets -4.15, 2.05; roll tops lean on post |
| Diamond box facing | hero shows diamond toward audience (+y); swr shows it toward room (+x) | hero camera | faces +y; note in section 8 |
| Entrance chest table in hero frame | gh far right shows it in frame; our 18 mm hero camera leaves it outside | gh composition vs our camera | placed at right wall y 12.0-12.25, visible in back view; question Q5 |
| Roof window shape | pictures show tall twin round arches; flat mock-up uses rectangular | pictures | target arched twin lights; flat pass keeps rectangular stand-ins until shell refinement |
| Gable windows | spec listed 3+2, pictures show plain brick gables | pictures | none; plain brick (`by design`) |
| Truss-hung lantern count | ev shows three lit truss-hung lanterns; lighting plan specifies four | owner lighting plan vs ev | three seen positions plus one lighting-plan lantern marked inferred |
| Ladder right type and count | swr shows an A-frame step-ladder with box near the right workbench/cabinet; gh far right shows an A-frame near the right entrance | both views | two A-frame step-ladders: ladder_right at right entrance (-6.35, 10.3) per gh, and ladder_right_b near right workbench (-5.3, -1.9) per swr, each with box on a step |

## 2. Structural skeleton and connections

Load path: brick walls bear the wall plates; inboard posts bear the tie
beams; principal rafters bear on the wall plates and ridge, the king post
hangs from the ridge/rafter apex and carries the tie beam mid-span; struts
brace tie beam to king post; purlins bear on principal rafters; common
rafters bear on purlins and ridge; roof deck bears on rafters. Confidence:
`seen` for member types and layout in gh/swl/swr/vb; sizes and joints
`inferred`.

| id | member | section (m) | material / finish | span and ends | connections / bearings | angle / geometry |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | floor | 14 x 28 slab | worn timber planks, mid warm brown, boards along y, scuffed paths | full footprint | meets walls; stage sits on it | z = 0 |
| S02 | side walls | 0.5 thick | aged red-brown brick, lime mortar, soot/damp low | x = +/-7 inner face, y +/-14, z 0 to 5.2 | carry wall plates; inboard posts stand 2.2 m inboard | vertical |
| S03 | gable walls | 0.5 thick | same brick | y = +/-14, z 5.2 to 10.2 | on wall tops; plain brick, no windows | triangular 35.5 deg |
| S04 | wall plates | 0.26 x 0.26 | dark timber | along both walls at z 5.2, full length | borne by brick walls; principal rafter feet land here | horizontal |
| S05 | inboard posts | 0.36 x 0.36 | dark aged oak; base blocks 0.5 x 0.5 x 0.16 | floor z 0 to 5.2, x = +/-4.8 at 6 truss lines (12 total) | base block on floor; carries tie beam; braces branch from z 4.15 | vertical |
| S06 | post braces | 0.16 x 0.2 | dark timber | post z 4.15 to tie beam at x = +/-3.15 inward and x = +/-6.45, z 5.12 outward | tenon under tie beam and into post | 31 deg rise; concept branches taller curved Y ~1.5 m rise, mock-up straight stand-in |
| S07 | tie beams | 0.26 x 0.3 | dark timber | x -7 to +7 at each truss, z 5.1 | bears on inboard posts and wall plates; king post and struts hang/brace to it | horizontal |
| S08 | principal rafters | 0.22 x 0.26 | dark timber | eaves (+/-7, 5.2) to ridge (0, 10.2) each slope each truss | feet on wall plates; meet at ridge; carry purlins | 35.5 deg |
| S09 | king posts | 0.2 x 0.22 | dark timber | x 0, z 5.1 to 10.05 at each truss | hangs from ridge/rafter apex; carries tie beam mid-span | vertical |
| S10 | struts | 0.16 x 0.18 | dark timber | tie beam x = +/-3.0, z 5.1 to king post z 8.1 | mortised to tie beam and king post | V pair |
| S11 | ridge beam | 0.18 x 0.18 | dark timber | along y at z 10.0 | on principal rafters/king post apex | horizontal |
| S12 | purlins | 0.14 x 0.14 | dark timber | along y at s = 0.9 (z 5.60), 4.4 (z 7.64), 6.2 (z 8.68) where z = 5.2 + 5 s/8.602 - 0.12; clear of the window band 1.45-3.65 | on principal rafters; no member crosses window glazing | parallel to ridge |
| S13 | common rafters | 0.11 x 0.14 | dark timber | 4-5 per bay per slope between trusses, eaves to ridge (concept density) | on purlins and ridge | 35.5 deg |
| S14 | roof deck | 0.18 thick | dark planks, soot | over both slopes | on rafters | 35.5 deg |
| S15 | roof windows | 1.2 wide x 2.2 along slope | timber frame, iron glazing bars, clear glass; s measured from eaves, slope length 8.6 | 5 per slope, bay centres y = -11.2, -5.6, 0, +5.6, +11.2, s 1.45 to 3.65 | set in roof deck; purlins cut clear above and below | tall round-arched twin lights; flat pass rectangular stand-in |
| S16 | stage | 7.4 x 4.25 x 0.55 | worn timber boards, skirt panel | y -13.85 to -9.6, x +/-3.7 | on floor; back at curtain wall | top z 0.55 |
| S17 | stage steps | two flights each 1.0 wide, 2 treads, 3 risers 0.1833, footprint depth 0.6 | same timber, worn nosings | left flight x +1.45 to +2.45, right flight x -2.45 to -1.45, y -9.6 to -9.0 | against stage front; plain skirt and gap between flights (2.9 m gap); no centre stair, no cheek blocks | measured against armchair 0.95 width at same depth; risers 0.1833, treads 0.3 |
| S18 | back curtain and valance | back 7.15 x 4.7; pelmet 0.72 tall with scalloped swags and pale fringe | deep crimson velvet, dusty folds | back y -13.68, x -3.56 to +3.56, z 0.56 to 5.26; valance top at z 4.95 | hangs from overhead rail; valance across stage opening | 30 vertical pleats; swagged lower edge |
| S19 | side drapes | two gathered legs about 0.6 wide at tie-back, 1.0 at floor, height 4.7 | same crimson velvet, gold cord and tassel | x = +/-3.25, y = -10.1, z 0.55 to 5.0 | gathered to front corner of stage opening, tied back at z ~2.15 with gold cord/tassel; lower cloth spreads to stage floor | gathered profile, not flat slab |
| S20 | loading doors | 2.2 wide x 3.4 to arch top | dark oak leaves, semicircular head radius 1.1; iron vertical strap and 3 horizontal bands | entrance wall y = +14, centres x = +/-1.4, 0.6 m brick pier between | fixed/closed outward-opening in arched brick openings (no inward swing) | arch springs z 2.3 |
| S21 | wall recesses | 1.5 wide x 2.9 tall | dark brick recess at stage flanks y = -11.2 both walls; shallow blind same-brick arch right wall behind workbench y ~0.2; all other bays plain | on side walls | cut in brick face | arch radius 0.75 springing z 2.15 |

Confidence: structure members and positions `seen`; joints, section sizes and
angles `inferred`. Leaning items recorded in section 4 are targets: the flat
mock-up must tilt them to contact or record them upright.

## 3. Openings, fixed surfaces and reserved zones

- Roof windows per S15; no gable windows (plain brick gables `seen` gh, vb).
- Loading doors fixed/closed outward-opening; door swing zone kept clear in
  front y 13.4-14.0 and noted as no inward swing; if later opened inward,
  reserve x -3.6..+3.6, y 11.8..14.0.
- Clear central aisle x [-2, +2], y [-9, +12.5]; stage front and both
  flanking stair flights kept clear; stage top clear around focal items.
- Reserved camera stands: hero/back/side positions above; clear sightlines
  hero camera to stage gable and both side wall bays, back camera to
  entrance gable and doors; hanging fixture drops; rope/chain floor clutter
  stays outside the aisle.
- Side aisles x [4.2, 6.8] and [-6.8, -4.2] hold wall clusters, benches,
  shelves, trunks and crates.

Confidence: openings, gables, stage, steps and doors `seen`; exact widths,
depths and reserved bounds `inferred` from scale anchors.

## 4. Items

| id | item | count | tier | source | position / facing | support and gravity | parts, material, display detail | size (m) | confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| armchair | Victorian tufted armchair | 1 | hero | gh centre stage, ac, ev, swl | (+1.1, -11.0, 0.55), facing +y | rests on stage | carved dark wood frame, red velvet tufted back/seat, arms, legs | 0.95 x 0.85 x 1.35 | seen |
| levitation_box | brass-trimmed chest on trestle | 1 | hero | gh, ac, ev | (-0.9, -11.3, 0.55), facing +y | rests on trestle on stage | dark wood chest, red-brown lid, brass straps/corners, two trestle feet | 1.8 x 0.65 x 0.75 | seen |
| stage_spotlight_left/right | brass spotlight on tripod | 2 | standard | ev stage corners (inferred positions) | (+3.0, -10.2, 0.55) aim (0.5,-11.0,1.6); (-3.0, -10.2, 0.55) aim (-0.5,-11.0,1.6) | tripod feet on stage floor | brass barrel, 3 iron legs, yoke, warm lens | 0.75 x 0.75 x 1.7 | inferred ev |
| cape_rack | coat/cape and top-hat stand | 1 | hero | gh left mid, swl left | (6.0, 3.4, 0) yaw 70, in front of y=2.8 post | freestanding on 4-foot cross base | carved wood pole, crossbar, finial; two top hats; three garments: two long black capes and a dark robe with red-purple lining | 0.95 x 0.95 x 1.9 | seen |
| workbench_left | left workbench | 1 | standard | gh left, swl middle | (5.95, 1.0, 0), long axis y | on floor, 4 legs and lower shelf | dark wood top/legs; top: boxes, bottles, jars, cups, iron jug/tin, chain coil; lower shelf: cases/bottles/cartons; chains with padlocks draped from room-side edge to floor; chain pile and rope at foot | 0.85 x 2.2 x 0.92 | seen |
| workbench_right | right workbench | 1 | standard | gh right, swr middle | (-6.0, 0.2, 0), long axis y | on floor | same build; brass/teal props, bottles, chain drapes, floor pile | 0.85 x 2.2 x 0.92 | seen |
| vanishing_cabinet | tall glass-fronted cabinet | 1 | hero | gh right, swr left | (-6.35, -5.6, 0) yaw -90 facing room | on floor against right wall bay | dark carved wood, crown, glass front, red velvet-lined interior, shelves with brass/metal curios | 1.0 x 0.55 x 2.05 | seen; interior inferred |
| backdrops_bundle | rolled painted canvas backdrops | 5 rolls | hero | gh right mid, swr middle | base centre (-5.45, 2.5, 0), y span 2.08-2.93; leans +x toward post face x=-4.98 | bases on floor, rolls lean 11 deg onto post face; top contact z ~2.6-2.7 at post face, below post rail/brace zone | 5 canvas rolls with scenic painted patterns per roll: sky blue, rose, cream, blue-green, beige; brass/wood ends, heights 2.45-2.72 | 0.85 x 0.6 x 2.7 | seen |
| fortune_table | round draped table | 1 | standard | gh right foreground, vb | (-2.75, 10.3, 0) right of aisle | on floor | round top 0.95 dia, tan fringed cloth to floor, wood pedestal | 0.95 x 0.95 x 0.78 | seen |
| crystal_ball | crystal ball on brass stand | 1 | standard | gh table, vb | (-2.9, 10.25, 0.78) | on table | clear glass sphere 0.27 dia on ornate brass ring/stand | 0.28 x 0.28 x 0.36 | seen |
| candlestick_a/b/c | brass candlestick with candle | 3 | repeat | gh table, ev | (-3.32, 10.02), (-2.36, 10.08), (-2.5, 9.98), z 0.78 | on table | brass base/stem/cup, white wax candle, lit flame in evening only | 0.12 x 0.12 x 0.38 | seen |
| table_lantern | brass oil lantern | 1 | standard | gh table right, ev lit | (-2.3, 10.62, 0.78) | on table | brass base, glass globe, guard wires, cap, bail handle; glass dark day, lit evening | 0.3 x 0.3 x 0.4 | seen |
| tarot_cards | tarot/playing cards | 9 | blender | gh table | scattered on table around (-2.75, 9.95, 0.78) | on table | paper cards 0.058 x 0.088, printed backs/faces, flat | 0.75 x 0.5 area | seen |
| trunk_a/b/c | leather trunks, 3-high left foreground stack | 3 | standard | gh lower left, swl left | a (3.55,10.0,0), b on a z .48, c on b z .90 | stacked on floor | brown leather and dark brown/black-green leather trunks with brass corners/straps/handles, small locks | .85x.55x.48; .78x.5x.42; .7x.44x.36 | seen |
| suitcase_a | small leather suitcase in front of stack | 1 | standard | gh lower left | (2.75, 9.55, 0) yaw 30 | on floor | brown leather, brass corners, handle | 0.62 x 0.4 x 0.2 | seen |
| trunk_g | dark leather trunk under resting cage | 1 | standard | gh lower left, swl left | (5.85, 5.6, 0) in front of entrance-left shelf | on floor | dark leather trunk, brass bands | 0.85 x 0.55 x 0.5 | seen |
| trunk_e/f | stage-right trunk stack | 2 | standard | gh right stage, swr left | e (-5.75,-7.9,0), f on e z .48 | stacked on floor | dark leather trunk and smaller brown trunk, brass | .85x.55x.48; .78x.5x.42 | seen |
| suitcase_c | small suitcase stage-right | 1 | standard | gh right stage | (-5.2, -6.7, 0) yaw 35 | on floor | brown leather, brass corners | 0.62 x 0.4 x 0.2 | seen |
| trunk_h/i | right entrance trunk stack | 2 | standard | swr right, gh far right | h (-6.1, 9.4, 0), i on h z .48 | stacked on floor | dark leather trunks, brass fittings | .85x.55x.48; .75x.48x.4 | seen |
| suitcase_b | small suitcase right entrance | 1 | standard | swr right | (-5.65, 10.2, 0) yaw -20 | on floor | brown leather | 0.62 x 0.4 x 0.2 | seen |
| crate_left_1 | wooden crate entrance-left | 1 | standard | swl left, gh | (5.55, 6.4, 0) | on floor | dark wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_2 | wooden crate by prop table | 1 | standard | swl middle | (5.9, -4.7, 0) | on floor | wood slatted crate; rope coil on top | 0.65 x 0.5 x 0.5 | seen |
| crate_right_1 | wooden crate room side of backdrops | 1 | standard | gh right, swr middle | target (-4.15, 2.05, 0), room side of roll bundle, clear of post base; rope trailing | on floor | dark wood slatted crate, rope coil on top | 0.65 x 0.5 x 0.5 | seen |
| crate_right_2 | wooden crate right entrance | 1 | standard | swr right | (-6.05, 7.0, 0) | on floor | wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_3 | rope-tied wooden box left bench end | 1 | standard | gh right of cape rack, vb | target (5.15, 2.15, 0), right of cape rack/post foot; rope-tied | on floor | wood box with rope tie | 0.55 x 0.45 x 0.45 | seen |
| crate_stage_left | small chest stage-left corner | 1 | standard | swl right third | (4.4, -9.4, 0) | on floor | wood chest with brass | 0.6 x 0.45 x 0.42 | seen |
| wall_shelf_left_a | shelf unit behind left workbench | 1 | background | swl middle, gh | (6.72, 0.8, 0) against wall | wall-fixed/floor-standing | dark wood 3-4 levels holding trunks, cases and boxes | 0.45 x 1.5 x 2.2 | seen |
| wall_shelf_left_b | shelf unit left entrance corner | 1 | background | swl left, gh far left | (6.74, 6.8, 0) against wall | against wall | 3-4 levels with trunks, cases, boxes | 0.45 x 1.4 x 2.1 | seen |
| wall_shelf_right_a | shelf unit right behind backdrops post | 1 | background | swr right third | (-6.95, 3.7, 0) yaw 180 | against right wall | 3-4 levels with cases, boxes | 0.45 x 1.3 x 2.2 | seen |
| ladder_left | wooden ladder | 1 | blender | swl middle | base (6.55, -4.55, 0), top leans on wall at ~10 deg | leaning, top contact on left wall | two rails, 7 rungs, wood | 0.5 x 0.14 x 2.5 | seen |
| ladder_right | wooden A-frame step-ladder | 1 | blender | gh far right | (-6.35, 10.3, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5-6 steps, wood; small box on step | 0.55 x 0.7 x 1.8 | seen |
| ladder_right_b | wooden A-frame step-ladder near right workbench | 1 | blender | swr middle | (-5.3, -1.9, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5 steps, wood; small box on step | 0.55 x 0.7 x 1.6 | seen |
| frames_left | leaning blank panels left entrance | 3 | background | gh far left, swl left | base (6.83, 4.65, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall x=7.0 z~1.14 | dark wood frames/canvas blanks, heights 0.8-1.15 | 0.75 x 0.18 x 1.15 | seen |
| frames_left_b | leaning panels behind left prop table | 3 | background | swl middle/right | base (6.83, -6.15, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall z~1.04 | tall blank panels/frames | 0.75 x 0.18 x 1.05 | seen |
| frames_right_b | leaning boards right mid-wall | 3 | background | swr left-middle | base (-6.83, -2.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.09 | boards/panels | 0.75 x 0.18 x 1.1 | seen |
| frames_right | leaning panels right entrance | 3 | background | swr right, gh far right | base (-6.83, 11.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.24 | dark panel and boards | 0.8 x 0.18 x 1.25 | seen |
| chains_left | wall chain/padlock rail left | 1 | blender | gh left, swl left | (6.92, 3.2, 1.7) yaw 90, rail y 2.5-3.9 | fixed on left wall behind cape rack | iron rail, 6 chains, padlocks | 1.4 x 0.06 x 0.9 | seen |
| chains_left_b | wall chain rail left entrance | 1 | blender | gh far left, vb | (6.92, 8.6, 1.75) yaw 90 | fixed on left wall above trunk stack | 6 chains and padlocks | 1.4 x 0.06 x 0.9 | seen |
| chains_right_b | wall chain/padlock rail right entrance | 1 | blender | swr right third, gh far right | (-6.92, 8.8, 1.7) yaw 90 | fixed on right wall above trunk stack | 6 chains and padlocks | 1.3 x 0.06 x 0.85 | seen |
| hooks_wall_left | wall hook rail with rings | 1 | blender | swl left, gh left | (6.88, 2.05, 1.9) yaw 90 | fixed on left wall near workbench | iron rail with 4 hooks and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_left_b | wall hook rail left entrance | 1 | blender | gh far left | (6.88, 9.45, 1.95) yaw 90 | fixed on left wall | hooks and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_right | wall hook rail right entrance | 1 | blender | swr right third | (-6.88, 8.9, 2.0) yaw -90 | fixed on right wall | hooks and rings projecting into room | 0.5 x 0.05 x 0.8 | seen |
| hoop_right | large iron hoop above right workbench | 1 | blender | swr middle, gh right | (-6.9, 0.5, 2.6) | flat on right wall | iron ring 0.5 dia | 0.55 dia | seen |
| hoop_entrance | large iron hoop right entrance | 1 | blender | gh far right | (-6.9, 10.3, 2.6) | flat on right wall | iron ring 0.5 dia | 0.55 dia | seen |
| birdcage_left_a/b/right_a/right_b | hanging birdcages | 4 | standard | gh left/right, swl, swr | anchors on tie beam underside z 4.95: (6.55, 2.8) chain drop 1.45; (6.5, -2.8) drop 1.15; (-6.3, 2.8) drop 1.35; (-6.5, 8.4) drop 1.65 | chain top at beam underside z 4.95, cage top at 4.95 - drop, cage hangs below | brass rings, dome, 8 bars, bottom ring, hook, circular-link chain | 0.42 dia x 0.62 cage | seen |
| birdcage_resting | resting birdcage on dark trunk | 1 | standard | gh far left, swl left | (5.85, 5.6, 0.50 base) on trunk_g top z 0.50 | rests on trunk_g | same cage, no chain | 0.4 x 0.6 | seen |
| diamond_box | diamond-window magic box on tall stand | 1 | background | gh right stage, swr left, swl right, vb, ev | (-4.5, -9.3, 0), front faces +y | on floor beside stage front-right | dark wood box on 4-legged stand, brass-framed diamond on front, red strap | 0.5 x 0.4 x 1.5 | seen |
| side_table | side table with chest and papers | 1 | background | swr left edge, gh | (-6.55, -9.0, 0) against right wall at stage corner | on floor | dark wood table, red-brown chest with brass band, paper sheets | 0.6 x 1.2 x 0.8 | seen |
| prop_table | left second prop table | 1 | standard | gh left stage, swl middle, ev | (5.5, -5.8, 0) long axis y | on floor | dark wood table, lower stretcher, small boxes toward y -5.35 and -6.25 clear of lantern base footprint (0.4 x 0.3 m at -5.8) | 0.6 x 1.4 x 0.85 | seen |
| arch_lantern | arch-top cage/lantern prop | 1 | background | swl middle/right, ev | (5.5, -5.8, 0.85) on table centre, clear of boxes at -5.35 and -6.25 | rests on prop_table | black arch-top box, gold front panel, round ornament | 0.4 x 0.3 x 0.55 | seen |
| chair_left | wooden chair at prop table | 1 | background | swl middle | (4.7, -6.4, 0) yaw -35 facing table | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen |
| stool_right_a | small stool by cabinet | 1 | background | swr left | (-6.15, -4.4, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| stool_right_b | small stool by right workbench | 1 | background | swr left-middle | (-5.2, -0.75, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| floor_lantern | oil lantern on floor by right post | 1 | standard | swr right third | (-6.05, 2.95, 0) | on floor beside y=2.8 post | brass/glass oil lantern, unlit day, lit evening | 0.3 x 0.3 x 0.42 | seen |
| entrance_chest_table | open chest table (merged with square box stand) | 1 set | background | gh far right | (-6.55, 12.25, 0) against right entrance wall | on floor | wood table, open leather chest, square wood box with brass plate on the same table (merge decision Q5); visible in back view | 0.5 x 0.95 x 0.85 | seen |
| post_rope | rope coil on right post y=-2.8 | 1 | blender | swr left | (-4.62, -2.8, 1.55) | hung on post face | 2 rope rings and tail | 0.3 x 0.3 | seen |
| post_rope_left | rope coil and hook on left post y=-2.8 | 1 | blender | swl middle | (4.62, -2.8, 1.55) | hung on post face | rope coil, iron hook | 0.3 x 0.3 | seen |
| pulley_right | ceiling pulley block and ropes | 1 | background | gh right post, swr middle | (-6.8, 2.8, 4.95) from tie beam underside, drop 2.0 | hung from y=2.8 truss | wood block, wheel, iron band, rope drops and hook | 0.2 x 0.2 x 2.0 | seen |
| pier_lantern | iron lantern on left post y=2.8 | 1 | standard | swl left, ev | (4.55, 2.8, 2.55) on bracket | fixed to left post with bracket | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | seen ev |
| workbench_lamp | shaded brass work lamp | 1 | standard | ev right bench | (-6.05, 0.85, 0.92) on bench top clear of boxes | rests on workbench_right | brass arm/shade, bulb, lit evening | 0.25 x 0.25 x 0.35 | inferred ev |
| hanging_lantern_stage | lantern over stage apron | 1 | standard | ev centre upper | anchor (0.3, -8.4, 4.95) beam underside, drop 1.0 -> lantern z ~3.95 | hung from y=-8.4 tie beam | brass cap, glass, flame, base, chain; lit evening | 0.35 x 0.35 | seen ev |
| hanging_lantern_aisle_a | lantern left of stage centre | 1 | standard | ev left upper | anchor (1.1, -2.8, 4.95) on y=-2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung directly from y=-2.8 tie beam, no bracket | same lantern; lit evening | 0.35 x 0.35 | fixture presence seen ev; anchor inferred |
| hanging_lantern_aisle_b | lantern over audience-side aisle | 1 | standard | lighting-plan.md owner decision (not seen in ev) | anchor (-0.9, 2.8, 4.95) on y=2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung from y=2.8 tie beam | same lantern; lit evening | 0.35 x 0.35 | inferred plan |
| hanging_lantern_work | lantern toward right mid | 1 | standard | ev upper right | anchor (-2.8, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span |x|<3.15, drop 1.2 -> lantern z ~3.75 | hung from y=2.8 tie beam at x=-2.8, clear of posts and braces | same lantern; lit evening | 0.35 x 0.35 | fixture presence seen ev; anchor inferred |
| door_lantern_left/right | wall lanterns by loading doors | 2 | standard | lighting-plan.md owner decision (not in pictures) | (+/-3.3, 13.86, 2.5) | wall bracket at door jambs | iron/glass lantern, lit evening | 0.26 x 0.26 x 0.4 | inferred plan |
| rope_coil_right | rope coil on crate_right_1 | 1 | blender | swr middle | target (-4.15, 2.05, 0.5), on crate top | rests on crate_right_1 | rope coil and tail | 0.36 dia | seen |
| rope_coil_left | rope coil on crate_left_2 | 1 | blender | swl middle | (5.9, -4.7, 0.5) | rests on crate_left_2 | rope coil | 0.36 dia | seen |
| rope_floor_left | rope coil at left bench foot | 1 | blender | gh left, swl middle | (5.05, 0.15, 0) | on floor | rope coil | 0.34 dia | seen |
| rope_floor_right | rope coil at cabinet foot | 1 | blender | swr left | (-5.45, -5.15, 0) | on floor | rope coil | 0.34 dia | seen |
| chains_floor_left | floor chain coil left entrance | 1 | blender | gh far left, swl left | (4.9, 6.3, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| chains_floor_right | floor chain coil right entrance | 1 | blender | swr right | (-5.5, 8.1, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| rolled_poles_left | rolled poles/canvases by left prop table | 3 | background | gh left stage, swl middle | base (5.92, -7.1, 0), tops toward left wall +x | bases on floor, lean 25 deg to left wall; lengths 2.2-2.4 m; top centres reach x~6.93 with radius touching wall at z 2.0-2.2 | rolled canvas/wood poles, 2.2-2.4 tall | 0.15-0.2 dia x 2.2-2.4 | seen; to add |
| tub_left | standing stave tub near left prop table | 1 | background | swl middle | (5.15, -7.35, 0) | freestanding on floor, upright | wooden stave tub, iron hoops, open top | 0.5 dia x 0.45 | seen; to add |
| chair_left_2 | second wooden chair near ladder/frames | 1 | background | swl right third | (5.75, -7.9, 0) yaw 25 | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen; to add |
| bench_jug_left | metal jug/tin on left bench top | 1 | blender | gh left bench | (5.65, 0.05, 0.92) on workbench_left top, clear of boxes | rests on workbench_left | iron/brass jug or tin canister | 0.18 dia x 0.24 | seen; to add |
| human_scale_figure | 1.8 m grey scale figure | 1 | mockup | none (mock-up aid only) | (2.1, -4.2, 0) | on floor | grey block figure | 1.8 tall | by design |

## 5. Clusters and dressing density

- Stage zone: back and side curtains gathered at front corners with
  tie-backs, swagged valance; armchair left of centre, levitation box right;
  two spotlights on stage floor front corners. Front: two flanking stair
  flights with plain skirt between. Front-to-back: spotlight > armchair/box >
  back curtain; valance over all. Calm, clean stage floor.
- Stage-right corner (x -6.6 to -4, y -10 to -6.5): diamond box on stand
  closest to steps (in front), side table with chest/papers behind toward
  wall, trunk_e/f and suitcase_c along wall in front of cabinet; cabinet at
  y=-5.6; stool a between cabinet and frames; frames right_b and stool b
  toward workbench. Occlusion: stage post line and diamond box overlap shelf
  bottom; cabinet hides wall bay behind.
- Right mid and backdrops (y -2.8 to +4.5): workbench right, workbench lamp,
  floor clutter, post at 2.8 with floor lantern and pulley; backdrops lean
  on post stage side, crate_right_1 with rope on room side of rolls; shelf
  right_a behind post; hoop_right above bench; birdcage right_a near wall
  above rolls; post_rope on -2.8 post; rope_floor_right at cabinet foot; ladder_right_b
  A-frame step-ladder with box at (-5.3,-1.9) between stool b and frames
  right_b. Order: workbench/lamp > post/floor lantern > rolls > crate/clutter;
  ladder frame stands in front of frames/wall; post hides shelf; crate hides
  roll bases; bench hides shelf bottom.
- Right entrance (y 6 to 13): crate_right_2, trunks h/i, suitcase_b, frames
  right, ladder right A-frame, floor chain coil, wall rails chains/hooks,
  hoop_entrance, elevated birdcage right_b, entrance chest table at 12.25.
  Order: chain pile/trunks/ladder > wall rails > hoop; rails behind trunks,
  birdcage hangs close to wall.
- Left entrance (y 4.5 to 11): shelf left_b, dark trunk_g with resting cage,
  crate_left_1, leaning frames_left, 3-high trunk stack a/b/c and suitcase_a,
  wall chain/hook rails, floor chain coil. Order: trunk stack/frames/shelf >
  wall rails; cage rests on trunk; rails above trunk stack.
- Left mid (y -2.8 to 4.5): cape rack in front of y=2.8 post with pier
  lantern above; left workbench behind post line with shelf left_a behind,
  wall chains/hooks, hanging cage left_a, crate_left_3 at bench entrance end,
  rope coil at foot; hanging cage left_b and post_rope_left at -2.8 post; bench_jug_left on left
  bench top. Order: rack > workbench > shelf/wall; post lap hides shelf edge;
  cape rack hides wall rail behind.
- Left stage-left bay (y -8.4 to -2.8): prop table with arch lantern at
  centre, chair aisle side, frames_left_b behind, ladder_left leaning wall,
  crate_left_2 with rope coil, rolled poles leaning wall at stage end, tub
  near them, crate_stage_left near corner, chair_left_2 at 5.75,-7.9 near frames;
  pier lantern is on left mid post y=2.8. Order: chair > table/arch lantern
  > crate > frames > wall.
- Fortune table cluster right foreground (-2.75, 10.3): table, crystal ball,
  3 candles, oil lantern, 9 cards; cloth covers pedestal. Calm aisle between
  it and left stack.
- Reserved calm: central aisle x [-2,2] empty; front stage steps clear;
  plain brick stretches between wall rails/shelves.

Confidence: cluster membership and counts `seen`; small exact positions
`inferred` from scale anchors.

## 6. Lighting and shadow plan

### Afternoon state (ac)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | afternoon sun | directional sun | high from +x (hero-left) through the 5 left roof-slope windows toward -x and slightly +y, down | parallel beam, strong (relative 1.0) | neutral white ~5600-6000K, slight warm | yes, crisp window-bar shadows and truss shadows on floor/right wall | bright window-shaped patches on right half floor (x ~ -2.5 to -0.2, y ~ -7 to +8), higher patches on right wall and right stage-flank; matched ac |
| A2 | sky fill | world sky through roof windows | outside above, diffuse | weak cool fill (relative 0.15-0.2) | pale blue-white ~8000K | no direct crisp shadow | soft lift in upper roof, trusses and far corners; outside glass reads bright pale blue-white; no constant interior ambient |
| A3 | floor bounce | diffuse bounce from sunlit floor/right wall | upward and inward from patches | low (relative 0.08-0.12) | warm timber bounce | soft, no crisp edge | warm under-lit planes on wall/bench faces, fills shadows near patches |
| A4 | all practicals | off | - | 0 | - | - | flames/lenses/lanterns dark; stage spots dark |

Mist/dust: faint dust haze only in the sun beams from roof windows; no haze
in dark areas. Dark gaps: left mid stage bay, ceiling corners, behind stage
curtain wings, under benches. Reflection: glints on brass/lantern glass,
crystal ball, cabinet glass from window/sky only.

### Evening state (ev)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | low sunset | directional sun | low from -x (hero-right) through right roof-slope windows toward +x/+y, grazing | parallel, weak (relative 0.2 vs A1) | deep orange ~2000-2500K | yes, thin dim long shafts and narrow patches | dim amber shaft near stage/upper roof and narrow floor/wall patch; matched ev; much weaker than afternoon |
| E2 | sky dusk | world sky through windows | outside, dim | very low (relative 0.04) | deep blue ~10000K+ | no crisp shadow | blue window panes and faint blue lift on gable/roof edge; ev |
| E3 | stage spotlights left/right | spot on tripods | on stage front corners (3.0,-10.2,2.0)/( -3.0,-10.2,2.0) aiming at stage centre items | narrow cone ~32-36 deg, strong warm (relative 1.0), casts sharp shadows | warm ~3000K | yes, crisp prop shadows on curtain/stage | two visible cones on red curtain, armchair and levitation box, warm rim on brass bodies; ev |
| E4 | truss-hung lanterns (3 seen) | point/wide spot | stage apron (0.3,-8.4,~3.95), left of stage centre (1.1,-2.8,~4.15), over right mid at (-2.8,2.8,~3.75) | ~wide downward cone/point, medium warm (relative 0.35 each), shadows yes soft | warm ~2700K | soft | small round pools on floor/stage apron and bench side; three lit hanging lanterns visible in ev |
| E5 | fourth truss lantern (lighting plan) | point/wide spot | (-0.9, 2.8, ~4.15) | medium warm (relative 0.35) | warm ~2700K | soft | inferred from lighting-plan.md; not visible lit in ev |
| E6 | table candles x3 + table lantern | points (flames) | on fortune table at z ~1.2 (candles), lantern glass z ~0.95 | tiny points (relative 0.04 each candles, 0.12 lantern) | ~1850K candles, ~2400K lantern | small soft/tight shadows | bright specular sparkle on crystal ball, glass cards, tablecloth and brass; ev |
| E7 | workbench lamp | spot/desk lamp | above right workbench (-6.05,0.85,~1.1) aimed down at bench | ~70 deg medium (relative 0.25) | warm white ~2800K | yes | local pool on bench clutter, bottles, cabinet side; ev |
| E8 | pier lantern | point | left post y=2.8 (4.55,2.8,2.55) | wide point (relative 0.3) | warm ~2700K | soft | warm pool on cape rack, hats, wall behind; ev |
| E9 | door lanterns left/right | point/wall lantern | (+/-3.3,13.86,2.5) | medium (relative 0.2 each) | warm ~2700K | soft | pools on loading doors and entrance wall; inferred from lighting-plan.md, not in pictures |
| E10 | fixtures glow | emissive surfaces | flames, bulbs, lantern glass, spot lenses | emissive strength as source | as above | no | visible bright points and glows at each fixture; ev |
| E11 | bounce and mist | diffuse bounce from pools | reflecting off floor/curtain/props | low relative | warm | soft | warm bounce on nearby surfaces only; dust haze only in sunset shafts and spotlight cones; dark gaps between every pool; ev |

No constant interior ambient; E2 and E1 minimal; outside through glass in
ev reads deep blue dusk. Reflections: brass, crystal ball, glass cabinet,
lantern glass catch warm highlights from E3/E4/E6/E7/E8.

## 7. Materials, use and wear

- Brick walls: aged red-brown brick with pale lime mortar, soot and damp low,
  light efflorescence; worn corners.
- Timber structure: dark aged oak, dust on horizontal ledges/tops, lighter
  worn hand-height patches on posts/braces.
- Floor: worn wide planks along hall, warm mid brown, darker path along
  centre aisle, stage steps and door, scuffs and dust in joints.
- Stage and steps: darker scuffed boards, worn nosings; crimson velvet
  curtains with dust in lower folds and sheen on ridges; gold cord/tassel on
  side tie-backs.
- Metals: brass on stands, lamp bases, cabinet fittings, spotlights,
  lanterns, trunk corners, chest bands: tarnished satin with bright
  highlights; iron on chains, hoops, hooks, door straps: blackened with rust
  in recesses; tin/steel inside lanterns; wooden stools and chairs (not
  iron).
- Wood furniture: dark stained oak with chipped edges and lighter wear at
  handles, table edges, chair arms.
- Trunks: brown leather and dark brown/black-green leather with brass
  corners/straps; suitcases brown leather; crates dark slatted wood with
  faint stencils (no readable text at camera).
- Fabrics: black/dark capes with red-purple lining; tan fringed tablecloth;
  painted canvas backdrops with scenic sky/rose/cream/blue-green painted
  patterns, dust and curled ends.
- Glass: clear crystal ball strong specular; dusty cabinet panes; lantern
  globes; dirty roof window glazing with dark iron bars.
- Paper: aged tarot/playing cards with slightly yellowed edges and simple
  printed backs/faces.
- Use: dusty working prop store; dense clusters at benches and along walls;
  calm aisle; chains draped at benches; ropes on crates/floor; cards scattered
  on fortune table.

Confidence: material classes and colours `seen` in gh/ac/ev/swl/swr; surface
wear amounts and exact grain `inferred` until material stage calibration.

## 8. Ambiguities, decisions and author questions

Hidden sides or interiors inferred: cabinet interior shelves/curios, shelf
contents, backs of furniture/trunks, curtain backs/folds, stage behind
curtains, box contents, card faces. Standard neutral choices recorded.

Numbered questions for the author:
1. Roof windows: build tall round-arched twin lights in the shell refinement,
   or keep rectangular flat stand-ins for the first mock-up pass? (Target
   arched.)
2. Entrance chest table sits outside our 18 mm hero camera frame though
   visible in gh far right; keep at right wall y 12.25 (back view) or move
   hall-ward and adjust cluster? (Current: keep; record.)
3. Braces: upgrade to taller curved Y branches, or accept straight stand-ins
   for flat pass? (Current: straight; record.)
4. Fourth truss-hung lantern is from lighting-plan.md, not ev-a2; keep it or
   use only the three seen lanterns? (Current: keep as inferred plan.)
5. Entrance chest table is a merge of an open chest table and a separate
   square box on a stand; split into two separate items or accept merge?
   (Current: accept merge; record.)
6. Backdrops crate target moves to room side (-4.2,2.3); confirm it stays
   outside reserved aisle x [-2,2] and clear of post base. (Current: yes.)

Other decisions: diamond box faces +y (hero view), roof windows rectangular
stand-in for flat pass, gables plain brick, entrance door fixed/closed.

## 9. Provenance

| Plan id / group | Picture(s) and region | Mock-up registry id | Model id |
| --- | --- | --- | --- |
| S01-S04 shell | all views | shell_floor, shell_walls | shell |
| S05-S06 posts+braces | gh left/right, swl, swr | shell_trusses | shell |
| S07-S14 trusses/purlins/rafters | gh top, swl top, swr top, vb | shell_trusses | shell |
| S15 roof windows | gh top, swl top, ev top, vb top | shell_roof | shell |
| S16-S17 stage + two flights | gh centre, ac, ev, swl | shell_stage | shell |
| S18-S19 curtains + valance + tie-backs | gh centre, ev, swl | shell_curtains | shell |
| S20 doors | vb centre | shell_doors | shell |
| S21 wall recesses | swl right third, gh right of stage, swr centre | shell_walls | shell |
| armchair, levitation_box | gh centre, ac, ev | armchair, levitation_box | hero |
| stage_spotlight_left/right | ev stage corners | stage_spotlight_left/right | standard |
| cape_rack | gh mid-left, swl left | cape_rack | hero |
| workbench_left/right | gh left/right, swl middle, swr middle | workbench_left/right | standard |
| vanishing_cabinet | gh right mid, swr left | vanishing_cabinet | hero |
| backdrops, crate_right_1, rope_coil_right | gh right mid, swr middle | backdrops_bundle, crate_right_1, rope_coil_right | hero/standard |
| fortune table set | gh right foreground, vb, ev | fortune_table, crystal_ball, candlestick_a/b/c, table_lantern, tarot_cards | standard/repeat |
| left foreground stack | gh lower left, swl left | trunk_a/b/c, suitcase_a | standard |
| left entrance cluster | gh far left, swl left | wall_shelf_left_b, trunk_g, birdcage_resting, frames_left, crate_left_1, chains_left_b, hooks_wall_left_b | background/standard |
| left mid cluster | gh left, swl middle, ev | workbench_left, bench_jug_left, wall_shelf_left_a, cape_rack, chains_left, hooks_wall_left, birdcage_left_a, crate_left_3, rope_floor_left, pier_lantern | standard/blender |
| left stage bay | gh left stage, swl middle/right, ev | prop_table, arch_lantern, chair_left, frames_left_b, ladder_left, crate_left_2, rope_coil_left, crate_stage_left, rolled_poles_left, tub_left, chair_left_2 | standard/background |
| right stage corner | gh right stage, swr left, swl right, vb, ev | diamond_box, side_table, vanishing_cabinet, trunk_e/f, suitcase_c, stool_right_a, frames_right_b, stool_right_b, post_rope | background/standard |
| right mid/backdrops | gh right, swr middle, vb | workbench_right, workbench_lamp, floor_lantern, pulley_right, backdrops_bundle, crate_right_1, rope_coil_right, wall_shelf_right_a, hoop_right, birdcage_right_a, ladder_right_b | standard/hero |
| right entrance cluster | swr right, gh far right, vb | crate_right_2, trunk_h/i, suitcase_b, frames_right, ladder_right, chains_floor_right, chains_right_b, hooks_wall_right, hoop_entrance, entrance_chest_table, birdcage_right_b | standard/background |
| truss/aisle lanterns | ev for stage/aisle_a/work; lighting-plan for aisle_b | hanging_lantern_stage/aisle_a/aisle_b/work | standard |
| door lanterns | lighting-plan.md (inferred) | door_lantern_left/right | standard |
| floor/wall clutter | gh/swl/swr/ev | rope_floor_left/right, rope_coil_left/right, chains_floor_left/right, hooks_wall_left(_b), chains_left(_b), chains_right_b, post_rope_left | blender |
| scale figure | none (mock-up aid) | human_scale_figure | none |
