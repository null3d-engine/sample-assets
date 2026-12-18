# Scene plan: Warehouse of Illusions

Master concept picture: `a-golden-hour.png` (the dressed hero room). It is the ultimate authority on what is in the scene; where another picture disagrees, the master governs, and the other five accepted pictures supply what the master cannot show.



### Hall width scaling

The whole scene is compressed in x by one factor S = 0.78: every x
coordinate, x offset and x dimension in this plan, `layout.json` and
`build_mockup.py` takes its base value times 0.78; y, z, heights and
y-spans are unchanged. Contacts and clearances stay exact because the same
factor applies to the shell and every item. Resulting key dimensions: hall
width 10.92 m (side walls x +/-5.46, thickness 0.39), inboard posts x
+/-3.744 (post spacing 7.488 m, clear wall-to-post-face aisle 1.794 m),
stage width 5.772 m (x +/-2.886), curtain 5.46 m wide, roof rise 7.29 m
over run 5.46 m (pitch 53.2 deg, slope 9.108 m), roof windows occupy base
x 3.70..5.04 scaled to 2.89..3.93. `layout.json` holds `hall.x_scale =
0.78`; the builder applies it to every mesh vertex, light and camera. Flat
mock-up stand-in rounds (crystal ball, table, barrels) compress to ellipses
in x; final models are built round to the compressed dimensions.

Concept set (accepted): `a-golden-hour.png` (gh, hero dressed room),
`afternoon-clear.png` (ac, afternoon light), `evening-practicals-a2.png`
(ev, evening light), `view-back.png` (vb, entrance end),
`side-wall-left-v2.png` (swl, left wall), `side-wall-right.png` (swr, right
wall).
Frame: origin at floor centre of the aisle, +x = left of the hero picture,
+y = entrance end, -y = stage end, +z = up, metres.

#### Final-frame structure reference

All section 2-4 table x coordinates are base values; the final built frame is
base x multiplied by 0.78, y and z unchanged. Final values for members:
hall 10.92 x 28.0 m; side walls x +/-5.46 (base thickness 0.5), brick top
z 2.91; post rows x +/-3.744 (base post 0.36 wide in x, 0.36 in y), base
blocks 0.39 wide in x; post heads z 5.2; roof plane z = 10.20 - 1.3352|x_f|,
pitch atan(7.29/5.46) = 53.17 deg, slope sqrt(5.46^2 + 7.29^2) = 9.11 m,
rafter underside z_u = 10.012 - 1.3352|x_f| (2.722 at x_f 5.46, 5.012 at
3.744); S04 wall plate centre x +/-5.46 (final width 0.203; top 2.72);
S22 blocked post-line girder chords x +/-3.744 (final width 0.203), z 4.56..4.95; no S23 upper
chord x +/-5.008 (final width 0.203), z 3.28, lower chord x +/-5.46, strut
run 0.452, rise 0.43, 43.6 deg; S06 inward run 1.287 rise 0.90 = 35.0 deg,
outward run 1.014 rise 0.36 = 19.5 deg; S12 purlins built at slope
numerator s 1.20, 2.45, 5.35 and 6.80 along the base slope of 10.107 m: final x
+/-4.812, +/-4.136, +/-2.567 and +/-1.786, centre z 3.60, 4.51, 6.60 and
7.64 (plane minus 0.171); S05-ext post upper extensions final x +/-3.744
(0.281 x 0.36), z 5.2..6.8; S13 common rafters run at 13 per bay per slope
(0.4 m centres; y offsets 0.40..5.20 in the 5.6 m bay, y not compressed),
11 cut at windows and 2 full at offsets 2.0 and 3.6; vertical depth 0.167;
S14 slatted soffit boards 0.09 wide x 0.035 thick at 0.15 m centres along the
9.11 m slope, 102 segments per bay per slope, 1020 total; S15 roof windows: 15 per slope, each arched 1.34 m wide x
1.93 m along slope, final x 2.889..3.931, z 4.95..6.34;
S16 stage final x +/-2.886, y -13.85..-9.6, z 0.55; S17 steps final x
+/-1.412..+/-2.496; S18 curtain final x +/-2.714, z 0.55..3.30, rail
z 3.42; S19 drapes final x +/-2.535, z 0.55..3.35; S20 doors final centres
+/-1.092, opening width 1.716, arch radius 0.858; S21 flank door openings
1.17 wide x 2.9 tall; S25 pilasters at truss lines, 0.273 wide x 0.117 deep x full wall
height to the plate underside.
Roof ridge cap timber base 0.5 x L x 0.14 at z 10.29 (z 10.22..10.36)
overlaps the deck apex 0.20 each side and bears on the rafters/ridge beam.
Leans in the final frame: ladder 10 deg base (effective x-tilt in compressed
frame atan(0.78 tan10)=7.8 deg), backdrops lean in two facing groups (left 8.6-15.0 deg, right 10.5-12.5 deg), rolled
poles 25 deg base (19.7 deg), frames 8.5 deg base (6.6 deg). Clear aisle
final x [-1.285, 1.285]; side aisles final 3.276..5.304.


## 1. Frame, cameras and dimensions

- Envelope (final built frame): hall 10.92 m wide (base 14.0, x_scale 0.78),
  28.0 m long, ridge 10.2 m, post heads 5.2 m, five bays of 5.6 m, six truss
  lines at y = -14.0, -8.4, -2.8, +2.8, +8.4, +14.0. Low brick side walls
  final x +/-5.46, top z 2.91 m; roof passes through post heads at
  (x +/-3.744, z 5.2) and descends to low eaves at (x +/-5.46, z 2.91):
  pitch atan(7.29/5.46) = 53.17 deg, slope length 9.11 m. Nave between post
  lines 7.488 m; clear wall-to-post-face aisle 5.46 - (3.744 - 0.14) =
  1.856 m. `seen` gh/swl/swr/ev; dimensions `inferred`.
- Inboard structural posts (final frame): two per truss line at x = +/-3.744 m
  (base 0.36 square at +/-4.8; final width 0.281 in x, 0.36 in y), floor to
  tie beam, base blocks 0.39 wide x 0.5 x 0.16 m. Each post carries an upper
  extension S05-ext (final 0.281 x 0.36 m) from the post head z 5.2 to z 6.8,
  rising behind the principal rafter and read against the roof-window glazing
  in the master picture.
- Stage (final frame): 5.772 m wide (x -2.886 to +2.886; base 7.4 x +/-3.7),
  4.25 m deep (front y = -9.6, back y = -13.85), 0.55 m high.
- Scale anchors (`anchors`): door arch top about 3.4 m, leaf 2.2 m wide,
  chair seat 0.45 m, tables 0.75-0.85 m, crates 0.5 m, figure 1.8 m (mock-up
  aid only), bricks and floorboards at real scale. Sizes `inferred`.

### Hero reference camera fit (owner ruling)

The final experience uses a free-fly camera, so the mock-up cameras are
reference viewpoints for matching the pictures, not a constraint on the
room's proportions. The scene keeps its planned roof and post heights; the
hero reference camera (eye height, target height and lens) is fitted to the
concept picture's vertical composition.

Fitted reference camera: eye (0, 13.45, 2.10), target (0, -9.0, 2.10),
24 mm, level. It projects the y=2.8 tie beam at y 108..132 (concept
96..142), curtain top 318..325 (concept 320), fortune table top about 612,
keeping the whole foreground table set in frame. Horizontal landmarks sit
6-85 px from the concept boxes (tie span 46.9 per cent against 59.4 per
cent; left post +85 px, right post -75 px): the compressed hall's proportions do not close exactly on the
picture; this compromise keeps every foreground item visible.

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
cameras, base coordinates before the 0.78 width compression): hero
(0, 13.45, 2.10) target (0, -9.0, 2.10) 24 mm; back (0, -8.9, 1.7) target
(0, 13.5, 2.5) 24 mm; side_right (5.0, -5.0, 1.6) target (-6.6, 2.0, 2.3)
16 mm; side_left (-1.5, 10.8, 1.7) target (5.5, -0.5, 2.4) 22 mm. The hero field at 24 mm from eye z 2.10 m, level, over the
0.78-compressed hall frames the y=2.8 tie beam at rows 108..132, the curtain
top at 318..325 and the fortune table top at about 612, with the left trunk stack
bottom-left. The side cameras look obliquely along each wall: side_left from the right
side near the entrance shows the left wall with the stage at the right
edge; side_right from the stage-side end of the left aisle shows the right
wall from the cabinet through the bench and backdrops to the entrance
cluster, matching the swr view.

Projection check for the hero camera, computed by tools/project_landmarks.py
in the final frame (0.78 width compression; lens 24 mm, eye
2.10 m, target (0,-9,2.10), camera y 13.45; report at
`local/warehouse/inventory/projection-report.md`, tolerance 25 px):

| landmark | projected px | concept px | residual px | frame fraction | within tolerance |
| --- | --- | --- | --- | --- | --- |
| near tie left post | (340.0, 111.6) | (255, None) | (85.0, None) | (0.2656, 0.155) | NO |
| near tie left tie end | (340.0, 119.6) | (255, 119) | (85.0, 0.6) | (0.2656, 0.1661) | NO |
| near tie right tie end | (940.0, 119.6) | (1015, 119) | (-75.0, 0.6) | (0.7344, 0.1661) | NO |
| near tie beam top centre | (640.0, 107.6) | (None, 96) | (None, 11.6) | (0.5, 0.1495) | yes |
| near tie beam bottom centre | (640.0, 131.6) | (None, 142) | (None, -10.4) | (0.5, 0.1828) | yes |
| stage curtain left | (554.6, 366.3) | (528, None) | (26.6, None) | (0.4333, 0.5087) | NO |
| stage curtain right | (725.4, 366.3) | (751, None) | (-25.6, None) | (0.5667, 0.5087) | NO |
| stage curtain top left | (554.6, 322.3) | (528, 320) | (26.6, 2.3) | (0.4333, 0.4476) | NO |
| stage curtain top right | (725.4, 322.3) | (751, 320) | (-25.6, 2.3) | (0.5667, 0.4476) | NO |
| trunk stack inner edge | (232.4, 561.3) | (215, None) | (17.4, None) | (0.1816, 0.7797) | yes |
| fortune table inner edge | (959.0, 652.6) | (965, None) | (-6.0, None) | (0.7492, 0.9063) | yes |

The projection table lists each landmark residual for this camera. Any
camera or scale change must regenerate it with the tool.


### Picture sections and what they show

| Picture | Picture sections (left to right / top to bottom) and 3D reading |
| --- | --- |
| gh | top: roof slopes with arched roof windows, trusses, purlins, rafters; upper sides: brick walls and inboard posts; centre back: stage, curtains, armchair, levitation box; left: shelf, trunk stack, cape rack, bench, prop table, ladder; right: shelf/cabinet, workbench, backdrops, crate, fortune table; floor: worn planks with sun pools and clear aisle |
| ac | same framing and sections as gh under afternoon light; right half floor sun patches, right wall window patches; fixtures are lit off; this picture omits all evening-only practicals that ev shows (2 stage spotlights, 5 hanging lanterns, 4 post bracket lanterns, workbench lamp, 2 door lanterns) while the table lantern, floor lantern and arch lantern prop stay unlit (view conflict recorded below) |
| ev | same framing and sections as gh under evening light; stage spotlights, three truss-hung lanterns visible plus left pier lantern, table candles/lantern, workbench lamp; dim low sunset |
| swl | left third: entrance shelf/trunk/cape rack/wall rails; middle: workbench, prop table with arch lantern, chair, frames, ladder, crate with rope, birdcages; right: inboard post, stage, armchair, curtain, prop table side; wall top: roof windows and truss braces |
| swr | left third: stage-right diamond box on stand, side table, trunk stack, cabinet; middle: workbench with chains/bottles, hoop, birdcage, backdrops with crate/rope, lantern at post; right: wall rails, trunks, frames, ladder, shelf behind post; top: rafters, purlins, braces, roof windows |
| vb | centre: plain brick gable, two arched loading doors with 0.6 m pier; left/right: entrance clusters (shelves, racks, trunks, table, crates); top: roof windows, trusses, braces |

### View conflicts and governing decisions

| Conflict | Views | Governing | Decision |
| --- | --- | --- | --- |
| Entrance cluster order and foreground placement | vb vs gh | gh for hero composition; swr/swl for wall clusters | vb used for doors, gable, entrance wall rails and trunk stacks only |
| Hoops on right wall | swr shows one above workbench; gh far right shows the painted hoop above the entrance chest table | master governs | keep two hoops: hoop_right above the entrance chest table at (-6.9, 5.37, 1.60); the swr workbench reading is recorded as a conflict in row 368; hoop_entrance at y 10.3, 2.15 |
| Backdrops and crate relation | gh/swr show crate on room side of rolls | gh, swr, swl | master governs: crate on the room side of the rolls and nearer the camera than the roll bases; row 344 places crate_right_1 at (-2.83, 6.33), roll base centre (-3.78, 5.9), roll tops lean on post |
| Diamond box facing | hero shows diamond toward audience (+y); swr shows it toward room (+x) | hero camera | faces +y; note in section 8 |
| Entrance chest table in hero frame | gh far right shows it in frame; swr and ac show different entrance furniture | master governs | single dark wood table entrance_chest_table at (-6.35, 6.0) in the hero right-edge bay, carrying the separate pieces entrance_chest_table_trunk and entrance_chest_table_chest; swr (two-drawer cabinet with open red-lined chest, separate table with open dark chest) and ac (one-drawer table, open chest and flat trunk) are recorded as view conflicts in the entrance_chest_table row |
| Roof window shape | pictures show single round-arched lights, 3 per bay | pictures | 15 per slope single round-arched lights, 3x3 panes, built in shell_roof |
| Gable windows | spec listed 3+2, pictures show plain brick gables | pictures | none; plain brick (`by design`) |
| Truss-hung lantern count | ev shows three lit truss-hung lanterns; lighting plan specifies four | owner lighting plan vs ev | three seen positions plus one lighting-plan lantern marked inferred |
| Afternoon fixtures | ev shows 2 stage spotlights, 5 hanging lanterns (stage, aisle_a, aisle_b, work, entrance) and lit post/door/workbench lamps; ac omits them and notes fixtures dark while showing the table, floor and arch lanterns unlit | ac for the afternoon state, ev for the evening state | the afternoon light plan uses only sun A1, sky fill A2 and bounce fill A3; all evening-only practical fixtures (stage_spotlight_left/right, hanging_lantern_stage/aisle_a/aisle_b/work/entrance, pier_lantern/right/left_stage/right_stage, workbench_lamp, door_lantern_left/right) are hidden in the afternoon render and built and lit in the evening state; table_lantern, floor_lantern and arch_lantern remain unlit in the afternoon |
| Ladder right type and count | swr shows an A-frame step-ladder with box near the right workbench/cabinet; gh far right shows an A-frame near the right entrance | master and swr | two A-frame step-ladders: ladder_right at right entrance (-6.35, 10.3) per gh, and ladder_right_b per master beside box_on_stand at (-6.40, 4.72); swr's near-workbench reading noted in row 355 |
| Lantern on left post y2.8 vs wall above shelf left_a | ev shows lit bracket lantern on left mid post; swl shows an unlit lantern on brick wall above shelf_left_a | ev for the lit post lantern (owner evening target) | keep pier_lantern on left post y2.8; swl wall lantern recorded as the same fixture in a different position, no second lantern built; owner ruling: keep as built |

### Whole-picture structural reading (image tools and crops)

The pictures were read whole first, then inspected in crops of the roof, post
heads and side walls (`a-golden-hour.png` roof and post crops,
`side-wall-left-v2.png` top, `side-wall-right.png` top and middle,
`view-back.png` top). The whole-picture pass shows, in addition to the
transverse trusses, continuous longitudinal timbers along both post rows at
the tie-beam level, linking the six frames down the hall on each side (S22),
and continuous wall plates on the brick walls (S04). The roof carries
longitudinal ridge and purlins at several slope positions (S11, S12). The
floor planks bear on hidden joists along the hall (S01 note). Painted
perspective is weakest in `view-back.png`, whose foreground clusters are
rearranged; its structure and doors govern there.

## 2. Structural skeleton and connections

Load path: low brick side walls bear the wall plates/lower eaves chords
(S04); inboard posts carry the post-line plates (S22, under the tie beams)
and the transverse tie beams (S07, post to post only); principal rafters
(S08) run from the ridge through the post heads down to the low eaves at
x +/-7, z ~2.91, where their plumb-cut feet seat with a birdsmouth on the S04 wall plate top z 2.72 at wall face x 7.0; the king
post hangs from the ridge/rafter apex and carries the tie beam mid-span;
struts brace tie beam to king post; the blocked post-line girder (S22) runs along
each side wall under the outer slope; purlins seat flush under the
common rafters and are housed into the principal rafters; common rafters
bear on purlins and ridge; roof deck bears on rafters.
Negative findings from brightened crops: no transverse aisle tie beams
post-to-wall, no visible floor beams/sleepers (joists hidden under boards),
no stage breastsummer beyond the truss tie beams and curtain rail.
Confidence: `seen` for member types and layout in gh/swl/swr/vb; sizes and
joints `inferred`.

| id | member | section (m) | material / finish | span and ends | connections / bearings | angle / geometry |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | floor | 14 x 28 slab, plank seams at 0.4 m centres along y | worn timber planks, mid warm brown, boards along y, dark seam strips 0.012 wide x 0.002 proud at x -6.6..6.6 step 0.4, staggered butt joints two per plank lane, scuffed paths | full footprint | planks bear on hidden joists under them; meets walls; stage sits on it | z = 0; hidden joists `inferred` |
| S02 | side walls | 0.5 thick | aged red-brown brick, lime mortar, soot/damp low; shallow engaged brick pilasters at truss lines (S25) | x = +/-7 inner face, wall body 7.0..7.5, y +/-14, z 0 to 2.91 (brick top); side-wall top 2.91 continues under the gable corners; continuous 0.13 deep x 0.26 high rebate cut in the inner face at z 2.46..2.72 seats wall plate S04 | brick rebate seats S04 wall plate; inboard posts stand 2.2 m inboard and rise to 5.2 m | vertical, low wall |
| S03 | gable walls | 0.5 thick | stage gable (y -14): pale whitewashed brick with soot streaks; entrance gable (y +14): same aged red-brown brick as side walls | y = +/-14, rectangular z 0 to 2.91 plus triangular 2.91 to 10.2; side-wall top at 2.91 continues under the gable corners | on side wall tops and tie/roof; plain brick, no windows | triangular pitch 53.17 deg |
| S04 | wall plates / lower eaves chords | 0.26 x 0.26 | dark timber | along both low brick walls at centre x = +/-7.00 (spans 6.87..7.13: outer half let into the 0.13 deep x 0.26 high brick rebate at z 2.46..2.72, inner face projects 0.13 into the room), centre z 2.59 (spans 2.46..2.72, top 2.72), full length y -14 to +14 | seated on the brick rebate floor z 2.46 and bolted to the wall face; principal rafter feet bear on plate top z 2.72 with birdsmouth seat cut over the inner 0.13 (x 6.87..7.0); S23 king struts and Y braces spring from plate top z 2.72; lower chord of S23 | horizontal; plate top 2.72 sits 0.19 below nominal wall top 2.91 and flush with rafter underside at wall face (2.722) |
| S05 | inboard posts | 0.36 x 0.36 | dark aged oak; base blocks 0.5 x 0.5 x 0.16 | floor z 0 to 5.2 nominal; post head cut with a sloping seat matching principal rafter underside: seat z 5.20 at inner face x = 4.62 down to 4.83 at outer face x = 4.98 (mirrored), rafter laid in the seat and bolted; x = +/-4.8 at 6 truss lines (12 total) | base block on floor; carries tie beam and post-line plate S22 at head; longitudinal knee braces S06 run from the post face to the S22 girder underside | vertical, post head seat cut 46.2 deg |
| S05-ext | post upper extensions | 0.36 x 0.36 | dark aged oak, same as S05 | 12 total, one above each inboard post at base x = +/-4.8 (final +/-3.744) at the 6 truss lines y = -14.0, -8.4, -2.8, 2.8, 8.4, 14.0; z 5.2 to 6.8 (1.60 tall), aligned with the post below | tenoned to the post head at z 5.2; rises behind the principal rafter and is read against the roof-window glazing (master gh); built in shell_trusses | vertical |
| S06 | longitudinal knee braces | 0.16 x 0.20 | dark timber | 2 per post, 24 total: one toward +y and one toward -y; spring from post face at z 3.59, rise at 52.3 deg (run 0.85 base, rise 1.10) to S22 girder underside z 4.69 (y offset 0.95 base) | tenoned to post face and S22 underside | no transverse post-to-tie or post-to-rafter braces in any picture; built in shell_trusses |
| S07 | tie beams | 0.26 x 0.3 | dark timber | post to post only x -4.8 to +4.8 at each truss, z 5.1 (no extension past posts to walls) | bears on inboard posts; king post and struts brace to it; notched/bolted to S22 under it | horizontal |
| S08 | principal rafters | 0.22 x 0.26 | dark timber | centreline low-eaves (base +/-7, 2.91; final +/-5.46) to ridge (0, 10.2) each slope each truss, passing through post heads (base +/-4.8, final +/-3.744, z 5.2); vertical depth 0.375; final-frame underside z_u(x_f) = 10.012 - 1.3352 abs(x_f) (2.722 at x_f 5.46, 5.012 at 3.744) | feet plumb-cut at wall inner face x = +/-7.0 with a birdsmouth seat bearing on S04 plate top z 2.72 over the inner 0.13 of the plate (x 6.87..7.0), max notch depth 0.137 (36% of rafter depth); laid in post-head seat cuts; meet at ridge; carry purlins; S23 upper chord housed 0.085 into underside at truss lines | final frame 53.17 deg, slope length 9.11 m |
| S09 | king posts | 0.2 x 0.22 | dark timber | x 0, z 5.1 to 10.05 at each truss | hangs from ridge/rafter apex; carries tie beam mid-span | vertical |
| S10 | struts | 0.12 x 0.16 | dark timber | 2 per truss, 12 total; apex on king post sides z 5.41, rising outward to principal rafter underside at final x +/-1.95, z 7.41 | mortised to king post and principal rafter; no strap at root | V opening upward; built in shell_trusses |
| S11 | ridge beam | 0.18 x 0.18 | dark timber | along y at z 10.0 | on principal rafters/king post apex | horizontal |
| S12 | purlins | 0.14 x 0.14 (outer two 0.11 x 0.11) | dark timber | built at slope s 1.20, 2.45, 5.35 and 6.80 along base slope 10.11 m (two main purlins below the window sill and above the window arch, plus two thinner 0.11 x 0.11 ceiling strips clear of the window band); final x +/-4.812, +/-4.136, +/-2.567, +/-1.786, centre z 3.60, 4.51, 6.60, 7.64; plane minus 0.171 | on principal and common rafters; top flush under common rafters; clear of the window glazing | parallel to ridge |
| S13 | common rafters | 0.07 x 0.10 | dark timber | 13 per bay per slope at 0.4 m centres (bay fractions 1/14..13/14); 11 positions cross a roof window opening and run only in the eaves band below the window (eaves to s 2.829) and the ridge band above it (s 4.759 to ridge), the two gap rafters (bay y offsets 2.0 and 3.6) run full eaves to ridge; section 0.07 x 0.10, vertical depth 0.167 on the 53.17 deg slope | clear of roof window openings by >= 0.02; on principal rafters | parallel to principal rafters |
| S14 | roof deck | 0.18 thick | dark planks, soot; underside lined with pale slatted soffit boards spanning between adjacent common rafters along the ridge direction: 0.09 wide x 0.035 thick at 0.15 m centres along the slope (0.06 m dark shadow gaps), 67 row positions from eaves to ridge, 102 segments per bay per slope (19 full eaves-side rows, 35 full ridge-side rows, 12 rows at the window band split into 4 bay-gap segments each), recessed 0.0075 behind the rafter underside; 1020 segments total | over both slopes, low eaves (z 2.91) to ridge (10.2); continuous timber eaves closure 0.30 x 0.14 at x = +/-7.0, z 2.86..3.00 seals the deck edge onto the brick wall top | on rafters; slats butt rafters and clear windows by 0.02; eaves closure bears on wall top S02 and covers deck edge, no open slit | 53.17 deg |
| S15 | roof windows | 1.34 wide x 1.93 along slope each, 15 per slope (3 per bay x 5 bays, 30 total) | timber frame 0.12, iron glazing bars, clear glass; s measured from low eaves, slope length 10.11; built at s 2.829..4.759 | single round-arched light: round-arched head of radius 0.67 from spring at s 4.089, timber sill/jambs/arch ring, roofdeck spandrels; 3x3 panes with 2 vertical and 2 horizontal iron bars 0.06 square; sill on S22 top chord z 4.95; frame 0.10 x 0.12 built in shell_roof | set in roof deck above S22 girder; purlins below sill and above arch; rafters in gaps between windows | arched timber frame, iron bars, clear glass | 1.34 wide x 1.93 | gh top, swl/swr top, vb top, ev top |
| S16 | stage | base 7.4 x 4.25 x 0.55 (final 5.772 wide, x +/-2.886) | worn timber boards, board-and-batten skirt: 19 narrow vertical battens 0.06 wide x 0.035 proud at 0.40 m centres (z 0.05..0.47), continuous top nosing 0.08 tall x 0.05 proud (z 0.47..0.55) | y -13.85 to -9.6, base x +/-3.7 | on floor; back at curtain wall | top z 0.55 |
| S17 | stage steps | two flights each 1.39 wide, 2 treads 0.30 deep, 3 risers 0.1833, footprint depth 0.6 | same timber, worn nosings | left flight x +1.81 to +3.20, right flight x -3.20 to -1.81 (base; final +/-1.412..+/-2.496), inset 0.50 from the stage ends, y -9.6 to -9.0 | against stage front; battened skirt and gap between flights (3.62 m gap base; inner edges final x +/-1.412, 0.127 m clear of the central aisle edge); no centre stair, no cheek blocks | master scale: stage 560 px = 7.4 base m gives flights 105 px = 1.39 m and insets 35/45 px = 0.46/0.59 m, master read as 1.39 wide inset 0.50; risers 0.1833, treads 0.3 |
| S18 | back curtain, heading and hardware | back 7.15 x 2.75 (base x; 5.577 wide in final frame); heading strip 0.16 tall under the rail; 15 pale canvas scalloped lace drops 0.08 tall under the heading (z 3.06..3.14) with pale rope fringe beads below (z 3.03..3.06); slim lower rod at z 3.13; 17 iron rings over the rail; 2 iron standards at x +/-3.56 with brass sphere finials and iron feet; pull cord at x 3.40 from rail to z 1.02 with brass tassel | deep crimson velvet, pale canvas lace, iron, brass, rope fringe | y -13.68, base x +/-3.48 | hangs from curtain rail z 3.42; heading strip z 3.14..3.30; lace drops z 3.06..3.14, fringe beads z 3.03..3.06 | vertical; owner ruling: pale scalloped lace trim, fringe, rods, standards and pull cord kept as built |
| S19 | side drapes | two gathered legs 0.48..0.54 wide at tie-back and floor spread, height 3.0; 5 fluted folds on each room-facing side; taut gold rope cord runs diagonally from the outer upper fold edge at the stage flank (x +/-3.46, y -9.80, z 2.02) down to the tie-back knot at (x +/-3.25, y -9.80, z 1.63); knot sphere r 0.055; gold tassel hangs immediately below the knot at y -9.76: cord neck z 1.50..1.62, brass head z 1.44..1.50, skirt z 1.13..1.44 (bottom z 1.13); above the knot the folds fan from the rail z 3.20 to the knot, below the knot they flare and sweep outward to the flank at the stage deck z 0.55 | same crimson velvet, gold cord and tassel | base x = +/-3.25, y -10.1 | tie-back at z 1.63 (one third of the drape height above the stage top 0.55), tassel bottom z 1.13; no ring torus, no loose room-side tail | vertical |
| S20 | loading doors | 2.2 wide x 3.4 to arch top | two closed leaves per opening (each 1.1 wide base) of dark oak vertical planks with dark plank seams and a centre meeting stile; semicircular head radius 1.1; radial brick arch ring of 17 voussoirs 0.30 deep x 0.20 wide at inner radius 1.1 on the wall face; pale timber kick rail 1.06 x 0.10 across each leaf at z 0.32..0.42; dark lower plinth band z 0..0.30 below the rail; vertical iron strap 0.07 x 1.96 at the centre meeting stile; 2 small iron latch plates low on each opening at z 0.16..0.26; pinned pale paper notices at z 1.0..1.85, 0.12-0.22 wide x 0.16-0.30 tall: view-back left opening 5 (2 on one leaf, 3 on the other), view-back right opening 4 (1 on one leaf, 3 on the other); no horizontal iron bands | entrance wall y = +14, centres x = +/-1.4, 0.6 m brick pier between | fixed/closed outward-opening in arched brick openings (no inward swing) | arch springs z 2.3 |
| S21 | wall recesses | 1.5 wide x 2.9 tall | stage flank openings y = -11.2 both walls are closed dark blue-black doors in dark timber frames with flat heads: right wall a panelled door of 2 columns x 4 raised panels 0.50 x 0.54 with stiles and rails; left wall 5 vertical dark boards 0.24 wide with 0.02 shadow gaps; shallow blind same-brick arch right wall behind workbench y ~0.2; all other bays plain | on side walls | cut in brick face; recess depth 0.14 (>= the 0.13 rebate); S04 rebate is cut in solid brick only where present, and where the blind arch crosses the plate line (right wall y 0.2) S04 bridges in front of the recess opening as a continuous member, rebate resumes each side; flank doors sit on the wall face plane | blind arch radius 0.75 springing z 2.15; flank door openings flat-headed |
| S22 | blocked longitudinal post-line girder (window-sill girder) | two chords (top sill 0.12 x 0.26, lower 0.20 x 0.26) plus 6 interior spacer blocks plus shared truss-line blocks (36 per side) of 0.24 x 0.16 x 0.15 | dark aged oak | built in shell_trusses along each post row x = +/-4.8: top chord z 4.83..4.95, lower chord z 4.56..4.76, blocks at bay fractions m/7 (m 1..7; m=0 shared with the previous bay) centred z 4.79; full length y -14 to +14; 7 pockets per bay between blocks | under tie beams and window sills; knee braces bear on the lower chord | one continuous girder each side; the 20 girder straps sit on its room face at blocks 2 and 5 of each bay |
| S23 | eaves longitudinal double-chord girder | not built | see S04 and S22 | pictures show only the plain wall plate at the eaves, no second chord, block row or strap plates; the blocked girder is the S22 post-line girder | plain S04 wall plate carries the rafter feet and brick top | roof frame |
| S25 | engaged brick pilasters | 0.35 wide x 0.15 deep x 2.72 tall | same brick, slightly proud | inner face of both side walls at each truss line (6 per side); full wall height to wall plate underside z 2.72, projecting cap at z 2.68 | bonded to brick wall face | vertical shallow piers with cap; built in shell_walls |

Confidence: structure members and positions `seen`; joints, section sizes and
angles `inferred`. Leaning items recorded in section 4 are targets: the flat
mock-up must tilt them to contact or record them upright.

## 3. Openings, fixed surfaces and reserved zones

- Roof windows per S15; no gable windows (stage gable pale whitewashed brick per S03, entrance gable aged red-brown brick, both plain without windows `seen` gh, vb).
- Loading doors fixed/closed outward-opening; door swing zone kept clear in
  front y 13.4-14.0 and noted as no inward swing; if later opened inward,
  reserve x -3.6..+3.6, y 11.8..14.0.
- Clear central aisle final x [-1.285, +1.285] (base +/-1.647), y [-9, +12.5]; stage front and both
  flanking stair flights kept clear; stage top clear around focal items.
- Reserved camera stands: hero/back/side positions above; clear sightlines
  hero camera to stage gable and both side wall bays, back camera to
  entrance gable and doors; hanging fixture drops; rope/chain floor clutter
  stays outside the aisle.
- Side aisles final x [3.57, 5.78] and [-5.78, -3.57] hold wall clusters, benches,
  shelves, trunks and crates. Mock-up aid exception: the grey 1.8 m scale
  figure at x 2.1 overlaps the reserved aisle edge by 0.175 m and is not
  part of the scene; it appears only in the neutral grey light pass and is
  hidden in the colour renders.

Confidence: openings, gables, stage, steps and doors `seen`; exact widths,
depths and reserved bounds `inferred` from scale anchors.

## 4. Items

### Placement census (every support and zone, all placed objects)

Every prop, fixture and attachment visible in the six pictures is held in the
item table below, near or far, whatever its later representation. Tiers are
decided after this census: distant or simple clusters marked background may
later become cards or baked texture (`Q7`), but stay as rows and counts here.

| support or zone | pictures / crops | objects seen (count) | plan ids | tier / later representation | places with none |
| --- | --- | --- | --- | --- | --- |
| inboard posts (12, 6 truss lines each row) | gh post crops, swl, swr, ev | rope coils on 4 posts (left -2.8, left -8.4, right -2.8, right -8.4); iron ladle beside rope on left -2.8; one chain ending in large oval ring on right entrance y8.4; bracket oil lantern on left y2.8 (ev); owner additions: right y2.8 and stage-side y-8.4 left and right bracket lanterns; swl also shows unlit wall lantern on brick above shelf_left_a (view conflict, ev governs) | post_rope, post_rope_left, post_rope_left_stage, post_rope_right_b, post_ladle_left, post_chain_ring_right, pier_lantern, pier_lantern_right, pier_lantern_left_stage, pier_lantern_right_stage (inferred owner additions) | blender/standard | other post faces plain |
| tie beams / trusses (6 lines) | gh beam crop, swl/swr top, vb top, ev | 3 seen hanging lanterns (stage apron, left of centre, right mid) + 2 inferred/owner lanterns (aisle_b, entrance); 2 hung rope loops (bays inferred from beam-crop hooks); iron joint straps/bolts at post heads, tie/king and girder joints | hanging_lantern_stage/aisle_a/aisle_b/work/entrance, beam_rope_left/right (bays inferred), truss_joint_straps | standard/blender; joint hardware shell texture | remaining beam spans plain timber |
| principal rafters / post-line plate / eaves girder | gh left/right post crops, swl, swr, ev | 3 hanging birdcages (left entrance at S04 wall plate top above flight case, left mid on S22 girder underside, right at S04 wall plate top in front of shelf right_a); iron straps at girder joints | birdcage_hanging_left_entrance, birdcage_hanging_left_mid, birdcage_hanging_right; S23 straps | standard/blender | remaining rafters plain |
| right post-line plate (under tie) | swr middle, gh right post | rope pulley block and ropes | pulley_right | background | rest of plate plain |
| left wall / left aisle floor | gh left, swl | workbench with top clutter and lower shelf, 2 wall shelves with boxes/cases, trunk stack and stack on trunk_g, resting cage, leaning frame, 2 chain rails, 2 hook rails, 2 rope coils, upright suitcase, canvas stretcher and boards, pale stage-left ladder, prop table with arch lantern and 2 boxes, 2 chairs, ladder, rolled poles bundle, tub, small chest, sun patches | workbench_left, bench_jug_left, workbench_kettles, bench_tools, workbench_left_top_clutter, workbench_left_lower_contents, wall_shelf_left_a/b, wall_shelf_left_a_contents, wall_shelf_left_b_contents, trunk_a/b/c, suitcase_a, trunk_g, birdcage_resting, frames_left, frames_left_b, crate_left_1/2/3, chains_left/_b, hooks_wall_left/_b, hook_rail_chains_left_a_pieces, hook_rail_chains_left_b_pieces, rope_floor_left, rope_coil_left, prop_table, prop_table_boxes, arch_lantern, chair_left, chair_left_2, ladder_left, ladder_stage_left, rolled_poles_left, tub_left, crate_stage_left, suitcase_upright, canvas_stretcher_left, boards_wall_left | standard/background/blender; contents cluster rows in card or baked-texture tier | wall strips between rails plain brick |
| right wall / right aisle floor | gh right, swr | workbench with clutter, desk lamp, cabinet with curios, side table with chest/papers, stools, diamond box on stand, trunk stacks e and h, suitcases, leaning frames, backdrop six-roll leaning bundle (1.30 x 0.71 x 2.09), crate with rope coil, shelf with boxes, 2 wall hoops, 1 hanging cage (right wall in front of shelf right_a) and 1 resting cage on trunk_i, 2 ladders, 2 chain rails, hook rail, floor lantern, rope coil, chain piles, entrance chest table | workbench_right, workbench_lamp, workbench_kettles, bench_tools, vanishing_cabinet, vanishing_cabinet_curios, cabinet_clock, side_table, side_table_book, stool_right_a/b, diamond_box, trunk_e/f, trunk_h/i, suitcase_b/c, frames_right_b, frames_right, backdrops_bundle, crate_right_1, rope_coil_right, wall_shelf_right_a, hoop_right, hoop_entrance, birdcage_hanging_right, birdcage_resting_right, ladder_right_b, ladder_right, chains_right_b, chains_floor_right, hooks_wall_right, floor_lantern, rope_floor_right, entrance_chest_table, workbench_right_top_clutter, workbench_right_lower_contents, wall_shelf_right_a_contents, hook_rail_chains_right_b_pieces | standard/hero/background/blender/card-texture | wall strips plain brick |
| stage platform, steps and back | gh centre, ac, ev, swl/swr | armchair, trestle chest, 2 tripod spotlights, back curtain 30 pleats, swagged valance with fringe, curtain rail, 2 gathered side drapes with tie-backs and tassels, 2 flanking stair flights | armchair, levitation_box, stage_spotlight_left/right, S16-S19 shell | hero/standard/shell | stage floor calm, steps clear |
| floor foreground right table | gh, vb, ev | draped round table, crystal ball on stand, 3 candlesticks, oil lantern, 9 cards, bead strand and small key/ornament | fortune_table, crystal_ball, candlestick_a/b/c, table_lantern, tarot_cards, table_beads_key | standard/hero/blender | floor around table clear |
| entrance gable wall and doors | vb, gh far right | 2 arched loading doors with radial brick arch rings, paper notices, pale timber kick rails, latch plates and vertical iron straps, 2 door lanterns, hooks/chains rails, entrance chest table and its contents | S20 shell, door_lantern_left/right, hooks_wall_left_b/right, entrance_chest_table, entrance_chest_table_trunk, entrance_chest_table_chest, entrance_chest_contents | shell/standard | plain brick gable above doors |
| roof slopes and windows | gh top, swl/swr top, vb top | 15 single round-arched roof windows per slope (3x3 panes, 2+2 iron bars); ridge, purlins, 13 common rafters per bay per slope, slatted soffit boards; post upper extensions | S05-ext, S11-S15 shell | shell | stage gable pale whitewashed brick, entrance gable red-brown brick, no windows |
| floor zone, central aisle | all views | designated clear aisle with sun pools; only mock-up grey scale figure as aid | clear aisle; human_scale_figure (mock-up only) | none / mock-up aid | kept clear |

Census notes for later stages (Q7): the small-prop clusters hold their
own item rows with counts and tiers (shelf contents, bench top and lower
shelf clutter, cabinet curios, prop-table boxes, chest contents, hook-rail
chains and truss joint straps may be baked to cards/textures or instanced
in the final engine); they stay as rows so that choice is explicit. Every
row carries its tier; none are dropped for being small or distant.

| id | item | count | tier | source | position / facing | support and gravity | parts, material, display detail | size (m) | confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| armchair | Victorian tufted armchair | 1 | hero | gh centre stage, ac, ev, swl | (+1.1, -11.0, 0.55), facing +y | rests on stage | gilded carved wood frame with dark wood seat rails, red velvet shield back with diamond button tufting (14 buttons), thick seat cushion, rolled arms with gilded carved scroll fronts on the room face, open carved fan/shell crest on a serpentine top rail with centre cartouche (top z 1.50), cabriole front legs with carved knees and gilded scroll feet, dark wood raked rear legs; master and views agree on the gilt frame and cabriole legs | 0.98 x 0.76 x 1.50 | seen |
| levitation_box | brass-trimmed sideboard on four-leg console table | 1 | hero | gh, ac, ev | (-0.9, -11.3, 0.55), facing +y | rests on stage deck; four-leg console table carries the sideboard | dark wood console table with four slender turned legs (ring turnings, brass foot ferrules at the feet), thin overhanging tabletop (top z 0.85), no lower shelf; sideboard with brass edge trim top and bottom, riveted brass corner plates, red-brown top with brass lip, two room-face drawer fronts each with an inset brass border inlay and a horizontal brass bar pull with rosette ends, small end drawer with brass drop-ring pull on the +x end face | 1.82 x 0.66 x 1.22 | seen |
| stage_spotlight_left/right | brass spotlight on tripod | 2 | standard | ev stage corners (inferred positions); evening-only, hidden in the afternoon render | (+2.20, -10.05, 0.55) aim (0.2,-9.0,1.0) beam target (0.0,-10.05,0.55); (-2.20, -10.05, 0.55) aim (-0.2,-9.0,1.0) beam target (0.0,-10.05,0.55) (aim is the point the barrel axis points at from the head: barrel direction from head base (+/-2.20,-10.05,2.20) to aim is base unit +/-(-0.7819,0.4105,-0.4691), final unit +/-(-0.6993,0.4707,-0.5379), screen tilt 37.6 deg down-inward, lens low inward end, rear up outward; beam target is a registry field on the stage deck)| tripod feet on stage floor; left fixture (+2.20) feet y -10.429..-9.656 (0.056 clear of stage front edge y=-9.6), right fixture (-2.20) feet y -10.471..-9.714 (0.114 clear); feet outer final x +2.057 (left fixture) / -2.052 (right fixture), inner final x +1.524 / -1.478; armchair occupies final x 0.472..1.244: left fixture clears it by 0.279 m, right fixture by 1.949 m; levitation_box occupies final x -1.412..0.008: right fixture inner foot clears its -x edge by 0.066 m, left fixture inner foot clears its +x edge by 1.516 m; drape floor spread inner edge final x +/-2.379 at z 0.575: clearance 0.322 / 0.327 at z 0.58..1.10 (drape upper folds and top ring reach final x +/-2.270 at z 3.25, above the spot top z 2.45, gap >= 0.42 m) | brass barrel r 0.17 length 0.42 along the aim, 3 iron legs, brass hub, iron mast, iron U-yoke arms and pivot rod, brass hood/rim r 0.175..0.195 with recessed warm lens r 0.14 (0.10 m behind the rim face); lens centre base (+/-2.0436,-9.9679,2.1062), final x +/-1.594; hood rim centre base (+/-1.9654,-9.9268,2.0593), final x +/-1.533 | 0.75 x 0.75 x 1.87 | inferred ev |
| cape_rack | coat/cape and top-hat stand | 1 | hero | gh left mid, swl left | (3.88, 5.73, 0) yaw 0, room side of near left post y=2.8 | freestanding on floor: four curved splayed bentwood legs with small feet, circular ring stretcher at z 0.42 (r 0.24) and lower ring at z 0.16 (r 0.11) around the pole | turned wood pole with collars and ball finial; four S-curved upper arms with upturned hooks in two tiers (two long upper arms on opposite sides carry the hats; a lower tier of four short curved hooks); two black top hats resting on the two opposite upper arms, tilted outward 30 deg (crowns up-left and up-right, brims on the arms); two black hooded capes on the left hooks; one black academic robe on a wooden hanger with brass hook on the right hook, bright magenta/crimson hood lining and hood drape, magenta trim on wide cuffs and hem, purple vertical front stripe; dark blue-black cape behind | 0.74 x 0.78 x 1.91 | seen |
| workbench_left | left workbench | 1 | standard | gh left, swl middle | (3.72, 3.0, 0), long axis y, room side of near left post | on floor, 4 legs and lower shelf | dark wood top/legs with room-face apron carrying a drawer front with a wooden knob near the right end; top: red-brown wooden chest with brass latch, grey iron kettle, dark metal pan, grey lidded jar, brass cups and measures, boxes, bottles, jars, iron jug/tin, chain heap at room-side edge with a large iron C-loop shackle; lower shelf: cases/bottles/cartons; three chains (15 links each) each with a 4-link heap on the top at the room-side edge y 2.38/3.05/3.70; drape links spaced 0.054 m at local room*0.476 (top link resting on the bench top edge, tube x 0.423..0.529) and local room*0.490 below, interlocking alternately in x-z and y-z planes with 1.6 mm clearance at the first joint and 8.0 mm below; top link centre z 0.86, lowest 15-link centre z 0.104 (bottom 0.051 above floor, 0.014 m into the floor-coil stack top 0.065), down the room-side face to floor coils, big oval rings and two dark iron cylinder padlocks 0.15 dia x 0.12 tall with shackle ring at the foot; chain pile and rope at foot World path (base): heap ring centres x 3.42/3.47 (4 small rings R 0.05 r 0.012 at x 3.42/3.47 and one big ring R 0.062 r 0.018 at x 3.42, z centres 0.95/0.97 and 0.995), centred on chain y 2.38/3.05/3.70 (small ring y offsets -0.045/-0.015/+0.015/+0.045, big ring y -0.05), x extents 3.358..3.532; top link centre x 3.244 at z 0.86, lower links x 3.230 (local room*0.476 / room*0.490); per-chain floor coils centre x 3.145/3.105/3.065 (R 0.09/0.075/0.06, r 0.02, outer radius 0.11/0.095/0.08, top z 0.065), y 2.38/3.05/3.70 with lane offsets -0.03/0/+0.03, z centres 0.025/0.045/0.025; padlocks x 3.085, y 2.42/3.09, cylinder z 0..0.12, shackle ring centre z 0.135 (top 0.177); oval rings x 3.185 (y 2.28/2.95) and x 3.205 (y 3.61), z 0.10; separate floor chain pile at (3.08, 2.75, 0.025)/(3.06, 2.81, 0.050)/(3.04, 2.87, 0.075), R 0.11/0.095/0.08, r 0.022; trailing rope beam (3.12, 3.25, 0.025) -> (2.94, 3.65, 0.02), 0.045 x 0.04. | 0.85 x 2.2 x 0.92 | seen |
| workbench_right | right workbench | 1 | standard | gh right, swr middle | (-6.0, 0.2, 0), long axis y | on floor | same build; brass/teal props, bottles, chain drapes (15 links each, lowest centre z 0.104, bottom 0.051 above floor), floor pile World path (base): heap ring centres x -5.70/-5.75 (4 small rings R 0.05 r 0.012 at x -5.70/-5.75 and one big ring R 0.062 r 0.018 at x -5.70, z centres 0.95/0.97 and 0.995), centred on chain y -0.22/0.45/1.10 (small ring y offsets -0.045/-0.015/+0.015/+0.045, big ring y -0.05), x extents -5.812..-5.638; top link centre x -5.524 at z 0.86, lower links x -5.510 (local room*0.476 / room*0.490); per-chain floor coils centre x -5.425/-5.385/-5.345 (R 0.09/0.075/0.06, r 0.02, outer radius 0.11/0.095/0.08, top z 0.065), y -0.22/0.45/1.10 with lane offsets -0.03/0/+0.03, z centres 0.025/0.045/0.025; padlocks x -5.365, y -0.38/0.29, cylinder z 0..0.12, shackle ring top 0.177; oval rings x -5.465 (y -0.52/0.15) and x -5.485 (y 0.81), z 0.10; separate floor chain pile at (-5.36, -0.05, 0.025)/(-5.34, 0.01, 0.050)/(-5.32, 0.07, 0.075), R 0.11/0.095/0.08, r 0.022; trailing rope beam (-5.40, 0.45, 0.025) -> (-5.22, 0.85, 0.02), 0.045 x 0.04. | 0.85 x 2.2 x 0.92 | seen |
| vanishing_cabinet | tall glazed display cabinet | 1 | hero | gh right, swr left | (-6.35, -5.60, 0) yaw -50, narrow glazed door face (+y local) toward the room and wide glazed side face (-x local) toward the hero camera; 0.090 m body and 0.048 m cornice corner clear of the right wall; cabinet footprint spans y -6.13..-5.07, 3.72 m clear along the wall of wall_shelf_right_a at y -1.35..-0.05 | on floor against right wall bay | dark carved wood; two glazed faces: narrow +y door face with wood stiles, rails, mid rail and ogee-arched upper pane frame, glass pane and small brass lock and knob at z 1.06; wide -x side face in a wood frame with one glass pane; solid wood back and return side; red velvet lining on the +x and -y interior walls; 3 glass shelf boards with wood edge trim at z 0.63, 1.115, 1.595; lower cupboard z 0.12..0.60 with two raised-panel doors, brass escutcheons and knobs on each visible face and brass hinges at the outer edges at z 0.22 and 0.50; moulded plinth on four bracket feet; stepped cornice z 1.94..2.04; pierced carved wood openwork scroll crest with two C-scrolls, centre rosette and upper scroll, wood only and no brass bosses; curios p01-p08 rest on the shelves | 0.55 x 1.0 x 2.27 | seen; interior inferred |
| backdrops_bundle | rolled painted canvas backdrops | 6 rolls | hero | gh right mid, swr middle | base centre (-3.78, 5.9, 0) yaw 0 right midground; 6 leaning rolls in two facing groups in lanes local y -0.24/0/+0.24: left +x group bases local x 0.42/0.52/0.34, tops local x 0.05/-0.02/0.06 (heights 1.80/2.04/1.86, radii 0.094/0.105/0.098; tallest centre roll leans 15.0 deg, front red roll 8.6 deg); right -x group bases local x -0.50/-0.52/-0.56, tops local x -0.133/-0.177/-0.129 (heights 1.91/1.85/1.97, radii 0.110/0.102/0.115; lean 10.5-12.5 deg); each base is lifted by its rim radius so the tilted base rim rests at z 0 and the top stays at its height; each pair touches at the shorter roll top on its lane axis (perpendicular gap 0.39 / 0.27 / 0.40 mm, horizontal clearance by height 4.1 / 7.4 / 5.4 mm, overlap along both roll axes -3.2 / -4.5 / -2.7 mm); two rope cords at z 1.0 and 1.35 on every roll; tallest top 2.04 with spindle peg to 2.086 | roll bases on floor; group tops lean against each other | 6 round canvas rolls painted cream, blue-green, rose, blue, rose and cream, heights 1.80-2.04, radii 0.09-0.12, each with wood core discs radius 0.55 r standing 0.002 m proud at the top and bottom ends, painted scene colour bands in two zones per roll (palette blue, red, green, dark, tan, cream) and a wood spindle peg at the top, leaning in two facing groups bound with two rope cords | 1.30 x 0.71 x 2.09 | seen |
| fortune_table | round draped table | 1 | standard | gh right foreground, vb | (-2.32, 9.6, 0) right of aisle| on floor | round top 1.32 dia (radius 0.66), tan cloth (40 segments, bottom radius 0.665) with 14 vertical fold ridges at radius 0.645 (outer 0.67, z 0.30..0.78), rope hem band radius 0.655 (outer 0.667) at z 0.335 and 26 tassel fringe drops radius 0.652 (outer 0.668) z 0.245..0.325, wood pedestal; worst edge base x -1.650 (fold ridge outer 0.67), 0.003 m clear of the aisle edge (tassel outer edge -1.652, 0.005 m clear) | 1.34 x 1.34 x 0.78 | seen |
| crystal_ball | crystal ball on brass stand | 1 | standard | gh table, vb | (-2.36, 9.78, 0.78) | on table | clear glass sphere 0.27 dia on a brass ring cup with four S-scrolled legs over a base ring (axis-aligned footprint 0.262 m) and a central stem | 0.26 x 0.26 x 0.36 | seen |
| candlestick_a/b/c | brass candlestick with candle | 3 | repeat | gh table, ev | a (-2.05, 9.62), b (-2.58, 9.78), c (-1.97, 9.85), z 0.78| on table | brass stepped base, baluster stem with two knops, drip pan cup, white wax candle, lit flame in evening only | 0.14 x 0.14 x 0.45 | seen |
| table_lantern | brass oil lantern | 1 | standard | gh table right, ev lit | (-2.85, 9.5, 0.78) at table right rim on 0.66 m radius top (base r 0.539 + 0.12 = 0.659 <= 0.66)| on table | brass base, bulbous glass globe, guard wires, cap, bail handle; glass dark day, lit evening | 0.3 x 0.3 x 0.4 | seen |
| tarot_cards | tarot/playing cards | 9 | blender | gh table | scattered on table around (-2.32, 9.6, 0.78); scatter box 0.75 x 0.50 | on table | paper cards 0.058 x 0.088, printed backs/faces, flat | scatter 0.75 x 0.50 footprint | seen |
| trunk_a/b/c | leather trunks, 3-high left foreground stack (blue-black base trunk, brown leather trunk, red-brown leather suitcase) | 3 | standard | gh lower left, swl left | a (3.15,9.0,0) z0..0.55; b on a z 0.55..0.99; c on b z 0.99..1.31; yaws 12/-8/14 | stacked on floor; b rests on a top, c rests on b top | a deep blue-black leather trunk with brass corner caps, horizontal brass edge bands, vertical brass straps, big brass lock/hasp and drop pull, leather side handle; b brown leather trunk 0.44 tall with brass corner caps, two brass latches at the lid seam, centre brass lock plate with keyhole and drop handle, front leather handle with brass mounts, brass edge strips and studs, leather side handle; c red-brown leather suitcase 0.32 tall with brass corner caps, two brass latches, leather handle with brass mounts, lid seam | 0.85 x 0.55 x 0.55; 0.80 x 0.52 x 0.44; 0.62 x 0.44 x 0.32 | seen |
| suitcase_a | upright leather suitcase right of stack | 1 | standard | gh lower left | (2.41, 9.25, 0.0) yaw 10, right of stack | on floor, standing on narrow edge | plain brown leather case with stitched/reinforced leather corner patches (no brass corner caps), top leather handle, two small latches on the top edge, darker side gusset | 0.42 x 0.22 x 0.65 | seen |
| trunk_g | black flight case under resting cage | 1 | standard | gh lower left, swl left | (5.33, 5.5, 0) in front of left wall shelf, clear of wall by 0.7 | on floor | black flight case with silver-grey aluminium extrusion edging on the lid seam and top edges, aluminium corner caps with rivets, a recessed chrome flush handle with two screws on the front face and a pale grey band below the lid (swl shows a black studded trunk with leather straps and brass corners; master governs) | 0.85 x 0.55 x 0.95 | seen |
| trunk_brown_left | brown leather trunk with lid seam and studs on floor in front of prop table | 1 | standard | gh left bench, swl middle | (4.45, -5.30, 0) yaw 0 | on floor, against the room face of prop_table, 0.185 clear of crate_left_2 in y | brown leather, lid seam, brass latch and corner caps, brass studs along the lid edge | 0.50 x 0.38 x 0.28 | seen |
| crate_rope_left | pale wooden crate with floor rope coil in front of prop table | 1 | standard | swl middle, gh left | (3.72, -6.20, 0) yaw 0 | on floor, 0.105 clear of crate_left_2 in x and 0.32 clear of prop_table face | pale wood box with lid seam, single leather buckle strap down the front, loose thick rope coil on the floor beside it at (3.72, -6.76) | 0.40 x 0.34 x 0.30 | seen |
| crate_under_prop | pale wooden crate with a rope band stored under the prop table | 1 | background | swl middle | (5.02, -6.199, 0) yaw 0 | on floor under prop_table between the legs, body faces 0.036 m from the near leg inner face and 0.0585 m from trunk_under_prop; built crate rear posts leave 0.0135 m to the leg and 0.0135 m to the trunk rear caps; top sits 0.015 m below the shelf underside at 0.315 | pale wood crate with one rope band | 0.55 x 0.30 x 0.30 | seen |
| trunk_under_prop | dark trunk with brass corners stored under the prop table | 1 | background | swl middle | (5.02, -5.8605, 0) yaw 0 | on floor under prop_table between the legs, body faces 0.0585 m from crate_under_prop and 0.0645 m from stave_bin_prop; built trunk rear caps 0.0135 m from the crate, handle 0.0025 m from the bin cylinder and caps 0.025 m from the bin band | dark wood trunk, brass corners | 0.45 x 0.26 x 0.24 | seen |
| can_oil_prop | black metal oil can stored under the prop table | 1 | background | swl middle | (5.02, -5.354, 0) yaw 0 | on floor under prop_table between the legs, body faces 0.022 m from stave_bin_prop and 0.049 m from the far leg inner face; built bin lower iron band 0.005 m from the can body | black sheet-metal can with curved handle | 0.18 x 0.18 x 0.24 | seen |
| stave_bin_prop | dark wooden stave bin with lid stored under the prop table | 1 | background | swl middle | (5.02, -5.566, 0) yaw 0 | on floor under prop_table between the legs, body faces 0.0645 m from trunk_under_prop and 0.022 m from can_oil_prop; built bin lower iron band 0.005 m from the can body | dark wooden stave cylinder with iron bands and leather lid, 0.20 dia x 0.28 tall | 0.20 x 0.20 x 0.28 | seen |
| plank_left | tall pale wooden plank leaning on the left wall below the mid chain rail, behind the trunk stack sight line from the hero camera | 1 | background | swl middle, gh left | base (6.82, 4.20, 0) yaw 90, leans +x to wall 8.5 deg | foot on floor, top on wall x 7.0 at z 1.13 | pale plain wood plank | 0.34 x 0.04 x 1.15 | seen |
| canvas_stretcher_left | tall pale wooden canvas stretcher frame leaning on left wall behind workbench | 1 | background | gh left mid, swl middle | base (6.75, -1.95, 0) yaw 90, leans +x 10 deg to wall | foot on floor, top back edge on left brick wall x 7.0 at z 1.43; in front of boards_wall_left | tall pale wooden stretcher frame 0.62 wide x 1.45 tall with outer frame bars and two vertical crossbars dividing the face into three panels plus a mid horizontal cross rail; pale muslin face | 0.62 x 0.06 x 1.45 | seen |
| boards_wall_left | darker boards leaning on left wall behind canvas stretcher | 3 | background | gh left mid, swl middle | base (6.80, -1.30, 0) yaw 90, leans +x 8.5 deg to wall | foot on floor, top back edge on left brick wall x 7.0 at z ~1.24; beside canvas_stretcher_left with 0.13 clear in y | three darker wooden boards/frames 0.30-0.36 wide, 0.92-1.25 tall, leaning side by side | 0.42 x 0.12 x 1.25 | seen |
| ladder_stage_left | pale wooden ladder leaning on left wall in stage-left corner behind chair_left_2 | 1 | blender | gh left stage, swl middle | base (6.30, -8.60, 0) yaw 90, leans +x 19 deg to wall | rail feet on floor; top rail ends on left wall x 7.0 at z ~2.03 (outer face); 0.16 clear of box_tower_left in y; behind chair_left_2; rolled_poles_left roll top leans on its rail at z 1.90 | two pale wood rails, 5 rungs, rail thickness 0.05 | 0.44 x 0.10 x 2.15 | seen |
| suitcase_upright | upright brown leather suitcase against left wall behind cape rack | 1 | standard | swl left, ac | (6.90, 5.45, 0) yaw 90, front to room (-x) | on floor against left wall, 0.03 clear of the wall face x 7.0; 0.40 clear of wall_shelf_left_b in y and above the hooks_wall_left batten z 1.95 | plain brown leather upright suitcase with leather top handle, brass latch on the front edge and brass corner caps | 0.45 x 0.18 x 0.75 | seen |
| box_tower_left | stacked box tower behind the prop table against the left wall | 1 | standard | swl middle/right | (6.50, -7.95, 0) yaw 0 | on floor against the wall bay, 0.25 clear of the wall face, 0.196 clear of chair_left_2 (0.158 against its rotated box) and 0.347 clear of the rolled canvases | three stacked wooden and teal boxes 0.50/0.43/0.33 wide, lids, rope strap | 0.50 x 0.50 x 1.80 | seen |
| flight_case_right | black flight case with silver aluminium edging on the right wall near the entrance | 1 | standard | swr right third, vb right | (-6.45, 12.3, 0) yaw -90, front to room | on floor against the right wall bay, 0.25 clear of the wall face and 0.15 clear of frames_right | black equipment case with silver aluminium corner posts and bands, two brass latches and top handle | 1.10 x 0.60 x 0.75 | seen |
| drawer_cabinet_left | wooden two-drawer cabinet on floor beside the left shelf | 1 | standard | gh left, swl left | (6.55, 2.4, 0) | on floor, 2.255 clear of workbench_left; 0.025 from the shelf_a board edge | dark wood cabinet, two pale drawer fronts with round brass knobs | 0.35 x 0.30 x 0.58 | seen |
| tall_chest_left | tall pale oak chest beside the drawer cabinet | 1 | standard | gh left, swl left | (6.41, 1.88, 0) | on floor, 0.205 from drawer_cabinet_left; 0.001 clear of the shelf_a board edge | pale oak, dark lid seam, brass corner caps | 0.28 x 0.22 x 0.52 | seen |
| case_red_left | red-brown leather upright case on the tall chest | 1 | standard | gh left, swl left | (6.41, 1.88, 0.52) | rests on tall_chest_left top at z 0.52 | red-brown leather, brass top handle and latches | 0.12 x 0.22 x 0.40 | seen |
| trunk_d | tall dark leather trunk near left wall | 1 | standard | gh lower left, swl left | (5.05, 6.95, 0) yaw -6 | on floor, clear of shelf left_b and trunk_g | dark brown-black leather trunk, brass corners/straps, height 1.10 | 0.85 x 0.55 x 1.10 | seen |
| trunk_e/f | stage-right trunk pair set side by side | 2 | standard | gh right stage, swr left | e (-5.75, -7.9, 0) yaw 18, f (-4.75, -7.40, 0) yaw -8, 0.17 m clear of trunk_e (0.04 m in x projection) and 0.10 m clear of suitcase_c | on floor | dark leather trunk and smaller brown trunk, brass | .85x.55x.48; .78x.5x.42 | seen |
| suitcase_c | small suitcase stage-right | 1 | standard | gh right stage | (-5.2, -6.7, 0) yaw 35 | on floor | brown leather, brass corners | 0.62 x 0.4 x 0.2 | seen |
| trunk_h/i | right entrance trunk stack | 2 | standard | swr right, gh far right | h (-6.1, 9.4, 0), i on h z .48 | stacked on floor | dark leather trunks, brass fittings | .85x.55x.48; .75x.48x.4 | seen |
| suitcase_b | small suitcase right entrance | 1 | standard | swr right | (-5.65, 10.2, 0) yaw -20 | on floor | brown leather | 0.62 x 0.4 x 0.2 | seen |
| crate_left_1 | wooden crate entrance-left | 1 | standard | swl left, gh | (5.55, 6.4, 0) | on floor | dark wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_2 | dark strapped leather trunk with rope coil on top, floor cluster in front of prop table | 1 | standard | swl middle, gh left stage | (4.30, -6.10, 0) on floor in front of prop_table, yaw 0 | on floor, 0.125 clear of prop_table room face x 4.7 and 0.185 clear of trunk_brown_left in y | dark brown leather-covered trunk with curved lid seam, 3 dark leather straps over the top with brass studs and buckles, 3 brass latches straddling the lid seam at the front, brass corner caps, leather side handle at the left; thick rope coil on top | 0.55 x 0.85 x 0.52 | seen |
| crate_right_1 | pale weathered wood crate room side of backdrops | 1 | standard | gh right, swr middle | (-2.83, 6.33, 0) yaw 15, right midground on the room side of and nearer the camera than the backdrops_bundle roll bases (roll base centre (-3.78, 5.9)); inner edge 0.54 m clear of the final aisle x -1.285; lands concept box 865..965, 529..607 | on floor | pale-mid weathered wood slatted crate with thick corner battens and top rail and a U-shaped rope side handle through the side slats; rope coil, corner drop and floor loop are built under rope_coil_right | 0.65 x 0.5 x 0.5 | seen |
| crate_right_2 | wooden crate right entrance | 1 | standard | swr right | (-6.05, 7.0, 0) | on floor | wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_3 | rope-top wooden box left bench end | 1 | standard | gh right of cape rack, vb | (3.25, 5.1, 0), floor right of cape rack, clear of rack feet, yaw -8 | on floor | wooden box with loose rope coil and tail on top, two leather buckle straps down the front face, single dark knob at the front right | 0.48 x 0.45 x 0.45 | seen |
| crate_stage_left | stage-top chest at stage front-left corner | 1 | standard | swl right third | (3.35, -10.0, 0.55) on the stage deck front-left corner (on the stage top, not the floor) | rests on stage top z 0.55 | teal-grey body with dark wood frame, two brass vertical straps and a brass front latch| 0.65 x 0.45 x 0.50 | seen |
| wall_shelf_left_a | shelf unit behind left workbench | 1 | background | swl middle, gh | (6.985, 1.6, 0) yaw 0, rear posts flush on wall x=7.0, frame and boards occupying x 6.55..7.0, y 1.0..2.2; 0.425 m clear of the brick pilaster edge at y 2.625 and 0.013 m clear of tall_chest_left at x 6.5375; contents at x 6.76, 0.033 m clear of the rear posts at x 6.955; no geometry behind x 7.0 | wall-fixed/floor-standing | grey steel angle-frame with 4 posts, visible bolt heads at the shelf joints, 4 shelf boards holding trunks, cases and boxes | 0.45 x 1.2 x 1.95 | seen |
| wall_shelf_left_b | shelf unit left entrance corner | 1 | background | swl left, gh far left | (6.985, 6.8, 0) yaw 0, rear posts flush on wall x=7.0, frame and boards occupying x 6.55..7.0, y 6.1..7.5; 0.411 m clear of suitcase_upright at y 5.211..5.689 and 0.498 m clear of hooks_wall_left at y 5.1..5.602; contents at x 6.743, 0.033 m clear of the rear posts at x 6.955; no geometry behind x 7.0 | against wall | grey steel angle-frame with 4 posts, visible bolt heads at shelf joints, 4 shelf boards carrying 12 pieces (chests, label box, document box, twine-tied suitcase, satchel, embossed trunk, trunks, 2-drawer cabinet, wooden case, red panel) | 0.45 x 1.4 x 2.1 | seen |
| wall_shelf_right_a | steel shelf unit right behind the workbench | 1 | background | swr right third, gh right | (-6.985, -0.70, 0) yaw 180, rear posts flush on wall x=-7.0, frame and boards occupying x -7.0..-6.55, behind the right workbench (workbench_right at y 0.2) toward its stage end, front face 0.125 m clear of workbench_right at x -6.425; 1.275 m clear of the brick pilaster edge at y -2.625 and 2.14 m clear of boards_right at y 2.09..2.59; contents at x -6.76, 0.033 m clear of the rear posts at x -6.955; no geometry behind x -7.0 | against right wall | blue-grey steel angle-frame with 4 posts, visible bolt heads at the shelf joints and four shelf boards holding a cardboard box with a dark bottle silhouette, a wooden crate, a dark cylindrical canister, a brown leather suitcase with handle and latches, two wooden boxes and a dark box; master shows this shelf behind the workbench; swr shows a second shelf at the entrance behind trunk_h/i (row wall_shelf_right_b); swr also places a shelf in the stage-right corner where the master and ac show the side table, leaning frames and brick recess, so the master governs and no shelf is placed there; ac shows no shelf in the stage-right corner | 0.45 x 1.3 x 2.2 | seen |
| wall_shelf_right_b | steel shelf unit right entrance beside trunk_h/i | 1 | background | swr right third | (-6.985, 9.77, 0) yaw 180, rear posts flush on wall x=-7.0, frame and boards occupying x -7.0..-6.62 (0.38 deep), y 9.17..10.37, beside and behind trunk_h/i (trunk_h at (-6.1, 9.4)); 0.050 m clear of trunk_h at x -6.570, 0.009 m clear of ladder_right at x -6.611, 0.020 m clear of hooks_wall_right at y 8.648..9.150 and 1.38 m clear of flight_case_right at y 11.75..12.85; contents at x -6.78, 0.025 m clear of the rear posts at x -6.955; no geometry behind x -7.0 | against right wall | blue-grey steel angle-frame with 4 posts, visible bolt heads at the shelf joints and four shelf boards holding a cardboard box, a wooden crate, a brass alarm clock, a red cylindrical tin, a white mug, two small chests and a grey metal bucket; swr hidden side not visible in the master | 0.38 x 1.2 x 1.9 | seen; swr only |
| ladder_left | wooden ladder | 1 | blender | swl middle | base centre (6.537, -4.55, 0), yaw 90 deg so width lies along wall (rails at y -4.55 +/-0.21), lean 10 deg in xz plane toward +x wall | rail feet underside -> floor; both upper rail end faces -> left wall x=7.0 at z~2.41, y -4.76 and -4.34 (flush, no penetration; top clears S04 plate bottom z 2.46 by 0.04) | two rails, 7 rungs, wood; rail thickness 0.07, width 0.5 | 0.5 x 0.14 x 2.45 | seen |
| ladder_short_left | shorter pale wooden ladder leaning in front of ladder_left | 1 | blender | swl middle, gh left stage | base (6.468, -5.15, 0) yaw 90, leans +x 14 deg | foot on floor, top outer face on the wall x 7.0 at z ~1.94; 0.194 clear of ladder_left in y | pale wood rails with 4 rungs | 0.40 x 0.10 x 2.00 | seen |
| easel_left | leaning wooden easel / trestle rails against the left wall beside frames_left_b | 1 | blender | swl middle/right, gh left stage | base (6.59, -6.70, 0) yaw 90, leans +x 11 deg | foot on floor, top outer face on the left wall x 7.0 at z ~1.93, 0.015 clear of frames_left_b and 1.19 clear of ladder_short_left | two dark wood rails with a cross peg at z 1.2 | 0.32 x 0.10 x 2.00 | seen |
| ladder_right | wooden A-frame step-ladder | 1 | blender | gh far right | (-6.35, 10.3, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5-6 steps, wood; small box on step | 0.55 x 0.7 x 1.8 | seen |
| ladder_right_b | wooden A-frame step-ladder near box_on_stand | 1 | blender | swr middle, gh right entrance | (-6.40, 4.72, 0) on the room side of trestle_right and between box_on_stand and entrance_chest_table, 0.035 m clear of trestle_right and 0.085 m clear of entrance_chest_table | freestanding on floor; box resting on a step | two hinged A-frame sides, 5 steps, wood; small box on step; master places the A-frame beside box_on_stand below hoop_right, while swr places an A-frame near the right workbench, recorded as a conflict with the master governing | 0.55 x 0.7 x 1.6 | seen |
| box_on_stand | black lacquered box with brass-framed panel on tall stand | 1 | standard | gh entrance right, ac, ev | (-6.70, 4.00, 0) right wall under hoop_right and between boards_right and entrance_chest_table, yaw 180 front to room; top 0.10 m nominal (0.084 m built, z gap unscaled) below hoop_right | on floor on four-leg stand | black box with curved brass carry handle on top, brass-framed brown panel on the room face, four tapered black legs with H stretcher | 0.36 x 0.56 x 1.06 | seen |
| boards_right | two boards leaning on the right wall beside the box on stand | 2 | standard | gh entrance right, ac | (-6.90, 2.35, 0) yaw 0, feet on the floor with tops on the right wall, 1.11 m clear of box_on_stand (y gap, unscaled), 0.26 m nominal / about 0.30 m built clear of ladder_right_b in x (0.20 / 0.23 m after the x scale) and 0.035 m built clear of the brick pilaster at y 2.8 (y gap, unscaled) | foot on floor, top on wall | pale plank 0.26 wide x 1.15 tall and darker board 0.22 wide x 0.95 tall leaning side by side | 0.14 x 0.52 x 1.15 | seen |
| frames_left | leaning framed panel by dark trunk | 3 | background | gh far left, swl left |base (4.78, 5.25, 0) yaw 90, leans +x to trunk_g room-side face x 4.905|lean 8.5 deg toward trunk_g; top back edge on trunk_g face at z~0.95; y span 4.975..5.525 overlaps trunk_g y 5.225..5.775 by 0.30| two silver aluminium frames with dark slate faces and one dark wooden board with canvas face, heights 0.8-1.15 | 0.55 x 0.14 x 0.95 | seen |
| frames_left_b | leaning panels behind left prop table | 4 | background | swl middle/right, gh left | base (6.84, -6.15, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall z~1.04 | four tall panels in wood frames with canvas faces, heights 0.74-1.05, outer span 0.74 | 0.75 x 0.18 x 1.05 | seen |
| frames_right_b | leaning boards right mid-wall | 3 | background | swr left-middle, gh right mid | base (-6.76, 2.2, 0) yaw -90, leans -x to right wall, beside boards_right on its room side with 0.02 m gap in x | lean 8.5 deg toward wall; top contact at wall x -7.0 at z~1.58 across y 2.2 +/-0.375; 0.07 m clear of the brick pilaster at y 2.65 | dark wood boards and panels, three at 1.6, 1.38 and 1.12 tall | 0.75 x 0.18 x 1.6 | seen |
| frames_right | leaning panels right entrance | 3 | background | swr right, gh far right | base (-6.825, 11.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.24, top reaches x -7.010 within +/-0.02 tolerance | dark panel and boards | 0.8 x 0.18 x 1.25 | seen |
| chains_left | wall chain/padlock rail left | 1 | blender | gh left, swl left | (6.92, 4.3, 1.9) yaw 90, rail y 3.6..5.0, chains hang z 1.0..1.9 | fixed on left wall behind cape rack | iron rail, 6 chains of varying length and padlocks/rings | 1.4 x 0.06 x 0.9 | seen |
| chains_left_b | wooden batten chain rail left entrance | 1 | blender | gh far left, vb | (6.92, 8.35, 1.75) yaw 90, batten y 7.65..9.05 | fixed on left wall above trunk stack | dark wooden batten with 6 upturned iron hooks; left to right: chain ending in a small round flat silver-grey plate and a larger silver-grey shield plate; chain ending in a flat silver-grey teardrop/oval padlock plate with pointed tail; heavy chain ending in a large round iron ring 0.17 m outer dia; chain bundle ending in a small ring; large dark iron hoop 0.18 m dia at the top with a chain bunch and small ring below; manacle pairs and figure-8 cuff links | 1.4 x 0.06 x 0.9 | seen |
| chains_right_b | wooden batten chain rail right entrance | 1 | blender | swr right third, gh far right | (-6.92, 7.85, 1.7) yaw 90, batten y 7.2..8.5 | fixed on right wall above trunk stack | dark wooden batten with 6 upturned iron hooks; chains ending in flat silver-grey oval/teardrop padlock plates with pointed tails, a large round iron ring 0.17 m outer dia, a large dark hoop 0.18 m dia, manacles and oval rings | 1.3 x 0.06 x 0.85 | seen |
| hooks_wall_left | wall hook batten left mid | 1 | blender | swl left, gh left | (6.88, 5.35, 1.95) yaw 90, clear of chains_left rail y 3.6..5.0 by 0.10 | fixed on left wall near workbench | dark wooden batten with 4 upturned iron hooks carrying chains ending in flat silver-grey oval padlock plates, oval iron rings and manacle pairs | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_left_b | wall hook batten left entrance | 1 | blender | gh far left | (6.88, 9.45, 1.95) yaw 90 | fixed on left wall, clear of chains_left_b batten y 7.65..9.05 by 0.15 | dark wooden batten with 4 upturned iron hooks carrying chains ending in flat silver-grey oval padlock plates and oval iron rings, with a horseshoe-shaped iron and figure-8 cuff links on the strands | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_right | wall hook batten right entrance | 1 | blender | swr right third | (-6.88, 8.9, 2.0) yaw -90 | fixed on right wall, clear of chains_right_b batten y 7.2..8.5 by 0.15 | dark wooden batten with 4 upturned iron hooks carrying chains, oval rings and flat silver-grey oval padlock plates projecting into room | 0.5 x 0.05 x 0.8 | seen |
| hoop_right | painted hoop and offset dark iron ring above the entrance chest table | 1 | blender | gh right entrance, swr middle | (-6.9, 5.37, 1.60), flat on right wall above entrance_chest_table | flat on right wall; painted outer hoop 0.78 dia spans z 1.21..1.99, offset dark inner ring behind it crossing at top and bottom, bent iron nail hook with small wire loop, hook top z 2.08, 0.38 m clear below S04 chord bottom 2.46 | painted outer hoop gold-yellow with red and blue painted segments, thin round section; offset dark iron inner ring 0.72 dia behind it, 0.06 m offset across the wall; bent nail hook with small loop; no leather strap; master shows the painted hoop and offset dark ring above the entrance chest table, while swr places its hoop above the workbench, recorded as a conflict with the master governing | 0.05 x 0.78 x 0.78 (0.78 dia ring group) | seen |
| hoop_entrance | large iron hoop right entrance | 1 | blender | gh far right | (-6.9, 10.3, 2.15) | flat on right wall; ring top 2.425, 0.035 clear below S04 chord bottom 2.46 | iron ring 0.5 dia | 0.55 dia | seen |
| birdcage_hanging_left_entrance | hanging birdcage, left entrance | 1 | standard | gh far left, swl left | anchor (6.54, 4.75, 2.72) on the S04 wall-plate timber top; short curved iron S-hook over the wall plate and a ring, hanger 0.17 m -> cage top 2.55, bottom 1.92, final x 5.10 | S-hook -> S04 wall plate at wall x 7.0; cage clears rack and shelf | brass/gold wire cage: 24 vertical bars, 24 curved dome ribs to brass finial cap and top ring, two horizontal body bands (z +0.22 and dome base +0.45), solid brass base band 0.06 tall with lower tray and feet, small rectangular door with brass latch lower right, small feeder opening lower left; short curved iron S-hook and ring, no chain; cage interior empty (no contents) | 0.40 x 0.40 x 0.63 | seen |
| birdcage_hanging_left_mid | hanging birdcage, left mid | 1 | standard | gh left, swl middle, ev | anchor (4.84, 0.9, 4.56) on the S22 blocked girder underside (z 4.56, base x 4.8 bay y 0.9) via a small eye; long link chain of oval iron links, drop 2.10 -> cage top 2.46, bottom 1.83, final x 3.78 | chain top -> S22 girder underside z 4.56 at (4.84, 0.9); swivel ring at cage top; cage clears rack and bench | same brass wire cage on a link chain of oval iron links with top eye and swivel ring; cage interior empty (no contents) | 0.40 x 0.40 x 0.63 | seen |
| birdcage_hanging_right | hanging birdcage, right wall in front of shelf right_a | 1 | standard | gh right post crop, swr middle, ev | anchor (-6.22, -4.15, 2.72) on the S04 wall-plate timber top; short bent-wire iron hook reaching 0.51 m final to the wall plate and a short drop 0.45 -> cage top 2.27, bottom 1.64, final x -4.85 | bent-wire hook -> S04 wall plate at wall x -7.0; hangs in front of wall_shelf_right_a, clear of its front face final x -5.11 by 0.06 | same brass wire cage on a bent-wire hook; contains owl_hanging_right, a small pale grey-white owl figure with ear tufts perched on the cage floor facing left (-y, stage side), 0.04 m +y of the cage axis | 0.40 x 0.40 x 0.63 | seen |
| birdcage_resting | resting birdcage on black flight case trunk_g | 1 | standard | gh far left, swl left | (5.33, 5.5, 0.95) on trunk_g top z 0.95 | base band -> trunk_g top z 0.95; cage extends z 0.95..1.58 | same brass wire cage, no chain; cage interior empty (no contents) | 0.40 x 0.40 x 0.63 | seen |
| birdcage_resting_right | resting birdcage on flight case top | 1 | standard | swr right third, vb | (-6.45, 12.3, 0.75) on flight_case_right top z 0.75 | base ring -> flight_case_right top z 0.75; extends z 0.75..1.38; behind the leaning frames_right at the entrance right wall | bronze wire birdcage, no chain; swr shows it on the black aluminium-edged flight case top, not on trunk_i; cage interior empty (no contents) | 0.40 x 0.40 x 0.63 | seen |
| owl_hanging_right | small pale grey-white owl figure inside birdcage_hanging_right | 1 | standard | swr right-wall hanging cage | (-6.22, -4.11, 1.70) inside birdcage_hanging_right, 0.04 m +y of the cage axis, facing -y (left in swr) | feet on the birdcage_hanging_right base band top z 1.70; inside the 24 bars r 0.19 and clear of the dome, door and feeder | pale grey-white owl figurine with two ear tufts, darker grey folded wings and back, white breast and face, dark eyes, small brass beak and grey feet on the cage floor | 0.06 x 0.10 x 0.07 | seen |
| diamond_box | diamond-window magic box on tall stand | 1 | background | gh right stage, swr left, swl right, vb, ev | (-4.5, -9.3, 0), front faces +y | on floor beside stage front-right | brown leather-covered box with brass corner protectors and brass vertical edge strips on a stand of 4 thin black square legs (0.04 square) with straight horizontal stretchers joining the legs at z 0.40; front (+y) has a flat brass diamond outline inlay round a black diamond; no red strap or buckle (the red item is the separate leaning side panel); cream paper scroll 0.28 long with a dark tie leaning on the box top toward the back-left; master reads straight square legs and horizontal stretchers, the views read cabriole legs and a crossed low stretcher with a red strap on the leg (master governs) | 0.5 x 0.4 x 1.80 | seen |
| diamond_side_panel | pointed-oval board leaning against the diamond box stand | 1 | standard | gh stage right, swr left | (-4.00, -8.971, 0) yaw 0, foot on floor, board top back corner (z 0.98) touching the stand front-right vertical edge at x -4.25, brass crest to z 1.06 | foot on floor, board top back face on the stand front-right corner | rounded/spade/ogee pointed-oval dark wood board 0.50 wide x 1.00 tall with dark red face, pale metallic edge and brass scrollwork inlays, leaning 12.6 deg toward the stand; master reads a rounded-top shouldered arched board with gold scroll/star ornaments, the views read a spade/ogee pointed at top and bottom (master governs) | 0.50 x 0.257 x 1.06 | seen |
| side_table | side table with casket and papers | 1 | background | swr left edge, gh | (-6.25, -9.0, 0) at stage corner, 0.45 m clear of the right wall in base coordinates | on floor | dark wood table with apron drawer and brass knob on the room face; wooden casket with slatted dark sides, half-round arched lid and two wire bail handles; stacks of printed papers, dark bottle with pale band and two flat grey metal items on the top; master and swr show no red-brown brass-banded chest on the table top, so that reading is dropped | 0.6 x 1.2 x 0.8 | seen |
| prop_table | left second prop table | 1 | standard | gh left stage, swl middle, ev | (5.0, -5.8, 0) long axis y, clear of left post y -2.8 sight line| on floor | dark wood table with lower shelf board, plain room-face apron rail between the legs with no drawer fronts or knobs, small boxes toward y -5.35 and -6.25 clear of lantern base footprint (0.4 x 0.3 m at -5.8) | 0.6 x 1.4 x 0.85 | seen |
| arch_lantern | gothic-tracery lantern prop | 1 | background | swl middle/right, ev | (5.0, -5.8, 0.85) on table centre | rests on prop_table top z 0.85 | flat-topped dark green-black case 0.34 x 0.26 x 0.44 on a pale ivory base plate 0.40 x 0.30 x 0.04 with a wire ring handle on top; arched gothic tracery panel on the room face (-x): outer brass arch border and jambs, central tall keyhole/round-arched dark niche with brass border and centre strip with small knob, and two stacked brass-framed rectangular panes each side (2x2) over dark brown fields | 0.40 x 0.30 x 0.59 | seen |
| chair_left | wooden chair at prop table | 1 | background | swl middle | (4.1, -6.6, 0) yaw -35 facing table, clear of prop_table| on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen |
| stool_right_a | small stool by cabinet | 1 | background | swr left | (-6.15, -4.4, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| stool_right_b | small stool by right workbench | 1 | background | swr left-middle | (-5.2, -0.75, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| floor_lantern | oil lantern on floor at the foot of the right post | 1 | standard | swr right third | (-4.42, 8.15, 0) | on floor at the foot of the right post carrying the chain (post_chain_ring_right at y 8.4), on the room side of the post face x -4.62, 0.05 m clear of the post | brass/glass oil lantern, unlit day, lit evening with a 3 W warm point outside the glass at (-4.24, 8.03, 0.3) (E12) | 0.3 x 0.3 x 0.42 | seen |
| entrance_chest_table | dark wood table with apron drawer and lower shelf | 1 | background | gh far right | (-6.35, 6.0, 0) in hero right-edge bay, 0.40 m clear of the right wall in base coordinates and clear of box_on_stand, trestle_right and ladder_right_b; under hoop_right at y 5.37; measured to concept box 1160-1280+ x 425-560; single position shared by the conflict table, cluster notes, question 2 and the registry | on floor | master governs: dark wood table with apron drawer and brass knob on the room face, square tapered legs and lower shelf; carries entrance_chest_table_trunk and entrance_chest_table_chest as separate registry pieces; swr shows at the entrance a brown two-drawer cabinet carrying an open red-lined chest and a separate table with an open dark chest, and ac shows a one-drawer table with an open chest and flat trunk, recorded as view conflicts with the master governing | 0.5 x 0.95 x 0.85 | seen |
| entrance_chest_table_trunk | flat dark leather trunk on entrance chest table | 1 | background | gh far right | (-6.23, 6.08, 0.95) on the room side of the table top, 0.035 m clear of the entrance_chest_table_chest body at x -6.375 and 0.007 m hardware gap | rests on entrance_chest_table top z 0.85 | flat dark leather trunk with two brass latches on the room face and centre drop handle, lid seam at z 1.02, built extents x -6.340..-6.102, z 0.85..1.05 | 0.24 x 0.62 x 0.20 | seen |
| entrance_chest_table_chest | open chest with raised lid on entrance chest table | 1 | background | gh far right | (-6.505, 6.10, 1.113) at the wall side of the table top | rests on entrance_chest_table top z 0.85; interior chest floor z 0.99 | open dark leather chest with raised lid, brown wood inner lid panel, brass latches and drop handle, dark lining holding glassware and metal trinkets; no red velvet visible; built extents x -6.635..-6.347, z 0.85..1.376, raised lid top z 1.376 overhangs the table wall edge x -6.60 by 0.035 | 0.29 x 0.56 x 0.53 | seen |
| trestle_right | leaning wooden ladder trestle with hanging rope leaning on the right wall behind the entrance chest table from the hero camera | 1 | standard | gh entrance right, ac | (-6.78, 4.88, 0) yaw 0, rails leaning 0.195 m to the wall so the top batten touches the right wall at z 1.9, 0.015 m clear of entrance_chest_table end and 0.34 m clear of box_on_stand | foot on floor, top batten on the wall at z 1.9 | dark wood ladder trestle with two rails, top batten, two rungs and a twisted rope hanging down the centre | 0.14 x 0.52 x 2.0 | seen |
| post_rope | rope coil on right post y=-2.8 | 1 | blender | swr left | (-4.59, -2.8, 1.55) | hung flat on right post room face x=-4.62, loop backs touching the face, 0.04 m wider span | coiled rope hank of five thick oval loops 0.28 wide x 0.79 tall with loose tail | 0.12 x 0.28 x 0.79 | seen |
| post_rope_left | rope coil and hook on left post y=-2.8 | 1 | blender | swl middle | (4.59, -2.8, 1.55) | hung on left post room face x=4.62, loop backs touching the face | coiled rope hank of five thick oval loops 0.28 wide x 0.79 tall with tail | 0.12 x 0.28 x 0.79 | seen |
| post_rope_left_stage | rope coil on left stage-side post y=-8.4 | 1 | blender | swl stage-left post, ev | (4.59, -8.4, 1.55) | hung on left post room face x=4.62, loop backs touching the face | coiled rope hank of five thick oval loops 0.28 wide x 0.79 tall with tail | 0.12 x 0.28 x 0.79 | seen |
| post_rope_right_b | rope coil on right stage-side post y=-8.4 | 1 | blender | swr left third, in front of cabinet | (-4.59, -8.4, 1.55) | hung on right post room face x=-4.62, loop backs touching the face | coiled rope hank of five thick oval loops 0.28 wide x 0.79 tall with tail | 0.12 x 0.28 x 0.79 | seen |
| post_chain_ring_right | chain ending in large oval ring on right entrance post y=8.4 | 1 | blender | swr right third | (-4.59, 8.4, 2.55) | iron hook plate at z 2.55 on right post room face; 5 chain links down to ring centre z ~1.95 | iron hook, chain links, oval ring/weight 0.17 dia | 0.2 x 0.2 x 0.85 | seen |
| pulley_right | ceiling pulley block and ropes | 1 | background | gh right post, swr middle | anchor (-6.42, 2.86, 3.37) on the right principal rafter underside at truss y 2.8; single rope to block top z 2.63, wheel z 2.47, ropes to hook z 1.92 | rope top -> principal rafter underside; rope to block top z 2.63; block z 2.31..2.63; wheel centre z 2.47; hook z 1.92; clears post and roll bundle | wood block, wheel, iron band, rope drops and hook | 0.2 x 0.2 x 1.52 | seen |
| floor_strap_pile | dark folding frame with leather straps on the floor right of the aisle | 1 | standard | gh, ac, ev, swr left floor | (-2.45, 3.95, 0) yaw 20, behind the stage-side floor between crate_right_1 and the clear aisle, at least 0.42 m clear of the central aisle edge and at least 0.19 m from crate_right_1 | on floor | four crossed iron bars in two layers (0.05 x 0.55 and 0.05 x 0.50 at +/-33 deg), leather pad and three leather straps across the top | 0.365 x 0.489 x 0.10 | seen |
| open_flat_case | small open flat hinged case with a red bowl on the floor | 1 | background | gh stage right, at the diamond box stand foot beside the diamond_side_panel base | (-3.55, -8.60, 0) yaw 10, at the foot of the diamond box stand beside the base of diamond_side_panel; base footprint x -3.757..-3.341, y -8.810..-8.401; 0.14 m clear of the panel base front face (y -8.952) in y and 0.61 m from the nearest diamond box stand front leg | on floor beside the panel base | brown leather flat case, lid hinged open flat toward the entrance with red inner face, dark-red tray and a shallow red bowl, brass clasp | 0.36 x 0.34 x 0.09 | seen |
| pier_lantern | iron lantern on left post y=2.8 | 1 | standard | swl left, ev | (4.47, 2.8, 2.55) on bracket | bracket rear plate fixed to left post aisle face x=4.62; bracket arm length 0.15 ends at hook x=4.47 directly above lantern centre (no overhang); lantern body spans x 4.33..4.61 (0.01 gap to post) | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | seen ev |
| pier_lantern_right | iron lantern on right post y=2.8 (mirror pair for evening light) | 1 | standard | owner addition (E13; not in accepted pictures) | (-4.47, 2.8, 2.55) yaw 180 on bracket | bracket plate on right post aisle face x=-4.62; arm 0.15 to hook x=-4.47; body spans -4.61..-4.33 | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | inferred ev |
| workbench_lamp | shaded brass work lamp | 1 | standard | ev right bench | (-6.05, 0.04, 0.92) on bench top in clear gap between clutter boxes | rests on workbench_right | brass arm/shade, bulb, lit evening | 0.25 x 0.25 x 0.35 | inferred ev |
| pier_lantern_left_stage | iron bracket lantern on left stage-side post y=-8.4 | 1 | standard | ev stage-left post (evening addition, not in hero concept) | (4.47, -8.4, 2.55) on left post aisle face, bracket arm 0.15 to hook x=4.47 | iron bracket on post; glass body spans z 2.33..2.61 | iron bracket, glass globe, lit in evening | 0.28 x 0.28 x 0.42 | seen ev |
| pier_lantern_right_stage | iron bracket lantern on right stage-side post y=-8.4 | 1 | standard | ev stage-right post (evening addition, not in hero concept) | (-4.47, -8.4, 2.55) on right post aisle face, bracket arm 0.15 to hook x=-4.47 | iron bracket on post; glass body spans z 2.33..2.61 | iron bracket, glass globe, lit in evening | 0.28 x 0.28 x 0.42 | seen ev |
| hanging_lantern_stage | lantern over stage apron | 1 | standard | ev centre upper | anchor (0.3, -8.4, 4.95) beam underside, drop 1.0 -> lantern span z 3.34..3.995 | hung from y=-8.4 tie beam by linked chain | square brass pagoda lantern: stepped eaves roof 0.38 square with top finial, four corner posts, glass box, bulb, lower plate and drop finial; lit evening | 0.38 x 0.38 x 1.55 | seen ev |
| hanging_lantern_aisle_a | lantern left of stage centre | 1 | standard | ev left upper | anchor (1.1, -2.8, 4.95) on y=-2.8 tie beam underside, drop 0.8 -> lantern span z 3.54..4.195 | hung directly from y=-2.8 tie beam by linked chain, no bracket | same pagoda lantern; lit evening | 0.38 x 0.38 x 1.35 | fixture presence seen ev; anchor inferred |
| hanging_lantern_aisle_b | lantern over audience-side aisle | 1 | standard | lighting-plan.md owner decision (not seen in ev) | anchor (-0.9, 2.8, 4.95) on y=2.8 tie beam underside, drop 0.8 -> lantern span z 3.54..4.195 | hung from y=2.8 tie beam by linked chain | same pagoda lantern; lit evening | 0.38 x 0.38 x 1.35 | inferred plan |
| hanging_lantern_work | lantern toward right mid | 1 | standard | ev upper right | anchor (-2.8, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span abs(x)<3.15, drop 1.2 -> lantern span z 3.14..3.795 | hangs from tie beam by linked chain | square brass pagoda lantern, glass box, lit evening | 0.38 x 0.38 x 1.55 | seen ev |
| hanging_lantern_entrance | lantern over entrance-centre aisle | 1 | standard | owner addition (practical lantern) | anchor (0.5, 8.4, 4.95) on y=8.4 tie beam underside, drop 1.5 -> lantern span z 2.84..3.495 | hung from y=8.4 tie beam, brace-free span, by linked chain | same pagoda lantern; lit evening | 0.38 x 0.38 x 1.55 | inferred plan |
| door_lantern_left/right | wall lanterns by loading doors | 2 | standard | lighting-plan.md owner decision (not in pictures) | (+/-3.3, 13.75, 2.5) | wall bracket at door jambs; lantern roof back 0.06 m clear of wall face y 14.0 | square brass pagoda lantern on iron bracket, lit evening | 0.38 x 0.38 x 0.65 | inferred plan |
| rope_coil_right | rope coil on crate_right_1 with corner drop and floor loop | 1 | blender | swr middle, gh right | (-2.83, 6.33, 0.5) yaw 15, three-turn coil on the crate top; floor loop centre (-2.355, 6.954, 0.026) | rests on crate_right_1 top z 0.50; built rope path: coil centre (-2.83, 6.33, 0.525..0.595), leaves the coil at (-2.754, 6.433, 0.525), crosses the crate front-left corner edge at (-2.600, 6.630, 0.525), drops along the corner through (-2.572, 6.679, 0.250) to floor contact at (-2.555, 6.694, 0.026), runs out to the floor loop at (-2.355, 6.954, 0.026) | three top coil turns 0.34/0.31/0.27 dia on the crate top; thick rope 0.05 m from the top over the front-left corner down to a floor loop 0.40 dia (outer 0.45, two upper turns 0.33 and 0.26 dia); floor loop edge final x -1.661, 0.38 m clear of the aisle edge final x -1.285 | 0.36 x 0.36 x 0.12 | seen |
| rope_coil_left | rope coil on crate_left_2 | 1 | blender | swl middle | (4.30, -6.10, 0.52), on crate_left_2 top | rests on crate_left_2 | rope coil | 0.36 dia | seen |
| rope_floor_left | rope coil at left bench foot | 1 | blender | gh left, swl middle | (2.13, 2.00, 0) floor beside crate_left_2 room-side, rings at least 0.095 m clear of the chest corner caps and tail 0.03 m clear of the chest, clear of bench leg| on floor | rope coil | 0.34 dia | seen |
| rope_floor_right | rope coil at cabinet foot | 1 | blender | swr left | (-5.45, -5.15, 0) | on floor | rope coil | 0.34 dia | seen |
| chains_floor_left | floor chain coil left entrance | 1 | blender | gh far left, swl left | (4.9, 6.3, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| chains_floor_right | floor chain coil right entrance | 1 | blender | swr right | (-5.5, 8.1, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| rolled_poles_left | tan canvas roll and pale pole by left prop table | 2 | background | gh left stage, swl middle | (6.62, -8.38, 0) yaw 90, tilt_x 9 toward wall (+x): roll at local x -0.075 (world y -8.455) and pole at local x +0.075 (world y -8.305) | bases on floor; roll top leans on ladder_stage_left rail at z 1.90; pole alongside; master shows one tan/cream roll with a single tie and a pale pole, no blue painted motif roll and no second cream roll (swl three-roll reading conflicts; master governs) | one tan/cream canvas roll 1.95 tall, dia 0.15, single dark tie at 1.30; one pale wooden pole 1.90 tall, dia 0.05 | 0.24 x 0.20 x 1.95 | seen |
| tub_left | standing stave tub near left prop table | 1 | background | swl middle | (5.15, -7.35, 0) | freestanding on floor, upright | wooden stave tub, iron hoops, open top | 0.5 dia x 0.45 | seen |
| chair_left_2 | second wooden chair near ladder/frames | 1 | background | swl right third | (5.75, -7.9, 0) yaw 25 | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen |
| bench_jug_left | metal jug/tin on left bench top | 1 | blender | gh left bench | (3.95, 3.75, 0.92) on workbench_left top, clear of boxes| rests on workbench_left | iron/brass jug or tin canister | 0.18 dia x 0.24 | seen |
| post_ladle_left | iron ladle/dipper on hook beside rope coil | 1 | blender | gh left mid post crop, swl middle | (4.59, -2.8, 1.98) on left post room face | iron hook plate on post face above rope; handle hangs down, bowl at z~1.8 | blackened iron | 0.12 x 0.12 x 0.30 | seen |
| beam_rope_left | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (2.6, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| beam_rope_right | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (-2.6, -2.8, 4.95) on y=-2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| wall_shelf_left_a_contents_p01 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.3, 0.27) | rests on or hangs from wall_shelf_left_a | trunk_red box | 0.324 x 0.3 x 0.26 | seen |
| wall_shelf_left_a_contents_p02 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.74, 0.25) | rests on or hangs from wall_shelf_left_a | leather box | 0.324 x 0.34 x 0.22 | seen |
| wall_shelf_left_a_contents_p03 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.36, 0.69) | rests on or hangs from wall_shelf_left_a | canvas box | 0.324 x 0.32 x 0.24 | seen |
| wall_shelf_left_a_contents_p04 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.8, 0.72) | rests on or hangs from wall_shelf_left_a | trunk_teal box | 0.324 x 0.28 x 0.3 | seen |
| wall_shelf_left_a_contents_p05 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.55, 1.14) | rests on or hangs from wall_shelf_left_a | wood_furn box | 0.324 x 0.36 x 0.28 | seen |
| wall_shelf_left_a_contents_p06 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.76, 1.66, 1.56) | rests on or hangs from wall_shelf_left_a | trunk_red box | 0.324 x 0.3 x 0.26 | seen |
| wall_shelf_left_b_contents_p01 | dark brown wooden chest on wall_shelf_left_b top level | 1 | background | gh far left, swl left | (6.743, 6.36, 1.58) | rests on wall_shelf_left_b top board z 1.43 | dark brown wooden chest with lid seam and brass latch | 0.28 x 0.44 x 0.30 | seen |
| wall_shelf_left_b_contents_p02 | light wooden box with metal label holder on wall_shelf_left_b top level | 1 | background | gh far left, swl left | (6.743, 6.7, 1.56) | rests on wall_shelf_left_b top board z 1.43 | light wooden box with metal label-holder and clasp, brass handle | 0.28 x 0.26 x 0.26 | seen |
| wall_shelf_left_b_contents_p03 | tan document box with dark label panel on wall_shelf_left_b top level | 1 | background | gh far left, swl left | (6.743, 7, 1.57) | rests on wall_shelf_left_b top board z 1.43 | tan/yellow document box with dark vertical label panel | 0.28 x 0.32 x 0.28 | seen |
| wall_shelf_left_b_contents_p04 | dark red-brown trunk on wall_shelf_left_b second level | 1 | background | gh far left, swl left | (6.743, 6.35, 0.71) | rests on wall_shelf_left_b second board z 0.57 | dark red-brown trunk with lid seam, brass latches and brass corner caps | 0.28 x 0.44 x 0.28 | seen |
| wall_shelf_left_b_contents_p05 | red-brown leather suitcase with twine on wall_shelf_left_b second level | 1 | background | gh far left, swl left | (6.743, 6.76, 0.7) | rests on wall_shelf_left_b second board z 0.57 | red-brown leather suitcase with leather handle, 2 brass latches and a twine cord tied around it | 0.28 x 0.36 x 0.26 | seen |
| wall_shelf_left_b_contents_p06 | dark leather satchel on wall_shelf_left_b second level | 1 | background | gh far left, swl left | (6.743, 7.06, 0.69) | rests on wall_shelf_left_b second board z 0.57 | dark leather satchel/bag with brass buckle | 0.26 x 0.24 x 0.24 | seen |
| wall_shelf_left_b_contents_p07 | dark trunk on wall_shelf_left_b third level | 1 | background | gh far left, swl left | (6.743, 6.35, 1.13) | rests on wall_shelf_left_b third board z 1.00 | dark trunk with brass latches | 0.28 x 0.40 x 0.26 | seen |
| wall_shelf_left_b_contents_p08 | brown leather trunk with embossed scroll logo on wall_shelf_left_b third level | 1 | background | gh far left, swl left | (6.743, 6.73, 1.14) | rests on wall_shelf_left_b third board z 1.00 | brown leather trunk with embossed scroll logo on the front, brass corner caps and ornate latches | 0.28 x 0.36 x 0.28 | seen |
| wall_shelf_left_b_contents_p09 | darker brown trunk on wall_shelf_left_b third level | 1 | background | gh far left, swl left | (6.743, 7.05, 1.13) | rests on wall_shelf_left_b third board z 1.00 | darker brown trunk with brass latches and corner caps | 0.28 x 0.28 x 0.26 | seen |
| wall_shelf_left_b_contents_p10 | wooden two-drawer cabinet on wall_shelf_left_b bottom level | 1 | background | gh far left, swl left | (6.743, 6.4, 0.39) | rests on wall_shelf_left_b bottom board z 0.14 | wooden two-drawer cabinet with round knobs | 0.28 x 0.40 x 0.50 | seen |
| wall_shelf_left_b_contents_p11 | wooden case on wall_shelf_left_b bottom level | 1 | background | gh far left, swl left | (6.743, 6.76, 0.3) | rests on wall_shelf_left_b bottom board z 0.14 | wooden case with lid seam | 0.26 x 0.26 x 0.32 | seen |
| wall_shelf_left_b_contents_p12 | red flat panel standing on edge on wall_shelf_left_b bottom level | 1 | background | gh far left, swl left | (6.743, 7.05, 0.38) | rests on wall_shelf_left_b bottom board z 0.14 | red flat panel/box standing on edge with dark frame | 0.06 x 0.32 x 0.48 | seen |
| wall_shelf_right_a_contents_p01 | cardboard box with dark bottle silhouette on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.36, 0.27) | rests on shelf board at z 0.12 on wall_shelf_right_a | cardboard box with dark bottle silhouette | 0.324 x 0.32 x 0.26 | seen |
| wall_shelf_right_a_contents_p02 | wooden crate on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.8, 0.26) | rests on shelf board at z 0.12 on wall_shelf_right_a | wooden crate | 0.324 x 0.3 x 0.24 | seen |
| wall_shelf_right_a_contents_p03 | dark cylindrical canister on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.42, 0.71) | rests on shelf board at z 0.55 on wall_shelf_right_a | dark cylindrical canister | 0.324 x 0.3 x 0.28 | seen |
| wall_shelf_right_a_contents_p04 | brown leather suitcase on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.86, 0.68) | rests on shelf board at z 0.55 on wall_shelf_right_a | brown leather suitcase with handle and latches | 0.324 x 0.34 x 0.22 | seen |
| wall_shelf_right_a_contents_p05 | wooden box on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.72, 1.14) | rests on shelf board at z 0.98 on wall_shelf_right_a | wooden box | 0.324 x 0.36 x 0.28 | seen |
| wall_shelf_right_a_contents_p06 | wooden box on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.66, 1.56) | rests on shelf board at z 1.41 on wall_shelf_right_a | wooden box | 0.324 x 0.3 x 0.26 | seen |
| wall_shelf_right_a_contents_p07 | dark box on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -1.18, 0.68) | rests on shelf board at z 0.55 on wall_shelf_right_a, 0.03 m clear of piece p04 | dark box | 0.3 x 0.24 x 0.22 | seen |
| wall_shelf_right_a_contents_p08 | wooden box on wall_shelf_right_a | 1 | background | swr stage-right shelf, gh right | (-6.76, -0.28, 1.09) | rests on shelf board at z 0.98 on wall_shelf_right_a, 0.11 m clear of piece p05 | wooden box | 0.3 x 0.3 x 0.18 | seen |
| wall_shelf_right_b_contents_p01 | cardboard box on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.47, 0.27) | rests on shelf board at z 0.12 on wall_shelf_right_b | cardboard box | 0.30 x 0.34 x 0.26 | seen; swr only |
| wall_shelf_right_b_contents_p02 | wooden crate on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.99, 0.26) | rests on shelf board at z 0.12 on wall_shelf_right_b | wooden crate | 0.30 x 0.34 x 0.24 | seen; swr only |
| wall_shelf_right_b_contents_p03 | brass alarm clock on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.49, 0.66) | rests on shelf board at z 0.55 on wall_shelf_right_b | brass alarm clock | 0.16 x 0.16 x 0.18 | seen; swr only |
| wall_shelf_right_b_contents_p04 | red cylindrical tin on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.89, 0.67) | rests on shelf board at z 0.55 on wall_shelf_right_b | red cylindrical tin | 0.14 x 0.14 x 0.20 | seen; swr only |
| wall_shelf_right_b_contents_p05 | white mug on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.67, 0.63) | rests on shelf board at z 0.55 on wall_shelf_right_b | white/silver mug | 0.11 x 0.11 x 0.12 | seen; swr only |
| wall_shelf_right_b_contents_p06 | small chest on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.53, 1.1) | rests on shelf board at z 0.98 on wall_shelf_right_b | small leather chest | 0.24 x 0.30 x 0.20 | seen; swr only |
| wall_shelf_right_b_contents_p07 | small chest on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.99, 1.11) | rests on shelf board at z 0.98 on wall_shelf_right_b | small dark chest | 0.24 x 0.30 x 0.22 | seen; swr only |
| wall_shelf_right_b_contents_p08 | grey metal bucket on wall_shelf_right_b | 1 | background | swr entrance shelf, right third | (-6.78, 9.73, 1.56) | rests on shelf board at z 1.41 on wall_shelf_right_b | grey metal bucket | 0.24 x 0.24 x 0.26 | seen; swr only |
| workbench_left_top_clutter_p01 | red-brown wooden chest with brass latch on workbench_left | 1 | standard | gh left bench, swl middle | (3.77, 2.42, 1.03) | rests on workbench_left | red-brown wooden chest with lid seam, brass front latch and brass edge strips | 0.45 x 0.5 x 0.22 | seen |
| workbench_left_top_clutter_p02 | wooden box with lid seam on workbench_left | 1 | standard | gh left bench, swl middle | (3.64, 3.43, 1.01) | rests on workbench_left | wooden box with lid seam | 0.4 x 0.52 x 0.18 | seen |
| workbench_left_top_clutter_p03 | leather-covered box with brass clasp on workbench_left | 1 | standard | gh left bench, swl middle | (3.84, 3.82, 0.99) | rests on workbench_left | leather-covered box with brass clasp | 0.32 x 0.28 x 0.14 | seen |
| workbench_left_top_clutter_p04 | dark metal pan on workbench_left | 1 | standard | gh left bench, swl middle | (3.72, 2.95, 0.95) | rests on workbench_left | shallow round dark metal pan with rolled rim and side handle | 0.32 x 0.32 x 0.06 | seen |
| workbench_left_top_clutter_p05 | tall brass cup/measure on workbench_left | 1 | standard | gh left bench, swl middle | (3.5, 3.72, 1.02) | rests on workbench_left | tall brass cup/measure cylinder | 0.07 x 0.07 x 0.2 | seen |
| workbench_left_top_clutter_p06 | small dark metal cup on workbench_left | 1 | standard | gh left bench, swl middle | (3.56, 3.82, 0.995) | rests on workbench_left | small iron cup | 0.056 x 0.056 x 0.15 | seen |
| workbench_left_top_clutter_p07 | grey lidded jar on workbench_left | 1 | standard | gh left bench, swl middle | (3.92, 2.88, 1.0) | rests on workbench_left | grey tin lidded jar with rim and lid knob | 0.18 x 0.18 x 0.16 | seen |
| workbench_left_top_clutter_p08 | brass canister on workbench_left | 1 | standard | gh left bench, swl middle | (3.54, 2.9, 1.01) | rests on workbench_left | tall brass bottle/canister | 0.08 x 0.08 x 0.18 | seen |
| workbench_left_top_clutter_p09 | brass cup on workbench_left | 1 | standard | gh left bench, swl middle | (3.98, 3.2, 0.98) | rests on workbench_left | brass cup | 0.09 x 0.09 x 0.12 | seen |
| workbench_left_top_clutter_p10 | leather-wrapped cup on workbench_left | 1 | standard | gh left bench, swl middle | (3.97, 3.36, 0.975) | rests on workbench_left | leather-wrapped cup/case | 0.08 x 0.08 x 0.11 | seen |
| workbench_left_lower_contents_p01 | box on workbench_left | 1 | background | swl middle | (3.67, 2.35, 0.405) | rests on or hangs from workbench_left | leather box | 0.42 x 0.35 x 0.2 | seen |
| workbench_left_lower_contents_p02 | box on workbench_left | 1 | background | swl middle | (3.77, 3.55, 0.415) | rests on or hangs from workbench_left | trunk_teal box | 0.4 x 0.42 x 0.22 | seen |
| workbench_left_lower_contents_p03 | box on workbench_left | 1 | background | swl middle | (3.68, 2.88, 0.395) | rests on or hangs from workbench_left | wood_furn box | 0.36 x 0.38 x 0.18 | seen |
| workbench_left_lower_contents_p04 | cylinder on workbench_left | 1 | background | swl middle | (3.62, 2.15, 0.385) | rests on or hangs from workbench_left | brass cyl | 0.07 x 0.07 x 0.16 | seen |
| workbench_left_lower_contents_p05 | cylinder on workbench_left | 1 | background | swl middle | (3.8, 3.15, 0.375) | rests on or hangs from workbench_left | iron cyl | 0.06 x 0.06 x 0.14 | seen |
| workbench_right_top_clutter_p01 | box on workbench_right | 1 | standard | swr middle, gh right | (-5.95, -0.38, 1.03) | rests on or hangs from workbench_right | trunk_red box | 0.45 x 0.5 x 0.22 | seen |
| workbench_right_top_clutter_p02 | box on workbench_right | 1 | standard | swr middle, gh right | (-6.08, 0.63, 1.01) | rests on or hangs from workbench_right | wood_furn box | 0.4 x 0.52 x 0.18 | seen |
| workbench_right_top_clutter_p03 | box on workbench_right | 1 | standard | swr middle, gh right | (-5.88, 1.02, 0.99) | rests on or hangs from workbench_right | leather box | 0.32 x 0.28 x 0.14 | seen |
| workbench_right_top_clutter_p04 | box on workbench_right | 1 | standard | swr middle, gh right | (-6.0, 0.15, 0.95) | rests on or hangs from workbench_right | canvas box | 0.32 x 0.32 x 0.06 | seen |
| workbench_right_top_clutter_p05 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-6.22, 0.92, 1.02) | rests on or hangs from workbench_right | brass cyl | 0.07 x 0.07 x 0.2 | seen |
| workbench_right_top_clutter_p06 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-6.16, 1.02, 0.995) | rests on or hangs from workbench_right | iron cyl | 0.056 x 0.056 x 0.15 | seen |
| workbench_right_top_clutter_p07 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-5.8, 0.08, 1.0) | rests on or hangs from workbench_right | trunk_teal cyl | 0.18 x 0.18 x 0.16 | seen |
| workbench_right_top_clutter_p08 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-6.18, 0.1, 1.01) | rests on or hangs from workbench_right | brass cyl | 0.08 x 0.08 x 0.18 | seen |
| workbench_right_top_clutter_p09 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-5.74, 0.4, 0.98) | rests on or hangs from workbench_right | brass cyl | 0.09 x 0.09 x 0.12 | seen |
| workbench_right_top_clutter_p10 | cylinder on workbench_right | 1 | standard | swr middle, gh right | (-5.75, 0.56, 0.975) | rests on or hangs from workbench_right | leather cyl | 0.08 x 0.08 x 0.11 | seen |
| workbench_right_lower_contents_p01 | box on workbench_right | 1 | background | swr middle | (-6.05, -0.45, 0.405) | rests on or hangs from workbench_right | leather box | 0.42 x 0.35 x 0.2 | seen |
| workbench_right_lower_contents_p02 | box on workbench_right | 1 | background | swr middle | (-5.95, 0.75, 0.415) | rests on or hangs from workbench_right | trunk_teal box | 0.4 x 0.42 x 0.22 | seen |
| workbench_right_lower_contents_p03 | box on workbench_right | 1 | background | swr middle | (-6.04, 0.08, 0.395) | rests on or hangs from workbench_right | wood_furn box | 0.36 x 0.38 x 0.18 | seen |
| workbench_right_lower_contents_p04 | cylinder on workbench_right | 1 | background | swr middle | (-6.1, -0.65, 0.385) | rests on or hangs from workbench_right | brass cyl | 0.07 x 0.07 x 0.16 | seen |
| workbench_right_lower_contents_p05 | cylinder on workbench_right | 1 | background | swr middle | (-5.92, 0.35, 0.375) | rests on or hangs from workbench_right | iron cyl | 0.06 x 0.06 x 0.14 | seen |
| vanishing_cabinet_curios_p01 | tall brass urn on vanishing_cabinet | 1 | background | gh right, swr left | (-6.251, -5.438, 1.78) | rests on shelf board at z 1.60 on vanishing_cabinet | tall brass urn/candelabra with turned stem, cup and four-prong crown | 0.16 x 0.16 x 0.36 | seen |
| vanishing_cabinet_curios_p02 | dark bottle on vanishing_cabinet | 1 | background | gh right, swr left | (-6.465, -5.618, 1.72) | rests on shelf board at z 1.60 on vanishing_cabinet | dark glass bottle/vase with narrow neck | 0.12 x 0.12 x 0.24 | seen |
| vanishing_cabinet_curios_p03 | leaning rapier on vanishing_cabinet | 1 | background | gh right, swr left | (-6.427, -5.508, 1.23) | leans from the lower shelf board at z 0.64 (blade tip z 0.66) to the top shelf board at z 1.60 (hilt top z 1.80) inside vanishing_cabinet | long thin sword/rapier leaning diagonally with steel blade, brass crossguard and pommel and leather grip | 0.06 x 0.64 x 1.14 | seen |
| vanishing_cabinet_curios_p04 | dark round hat/bowl on vanishing_cabinet | 1 | background | gh right, swr left | (-6.542, -5.683, 1.18) | rests on shelf board at z 1.12 on vanishing_cabinet | dark round hat/bowl with flat brim and rounded crown | 0.26 x 0.26 x 0.12 | seen |
| vanishing_cabinet_curios_p05 | brass goblet on vanishing_cabinet | 1 | background | gh right, swr left | (-6.235, -5.425, 1.23) | rests on shelf board at z 1.12 on vanishing_cabinet | brass goblet with stem and flared bowl | 0.10 x 0.10 x 0.22 | seen |
| vanishing_cabinet_curios_p06 | round brass basin on vanishing_cabinet | 1 | background | gh right, swr left | (-6.266, -5.451, 0.70) | rests on shelf board at z 0.64 on vanishing_cabinet | round brass basin/bowl with rolled rim | 0.28 x 0.28 x 0.12 | seen |
| vanishing_cabinet_curios_p07 | dark books on vanishing_cabinet | 1 | background | gh right, swr left | (-6.481, -5.631, 0.72) | rests on shelf board at z 0.64 on vanishing_cabinet | stacked dark books/boxes | 0.20 x 0.26 x 0.16 | seen |
| vanishing_cabinet_curios_p08 | papers on vanishing_cabinet | 1 | background | gh right, swr left | (-6.631, -5.732, 0.69) | rests on shelf board at z 0.64 on vanishing_cabinet | printed cards/papers stack | 0.16 x 0.22 x 0.10 | seen |
| prop_table_boxes_p01 | box on prop_table | 1 | background | swl middle/right | (5.02, -5.35, 0.94) | rests on or hangs from prop_table | trunk_red box | 0.3 x 0.28 x 0.18 | seen |
| prop_table_boxes_p02 | box on prop_table | 1 | background | swl middle/right | (5.04, -6.25, 0.92) | rests on or hangs from prop_table | leather box | 0.26 x 0.24 x 0.14 | seen |
| entrance_chest_contents_p01 | glass goblet in entrance chest | 1 | background | gh far right, vb | (-6.45, 6.26, 1.055) | rests inside the open chest on entrance_chest_table_chest at chest floor z 0.99 | glass goblet | 0.07 x 0.07 x 0.13 | seen |
| entrance_chest_contents_p02 | glass bottle in entrance chest | 1 | background | gh far right, vb | (-6.50, 6.08, 1.07) | rests inside the open chest on entrance_chest_table_chest at chest floor z 0.99 | glass bottle/decanter | 0.08 x 0.08 x 0.16 | seen |
| entrance_chest_contents_p03 | brass trinket in entrance chest | 1 | background | gh far right, vb | (-6.44, 5.94, 1.025) | rests inside the open chest on entrance_chest_table_chest at chest floor z 0.99 | brass trinket box | 0.12 x 0.10 x 0.07 | seen |
| hook_rail_chains_left_a_pieces_p01 | hanging chain strand with oval iron ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.02, 1.66) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.48 | seen |
| hook_rail_chains_left_a_pieces_p02 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.092, 1.61) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_left_a_pieces_p03 | hanging chain strand with oval iron ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.164, 1.64) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.52 | seen |
| hook_rail_chains_left_a_pieces_p04 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.236, 1.58) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.64 | seen |
| hook_rail_chains_left_a_pieces_p05 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.308, 1.625) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.55 | seen |
| hook_rail_chains_left_a_pieces_p06 | hanging chain strand with oval iron ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.38, 1.69) | rests on or hangs from hooks_wall_left | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.42 | seen |
| hook_rail_chains_left_b_pieces_p01 | hanging chain strand with oval iron ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.27, 1.69) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.42 | seen |
| hook_rail_chains_left_b_pieces_p02 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.342, 1.625) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.55 | seen |
| hook_rail_chains_left_b_pieces_p03 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.414, 1.6) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.6 | seen |
| hook_rail_chains_left_b_pieces_p04 | hanging chain strand with oval iron ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.486, 1.675) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.45 | seen |
| hook_rail_chains_left_b_pieces_p05 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.558, 1.61) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_left_b_pieces_p06 | hanging chain strand with oval iron ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.63, 1.65) | rests on or hangs from hooks_wall_left_b | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.5 | seen |
| hook_rail_chains_right_b_pieces_p01 | hanging chain strand with oval iron ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 9.08, 1.7) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.5 | seen |
| hook_rail_chains_right_b_pieces_p02 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 9.008, 1.64) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.62 | seen |
| hook_rail_chains_right_b_pieces_p03 | hanging chain strand with oval iron ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.936, 1.725) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.45 | seen |
| hook_rail_chains_right_b_pieces_p04 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.864, 1.66) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_right_b_pieces_p05 | hanging chain strand with oval iron ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.792, 1.69) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.52 | seen |
| hook_rail_chains_right_b_pieces_p06 | hanging chain strand with flat silver-grey oval padlock plate on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.72, 1.75) | rests on or hangs from hooks_wall_right | iron chain with silver-grey plate or oval ring | 0.08 x 0.08 x 0.4 | seen |
| truss_joint_straps_p01 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p02 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p03 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p04 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p05 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p06 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p07 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -14.0, 0) on shell_trusses truss line y -14.0 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p08 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p09 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p10 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p11 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p12 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p13 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p14 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -8.4, 0) on shell_trusses truss line y -8.4 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p15 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p16 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p17 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p18 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p19 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p20 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p21 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -2.8, 0) on shell_trusses truss line y -2.8 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p22 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p23 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p24 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p25 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p26 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p27 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p28 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, 2.8, 0) on shell_trusses truss line y 2.8 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p29 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p30 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p31 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p32 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p33 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p34 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p35 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, 8.4, 0) on shell_trusses truss line y 8.4 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p36 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p37 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p38 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p39 | diagonal studded tie-end strap, 5 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p40 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p41 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p42 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, 14.0, 0) on shell_trusses truss line y 14.0 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p43 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, -12.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p44 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, -10.0, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p45 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, -6.8, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p46 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, -4.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p47 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, -1.2, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p48 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, 1.2, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p49 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, 4.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p50 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, 6.8, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p51 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, 10.0, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p52 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (-4.655, 12.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p53 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, -12.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p54 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, -10.0, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p55 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, -6.8, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p56 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, -4.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p57 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, -1.2, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p58 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, 1.2, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p59 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, 4.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p60 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, 6.8, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p61 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, 10.0, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| truss_joint_straps_p62 | studded strap on the room face of the S22 blocked girder at a spacer block | 1 | shell | gh roof crops, swl/swr top | (4.655, 12.4, 4.82) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.03 x 0.1 x 0.18 | seen |
| workbench_kettles | metal kettle/teapot on each workbench | 2 | standard | gh centre-left bench crop, view-back right bench | left kettle on workbench_left top (3.86, 3.45, 0.92); right kettle on workbench_right top | rests on workbench tops; right kettle left of lamp gap | iron/sheet-metal kettle with spout, lid knob and handle | 0.22 dia x 0.24 | seen |
| bench_tools | hand tools laid on workbench/prop table | 2 sets (5 tools) | blender | gh centre table crop, swr middle, swl middle | left tools on workbench_left top near stage end (3.80, 2.30, 0.92); right tools on workbench_right top | rest flat on bench tops | wood/iron handles and blades | 0.12-0.22 each | seen |
| table_beads_key | bead strand and small key/brass ornament on fortune table cloth | 2 | blender | gh right foreground table crop, ac, ev | on table cloth around (-2.0, 9.3, 0.78) and (-2.35, 9.25, 0.78) base near cards, within top radius 0.66 | rest on fortune table cloth | tiny beads on string; small brass key/ornament | 0.08-0.12 | seen |
| cabinet_clock | small mantel/clock and books on cabinet shelves among curios | 1 | background | swr left cabinet crop | (-6.100, -5.338, 1.60) yaw -140 dial facing the wide glazed side face on the top shelf free bay inside vanishing_cabinet | rests on cabinet shelf behind glass | small brass/wood clock case | 0.16 x 0.1 x 0.27 | seen |
| side_table_book | leather ledger/book on side table beside papers | 1 | background | swr left side-table crop | on side_table top (-6.36, -8.50, 0.8) base beside casket, clear of the papers | rests on side table | leather-bound book/ledger | 0.24 x 0.18 x 0.05 | seen |
| side_table_ladder | light wood ladder leaning on the right wall behind the side table | 1 | background | swr left edge, gh | (-6.62, -9.0, 0) yaw 0, foot on floor 0.04 m clear of the side table edge, top leaning to the right wall; 0.18 m built clear of the brick pilaster at y -8.4 | foot on floor, top near right wall | pale wood ladder with 2 rails and 3 rungs, lean 12 deg | 0.38 x 0.50 x 1.72 | seen |
| human_scale_figure | 1.8 m grey scale figure | 1 | mockup | none (mock-up aid only) | (2.1, -4.2, 0) | on floor | grey block figure; shown in the neutral grey light pass only, hidden in colour renders | 1.8 tall | by design |

### Pose, contact and clearance schedule

All coordinates in metres in the plan frame. Each contact is written as
`object.part -> target.part`; contact heights are computed from base, height
and lean angle.

| object | base / mount | pose (yaw / pitch / roll) | contacts and clearances |
| --- | --- | --- | --- |
| floor items (tables, floor trunks/crates, tub, stools, chairs, cabinet, prop table, side table) | underside on floor z=0 or named support | upright; yaw as listed | base underside -> floor z=0; nearest gaps to post base, wall or neighbour recorded in clusters; all inside side aisles, none in reserved aisle final x [-1.285,1.285] (base +/-1.647) |
| stage items (armchair, levitation box, spotlights) | underside -> stage top z=0.55 | upright, facing +y / aim points | armchair legs -> stage z=0.55; levitation_box console leg feet -> stage z=0.55; spotlight tripod feet -> stage z=0.55 at (+/-2.20,-10.05), feet y -10.429..-9.656 at +2.20 (0.056 clear of stage front edge y -9.6) and -10.471..-9.714 at -2.20 (0.114 clear); heads at z 2.20, barrel axes from the head (base +/-2.20,-10.05,2.20) to the aim (+/-0.2,-9.0,1.0) (base unit +/-(-0.7819,0.4105,-0.4691), final unit +/-(-0.6993,0.4707,-0.5379)), lens low inward and rear up outward; evening light cones aim at the stage deck centre (+/-0.0,-10.05,0.55) from spot light point base (+/-1.85,-10.05,1.97) = final (+/-1.443,-10.05,1.97), sweeping down and inward across the stage; footprint outer final x +2.057 (left) / -2.052 (right) clears the drape floor spread final x +/-2.379..2.918 by 0.322 / 0.327 at z 0.58..1.10; right fixture inner foot clears the levitation_box edge final x -1.412 by 0.066 m; left fixture inner foot clears the armchair edge final x 1.244 by 0.279 m; right fixture clears the armchair by 1.949 m |
| fortune table set (crystal ball, 3 candlesticks, oil lantern, tarot cards) | base -> table top z=0.78 | upright / cards flat | bases -> fortune_table top z=0.78 at table centre (-2.32, 9.6) base (final x -1.81); full footprint inside top radius 0.66: crystal r 0.185; candle a r 0.271; candle b r 0.316; candle c r 0.485; lantern r 0.539+0.12=0.659; cards scatter inside radius 0.45 |
| trunk_b | underside -> trunk_a top | yaw -8, upright | trunk_b base underside -> trunk_a top z=0.55, centred (3.15, 9.0) base; top z 0.99 |
| trunk_c | underside -> trunk_b top | yaw 14, upright | trunk_c base underside -> trunk_b top z=0.99, centred (3.15, 9.0) base; top z 1.31; top leather handle with brass mounts |
| trunk_f | underside -> floor | yaw -8, upright | base -> floor, 0.17 m clear of trunk_e |
| trunk_i | underside -> trunk_h top | yaw 7, upright | base -> trunk_h top z=0.48 |
| birdcage_resting | base band -> trunk_g top | upright, no chain | base band underside z=0.95 -> trunk_g top z=0.95 at (5.33, 5.5); cage body local z 0..0.63, extents z 0.95..1.58 |
| birdcage_resting_right | base ring -> flight_case_right top | upright, no chain | base ring underside z=0.75 -> flight_case_right top z=0.75 at (-6.45, 12.3); cage body z 0.75..1.38; no chain |
| rope_coil_right / rope_coil_left | underside -> crate tops | flat | rope_coil_right -> crate_right_1 top z=0.50 at (-2.83, 6.33), coil z 0.525..0.595, corner edge (-2.600, 6.630, 0.525), floor contact (-2.555, 6.694, 0.026), floor loop centre (-2.355, 6.954, 0.026) radius 0.20; rope_coil_left -> crate_left_2 top z=0.52 at (4.30, -6.10) |
| entrance_chest_table_trunk | underside -> entrance_chest_table top | yaw 0, flat | trunk base underside z=0.85 -> entrance_chest_table top z=0.85 at (-6.23, 6.08); trunk body z 0.85..1.05 |
| entrance_chest_table_chest | underside -> entrance_chest_table top | yaw 0, open lid toward wall | chest base underside z=0.85 -> entrance_chest_table top z=0.85 at (-6.505, 6.10); chest body z 0.85..0.99; raised lid z 0.99..1.38 leaning 0.16 rad to the wall; interior floor z 0.99 |
| arch_lantern | base -> prop_table top | upright | base underside -> prop_table top z=0.85 at (5.0, -5.8), clear of boxes |
| workbench_lamp | base -> workbench_right top | upright, arm toward +y | base underside -> right bench top z=0.92 at (-6.05, 0.04), in free gap local y -0.33..0.005 (base diameter 0.18); shade over bench, clear of boxes |
| bench_jug_left | base -> workbench_left top | upright | base underside -> left bench top z=0.92 at (3.95, 3.75), clear of boxes/chain coil |
| ladder_left | rail feet -> floor; both top rail ends -> left wall | yaw 90, lean 10 deg toward +x | feet -> floor z=0 at (6.537, -4.55); top ends -> wall x=7.0 z~2.41 at y -4.76/-4.34; width along wall; outermost face reaches x=7.0 flush; top 0.04 below S04 plate bottom 2.46 |
| backdrops_bundle | roll bases -> floor; facing groups lean against each other at their tops | roll bases on floor local x -0.675..+0.625, y -0.35..+0.355 around (-3.78, 5.9); each base lifted by its rim radius so the tilted base rim rests at z 0; left group leans -x 8.6-15.0 deg, right group leans +x 10.5-12.5 deg; each pair closes at the shorter roll top (z 1.80, 1.86, 1.85) on its lane axis, perpendicular gaps 0.39 / 0.27 / 0.40 mm (horizontal clearance by height 4.1 / 7.4 / 5.4 mm, overlap along both roll axes -3.2 / -4.5 / -2.7 mm); two rope cords at z 1.0 and 1.35 per roll | yaw 0, base centre (-3.78, 5.9), 6 rolls radii 0.09-0.12, heights 1.80-2.04, lane spacing 0.24 m |
| frames_left | bottom edges -> floor; top back edge -> trunk_g room-side face | yaw 90, leans +x toward trunk_g, base datum (4.78, 5.25), top contact on trunk_g face x 4.905 at z~0.95 |
| frames_left_b | same | yaw 90, lean 8.5 deg toward +x, base (6.84, -6.15) | top edge -> wall z~1.04 across y -6.15 +/-0.375; tolerance +/-0.02 |

| suitcase_upright | underside -> floor; back -> left wall | yaw 90, upright | base -> floor z=0 at (6.90, 5.45); back face 0.03 clear of wall x 7.0 |
| canvas_stretcher_left | rail feet -> floor; top back edge -> left wall | yaw 90, lean 10 deg toward +x | foot on floor at (6.75, -1.95); top back edge -> wall x 7.0 at z 1.43 |
| boards_wall_left | bottom edges -> floor; top back edges -> left wall | yaw 90, lean 8.5 deg toward +x | feet on floor at (6.80, -1.30); top edges -> wall x 7.0 at z ~1.24 |
| ladder_stage_left | rail feet -> floor; top ends -> left wall | yaw 90, lean 19 deg toward +x | feet on floor at (6.30, -8.60); top rail ends -> wall x 7.0 at z ~2.03; 0.16 clear of box_tower_left; behind chair_left_2 |
| frames_right_b | bottom edges -> floor; top edges -> right wall | yaw -90, lean 8.5 deg toward -x, base (-6.76, 2.2) | top edge -> wall x=-7.0 z~1.58 across y 2.2 +/-0.375; tolerance +/-0.02 |
| frames_right | same | yaw -90, lean 8.5 deg toward -x, base (-6.825, 11.2) | top edge -> wall x=-7.0 z~1.24 across y 11.2 +/-0.4; top reaches x -7.010, within +/-0.02 tolerance |
| rolled_poles_left | bases -> floor; roll top -> ladder_stage_left rail | yaw 90, tilt_x 9 deg toward wall (+x), base (6.62, -8.38) | roll base z 0 on floor at world y -8.455, pole base z 0 at world y -8.305; roll top centre x 6.917 at z ~1.90 touches the ladder_stage_left rail x 6.919 at world y -8.41 |
| ladder_right / ladder_right_b | four feet -> floor | A-frame open, upright, yaw 0 | feet -> floor; box underside -> step top; no wall contact; clear of stool/frames/post base |
| wall shelves left_a/left_b/right_a | base -> floor; back panel -> brick wall | back panel face at x=+/-7.0 (positions 6.985/-6.985), unit occupies 6.55..7.0 / -7.0..-6.55 | back panel -> wall x=+/-7.0 flush; base -> floor z=0; contents rest on shelf boards; left_a front x 6.55 clears bench back 6.375 by 0.175 |
| wall rails chains/hooks and hoops | mounting plates/pegs -> brick wall face | flat on wall plane | rails stand 0.06-0.10 proud of wall on iron pegs/brackets whose rear plates -> wall x=+/-7.0; rail tops <=2.4 clear below S04 chord bottom 2.46; hoops on wall pegs 0.075 proud, ring plane in wall plane, centre z 2.15, top 2.425 (0.035 clear below S04 chord bottom 2.46); chains/rings hang vertical from rail hooks; no part buried in brick |
| hanging birdcages (3) | chain top -> carrying member | vertical hang | left entrance anchor (6.54, 4.75, 2.72) -> S04 wall plate top, S-hook 0.17 m; left mid anchor (4.84, 0.9, 4.56) -> S22 girder underside, link chain 2.10 m; right anchor (-6.22, -4.15, 2.72) -> S04 wall plate top in front of shelf right_a, bent-wire hook 0.45 m |
| owl_hanging_right | feet -> birdcage_hanging_right base band top | upright, facing -y (left in swr) | feet on the cage base band top z 1.70 at (-6.22, -4.11), 0.04 m +y of the cage axis; owl spans x -6.25..-6.19, y -4.16..-4.065, z 1.70..1.77, max radius 0.090 from the cage axis inside the bars r 0.19 |
| hanging lanterns (5) | chain top -> tie beam underside z=4.95 | vertical hang | (0.3,-8.4) drop 1.0; (1.1,-2.8) drop 0.8; (-0.9,2.8) drop 0.8; (-2.8,2.8) drop 1.2; (0.5,8.4) drop 1.5; lantern cap ring -> chain bottom z=4.95-drop; clear of posts/braces, aisle_b drop zone declared |
| pulley_right | rope top -> principal rafter underside at truss y 2.8 | hangs vertical at (-6.42, 2.86) | rope top -> rafter underside (-6.42,2.86,3.37); rope to block top z 2.63; block z 2.31..2.63, wheel centre z 2.47; ropes to hook z 1.92 |
| pier_lantern | bracket end -> left post face | upright on bracket | bracket rear plate -> post aisle face x=4.62 at z~2.7; bracket arm length 0.15 ends at hook x=4.47 directly above lantern centre; lantern centre (4.47, 2.8, 2.55), body spans 4.33..4.61 (0.01 clear of post); top ring -> bracket hook z~2.75 |
| post_rope / post_rope_left and dressing coils, ladle, chain-ring | hook plates -> post room face x=+/-4.62 | flat on post face, hang vertical | rope loop centres 3 cm proud at x +/-4.59, z 1.55 on posts: right y=-2.8, left y=-2.8, left y=-8.4, right y=-8.4; ladle hook at left y=-2.8, z 1.98 beside the rope; chain-ring assembly on right y=8.4 hook z 2.55, 5 links to oval ring centre z ~1.95; pier_lantern_right bracket on right post aisle face x=-4.62 at z 2.55, body spans -4.61..-4.33 |
| door lanterns | bracket plate -> entrance wall inner face | upright bracket | plate -> wall y=14.0 at x=+/-3.3, z 2.5; lantern hangs at y=13.75, roof back 0.06 m clear of wall face y 14.0 |
| floor clutter (rope coils, chain piles) | underside -> floor | flat/coiled | base -> floor z=0; clear of post bases and reserved aisle (left min x 4.69, right max x -5.29) |


## 5. Clusters and dressing density

- Stage zone: back and side curtains gathered at front corners with
  tie-backs, swagged valance; armchair left of centre, levitation box right;
  two spotlights on stage floor front corners. Front: two flanking stair
  flights with a board-and-batten skirt between. Front-to-back: spotlight > armchair/box >
  back curtain; valance over all. Calm, clean stage floor.
- Stage-right corner (x -6.6 to -4, y -10 to -6.5): diamond box on stand
  closest to steps (in front), side table with chest/papers behind toward
  wall, trunk_e/f and suitcase_c along wall in front of cabinet; cabinet at
  y=-5.6; stool a between cabinet and frames; frames right_b and stool b
  toward workbench. Occlusion: stage post line and diamond box overlap shelf
  bottom; cabinet hides wall bay behind.
- Right mid and backdrops (y -2.8 to +4.5): workbench right, workbench lamp,
  floor clutter, post at 2.8 with floor lantern and pulley; backdrops upright tied bundle
  on post stage side, crate_right_1 with rope on room side of rolls; shelf
  right_a behind the workbench; hoop_right above the entrance chest table; birdcage right_a near wall
  above rolls; post_rope on -2.8 post; rope_floor_right at cabinet foot; ladder_right_b
  A-frame step-ladder with box at (-6.40, 4.72) beside box_on_stand. Order: workbench/lamp > post/floor lantern > rolls > crate/clutter;
  ladder frame stands in front of frames/wall; post hides shelf; crate hides
  roll bases; bench hides shelf bottom.
- Right entrance (y 6 to 13): crate_right_2, trunks h/i, suitcase_b, frames
  right, ladder right A-frame, floor chain coil, wall rails chains/hooks,
  hoop_entrance, elevated birdcage right_b, entrance chest table at (-6.35, 6.0) under the painted hoop with its flat trunk and open chest.
  Order: chain pile/trunks/ladder > wall rails > hoop; rails behind trunks,
  birdcage hangs close to wall.
- Left entrance (y 4.5 to 11): shelf left_b, dark trunk_g with resting cage,
  crate_left_1, leaning frames_left, 3-high trunk stack a/b/c and suitcase_a,
  wall chain/hook rails, floor chain coil. Order: trunk stack/frames/shelf >
  wall rails; cage rests on trunk; rails above trunk stack.
- Left mid (y -2.8 to 4.5): cape rack in front of y=2.8 post with pier
  lantern above; left workbench behind post line with shelf left_a behind,
  wall chains/hooks, upright brown suitcase at the wall behind the cape rack, crate_left_3 at bench entrance end,
  rope coil at foot; hanging cage hanging_left_mid and post_rope_left at -2.8 post; bench_jug_left on left
  bench top. Order: rack > workbench > shelf/wall; post lap hides shelf edge;
  cape rack hides wall rail behind.
- Left stage-left bay (y -8.4 to -2.8): prop table with arch lantern at
  centre, chair aisle side, frames_left_b behind, ladder_left leaning wall,
  prop-table floor cluster (crate_left_2 with rope coil, trunk_brown_left, crate_rope_left with floor rope coil), rolled tan canvas roll and pale pole leaning on the pale ladder at stage end, tub
  near them, crate_stage_left near corner, chair_left_2 at 5.75,-7.9 near frames, pale ladder_stage_left in the stage-left corner behind it;
  pier lantern is on left mid post y=2.8. Order: chair > table/arch lantern
  > crate > frames > wall.
- Fortune table cluster right foreground (-2.75, 9.5): table, crystal ball,
  3 candles, oil lantern, 9 cards; cloth covers pedestal. Calm aisle between
  it and left stack.
- Reserved calm: central aisle final x [-1.285,1.285] (base +/-1.647) empty; front stage steps clear;
  plain brick stretches between wall rails/shelves.

Confidence: cluster membership and counts `seen`; small exact positions
`inferred` from scale anchors.

## 6. Lighting and shadow plan

### Afternoon state (ac)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | afternoon sun | directional sun | from +x (hero-left) through the 15 left roof-slope windows (3 per bay) toward -x and slightly +y, downward ~36 deg, direction (-0.82,+0.15,-0.51) | parallel beam, strong (relative 1.0) | neutral white ~5600-6000K, nearly neutral (1.0,0.97,0.93) in mock-up | yes, crisp window-bar shadows and truss shadows on floor | bright window-shaped patches on right half floor (x ~ -3.1 to -1.6), sweeping +y across the hall; right-wall window-shaped patches come from sky fill A2, not direct sun; matched ac |
| A2 | sky fill | world sky through roof windows | outside above, diffuse | weak cool fill (world colour (0.52,0.68,0.95) at strength 1.95 in mock-up) | pale blue-white ~8000K | no direct crisp shadow | soft lift in upper roof, trusses and far corners; outside glass reads bright pale blue-white; no constant interior ambient |
| A3 | afternoon bounce fill | 5 wide spot lights | three at base (-3.2, y -4.5/0.5/5.5, 1.2) aimed at the left bench and shelf front (3.4, y, 0.6), 64 deg cone, 310/310/122 W (the entrance-bay spot is 122 W so it does not wash the back view); a fourth at (-3.2, 6.2, 1.2) aimed at the left foreground floor (5.5, 6.7, 0.0), 29 deg cone, 1045 W from a small 0.06 radius source (sharper shadows inside the pool; the cone blend sets the pool edge), forming the left floor sun pool, cool neutral (0.75,0.88,1.0); a fifth low fill at (-1.2, 3.6, 1.5) aimed at the bench and shelf front (4.6, 4.6, 0.65), 66 deg cone, 80 W, cool neutral (0.72,0.86,1.0), lifting the hero and side_left mid tones while leaving the left wall face mostly unchanged | soft, medium | cool neutral blue-shifted | soft | lifts the left bench, shelf and floor edge as bounced sunlight from the sunlit right-hand floor without washing the wall; measured afternoon hero channel mean red -0.69, green -4.84, blue -6.87 per cent against concept; the fifth spot lifts side_left; side_right (+16.7/+25.9/+36.1 per cent) and back (+23.2/+20.5/+18.4 per cent) stay well above their concepts |
| A4 | all practicals | off | - | 0 | - | - | flames/lenses/lanterns dark; the evening-only practical fixtures (2 stage spotlights, 5 hanging lanterns, 4 post bracket lanterns, workbench_lamp, 2 door lanterns) are hidden in the afternoon render to match ac; table_lantern, floor_lantern and arch_lantern stay as unlit day props (conflict recorded in the view-conflict table) |

Mist/dust: faint dust haze only in the sun beams from roof windows; no haze
in dark areas. Afternoon mock-up: a scattering volume fills the hall interior
(final x +/-7.2, y +/-15.7, z -0.55..10.05, larger than the falloff ellipsoid so the density reaches zero before every box face; forward anisotropy 0.80, colour
(1.0, 0.97, 0.92)) whose density follows a squared ellipsoidal falloff centred
at final (2.0, -6.8, 3.9) with radii (4.6, 7.6, 5.2) and peak 0.020, reaching
zero at the falloff boundary so the stage-side sun shafts from the left roof
windows show as visible rays and the dark gaps away from that bay stay clear;
the afternoon sun runs at 8.1 W to offset the scattering loss, world strength 1.95; the top plan,
cutaway and grey pass render without the volume; the evening state has no
volume. Dark gaps: left mid stage bay, ceiling corners, behind stage
curtain wings, under benches. Reflection: glints on brass/lantern glass,
crystal ball, cabinet glass from window/sky only.

### Evening state (ev)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | low sunset | directional sun | low from -x (hero-right) through right roof-slope windows toward +x/+y, grazing | parallel, weak (0.35 in mock-up) | deep orange ~2000-2500K | yes, thin dim long shafts and narrow patches | dim amber shaft near stage/upper roof and narrow floor/wall patch; matched ev; much weaker than afternoon |
| E2 | sky dusk | world sky through windows | outside, dim | dim blue dusk world fill: colour (0.06,0.11,0.34) at strength 0.20 in mock-up | deep blue ~10000K+ | no crisp shadow | blue window panes and faint blue lift on gable/roof edge; ev | E17 adds 10 cool sky-fill points inside the roof-window band at 54 W each (a physical window source, separate from the dim world fill) |
| E3 | stage spotlights left/right | spot on tripods | tripods (+/-2.20,-10.05,0.55); spot light point base (+/-1.85,-10.05,1.97) = 0.35 m from the tripod base point (+/-2.20,-10.05,0.55) along the horizontal beam-target direction (+/-(-1.0,0.0,0.0), base length 2.2), z set to 1.97; the light location is x-scaled by 0.78 so its world position is final (+/-1.443,-10.05,1.97); the light cone aims at the stage deck centre (+/-0.0,-10.05,0.55): base direction from the spot (+/-(-1.85,0.0,-1.42)), final unit (+/-(-0.7128,0.0,-0.7014)), 44.5 deg below horizontal, so the cone sweeps down and inward across the stage deck; the fixture head follows the ev crop: barrel axis from head (world base +/-2.20,-10.05,2.20) to aim (+/-0.2,-9.0,1.0), base unit (+/-(-0.7819,0.4105,-0.4691)), final unit (+/-(-0.6993,0.4707,-0.5379)), lens low inward end and rear up outward, 37.6 deg down-inward on screen; ~820 W each in mock-up, warm (0.95,1.0,0.45) | narrow cone ~24 deg, strong warm (relative 1.0), casts sharp shadows | warm ~3000K | yes, crisp prop shadows on stage deck and furniture | two warm beams sweeping down and inward onto the stage deck; lens and rear pose as the ev crop; ev |
| E4 | truss-hung lanterns (5: 3 seen, 1 aisle_b inferred plan, 1 entrance owner addition E14) | point/wide spot | stage apron (0.3,-8.4,~3.95), left of stage centre (1.1,-2.8,~4.15), right mid (-2.8,2.8,~3.75), entrance-centre (0.5,8.4,~3.45), aisle_b (-0.9,2.8,~4.15) | ~wide downward cone/point, stage 17, work 14, entrance 9 W points placed 0.82 m below each lantern top anchor (0.21 m below the drop finial bottom); aisle_a and aisle_b are downward 46 deg floor-pool spots aimed at (0.6,-3.6,0) at 200 W and (-0.28,3.5,0) at 240 W, shadows yes soft | warm ~2700K | soft | round pools on floor/stage apron, bench side and entrance aisle; three chain-hung lanterns seen in ev plus E5/E14 additions |
| E5 | fourth truss lantern (lighting plan) | point/wide spot | (-0.9, 2.8, ~4.15) | medium warm (relative 0.35), downward 46 deg floor-pool spot at 240 W in mock-up aimed at (-0.28, 3.5, 0) | warm ~2700K | soft | inferred from lighting-plan.md; not visible lit in ev |
| E6 | table candles x3 + table lantern | points (flames) | on fortune table at z ~1.2 (candles), lantern glass z ~0.95 | tiny points (relative 0.04 each candles, 0.12 lantern); 3.4 W candles, 1.0 W lantern in mock-up | ~1850K candles, ~2400K lantern | small soft/tight shadows | bright specular sparkle on crystal ball, glass cards, tablecloth and brass; ev |
| E7 | workbench lamp | point/desk lamp | above right workbench: warm point at (-6.05, 0.24, 0.88), 19 cm below the bulb and shade rim (shade bottom 1.08), in the clear bay between bench clutter boxes, 3 W in mock-up | small-medium (relative 0.25) | warm white ~2800K | yes | local pool on bench clutter, boxes and bottles, cabinet side; bench clutter clear under the shade; ev |
| E8 | pier lantern | point | left post y=2.8 (4.08,2.72,2.45) | wide point (relative 0.3), 19 W in mock-up | warm ~2700K | soft | warm pool on cape rack, hats, wall behind; ev |
| E9 | door lanterns left/right | point/wall lantern | fixture (+/-3.3,13.75,2.5); point light 0.40 m in front (+/-3.3,13.35,2.45) | medium (relative 0.2 each), 5 W in mock-up | warm ~2700K | soft | pools on loading doors and entrance wall; inferred from lighting-plan.md, not in pictures |
| E10 | fixtures glow | emissive surfaces | flames, bulbs, lantern glass, spot lenses | emissive strength as source | as above | no | visible bright points and glows at each fixture; ev |
| E11 | bounce and mist | diffuse bounce from pools | reflecting off floor/curtain/props | low relative | warm | soft | warm bounce on nearby surfaces only; dust haze only in sunset shafts and spotlight cones; dark gaps between every pool; ev |
| E12 | floor lantern at the chained right post | point | (-4.24, 8.03, 0.3) just outside the floor lantern glass | small warm (relative ~0.08), 3 W in mock-up | warm ~2400K | soft | small warm pool on floor and wall base at the foot of the right post y 8.4 (lantern at (-4.42, 8.15, 0)), light 0.18 m into the room and 0.12 m toward the stage; lantern glass glows; swr |
| E13 | right-post bracket lantern (owner addition, not in accepted pictures) | point | (-4.08, 2.72, 2.45) on right post y=2.8, mirror of E8 | wide point, 3 W in mock-up | warm ~2700K | soft | warm pool on right workbench side, backdrops and aisle; fixture mesh pier_lantern_right inside frame |
| E14 | entrance tie-beam lantern (owner addition) | point | (0.5, 8.4, 4.95 - 1.5 - 0.82 = 2.63) just below the lantern body hung from y=8.4 tie beam, drop 1.5 | medium, 9 W in mock-up | warm ~2700K | soft | centre/entrance floor pool; lantern z ~3.45 inside hero frame top |
| E15 | left stage-side post bracket lantern (owner addition, not in accepted pictures) | point | (3.70, -8.48, 2.37) on left post y=-8.4 | wide point, 14 W in mock-up | warm ~2700K | soft | warm pool on stage-left flank, cabinet side and rear shelves; lights the back of the hall |
| E16 | right stage-side post bracket lantern (owner addition, not in accepted pictures) | point | (-4.08, -8.48, 2.45) on right post y=-8.4 | wide point, 5 W in mock-up | warm ~2700K | soft | warm pool on side table, trunks and right rear wall |
| E17 | evening sky fill through roof windows | 10 point fills, 54 W cool blue (0.34,0.55,1.0) inside the roof-window band at each bay-centre window (±4.37, y -11.2/-5.6/0/5.6/11.2, 5.5), 0.15 m under the roof plane | no emission mesh; represents sky light entering the windows | cool ~9000 K | soft | cool shafts from the roof windows; the dim blue world fill is E2 |
| E18 | evening bounce fill on the left bench and shelf | point, soft radius 0.35 | base (4.8, 2.4, 1.1), in the aisle in front of the left workbench and shelf | 22 W cool neutral (0.74,0.92,1.0) in mock-up | cool neutral blue-shifted | soft | lifts the left bench, shelf front and trunks as bounced lantern light from the aisle floor pools; measured evening hero channel mean red -0.8, green -6.2, blue -0.7 per cent against concept |

No constant interior ambient besides the dim dusk sky world fill (E2); E1 minimal; outside through glass in
ev reads deep blue dusk. Mock-up exposure: afternoon 3.05 EV, evening 1.86 EV (AgX Punchy).
Reflections: brass, crystal ball, glass cabinet,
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
0. Envelope: low brick side walls top/eaves 2.91 m, post heads 5.2 m, tie
   beams post-to-post. Final frame after x compression S=0.78: 10.92 m wide,
   walls +/-5.46, posts +/-3.744, roof pitch 53.2 deg, slope 9.108 m.
1. Roof windows: built as 15 single round-arched lights per slope (3 per
   bay, 1.34 m wide x 1.93 m along slope, 3x3 panes, 2+2 iron bars) with
   sills on the S22 top chord.
2. Entrance chest table position: settled in the hero right-edge bay at
   (-6.35, 6.0, 0) under the painted hoop, matching the master's right-edge table,
   with separate trunk and chest rows; the earlier right-wall y 12.0-12.25 reading
   is dropped. (Current: kept in the hero frame; recorded.)
3. Braces: upgrade to taller curved Y branches, or accept straight stand-ins
   for flat pass? (Current: straight; record.)
4. Fourth truss-hung lantern is from lighting-plan.md, not ev-a2; keep it or
   use only the three seen lanterns? (Current: keep as inferred plan.)
5. Entrance chest table grouping: table, flat trunk and open chest are separate
   pieces with separate rows and registry ids entrance_chest_table,
   entrance_chest_table_trunk and entrance_chest_table_chest.
   (Current: split into three pieces; recorded.)
6. Backdrops crate target moves to room side base (-4.15, 2.05), final x -3.53; confirm it
   stays outside reserved aisle final x [-1.285,1.285] and clear of post base. (Current: yes.)
7. Representation tiers for distant/small props (roof-frame straps, shelf
   contents, small jars, wall hardware) are decided after the census: keep
   their rows and choose mesh, instanced copy, card or baked texture at the
   materials stage; confirm the planned background/card treatment.

Other decisions: diamond box faces +y (hero view), stage gable pale
whitewashed brick and entrance gable red-brown brick (no gable windows),
entrance door fixed/closed.

## 9. Provenance

| Plan id / group | Picture(s) and region | Mock-up registry id | Model id |
| --- | --- | --- | --- |
| S01-S03 floor and brick walls | all views | shell_floor, shell_walls | shell |
| S04 wall plates | gh left/right wall top, swl, swr | shell_trusses | shell |
| S05-S06 posts+braces, S05-ext post upper extensions | gh left/right, swl, swr | shell_trusses | shell |
| S07-S14 trusses/purlins/rafters/slatted soffit | gh top, swl top, swr top, vb | shell_trusses, shell_roof | shell |
| S22-S23 post-line plates and eaves braced girder | gh top, swl top/mid, swr top/mid, vb | shell_trusses | shell |
| S25 pilasters | swl top, swr top | shell_walls (built) | shell |
| S15 roof windows | gh top, swl top, ev top, vb top | shell_roof | shell |
| S16-S17 stage + two flights | gh centre, ac, ev, swl | shell_stage | shell |
| S18-S19 curtains + valance + tie-backs | gh centre, ev, swl | shell_curtains | shell |
| S18 curtain rail | swl, ev, gh stage top | shell_curtains | shell |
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
| left mid cluster | gh left, swl middle, ev | workbench_left, bench_jug_left, wall_shelf_left_a, cape_rack, chains_left, hooks_wall_left, birdcage_hanging_left_entrance, crate_left_3, rope_floor_left, pier_lantern | standard/blender |
| left stage bay | gh left stage, swl middle/right, ev | prop_table, arch_lantern, chair_left, frames_left_b, ladder_left, crate_left_2, rope_coil_left, crate_stage_left, rolled_poles_left, tub_left, chair_left_2 | standard/background |
| right stage corner | gh right stage, swr left, swl right, vb, ev | diamond_box, side_table, vanishing_cabinet, trunk_e/f, suitcase_c, stool_right_a, frames_right_b, stool_right_b, post_rope | background/standard |
| right mid/backdrops | gh right, swr middle, vb | workbench_right, workbench_lamp, floor_lantern, pulley_right, backdrops_bundle, crate_right_1, rope_coil_right, wall_shelf_right_a, hoop_right, birdcage_hanging_right, ladder_right_b | standard/hero |
| right entrance cluster | swr right, gh far right, vb | crate_right_2, trunk_h/i, suitcase_b, frames_right, ladder_right, chains_floor_right, chains_right_b, hooks_wall_right, hoop_entrance, entrance_chest_table, entrance_chest_table_trunk, entrance_chest_table_chest, birdcage_resting_right | standard/background |
| truss/aisle lanterns | ev for stage/aisle_a/work; lighting-plan for aisle_b | hanging_lantern_stage/aisle_a/aisle_b/work | standard |
| door lanterns | lighting-plan.md (inferred) | door_lantern_left/right | standard |
| floor/wall clutter | gh/swl/swr/ev | rope_floor_left/right, rope_coil_left/right, chains_floor_left/right, hooks_wall_left(_b), chains_left(_b), chains_right_b, post_rope_left | blender |
| post and beam dressing | gh post/beam crops, swl, swr, ev | post_rope, post_rope_left, post_rope_left_stage, post_rope_right_b, post_ladle_left, post_chain_ring_right, beam_rope_left/right, pier_lantern, pier_lantern_right, hanging_lantern_entrance | blender/standard |
| evening post lanterns (owner addition) | owner addition | pier_lantern_left_stage, pier_lantern_right_stage | standard |
| hanging and resting cages | gh left/right post crops, swl, swr, ev | birdcage_hanging_left_entrance/left_mid/right, birdcage_resting, birdcage_resting_right | standard |
| cluster inventories (card/texture tier) | swl/swr/gh shelf, bench, cabinet crops | wall_shelf_left_a/b/right_a/right_b_contents, workbench_left/right_top_clutter, workbench_left/right_lower_contents, vanishing_cabinet_curios, prop_table_boxes, entrance_chest_contents, hook_rail_chains_*_pieces, truss_joint_straps | background/card-texture/shell |
| scale figure | none (mock-up aid) | human_scale_figure | none |

## Item id expansion (plan table row -> registry ids)

Each combined row in the item table expands to these `layout.json` ids:

| plan row id | registry ids |
| --- | --- |
| stage_spotlight_left/right | stage_spotlight_left, stage_spotlight_right |
| candlestick_a/b/c | candlestick_a, candlestick_b, candlestick_c |
| trunk_a/b/c | trunk_a, trunk_b, trunk_c |
| trunk_e/f | trunk_e, trunk_f |
| trunk_h/i | trunk_h, trunk_i |
| door_lantern_left/right | door_lantern_left, door_lantern_right |
| workbench_kettles | workbench_kettle_left, workbench_kettle_right |
| bench_tools | bench_tools_left, bench_tools_right |
| table_beads_key | table_beads, table_key |

Cluster content rows (shelf contents, bench top clutter, lower contents, cabinet
curios, prop table boxes, entrance chest contents, hook-rail chains, owl_hanging_right)
still each has its own registry item and plan row.

Child row: owl_hanging_right is the child of birdcage_hanging_right (registry id
owl_hanging_right, support birdcage_hanging_right).
