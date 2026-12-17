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
7.64 (plane minus 0.171); S13 common
rafters sit in the gaps between the three roof windows per bay (y offsets
0.18, 1.867, 3.733, 5.42 in the 5.6 m y bay; y is not compressed), vertical
depth 0.20; S15 roof windows: 15 per slope, each arched 1.34 m wide x
1.93 m along slope, final x 2.889..3.931, z 4.95..6.34;
S16 stage final x +/-2.886, y -13.85..-9.6, z 0.55; S17 steps final x
+/-1.131..+/-1.911; S18 curtain final x +/-2.714, z 0.55..3.30, rail
z 3.42; S19 drapes final x +/-2.535, z 0.55..3.35; S20 doors final centres
+/-1.092, leaf width 1.716, arch radius 0.858; S21 recess widths 1.17
x 2.9; S25 pilasters at truss lines, 0.273 wide x 0.117 deep x full wall
height to the plate underside (cycle-5 round-1 R-08: true height, to build).
Roof ridge cap timber base 0.5 x L x 0.14 at z 10.29 (z 10.22..10.36)
overlaps the deck apex 0.20 each side and bears on the rafters/ridge beam.
Leans in the final frame: ladder 10 deg base (effective x-tilt in compressed
frame atan(0.78 tan10)=7.8 deg), backdrops upright (no lean), rolled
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
  tie beam, base blocks 0.39 wide x 0.5 x 0.16 m.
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
picture; this compromise keeps every foreground item visible. Earlier
28 mm fits from eye 1.65 m gave tie 65..92 (target 2.5) or 89..116 (target
3.0) with curtain 333..355.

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
cluster, matching the swr view. The earlier 18/22/19 mm
lenses were wider than the concept recovery and made the hall read wider
than the concepts.

Projection check for the hero camera, regenerated by tools/project_landmarks.py
after the cycle-4 0.78 width compression (final frame; lens 24 mm, eye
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
| Entrance chest table in hero frame | gh far right shows it in frame; our earlier 18 mm hero camera left it outside | gh composition vs our camera | placed at right wall y 12.0-12.25, visible in back view; question Q5 |
| Roof window shape | pictures show single round-arched lights, 3 per bay | pictures | 15 per slope single round-arched lights, 3x3 panes, built in shell_roof |
| Gable windows | spec listed 3+2, pictures show plain brick gables | pictures | none; plain brick (`by design`) |
| Truss-hung lantern count | ev shows three lit truss-hung lanterns; lighting plan specifies four | owner lighting plan vs ev | three seen positions plus one lighting-plan lantern marked inferred |
| Ladder right type and count | swr shows an A-frame step-ladder with box near the right workbench/cabinet; gh far right shows an A-frame near the right entrance | both views | two A-frame step-ladders: ladder_right at right entrance (-6.35, 10.3) per gh, and ladder_right_b near right workbench (-5.3, -1.9) per swr, each with box on a step |
| Lantern on left post y2.8 vs wall above shelf left_a | ev shows lit bracket lantern on left mid post; swl shows an unlit lantern on brick wall above shelf_left_a | ev for the lit post lantern (owner evening target) | keep pier_lantern on left post y2.8; swl wall lantern recorded as the same fixture in a different position, no second lantern built |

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
| S01 | floor | 14 x 28 slab, planks 0.2-0.25 wide | worn timber planks, mid warm brown, boards along y, scuffed paths | full footprint | planks bear on hidden joists under them; meets walls; stage sits on it | z = 0; hidden joists `inferred` |
| S02 | side walls | 0.5 thick | aged red-brown brick, lime mortar, soot/damp low; shallow engaged brick pilasters at truss lines (S25) | x = +/-7 inner face, wall body 7.0..7.5, y +/-14, z 0 to 2.91 (brick top); side-wall top 2.91 continues under the gable corners; continuous 0.13 deep x 0.26 high rebate cut in the inner face at z 2.46..2.72 seats wall plate S04 | brick rebate seats S04 wall plate; inboard posts stand 2.2 m inboard and rise to 5.2 m | vertical, low wall |
| S03 | gable walls | 0.5 thick | same brick | y = +/-14, rectangular z 0 to 2.91 plus triangular 2.91 to 10.2; side-wall top at 2.91 continues under the gable corners | on side wall tops and tie/roof; plain brick, no windows | triangular pitch 53.17 deg |
| S04 | wall plates / lower eaves chords | 0.26 x 0.26 | dark timber | along both low brick walls at centre x = +/-7.00 (spans 6.87..7.13: outer half let into the 0.13 deep x 0.26 high brick rebate at z 2.46..2.72, inner face projects 0.13 into the room), centre z 2.59 (spans 2.46..2.72, top 2.72), full length y -14 to +14 | seated on the brick rebate floor z 2.46 and bolted to the wall face; principal rafter feet bear on plate top z 2.72 with birdsmouth seat cut over the inner 0.13 (x 6.87..7.0); S23 king struts and Y braces spring from plate top z 2.72; lower chord of S23 | horizontal; plate top 2.72 sits 0.19 below nominal wall top 2.91 and flush with rafter underside at wall face (2.722) |
| S05 | inboard posts | 0.36 x 0.36 | dark aged oak; base blocks 0.5 x 0.5 x 0.16 | floor z 0 to 5.2 nominal; post head cut with a sloping seat matching principal rafter underside: seat z 5.20 at inner face x = 4.62 down to 4.83 at outer face x = 4.98 (mirrored), rafter laid in the seat and bolted; x = +/-4.8 at 6 truss lines (12 total) | base block on floor; carries tie beam and post-line plate S22 at head; braces branch to tie beam inward and to outer rafter outward | vertical, post head seat cut 46.2 deg |
| S06 | longitudinal knee braces | 0.16 x 0.20 | dark timber | 2 per post, 24 total: one toward +y and one toward -y; spring from post face at z 3.59, rise at 52.3 deg (run 0.85 base, rise 1.10) to S22 girder underside z 4.69 (y offset 0.95 base) | tenoned to post face and S22 underside | no transverse post-to-tie or post-to-rafter braces in any picture; built in shell_trusses |
| S07 | tie beams | 0.26 x 0.3 | dark timber | post to post only x -4.8 to +4.8 at each truss, z 5.1 (no extension past posts to walls) | bears on inboard posts; king post and struts brace to it; notched/bolted to S22 under it | horizontal |
| S08 | principal rafters | 0.22 x 0.26 | dark timber | centreline low-eaves (base +/-7, 2.91; final +/-5.46) to ridge (0, 10.2) each slope each truss, passing through post heads (base +/-4.8, final +/-3.744, z 5.2); vertical depth 0.375; final-frame underside z_u(x_f) = 10.012 - 1.3352 abs(x_f) (2.722 at x_f 5.46, 5.012 at 3.744) | feet plumb-cut at wall inner face x = +/-7.0 with a birdsmouth seat bearing on S04 plate top z 2.72 over the inner 0.13 of the plate (x 6.87..7.0), max notch depth 0.137 (36% of rafter depth); laid in post-head seat cuts; meet at ridge; carry purlins; S23 upper chord housed 0.085 into underside at truss lines | final frame 53.17 deg, slope length 9.11 m |
| S09 | king posts | 0.2 x 0.22 | dark timber | x 0, z 5.1 to 10.05 at each truss | hangs from ridge/rafter apex; carries tie beam mid-span | vertical |
| S10 | struts | 0.12 x 0.16 | dark timber | 2 per truss, 12 total; apex on king post sides z 5.41, rising outward to principal rafter underside at final x +/-1.95, z 7.41 | mortised to king post and principal rafter; no strap at root | V opening upward; built in shell_trusses |
| S11 | ridge beam | 0.18 x 0.18 | dark timber | along y at z 10.0 | on principal rafters/king post apex | horizontal |
| S12 | purlins | 0.14 x 0.14 (outer two 0.11 x 0.11) | dark timber | built at slope s 1.20, 2.45, 5.35 and 6.80 along base slope 10.11 m (two main purlins below the window sill and above the window arch, plus two thinner 0.11 x 0.11 ceiling strips clear of the window band); final x +/-4.812, +/-4.136, +/-2.567, +/-1.786, centre z 3.60, 4.51, 6.60, 7.64; plane minus 0.171 | on principal and common rafters; top flush under common rafters; clear of the window glazing | parallel to ridge |
| S13 | common rafters | 0.11 x 0.14 | dark timber | 4 per bay per slope between trusses at bay fractions 0.0355, 0.3333, 0.6667, 0.9645 (y offsets 0.199, 1.867, 3.733, 5.40 in the 5.6 m bay), set in the clear gaps between the three roof windows; low eaves to ridge; vertical depth 0.20 | clear of roof window openings by >= 0.010 and of truss lines; on principal rafters | parallel to principal rafters |
| S14 | roof deck | 0.18 thick | dark planks, soot | over both slopes, low eaves (z 2.91) to ridge (10.2); continuous timber eaves closure 0.30 x 0.14 at x = +/-7.0, z 2.86..3.00 seals the deck edge onto the brick wall top | on rafters; eaves closure bears on wall top S02 and covers deck edge, no open slit | 46.2 deg |
| S15 | roof windows | 1.34 wide x 1.93 along slope each, 15 per slope (3 per bay x 5 bays, 30 total) | timber frame 0.12, iron glazing bars, clear glass; s measured from low eaves, slope length 10.11; built at s 2.829..4.759 | single round-arched light: round-arched head of radius 0.67 from spring at s 4.089, timber sill/jambs/arch ring, roofdeck spandrels; 3x3 panes with 2 vertical and 2 horizontal iron bars (0.045); sill on S22 top chord z 4.95; frame 0.10 x 0.12 built in shell_roof | set in roof deck above S22 girder; purlins below sill and above arch; rafters in gaps between windows | arched timber frame, iron bars, clear glass | 1.34 wide x 1.93 | gh top, swl/swr top, vb top, ev top |
| S16 | stage | base 7.4 x 4.25 x 0.55 (final 5.772 wide, x +/-2.886) | worn timber boards, skirt panel | y -13.85 to -9.6, base x +/-3.7 | on floor; back at curtain wall | top z 0.55 |
| S17 | stage steps | two flights each 1.0 wide, 2 treads, 3 risers 0.1833, footprint depth 0.6 | same timber, worn nosings | left flight x +1.45 to +2.45, right flight x -2.45 to -1.45, y -9.6 to -9.0 | against stage front; plain skirt and gap between flights (2.9 m gap); no centre stair, no cheek blocks | measured against armchair 0.95 width at same depth; risers 0.1833, treads 0.3 |
| S18 | back curtain and heading | back 7.15 x 2.75 (base x; 5.577 wide in final frame); gathered heading strip 0.16 tall under the rail; no swagged pelmet (cycle-5 audit) | deep crimson velvet | y -13.68, base x +/-3.48 | hangs from curtain rail z 3.42; heading strip z 3.14..3.30 | vertical |
| S19 | side drapes | two gathered legs 0.6 wide at tie-back and at floor, height 3.0 | same crimson velvet, gold cord and tassel | base x = +/-3.25, y -10.1 | tie-back at z 1.72 (0.4 m lower than cycle-3), tassel z 1.52 | vertical |
| S20 | loading doors | 2.2 wide x 3.4 to arch top | dark oak leaves, semicircular head radius 1.1; iron vertical strap and 3 horizontal bands | entrance wall y = +14, centres x = +/-1.4, 0.6 m brick pier between | fixed/closed outward-opening in arched brick openings (no inward swing) | arch springs z 2.3 |
| S21 | wall recesses | 1.5 wide x 2.9 tall | dark brick recess at stage flanks y = -11.2 both walls; shallow blind same-brick arch right wall behind workbench y ~0.2; all other bays plain | on side walls | cut in brick face; recess depth 0.14 (>= the 0.13 rebate); S04 rebate is cut in solid brick only where present, and where a recess crosses the plate line (stage flanks y -11.2, right wall y 0.2) S04 bridges in front of the recess opening as a continuous member, rebate resumes each side | arch radius 0.75 springing z 2.15 |
| S22 | blocked longitudinal post-line girder (window-sill girder) | two chords (top sill 0.12 x 0.26, lower 0.20 x 0.26) plus 6 interior spacer blocks plus shared truss-line blocks (36 per side) of 0.24 x 0.16 x 0.15 | dark aged oak | built in shell_trusses along each post row x = +/-4.8: top chord z 4.83..4.95, lower chord z 4.56..4.76, blocks at bay fractions m/7 (m 1..7; m=0 shared with the previous bay) centred z 4.79; full length y -14 to +14; 7 pockets per bay between blocks | under tie beams and window sills; knee braces bear on the lower chord | one continuous girder each side; the 20 girder straps sit on its room face at blocks 2 and 5 of each bay |
| S23 | eaves longitudinal double-chord girder | not built | see S04 and S22 | pictures show only the plain wall plate at the eaves, no second chord, block row or strap plates; the blocked girder is the S22 post-line girder | plain S04 wall plate carries the rafter feet and brick top | roof frame |
| S25 | engaged brick pilasters | 0.35 wide x 0.15 deep x 2.72 tall | same brick, slightly proud | inner face of both side walls at each truss line (6 per side); full wall height to wall plate underside z 2.72, projecting cap at z 2.68 | bonded to brick wall face | vertical shallow piers with cap; built in shell_walls |

Confidence: structure members and positions `seen`; joints, section sizes and
angles `inferred`. Leaning items recorded in section 4 are targets: the flat
mock-up must tilt them to contact or record them upright.

## 3. Openings, fixed surfaces and reserved zones

- Roof windows per S15; no gable windows (plain brick gables `seen` gh, vb).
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

### Placement census (cycle 3: every support and zone, all placed objects)

Every prop, fixture and attachment visible in the six pictures is held in the
item table below, near or far, whatever its later representation. Tiers are
decided after this census: distant or simple clusters marked background may
later become cards or baked texture (`Q7`), but stay as rows and counts here.

| support or zone | pictures / crops | objects seen (count) | plan ids | tier / later representation | places with none |
| --- | --- | --- | --- | --- | --- |
| inboard posts (12, 6 truss lines each row) | gh post crops, swl, swr, ev | rope coils on 4 posts (left -2.8, left -8.4, right -2.8, right -8.4); iron ladle beside rope on left -2.8; one chain ending in large oval ring on right entrance y8.4; bracket oil lantern on left y2.8 (ev); owner additions: right y2.8 and stage-side y-8.4 left and right bracket lanterns; swl also shows unlit wall lantern on brick above shelf_left_a (view conflict, ev governs) | post_rope, post_rope_left, post_rope_left_stage, post_rope_right_b, post_ladle_left, post_chain_ring_right, pier_lantern, pier_lantern_right, pier_lantern_left_stage, pier_lantern_right_stage (inferred owner additions) | blender/standard | other post faces plain |
| tie beams / trusses (6 lines) | gh beam crop, swl/swr top, vb top, ev | 3 seen hanging lanterns (stage apron, left of centre, right mid) + 2 inferred/owner lanterns (aisle_b, entrance); 2 hung rope loops (bays inferred from beam-crop hooks); iron joint straps/bolts at post heads, tie/king and girder joints | hanging_lantern_stage/aisle_a/aisle_b/work/entrance, beam_rope_left/right (bays inferred), truss_joint_straps | standard/blender; joint hardware shell texture | remaining beam spans plain timber |
| principal rafters / post-line plate / eaves girder | gh left/right post crops, swl, swr, ev | 3 hanging birdcages (left entrance y6.9 on curved hook under eaves/girder, left mid y-2.8 on rafter, right near post under S22 post-line plate x-4.08 final); iron straps at girder joints | birdcage_hanging_left_entrance, birdcage_hanging_left_mid, birdcage_hanging_right; S23 straps | standard/blender | remaining rafters plain |
| right post-line plate (under tie) | swr middle, gh right post | rope pulley block and ropes | pulley_right | background | rest of plate plain |
| left wall / left aisle floor | gh left, swl | workbench with top clutter and lower shelf, 2 wall shelves with boxes/cases, trunk stack and stack on trunk_g, resting cage, leaning frames, 2 crates, 2 chain rails, 2 hook rails, 2 rope coils, prop table with arch lantern and 2 boxes, 2 chairs, ladder, rolled poles bundle, tub, small chest, sun patches | workbench_left, bench_jug_left, workbench_kettles, bench_tools, workbench_left_top_clutter, workbench_left_lower_contents, wall_shelf_left_a/b, wall_shelf_left_a_contents, wall_shelf_left_b_contents, trunk_a/b/c, suitcase_a, trunk_g, birdcage_resting, frames_left, frames_left_b, crate_left_1/2/3, chains_left/_b, hooks_wall_left/_b, hook_rail_chains_left_a_pieces, hook_rail_chains_left_b_pieces, rope_floor_left, rope_coil_left, prop_table, prop_table_boxes, arch_lantern, chair_left, chair_left_2, ladder_left, rolled_poles_left, tub_left, crate_stage_left | standard/background/blender; contents cluster rows later card/texture | wall strips between rails plain brick |
| right wall / right aisle floor | gh right, swr | workbench with clutter, desk lamp, cabinet with curios, side table with chest/papers, stools, diamond box on stand, trunk stacks e and h, suitcases, leaning frames, backdrop six-roll tied bundle (1.28 x 0.36 x 2.04), crate with rope coil, shelf with boxes, 2 wall hoops, 1 hanging cage (right post) and 1 resting cage on trunk_i, 2 ladders, 2 chain rails, hook rail, floor lantern, rope coil, chain piles, entrance chest table | workbench_right, workbench_lamp, workbench_kettles, bench_tools, vanishing_cabinet, vanishing_cabinet_curios, cabinet_clock, side_table, side_table_book, stool_right_a/b, diamond_box, trunk_e/f, trunk_h/i, suitcase_b/c, frames_right_b, frames_right, backdrops_bundle, crate_right_1, rope_coil_right, wall_shelf_right_a, hoop_right, hoop_entrance, birdcage_hanging_right, birdcage_resting_right, ladder_right_b, ladder_right, chains_right_b, chains_floor_right, hooks_wall_right, floor_lantern, rope_floor_right, entrance_chest_table, workbench_right_top_clutter, workbench_right_lower_contents, wall_shelf_right_a_contents, hook_rail_chains_right_b_pieces | standard/hero/background/blender/card-texture | wall strips plain brick |
| stage platform, steps and back | gh centre, ac, ev, swl/swr | armchair, trestle chest, 2 tripod spotlights, back curtain 30 pleats, swagged valance with fringe, curtain rail, 2 gathered side drapes with tie-backs and tassels, 2 flanking stair flights | armchair, levitation_box, stage_spotlight_left/right, S16-S19 shell | hero/standard/shell | stage floor calm, steps clear |
| floor foreground right table | gh, vb, ev | draped round table, crystal ball on stand, 3 candlesticks, oil lantern, 9 cards, bead strand and small key/ornament | fortune_table, crystal_ball, candlestick_a/b/c, table_lantern, tarot_cards, table_beads_key | standard/hero/blender | floor around table clear |
| entrance gable wall and doors | vb, gh far right | 2 arched loading doors with iron straps, 2 door lanterns, hooks/chains rails, entrance chest table and its contents | S20 shell, door_lantern_left/right, hooks_wall_left_b/right, entrance_chest_table, entrance_chest_contents | shell/standard | plain brick gable above doors |
| roof slopes and windows | gh top, swl/swr top, vb top | 15 single round-arched roof windows per slope (3x3 panes, 2+2 iron bars); ridge, purlins, common rafters, deck | S11-S15 shell | shell | gables plain brick |
| floor zone, central aisle | all views | designated clear aisle with sun pools; only mock-up grey scale figure as aid | clear aisle; human_scale_figure (mock-up only) | none / mock-up aid | kept clear |

Census notes for later stages (Q7): the small-prop clusters now hold their
own item rows with counts and tiers (shelf contents, bench top and lower
shelf clutter, cabinet curios, prop-table boxes, chest contents, hook-rail
chains and truss joint straps may be baked to cards/textures or instanced
in the final engine); they stay as rows so that choice is explicit. Every
row carries its tier; none are dropped for being small or distant.

| id | item | count | tier | source | position / facing | support and gravity | parts, material, display detail | size (m) | confidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| armchair | Victorian tufted armchair | 1 | hero | gh centre stage, ac, ev, swl | (+1.1, -11.0, 0.55), facing +y | rests on stage | carved dark wood frame, red velvet tufted back/seat, arms, legs | 0.95 x 0.85 x 1.35 | seen |
| levitation_box | brass-trimmed sideboard on two-tier console table | 1 | hero | gh, ac, ev | (-0.9, -11.3, 0.55), facing +y | rests on stage deck; six-leg console table with lower shelf carries the sideboard | dark wood six-leg console table (top z 0.85, lower shelf), brass-trimmed sideboard with red-brown top, vertical brass straps and corner plates | 1.82 x 0.66 x 1.22 | seen |
| stage_spotlight_left/right | brass spotlight on tripod | 2 | standard | ev stage corners (inferred positions) | (+3.15, -10.05, 0.55) aim (1.3,-8.2,1.6) beam target (1.1,-13.0,1.45); (-3.15, -10.05, 0.55) aim (-1.3,-8.2,1.6) beam target (-1.1,-13.0,1.45) (fixture lens faces stage front and hero camera; beam target is a registry field)| tripod feet on stage floor; feet y -10.47..-9.63, 0.03 clear of stage front edge y=-9.6; foot-edge clearance to stair upper block corner (2.45,-9.6) 0.03 (0.45 centre to corner); feet outer final x +/-2.88 clear of the stage edge 2.886 and drape floor spread starting x +/-2.95 by 0.07 | brass barrel, 3 iron legs, yoke, warm lens | 0.75 x 0.75 x 1.87 | inferred ev |
| cape_rack | coat/cape and top-hat stand | 1 | hero | gh left mid, swl left | (3.88, 5.73, 0) yaw 0, room side of near left post y=2.8, crossbar along x | freestanding on 4-foot cross base | carved wood pole, crossbar, finial; two top hats side by side on the crossbar; two long black capes and a dark robe with red-purple lining; base cross feet | 0.95 x 0.95 x 1.9 | seen |
| workbench_left | left workbench | 1 | standard | gh left, swl middle | (3.72, 3.0, 0), long axis y, room side of near left post | on floor, 4 legs and lower shelf | dark wood top/legs; top: boxes, bottles, jars, cups, iron jug/tin, chain heap at room-side edge; lower shelf: cases/bottles/cartons; three chains (11, 10 and 9 links) each with a 4-link heap on the top at the room-side edge y -0.62, 0.05, 0.7, over the edge at x -0.435, down the room-side face to floor coils and padlocks at the foot; chain pile and rope at foot World path (base): heap tops at (3.42..3.29, y 2.38/3.05/3.70, z 0.95); over edge x 3.285 at z 0.92; hang down room-side face to z 0.05; floor coils x 3.145/3.105/3.065, y 2.38/3.05/3.70, z 0.025-0.065; padlocks at (3.085, y 2.42/3.09, z 0.06). | 0.85 x 2.2 x 0.92 | seen |
| workbench_right | right workbench | 1 | standard | gh right, swr middle | (-6.0, 0.2, 0), long axis y | on floor | same build; brass/teal props, bottles, chain drapes, floor pile World path (base): heap tops at (-5.70..-5.83, y -0.42/0.25/0.90, z 0.95); over edge x -5.565 at z 0.92; hang down room-side face to z 0.05; floor coils x -5.705/-5.745/-5.785, y -0.42/0.25/0.90; padlocks at (-5.765, y -0.38/0.29, z 0.06). | 0.85 x 2.2 x 0.92 | seen |
| vanishing_cabinet | tall glass-fronted cabinet | 1 | hero | gh right, swr left | (-6.35, -5.6, 0) yaw -90 facing room | on floor against right wall bay | dark carved wood, crown, glass front, red velvet-lined interior, shelves with brass/metal curios | 1.0 x 0.55 x 2.05 | seen; interior inferred |
| backdrops_bundle | rolled painted canvas backdrops | 6 rolls | hero | gh right mid, swr middle | base centre (-3.78, 5.9, 0) yaw 0 right midground; 6 upright rolls at local x -0.541..+0.541 (radii sums, tangent), bases x -4.423..-3.145 base, tied upright by two rope cords at z 1.2 and 1.6, tallest roll 2.04 m| bases on floor; tied upright by two rope cords; free-standing bundle| 6 round canvas rolls painted sky blue, rose, cream, blue-green, beige and blue, heights 1.80-2.04, radii 0.09-0.12, tied upright with two rope cords | 1.28 x 0.36 x 2.04 | seen |
| fortune_table | round draped table | 1 | standard | gh right foreground, vb | (-2.32, 9.6, 0) right of aisle| on floor | round top 1.32 dia (radius 0.66), tan fringed cloth to floor, wood pedestal | 1.32 x 1.32 x 0.78 | seen |
| crystal_ball | crystal ball on brass stand | 1 | standard | gh table, vb | (-2.36, 9.78, 0.78) | on table | clear glass sphere 0.27 dia on ornate brass ring/stand | 0.28 x 0.28 x 0.36 | seen |
| candlestick_a/b/c | brass candlestick with candle | 3 | repeat | gh table, ev | a (-2.05, 9.62), b (-2.58, 9.78), c (-1.97, 9.85), z 0.78| on table | brass base/stem/cup, white wax candle, lit flame in evening only | 0.12 x 0.12 x 0.38 | seen |
| table_lantern | brass oil lantern | 1 | standard | gh table right, ev lit | (-2.85, 9.5, 0.78) at table right rim on 0.66 m radius top (base r 0.539 + 0.12 = 0.659 <= 0.66)| on table | brass base, glass globe, guard wires, cap, bail handle; glass dark day, lit evening | 0.3 x 0.3 x 0.4 | seen |
| tarot_cards | tarot/playing cards | 9 | blender | gh table | scattered on table around (-2.32, 9.6, 0.78); scatter box 0.75 x 0.50 | on table | paper cards 0.058 x 0.088, printed backs/faces, flat | scatter 0.75 x 0.50 footprint | seen |
| trunk_a/b/c | leather trunks, 3-high left foreground stack (dark base trunk, two brown leather cases) | 3 | standard | gh lower left, swl left | a (3.15,9.0,0) z0..0.55; b on a z 0.55..0.81; c on b z 0.81..1.05; yaws 12/-8/14 | stacked on floor | a dark green-black leather trunk, b brown leather trunk 0.26 tall, c brown leather suitcase 0.62 x 0.44 x 0.24 with top handle; brass locks | .85x.55x.55; .80x.52x.26; .62x.44x.24 | seen |
| suitcase_a | upright leather suitcase right of stack | 1 | standard | gh lower left | (2.41, 9.25, 0.0) yaw 10, right of stack | on floor, standing on narrow edge | brown leather case with brass corners and top handle | 0.42 x 0.22 x 0.65 | seen |
| trunk_g | dark leather trunk under resting cage | 1 | standard | gh lower left, swl left | (5.33, 5.5, 0) in front of left wall shelf, clear of wall by 0.7 | on floor | dark leather trunk, brass bands | 0.85 x 0.55 x 0.95 | seen |
| trunk_brown_left | brown leather trunk with lid seam and studs on floor in front of prop table | 1 | standard | gh left bench, swl middle | (4.45, -5.35, 0) yaw 0 | on floor, against the room face of prop_table | brown leather, lid seam, brass studs along the lid edge, brass corners | 0.50 x 0.38 x 0.28 | seen |
| crate_rope_left | rope-tied pale wooden crate on floor in front of prop table | 1 | standard | swl middle, gh left | (4.05, -5.95, 0) yaw 0 | on floor, 0.45 clear of prop_table face and 0.24 clear of trunk_brown_left | pale wood crate with strapping rope tied both ways and a loose floor rope coil beside it | 0.40 x 0.34 x 0.30 | seen |
| crate_under_prop | pale wooden crate with a rope band stored under the prop table | 1 | background | swl middle | (5.02, -6.199, 0) yaw 0 | on floor under prop_table between the legs, 0.0135 clear of the near leg inner face; 0.015 m below the raised lower shelf underside at 0.315 (rope band top 0.015 below) | pale wood crate with one rope band | 0.55 x 0.30 x 0.30 | seen |
| trunk_under_prop | dark trunk with brass corners stored under the prop table | 1 | background | swl middle | (5.02, -5.8605, 0) yaw 0 | on floor under prop_table between the legs, 0.0135 clear of crate_under_prop and 0.025 clear of stave_bin_prop (handle margin 2.5 mm) | dark wood trunk, brass corners | 0.45 x 0.26 x 0.24 | seen |
| can_oil_prop | black metal oil can stored under the prop table | 1 | background | swl middle | (5.02, -5.354, 0) yaw 0 | on floor under prop_table between the legs, 0.049 clear of the far leg inner face | black sheet-metal can with curved handle | 0.18 x 0.18 x 0.24 | seen |
| stave_bin_prop | dark wooden stave bin with lid stored under the prop table | 1 | background | swl middle | (5.02, -5.566, 0) yaw 0 | on floor under prop_table between the legs, 0.025 clear of trunk_under_prop and 0.005 clear of can_oil_prop | dark wooden stave cylinder with iron bands and leather lid, 0.20 dia x 0.28 tall | 0.20 x 0.20 x 0.28 | seen |
| plank_left | tall pale wooden plank leaning on the left wall below the mid chain rail, clear of trunk stack and cage in the hero sight line | 1 | background | swl middle, gh left | base (6.82, 4.20, 0) yaw 90, leans +x to wall 8.5 deg | foot on floor, top on wall x 7.0 at z 1.13 | pale plain wood plank | 0.34 x 0.04 x 1.15 | seen |
| box_tower_left | stacked box tower behind the prop table against the left wall | 1 | standard | swl middle/right | (6.50, -7.95, 0) yaw 0 | on floor against the wall bay, 0.25 clear of the wall face, 0.196 clear of chair_left_2 (0.158 against its rotated box) and 0.347 clear of the rolled canvases | three stacked wooden and teal boxes 0.50/0.43/0.33 wide, lids, rope strap | 0.50 x 0.50 x 1.80 | seen |
| flight_case_right | black flight case with silver aluminium edging on the right wall near the entrance | 1 | standard | swr right third, vb right | (-6.45, 12.3, 0) yaw -90, front to room | on floor against the right wall bay, 0.25 clear of the wall face and 0.15 clear of frames_right | black equipment case with silver aluminium corner posts and bands, two brass latches and top handle | 1.10 x 0.60 x 0.75 | seen |
| drawer_cabinet_left | wooden two-drawer cabinet on floor beside the left shelf | 1 | standard | gh left, swl left | (6.55, 2.40, 0) yaw 90, front to room | on floor, 1.455 clear of workbench_left; touches the shelf_a end frame (0.000) and is 0.025 from its board | dark wood cabinet, two pale drawer fronts with round brass knobs | 0.35 x 0.30 x 0.58 | seen |
| tall_chest_left | tall pale oak chest beside the drawer cabinet | 1 | standard | gh left, swl left | (6.55, 1.88, 0) yaw 90, front to room | on floor, 0.205 from drawer_cabinet_left; 0.001 clear of the shelf_a board edge | pale oak, dark lid seam, brass corner caps | 0.28 x 0.22 x 0.52 | seen |
| case_red_left | red-brown leather upright case on the tall chest | 1 | standard | gh left, swl left | (6.55, 1.88, 0.52) yaw 90 | rests on tall_chest_left top at z 0.52 | red-brown leather, brass top handle and latches | 0.12 x 0.22 x 0.40 | seen |
| trunk_d | tall dark leather trunk near left wall | 1 | standard | gh lower left, swl left | (5.05, 6.95, 0) yaw -6 | on floor, clear of shelf left_b and trunk_g | dark brown-black leather trunk, brass corners/straps, height 1.10 | 0.85 x 0.55 x 1.10 | seen |
| trunk_e/f | stage-right trunk stack | 2 | standard | gh right stage, swr left | e (-5.75,-7.9,0), f on e z .48 | stacked on floor | dark leather trunk and smaller brown trunk, brass | .85x.55x.48; .78x.5x.42 | seen |
| suitcase_c | small suitcase stage-right | 1 | standard | gh right stage | (-5.2, -6.7, 0) yaw 35 | on floor | brown leather, brass corners | 0.62 x 0.4 x 0.2 | seen |
| trunk_h/i | right entrance trunk stack | 2 | standard | swr right, gh far right | h (-6.1, 9.4, 0), i on h z .48 | stacked on floor | dark leather trunks, brass fittings | .85x.55x.48; .75x.48x.4 | seen |
| suitcase_b | small suitcase right entrance | 1 | standard | swr right | (-5.65, 10.2, 0) yaw -20 | on floor | brown leather | 0.62 x 0.4 x 0.2 | seen |
| crate_left_1 | wooden crate entrance-left | 1 | standard | swl left, gh | (5.55, 6.4, 0) | on floor | dark wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_2 | strapped leather chest by prop table | 1 | standard | swl middle | (2.82, 2.52, 0) room side of workbench_left stage end, front to room (-x), yaw -15 | on floor | dark leather-covered chest with lid seam, 3 dark straps over the top with brass studs, 3 brass latches across the lid front and brass corner caps; rope coil on top | 0.85 long (y) x 0.55 deep x 0.52 high | seen |
| crate_right_1 | wooden crate room side of backdrops | 1 | standard | gh right, swr middle | (-2.8, 4.8, 0) yaw 15, right midground left of backdrop bundle, inner edge clear of final aisle x -1.285 (circle-round-2 measurement: base -2.8, 4.8 lands concept box 859..965, 529..621) | on floor | dark wood slatted crate, rope coil on top, trailing rope on floor | 0.65 x 0.5 x 0.5 | seen |
| crate_right_2 | wooden crate right entrance | 1 | standard | swr right | (-6.05, 7.0, 0) | on floor | wood slatted crate | 0.65 x 0.5 x 0.5 | seen |
| crate_left_3 | rope-tied wooden box left bench end | 1 | standard | gh right of cape rack, vb | (3.25, 5.1, 0), floor right of cape rack, clear of rack feet, yaw -8 | on floor | wood box with crossed rope tie and two brass latch studs | 0.48 x 0.45 x 0.45 | seen |
| crate_stage_left | stage-top chest at stage front-left corner | 1 | standard | swl right third | (3.35, -10.0, 0.55) on the stage deck front-left corner (cycle-5 audits: it sits on the stage top, not the floor) | rests on stage top z 0.55 | teal-grey body with dark wood frame, two brass vertical straps and a brass front latch| 0.65 x 0.45 x 0.50 | seen |
| wall_shelf_left_a | shelf unit behind left workbench | 1 | background | swl middle, gh | (6.985, 1.6, 0) back face flush on wall x=7.0, occupying x 6.55..7.0, y 1.0..2.2 | wall-fixed/floor-standing | grey steel frame uprights and 4 shelf boards holding trunks, cases and boxes (cycle-5 audit: steel, not dark wood)| 0.45 x 1.2 x 1.95 | seen |
| wall_shelf_left_b | shelf unit left entrance corner | 1 | background | swl left, gh far left | (6.985, 6.8, 0) back face flush on wall x=7.0, occupying x 6.55..7.0 | against wall | grey steel frame and boards with trunks, cases, boxes| 0.45 x 1.4 x 2.1 | seen |
| wall_shelf_right_a | shelf unit right behind backdrops post | 1 | background | swr right third | (-6.985, -4.4, 0) yaw 180, back face flush on wall x=-7.0, behind cabinet/side table area | against right wall | grey steel frame and boards with cases, boxes| 0.45 x 1.3 x 2.2 | seen |
| ladder_left | wooden ladder | 1 | blender | swl middle | base centre (6.537, -4.55, 0), yaw 90 deg so width lies along wall (rails at y -4.55 +/-0.21), lean 10 deg in xz plane toward +x wall | rail feet underside -> floor; both upper rail end faces -> left wall x=7.0 at z~2.41, y -4.76 and -4.34 (flush, no penetration; top clears S04 plate bottom z 2.46 by 0.04) | two rails, 7 rungs, wood; rail thickness 0.07, width 0.5 | 0.5 x 0.14 x 2.45 | seen |
| ladder_short_left | shorter pale wooden ladder leaning in front of ladder_left | 1 | blender | swl middle, gh left stage | base (6.468, -5.15, 0) yaw 90, leans +x 14 deg | foot on floor, top outer face on the wall x 7.0 at z ~1.94; 0.194 clear of ladder_left in y | pale wood rails with 4 rungs | 0.40 x 0.10 x 2.00 | seen |
| easel_left | leaning wooden easel / trestle rails against the left wall beside frames_left_b | 1 | blender | swl middle/right, gh left stage | base (6.59, -6.70, 0) yaw 90, leans +x 11 deg | foot on floor, top outer face on the left wall x 7.0 at z ~1.93, 0.015 clear of frames_left_b and 1.19 clear of ladder_short_left | two dark wood rails with a cross peg at z 1.2 | 0.32 x 0.10 x 2.00 | seen |
| ladder_right | wooden A-frame step-ladder | 1 | blender | gh far right | (-6.35, 10.3, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5-6 steps, wood; small box on step | 0.55 x 0.7 x 1.8 | seen |
| ladder_right_b | wooden A-frame step-ladder near right workbench | 1 | blender | swr middle | (-6.3, 2.9, 0) A-frame beside right post y=2.8 | freestanding on floor; box resting on a step | two hinged A-frame sides, 5 steps, wood; small box on step | 0.55 x 0.7 x 1.6 | seen |
| frames_left | leaning framed panel by dark trunk | 3 | background | gh far left, swl left |base (4.78, 5.25, 0) yaw 90, leans +x to trunk_g room-side face x 4.905|lean 8.5 deg toward trunk_g; top back edge on trunk_g face at z~0.95; y span 4.975..5.525 overlaps trunk_g y 5.225..5.775 by 0.30| two silver aluminium frames with dark slate faces and one dark wooden board with canvas face, heights 0.8-1.15 | 0.55 x 0.14 x 0.95 | seen |
| frames_left_b | leaning panels behind left prop table | 4 | background | swl middle/right, gh left | base (6.84, -6.15, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall z~1.04 | four tall panels in wood frames with canvas faces, heights 0.74-1.05, outer span 0.74 | 0.75 x 0.18 x 1.05 | seen |
| frames_right_b | leaning boards right mid-wall | 3 | background | swr left-middle | base (-6.84, -2.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.09 | boards/panels | 0.75 x 0.18 x 1.1 | seen |
| frames_right | leaning panels right entrance | 3 | background | swr right, gh far right | base (-6.825, 11.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.24, top reaches x -7.010 within +/-0.02 tolerance | dark panel and boards | 0.8 x 0.18 x 1.25 | seen |
| chains_left | wall chain/padlock rail left | 1 | blender | gh left, swl left | (6.92, 4.3, 1.9) yaw 90, rail y 3.6..5.0, chains hang z 1.0..1.9 | fixed on left wall behind cape rack | iron rail, 6 chains of varying length and padlocks/rings | 1.4 x 0.06 x 0.9 | seen |
| chains_left_b | wall chain rail left entrance | 1 | blender | gh far left, vb | (6.92, 8.6, 1.75) yaw 90 | fixed on left wall above trunk stack | 6 chains and padlocks | 1.4 x 0.06 x 0.9 | seen |
| chains_right_b | wall chain/padlock rail right entrance | 1 | blender | swr right third, gh far right | (-6.92, 8.8, 1.7) yaw 90 | fixed on right wall above trunk stack | 6 chains and padlocks | 1.3 x 0.06 x 0.85 | seen |
| hooks_wall_left | wall hook rail with rings | 1 | blender | swl left, gh left | (6.88, 5.2, 1.95) yaw 90, clear of chains_left rail y 3.6..5.0 | fixed on left wall near workbench | iron rail with 4 hooks, 3-6 link chains and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_left_b | wall hook rail left entrance | 1 | blender | gh far left | (6.88, 9.45, 1.95) yaw 90 | fixed on left wall | hooks and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_right | wall hook rail right entrance | 1 | blender | swr right third | (-6.88, 8.9, 2.0) yaw -90 | fixed on right wall | hooks and rings projecting into room | 0.5 x 0.05 x 0.8 | seen |
| hoop_right | large iron hoop above right workbench | 1 | blender | swr middle, gh right | (-6.9, 4.1, 1.55), flat on right wall| flat on right wall; ring top 2.425, 0.035 clear below S04 chord bottom 2.46 | banded nested iron/brass rings 0.78 dia (two concentric bands), built in mock-up| 0.78 dia| seen |
| hoop_entrance | large iron hoop right entrance | 1 | blender | gh far right | (-6.9, 10.3, 2.15) | flat on right wall; ring top 2.425, 0.035 clear below S04 chord bottom 2.46 | iron ring 0.5 dia | 0.55 dia | seen |
| birdcage_hanging_left_entrance | hanging birdcage, left entrance | 1 | standard | gh far left, swl left | anchor (5.71, 4.75, 3.15) on a hook arm rising to the common rafter at y 4.667 (z 4.16), drop 0.69 -> dome top 2.46, bottom 1.84 | chain top -> common rafter at y 4.667; cage clears rack and shelf | brass rings, dome, 8 bars, bottom ring, hook, chain | 0.42 dia x 0.62 | seen |
| birdcage_hanging_left_mid | hanging birdcage, left mid | 1 | standard | gh left, swl middle, ev | anchor (4.84, 0.9, 4.97) on common rafter y=0.9 underside, drop 2.67 -> top 2.30, bottom 1.68 | chain top -> common rafter underside z 4.97 at (4.84, 0.9); cage clears rack and bench | same cage on chain | 0.42 dia x 0.62 | seen |
| birdcage_hanging_right | hanging birdcage, right post-line plate | 1 | standard | gh right post crop, swr middle, ev | anchor (-4.45, 2.38, 4.69) on S22 post-line plate underside via 0.35 m iron hook arm, drop 2.45 -> dome top 2.24, bottom 1.62| rope/chain top -> S22 underside; cage y max 2.59 clears post face y 2.62 by 0.03; bottom 1.62 clears the post face and is 3.1 m from the free-standing roll bundle (tallest roll top 2.04 lies outside cage x range); clear of pulley ropes (y 3.08..3.22) | same cage on chain/rope | 0.42 dia x 0.62 | seen |
| birdcage_resting | resting birdcage on dark trunk left | 1 | standard | gh far left, swl left | (5.33, 5.5, 0.95) on trunk_g top z 0.95 | base ring -> trunk_g top z 0.95; cage extends z 0.95..1.57 | same cage, no chain | 0.4 x 0.6 | seen |
| birdcage_resting_right | resting birdcage on right entrance trunk | 1 | standard | swr right third, vb | (-6.1, 9.4, 0.88) on trunk_i top z 0.88 | base ring -> trunk_i top z 0.88; extends to z 1.50; below hook rail y 8.65..9.15, clear of wall | same cage, no chain | 0.4 x 0.6 | seen |
| diamond_box | diamond-window magic box on tall stand | 1 | background | gh right stage, swr left, swl right, vb, ev | (-4.5, -9.3, 0), front faces +y | on floor beside stage front-right | dark wood box on 4-legged stand, brass-framed diamond on front, red strap | 0.5 x 0.4 x 1.5 | seen |
| side_table | side table with chest and papers | 1 | background | swr left edge, gh | (-6.55, -9.0, 0) against right wall at stage corner | on floor | dark wood table, red-brown chest with brass band, paper sheets | 0.6 x 1.2 x 0.8 | seen |
| prop_table | left second prop table | 1 | standard | gh left stage, swl middle, ev | (5.0, -5.8, 0) long axis y, clear of left post y -2.8 sight line| on floor | dark wood table, lower stretcher, small boxes toward y -5.35 and -6.25 clear of lantern base footprint (0.4 x 0.3 m at -5.8) | 0.6 x 1.4 x 0.85 | seen |
| arch_lantern | arch-top cage/lantern prop | 1 | background | swl middle/right, ev | (5.0, -5.8, 0.85) on table centre| rests on prop_table | black arch-top box, gold front panel, round ornament | 0.4 x 0.3 x 0.55 | seen |
| chair_left | wooden chair at prop table | 1 | background | swl middle | (4.1, -6.6, 0) yaw -35 facing table, clear of prop_table| on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen |
| stool_right_a | small stool by cabinet | 1 | background | swr left | (-6.15, -4.4, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| stool_right_b | small stool by right workbench | 1 | background | swr left-middle | (-5.2, -0.75, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| floor_lantern | oil lantern on floor by right post | 1 | standard | swr right third | (-6.05, 4.15, 0) | on floor by the right wall, clear of the right post silhouette from the side_right camera at y -5.0 | brass/glass oil lantern, unlit day, lit evening with a 3 W warm point outside the glass at (-5.77, 4.0, 0.3) (E12) | 0.3 x 0.3 x 0.42 | seen |
| entrance_chest_table | open chest table (merged with square box stand) | 1 set | background | gh far right | (-6.7, 4.25, 0) against right wall in hero right-edge bay, clear of ladder_right_b; measured to concept box 1160-1280+ x 425-560 (cycle-5 round-2)| on floor | wood table, open leather chest, square wood box with brass plate on the same table (merge decision Q5); visible in back view | 0.5 x 0.95 x 0.85 | seen |
| post_rope | rope coil on right post y=-2.8 | 1 | blender | swr left | (-4.59, -2.8, 1.55) | looped on hook on right post room face x=-4.62, centre 3 cm proud | 2 rope rings, iron hook and tail | 0.3 x 0.3 | seen |
| post_rope_left | rope coil and hook on left post y=-2.8 | 1 | blender | swl middle | (4.59, -2.8, 1.55) | looped on hook on left post room face x=4.62, centre 3 cm proud | rope coil, iron hook | 0.3 x 0.3 | seen |
| post_rope_left_stage | rope coil on left stage-side post y=-8.4 | 1 | blender | swl stage-left post, ev | (4.59, -8.4, 1.55) | looped on hook on left post room face x=4.62 | rope coil, iron hook | 0.3 x 0.3 x 0.5 | seen |
| post_rope_right_b | rope coil on right stage-side post y=-8.4 | 1 | blender | swr left third, in front of cabinet | (-4.59, -8.4, 1.55) | looped on hook on right post room face | rope coil, iron hook | 0.3 x 0.3 x 0.5 | seen |
| post_chain_ring_right | chain ending in large oval ring on right entrance post y=8.4 | 1 | blender | swr right third | (-4.59, 8.4, 2.55) | iron hook plate at z 2.55 on right post room face; 5 chain links down to ring centre z ~1.95 | iron hook, chain links, oval ring/weight 0.17 dia | 0.2 x 0.2 x 0.85 | seen |
| pulley_right | ceiling pulley block and ropes | 1 | background | gh right post, swr middle | anchor (-6.42, 2.86, 3.37) on the right principal rafter underside at truss y 2.8; single rope to block top z 2.41, wheel z 2.25, ropes to hook z 1.70 | rope top -> principal rafter underside; rope to block top z 2.41; block z 2.09..2.41; wheel centre z 2.25; hook z 1.70; clears post and roll bundle | wood block, wheel, iron band, rope drops and hook | 0.2 x 0.2 x 1.45 | seen |
| pier_lantern | iron lantern on left post y=2.8 | 1 | standard | swl left, ev | (4.47, 2.8, 2.55) on bracket | bracket rear plate fixed to left post aisle face x=4.62; bracket arm length 0.15 ends at hook x=4.47 directly above lantern centre (no overhang); lantern body spans x 4.33..4.61 (0.01 gap to post) | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | seen ev |
| pier_lantern_right | iron lantern on right post y=2.8 (mirror pair for evening light) | 1 | standard | owner cycle-3 evening addition (E13; not in accepted pictures) | (-4.47, 2.8, 2.55) yaw 180 on bracket | bracket plate on right post aisle face x=-4.62; arm 0.15 to hook x=-4.47; body spans -4.61..-4.33 | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | inferred ev |
| workbench_lamp | shaded brass work lamp | 1 | standard | ev right bench | (-6.05, 0.04, 0.92) on bench top in clear gap between clutter boxes | rests on workbench_right | brass arm/shade, bulb, lit evening | 0.25 x 0.25 x 0.35 | inferred ev |
| pier_lantern_left_stage | iron bracket lantern on left stage-side post y=-8.4 | 1 | standard | ev stage-left post (evening addition, not in hero concept) | (4.47, -8.4, 2.55) on left post aisle face, bracket arm 0.15 to hook x=4.47 | iron bracket on post; glass body spans z 2.33..2.61 | iron bracket, glass globe, lit in evening | 0.28 x 0.28 x 0.42 | seen ev |
| pier_lantern_right_stage | iron bracket lantern on right stage-side post y=-8.4 | 1 | standard | ev stage-right post (evening addition, not in hero concept) | (-4.47, -8.4, 2.55) on right post aisle face, bracket arm 0.15 to hook x=-4.47 | iron bracket on post; glass body spans z 2.33..2.61 | iron bracket, glass globe, lit in evening | 0.28 x 0.28 x 0.42 | seen ev |
| hanging_lantern_stage | lantern over stage apron | 1 | standard | ev centre upper | anchor (0.3, -8.4, 4.95) beam underside, drop 1.0 -> lantern z ~3.95 | hung from y=-8.4 tie beam | brass cap, glass, flame, base, chain; lit evening | 0.35 x 0.35 | seen ev |
| hanging_lantern_aisle_a | lantern left of stage centre | 1 | standard | ev left upper | anchor (1.1, -2.8, 4.95) on y=-2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung directly from y=-2.8 tie beam, no bracket | same lantern; lit evening | 0.35 x 0.35 | fixture presence seen ev; anchor inferred |
| hanging_lantern_aisle_b | lantern over audience-side aisle | 1 | standard | lighting-plan.md owner decision (not seen in ev) | anchor (-0.9, 2.8, 4.95) on y=2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung from y=2.8 tie beam | same lantern; lit evening | 0.35 x 0.35 | inferred plan |
| hanging_lantern_work | lantern toward right mid | 1 | standard | ev upper right | anchor (-2.8, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span abs(x)<3.15, drop 1.2 -> lantern z 3.75 | hangs from tie beam by chain | brass pagoda lantern, glass, lit evening | 0.35 x 0.35 x 1.55 | seen ev |
| hanging_lantern_entrance | lantern over entrance-centre aisle | 1 | standard | owner evening feedback (added practical) | anchor (0.5, 8.4, 4.95) on y=8.4 tie beam underside, drop 1.5 -> lantern z ~3.45 | hung from y=8.4 tie beam, brace-free span | same lantern; lit evening | 0.35 x 0.35 | inferred plan cycle 3 |
| door_lantern_left/right | wall lanterns by loading doors | 2 | standard | lighting-plan.md owner decision (not in pictures) | (+/-3.3, 13.86, 2.5) | wall bracket at door jambs | iron/glass lantern, lit evening | 0.26 x 0.26 x 0.4 | inferred plan |
| rope_coil_right | rope coil on crate_right_1 | 1 | blender | swr middle | (-2.8, 4.8, 0.5), on crate top | rests on crate_right_1 | rope coil and tail | 0.36 dia | seen |
| rope_coil_left | rope coil on crate_left_2 | 1 | blender | swl middle | (2.82, 2.52, 0.52), on crate top| rests on crate_left_2 | rope coil | 0.36 dia | seen |
| rope_floor_left | rope coil at left bench foot | 1 | blender | gh left, swl middle | (2.34, 2.16, 0) floor beside crate_left_2 room-side, clear of crate face by 0.11 m and bench leg| on floor | rope coil | 0.34 dia | seen |
| rope_floor_right | rope coil at cabinet foot | 1 | blender | swr left | (-5.45, -5.15, 0) | on floor | rope coil | 0.34 dia | seen |
| chains_floor_left | floor chain coil left entrance | 1 | blender | gh far left, swl left | (4.9, 6.3, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| chains_floor_right | floor chain coil right entrance | 1 | blender | swr right | (-5.5, 8.1, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| rolled_poles_left | rolled poles/canvases by left prop table | 3 | background | gh left stage, swl middle | (5.9, -7.1, 0) yaw 90, tilt_x 25: three rolls spread along y (-0.16, 0, +0.155) and lean toward left wall x 5.46| bases on floor, lean 25 deg to left wall; longest 2.4 m pole top centre x~6.91 with radius 0.085 touches wall x=7.0 at z~2.18; 2.3 and 2.2 m poles rest on the bundle 5-10 cm from wall | rolled canvases: tan canvas roll, blue canvas roll with a dark painted motif band, cream roll; rope ties at 0.7 and 1.6 m; 2.2-2.4 tall | 0.15-0.2 dia x 2.2-2.4 | seen; to add |
| tub_left | standing stave tub near left prop table | 1 | background | swl middle | (5.15, -7.35, 0) | freestanding on floor, upright | wooden stave tub, iron hoops, open top | 0.5 dia x 0.45 | seen; to add |
| chair_left_2 | second wooden chair near ladder/frames | 1 | background | swl right third | (5.75, -7.9, 0) yaw 25 | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen; to add |
| bench_jug_left | metal jug/tin on left bench top | 1 | blender | gh left bench | (3.95, 3.75, 0.92) on workbench_left top, clear of boxes| rests on workbench_left | iron/brass jug or tin canister | 0.18 dia x 0.24 | seen; to add |
| post_ladle_left | iron ladle/dipper on hook beside rope coil | 1 | blender | gh left mid post crop, swl middle | (4.59, -2.8, 1.98) on left post room face | iron hook plate on post face above rope; handle hangs down, bowl at z~1.8 | blackened iron | 0.12 x 0.12 x 0.30 | seen |
| beam_rope_left | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (2.6, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| beam_rope_right | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (-2.6, -2.8, 4.95) on y=-2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| wall_shelf_left_a_contents_p01 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.3, 0.27) | rests on or hangs from wall_shelf_left_a | trunk_red box | 0.324 x 0.3 x 0.26 | seen |
| wall_shelf_left_a_contents_p02 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.74, 0.25) | rests on or hangs from wall_shelf_left_a | leather box | 0.324 x 0.34 x 0.22 | seen |
| wall_shelf_left_a_contents_p03 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.36, 0.69) | rests on or hangs from wall_shelf_left_a | canvas box | 0.324 x 0.32 x 0.24 | seen |
| wall_shelf_left_a_contents_p04 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.8, 0.72) | rests on or hangs from wall_shelf_left_a | trunk_teal box | 0.324 x 0.28 x 0.3 | seen |
| wall_shelf_left_a_contents_p05 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.55, 1.14) | rests on or hangs from wall_shelf_left_a | wood_furn box | 0.324 x 0.36 x 0.28 | seen |
| wall_shelf_left_a_contents_p06 | box on wall_shelf_left_a | 1 | background | gh left, swl middle | (6.877, 1.66, 1.56) | rests on or hangs from wall_shelf_left_a | trunk_red box | 0.324 x 0.3 x 0.26 | seen |
| wall_shelf_left_b_contents_p01 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.44, 0.28) | rests on or hangs from wall_shelf_left_b | leather box | 0.324 x 0.3 x 0.28 | seen |
| wall_shelf_left_b_contents_p02 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.88, 0.26) | rests on or hangs from wall_shelf_left_b | trunk_red box | 0.324 x 0.34 x 0.24 | seen |
| wall_shelf_left_b_contents_p03 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.5, 0.7) | rests on or hangs from wall_shelf_left_b | wood_furn box | 0.324 x 0.32 x 0.26 | seen |
| wall_shelf_left_b_contents_p04 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.94, 0.72) | rests on or hangs from wall_shelf_left_b | canvas box | 0.324 x 0.3 x 0.3 | seen |
| wall_shelf_left_b_contents_p05 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.52, 1.12) | rests on or hangs from wall_shelf_left_b | trunk_teal box | 0.324 x 0.3 x 0.24 | seen |
| wall_shelf_left_b_contents_p06 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.96, 1.14) | rests on or hangs from wall_shelf_left_b | leather box | 0.324 x 0.34 x 0.28 | seen |
| wall_shelf_left_b_contents_p07 | box on wall_shelf_left_b | 1 | background | gh far left, swl left | (6.877, 6.8, 1.58) | rests on or hangs from wall_shelf_left_b | trunk_red box | 0.324 x 0.32 x 0.3 | seen |
| wall_shelf_right_a_contents_p01 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.06, 0.27) | rests on or hangs from wall_shelf_right_a | trunk_teal box | 0.324 x 0.32 x 0.26 | seen |
| wall_shelf_right_a_contents_p02 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.5, 0.26) | rests on or hangs from wall_shelf_right_a | wood_furn box | 0.324 x 0.3 x 0.24 | seen |
| wall_shelf_right_a_contents_p03 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.12, 0.71) | rests on or hangs from wall_shelf_right_a | trunk_red box | 0.324 x 0.3 x 0.28 | seen |
| wall_shelf_right_a_contents_p04 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.56, 0.68) | rests on or hangs from wall_shelf_right_a | leather box | 0.324 x 0.34 x 0.22 | seen |
| wall_shelf_right_a_contents_p05 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.42, 1.14) | rests on or hangs from wall_shelf_right_a | canvas box | 0.324 x 0.36 x 0.28 | seen |
| wall_shelf_right_a_contents_p06 | box on wall_shelf_right_a | 1 | background | swr right third, gh right | (-6.877, -4.36, 1.56) | rests on or hangs from wall_shelf_right_a | wood_furn box | 0.324 x 0.3 x 0.26 | seen |
| workbench_left_top_clutter_p01 | box on workbench_left | 1 | standard | gh left bench, swl middle | (3.77, 2.42, 1.03) | rests on or hangs from workbench_left | trunk_red box | 0.45 x 0.5 x 0.22 | seen |
| workbench_left_top_clutter_p02 | box on workbench_left | 1 | standard | gh left bench, swl middle | (3.64, 3.43, 1.01) | rests on or hangs from workbench_left | wood_furn box | 0.4 x 0.52 x 0.18 | seen |
| workbench_left_top_clutter_p03 | box on workbench_left | 1 | standard | gh left bench, swl middle | (3.84, 3.82, 0.99) | rests on or hangs from workbench_left | leather box | 0.32 x 0.28 x 0.14 | seen |
| workbench_left_top_clutter_p04 | box on workbench_left | 1 | standard | gh left bench, swl middle | (3.72, 2.95, 0.95) | rests on or hangs from workbench_left | canvas box | 0.32 x 0.32 x 0.06 | seen |
| workbench_left_top_clutter_p05 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.5, 3.72, 1.02) | rests on or hangs from workbench_left | brass cyl | 0.07 x 0.07 x 0.2 | seen |
| workbench_left_top_clutter_p06 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.56, 3.82, 0.995) | rests on or hangs from workbench_left | iron cyl | 0.056 x 0.056 x 0.15 | seen |
| workbench_left_top_clutter_p07 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.92, 2.88, 1.0) | rests on or hangs from workbench_left | trunk_teal cyl | 0.18 x 0.18 x 0.16 | seen |
| workbench_left_top_clutter_p08 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.54, 2.9, 1.01) | rests on or hangs from workbench_left | brass cyl | 0.08 x 0.08 x 0.18 | seen |
| workbench_left_top_clutter_p09 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.98, 3.2, 0.98) | rests on or hangs from workbench_left | brass cyl | 0.09 x 0.09 x 0.12 | seen |
| workbench_left_top_clutter_p10 | cylinder on workbench_left | 1 | standard | gh left bench, swl middle | (3.97, 3.36, 0.975) | rests on or hangs from workbench_left | leather cyl | 0.08 x 0.08 x 0.11 | seen |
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
| vanishing_cabinet_curios_p01 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.38, 0.76) | rests on or hangs from vanishing_cabinet | brass box | 0.2 x 0.14 x 0.24 | seen |
| vanishing_cabinet_curios_p02 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.6, 0.73) | rests on or hangs from vanishing_cabinet | trunk_teal box | 0.16 x 0.14 x 0.18 | seen |
| vanishing_cabinet_curios_p03 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.82, 0.77) | rests on or hangs from vanishing_cabinet | wood_furn box | 0.18 x 0.14 x 0.26 | seen |
| vanishing_cabinet_curios_p04 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.38, 1.22) | rests on or hangs from vanishing_cabinet | trunk_teal box | 0.18 x 0.14 x 0.2 | seen |
| vanishing_cabinet_curios_p05 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.62, 1.2) | rests on or hangs from vanishing_cabinet | brass box | 0.22 x 0.14 x 0.16 | seen |
| vanishing_cabinet_curios_p06 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.84, 1.23) | rests on or hangs from vanishing_cabinet | wood_furn box | 0.14 x 0.14 x 0.22 | seen |
| vanishing_cabinet_curios_p07 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.45, 1.72) | rests on or hangs from vanishing_cabinet | brass box | 0.2 x 0.14 x 0.24 | seen |
| vanishing_cabinet_curios_p08 | box on vanishing_cabinet | 1 | background | gh right, swr left | (-6.52, -5.78, 1.7) | rests on or hangs from vanishing_cabinet | trunk_teal box | 0.16 x 0.14 x 0.2 | seen |
| prop_table_boxes_p01 | box on prop_table | 1 | background | swl middle/right | (5.02, -5.35, 0.94) | rests on or hangs from prop_table | trunk_red box | 0.3 x 0.28 x 0.18 | seen |
| prop_table_boxes_p02 | box on prop_table | 1 | background | swl middle/right | (5.04, -6.25, 0.92) | rests on or hangs from prop_table | leather box | 0.26 x 0.24 x 0.14 | seen |
| entrance_chest_contents_p01 | box on entrance_chest_table | 1 | background | gh far right, vb | (-6.68, 4.07, 1.08) | rests on or hangs from entrance_chest_table | paper box | 0.3 x 0.34 x 0.1 | seen |
| entrance_chest_contents_p02 | box on entrance_chest_table | 1 | background | gh far right, vb | (-6.68, 4.05, 1.13) | rests on or hangs from entrance_chest_table | leather box | 0.26 x 0.3 x 0.06 | seen |
| entrance_chest_contents_p03 | box on entrance_chest_table | 1 | background | gh far right, vb | (-6.66, 4.03, 1.19) | rests on or hangs from entrance_chest_table | brass box | 0.14 x 0.16 x 0.08 | seen |
| hook_rail_chains_left_a_pieces_p01 | hanging chain strand with ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.02, 1.66) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.48 | seen |
| hook_rail_chains_left_a_pieces_p02 | hanging chain strand with brass padlock on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.092, 1.61) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_left_a_pieces_p03 | hanging chain strand with ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.164, 1.64) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.52 | seen |
| hook_rail_chains_left_a_pieces_p04 | hanging chain strand with brass padlock on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.236, 1.58) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.64 | seen |
| hook_rail_chains_left_a_pieces_p05 | hanging chain strand with brass padlock on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.308, 1.625) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.55 | seen |
| hook_rail_chains_left_a_pieces_p06 | hanging chain strand with ring on hooks_wall_left | 1 | blender | gh left, swl middle | (6.76, 5.38, 1.69) | rests on or hangs from hooks_wall_left | iron chain | 0.08 x 0.08 x 0.42 | seen |
| hook_rail_chains_left_b_pieces_p01 | hanging chain strand with ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.27, 1.69) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.42 | seen |
| hook_rail_chains_left_b_pieces_p02 | hanging chain strand with brass padlock on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.342, 1.625) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.55 | seen |
| hook_rail_chains_left_b_pieces_p03 | hanging chain strand with brass padlock on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.414, 1.6) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.6 | seen |
| hook_rail_chains_left_b_pieces_p04 | hanging chain strand with ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.486, 1.675) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.45 | seen |
| hook_rail_chains_left_b_pieces_p05 | hanging chain strand with brass padlock on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.558, 1.61) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_left_b_pieces_p06 | hanging chain strand with ring on hooks_wall_left_b | 1 | blender | gh far left, vb | (6.76, 9.63, 1.65) | rests on or hangs from hooks_wall_left_b | iron chain | 0.08 x 0.08 x 0.5 | seen |
| hook_rail_chains_right_b_pieces_p01 | hanging chain strand with ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 9.08, 1.7) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.5 | seen |
| hook_rail_chains_right_b_pieces_p02 | hanging chain strand with brass padlock on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 9.008, 1.64) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.62 | seen |
| hook_rail_chains_right_b_pieces_p03 | hanging chain strand with ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.936, 1.725) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.45 | seen |
| hook_rail_chains_right_b_pieces_p04 | hanging chain strand with brass padlock on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.864, 1.66) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.58 | seen |
| hook_rail_chains_right_b_pieces_p05 | hanging chain strand with ring on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.792, 1.69) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.52 | seen |
| hook_rail_chains_right_b_pieces_p06 | hanging chain strand with brass padlock on hooks_wall_right | 1 | blender | swr right third, gh far right | (-6.76, 8.72, 1.75) | rests on or hangs from hooks_wall_right | iron chain | 0.08 x 0.08 x 0.4 | seen |
| truss_joint_straps_p01 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p02 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p03 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p04 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p05 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p06 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p07 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -14.0, 0) on shell_trusses truss line y -14.0 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p08 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p09 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p10 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p11 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p12 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p13 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p14 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -8.4, 0) on shell_trusses truss line y -8.4 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p15 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p16 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p17 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p18 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p19 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p20 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, -2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p21 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, -2.8, 0) on shell_trusses truss line y -2.8 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p22 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p23 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p24 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p25 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p26 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p27 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 2.8, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p28 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, 2.8, 0) on shell_trusses truss line y 2.8 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p29 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p30 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p31 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p32 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p33 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p34 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 8.4, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p35 | vertical strap over the king post, 3 bolts | 1 | shell | gh roof crops, swl/swr top | (0, 8.4, 0) on shell_trusses truss line y 8.4 | fixed to shell_trusses | iron strap | 0.14 x 0.1 x 1.55 | seen |
| truss_joint_straps_p36 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
| truss_joint_straps_p37 | wrap strap and L-bracket at post head, 4 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.45 x 0.36 x 0.52 | seen |
| truss_joint_straps_p38 | studded strap over the S22 plate, 2 bolts | 1 | shell | gh roof crops, swl/swr top | (-4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.14 x 0.12 x 0.42 | seen |
| truss_joint_straps_p39 | diagonal studded tie-end strap, 6 bolts | 1 | shell | gh roof crops, swl/swr top | (4.8, 14.0, 0) on shell_trusses truss line | fixed to shell_trusses | iron strap | 0.3 x 0.12 x 0.55 | seen |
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
| workbench_kettles | metal kettle/teapot on each workbench | 2 | standard | gh centre-left bench crop, view-back right bench | left kettle on workbench_left top (3.86, 3.45, 0.92); right kettle on workbench_right top | rests on workbench tops; right kettle left of lamp gap | iron/sheet-metal kettle with spout, lid knob and handle | 0.22 dia x 0.24 | seen; audit cycle 4 |
| bench_tools | hand tools laid on workbench/prop table | 2 sets (5 tools) | blender | gh centre table crop, swr middle, swl middle | left tools on workbench_left top near stage end (3.80, 2.30, 0.92); right tools on workbench_right top | rest flat on bench tops | wood/iron handles and blades | 0.12-0.22 each | seen; audit cycle 4 |
| table_beads_key | bead strand and small key/brass ornament on fortune table cloth | 2 | blender | gh right foreground table crop, ac, ev | on table cloth around (-2.0, 9.3, 0.78) and (-2.35, 9.25, 0.78) base near cards, within top radius 0.66 | rest on fortune table cloth | tiny beads on string; small brass key/ornament | 0.08-0.12 | seen; audit cycle 4 |
| cabinet_clock | small mantel/clock and books on cabinet shelves among curios | 1 | background | swr left cabinet crop | (-6.52, -5.25, 1.60) on top shelf free bay inside vanishing_cabinet| rests on cabinet shelf behind glass | small brass/wood clock case | 0.16 x 0.1 x 0.2 | seen; audit cycle 4; later card/texture |
| side_table_book | leather ledger/book on side table beside papers | 1 | background | swr left side-table crop | on side_table top (-6.5, -8.6, 0.8) base beside chest | rests on side table | leather-bound book/ledger | 0.24 x 0.18 x 0.05 | seen; audit cycle 4 |
| human_scale_figure | 1.8 m grey scale figure | 1 | mockup | none (mock-up aid only) | (2.1, -4.2, 0) | on floor | grey block figure; shown in the neutral grey light pass only, hidden in colour renders | 1.8 tall | by design |

### Pose, contact and clearance schedule

All coordinates in metres in the plan frame. Each contact is written as
`object.part -> target.part`; contact heights are computed from base, height
and lean angle.

| object | base / mount | pose (yaw / pitch / roll) | contacts and clearances |
| --- | --- | --- | --- |
| floor items (tables, floor trunks/crates, tub, stools, chairs, cabinet, prop table, side table) | underside on floor z=0 or named support | upright; yaw as listed | base underside -> floor z=0; nearest gaps to post base, wall or neighbour recorded in clusters; all inside side aisles, none in reserved aisle final x [-1.285,1.285] (base +/-1.647) |
| stage items (armchair, levitation box, spotlights) | underside -> stage top z=0.55 | upright, facing +y / aim points | armchair legs -> stage z=0.55; box trestle feet -> stage z=0.55; spotlight tripod feet -> stage z=0.55 at (+/-2.5,-10.05), feet y -10.47..-9.63 (0.03 clear of stage front edge y -9.6; 0.03 foot-edge clear of the stair upper block corner, 0.45 centre to corner), heads at z~2.0 aiming across stage at (+/-1.1,-13.0,1.45) so cone axes meet the curtain; footprint outer x +/-2.92 clears drape floor spread x +/-2.95..3.55 by 0.03 |
| fortune table set (crystal ball, 3 candlesticks, oil lantern, tarot cards) | base -> table top z=0.78 | upright / cards flat | bases -> fortune_table top z=0.78 at table centre (-2.32, 9.6) base (final x -1.81); full footprint inside top radius 0.66: crystal r 0.185; candle a r 0.271; candle b r 0.316; candle c r 0.485; lantern r 0.539+0.12=0.659; cards scatter inside radius 0.45 |
| trunk_b | underside -> trunk_a top | yaw -8, upright | trunk_b base underside -> trunk_a top z=0.55, centred (3.15, 9.0) base |
| trunk_c | underside -> trunk_b top | yaw 14, upright | trunk_c base underside -> trunk_b top z=0.81, centred (3.15, 9.0) base; top handle |
| trunk_f | underside -> trunk_e top | yaw -8, upright | base -> trunk_e top z=0.48 |
| trunk_i | underside -> trunk_h top | yaw 7, upright | base -> trunk_h top z=0.48 |
| birdcage_resting | base ring -> trunk_g top | upright, no chain | base ring underside z=0.95 -> trunk_g top z=0.95 at (5.33, 5.5); cage body local z 0..0.62, extents z 0.95..1.57 |
| birdcage_resting_right | base ring -> trunk_i top | upright, no chain | base ring underside z=0.88 -> trunk_i top z=0.88 at (-6.1, 9.4); cage body z 0.88..1.50; no chain |
| rope_coil_right / rope_coil_left | underside -> crate tops | flat | rope_coil_right -> crate_right_1 top z=0.50 at (-2.8, 4.8); rope_coil_left -> crate_left_2 top z=0.52 at (2.82, 2.52) |
| arch_lantern | base -> prop_table top | upright | base underside -> prop_table top z=0.85 at (5.0, -5.8), clear of boxes |
| workbench_lamp | base -> workbench_right top | upright, arm toward +y | base underside -> right bench top z=0.92 at (-6.05, 0.04), in free gap local y -0.33..0.005 (base diameter 0.18); shade over bench, clear of boxes |
| bench_jug_left | base -> workbench_left top | upright | base underside -> left bench top z=0.92 at (3.95, 3.75), clear of boxes/chain coil |
| ladder_left | rail feet -> floor; both top rail ends -> left wall | yaw 90, lean 10 deg toward +x | feet -> floor z=0 at (6.537, -4.55); top ends -> wall x=7.0 z~2.41 at y -4.76/-4.34; width along wall; outermost face reaches x=7.0 flush; top 0.04 below S04 plate bottom 2.46 |
| backdrops_bundle | roll bases -> floor; two rope cords bind rolls | roll bases on floor x -4.423..-3.145 base, y 5.78..6.02 at the bases, leaning +y to 6.14 at the tallest roll top; upright rolls tied by cords at z 1.2 and 1.6; free-standing tied bundle; master ruling: golden-hour hero governs over side views | yaw 0, upright, base centre (-3.78, 5.9), 6 rolls radii 0.09-0.12, heights 1.80-2.04, slight y stagger 0.03 per roll, two rope cords |
| frames_left | bottom edges -> floor; top back edge -> trunk_g room-side face | yaw 90, leans +x toward trunk_g, base datum (4.78, 5.25), top contact on trunk_g face x 4.905 at z~0.95 |
| frames_left_b | same | yaw 90, lean 8.5 deg toward +x, base (6.84, -6.15) | top edge -> wall z~1.04 across y -6.15 +/-0.375; tolerance +/-0.02 |
| frames_right_b | bottom edges -> floor; top edges -> right wall | yaw -90, lean 8.5 deg toward -x, base (-6.84, -2.2) | top edge -> wall x=-7.0 z~1.09 across y -2.2 +/-0.375; tolerance +/-0.02 |
| frames_right | same | yaw -90, lean 8.5 deg toward -x, base (-6.825, 11.2) | top edge -> wall x=-7.0 z~1.24 across y 11.2 +/-0.4; top reaches x -7.010, within +/-0.02 tolerance |
| rolled_poles_left | bases -> floor; outer poles -> left wall | yaw 90, tilt_x 25 deg toward wall (+x), base (5.90, -7.1) | pole bases z 0 on floor, spread along y at local x -0.16/0/+0.155 -> world y -7.26/-7.10/-6.945; longest pole top centre x 6.914 + radius 0.085 = 6.999 -> wall x 7.0 at z 2.18 |
| ladder_right / ladder_right_b | four feet -> floor | A-frame open, upright, yaw 0 | feet -> floor; box underside -> step top; no wall contact; clear of stool/frames/post base |
| wall shelves left_a/left_b/right_a | base -> floor; back panel -> brick wall | back panel face at x=+/-7.0 (positions 6.985/-6.985), unit occupies 6.55..7.0 / -7.0..-6.55 | back panel -> wall x=+/-7.0 flush; base -> floor z=0; contents rest on shelf boards; left_a front x 6.55 clears bench back 6.375 by 0.175 |
| wall rails chains/hooks and hoops | mounting plates/pegs -> brick wall face | flat on wall plane | rails stand 0.06-0.10 proud of wall on iron pegs/brackets whose rear plates -> wall x=+/-7.0; rail tops <=2.4 clear below S04 chord bottom 2.46; hoops on wall pegs 0.075 proud, ring plane in wall plane, centre z 2.15, top 2.425 (0.035 clear below S04 chord bottom 2.46); chains/rings hang vertical from rail hooks; no part buried in brick |
| hanging birdcages (3) | chain top -> carrying member | vertical hang | left entrance anchor (5.71, 4.75, 3.15) -> common-rafter hook arm at y 4.667, drop 0.69; left mid anchor (4.84, 0.9, 4.97) -> common rafter y 0.9, drop 2.67; right anchor (-4.45, 2.38, 4.69) -> 0.35 m hook arm to S22 post-line plate, drop 2.45 |
| hanging lanterns (5) | chain top -> tie beam underside z=4.95 | vertical hang | (0.3,-8.4) drop 1.0; (1.1,-2.8) drop 0.8; (-0.9,2.8) drop 0.8; (-2.8,2.8) drop 1.2; (0.5,8.4) drop 1.5; lantern cap ring -> chain bottom z=4.95-drop; clear of posts/braces, aisle_b drop zone declared |
| pulley_right | rope top -> principal rafter underside at truss y 2.8 | hangs vertical at (-6.42, 2.86) | rope top -> rafter underside (-6.42,2.86,3.37); rope to block top z 2.41; block z 2.09..2.41, wheel centre z 2.25; ropes to hook z 1.70 |
| pier_lantern | bracket end -> left post face | upright on bracket | bracket rear plate -> post aisle face x=4.62 at z~2.7; bracket arm length 0.15 ends at hook x=4.47 directly above lantern centre; lantern centre (4.47, 2.8, 2.55), body spans 4.33..4.61 (0.01 clear of post); top ring -> bracket hook z~2.75 |
| post_rope / post_rope_left and dressing coils, ladle, chain-ring | hook plates -> post room face x=+/-4.62 | flat on post face, hang vertical | rope loop centres 3 cm proud at x +/-4.59, z 1.55 on posts: right y=-2.8, left y=-2.8, left y=-8.4, right y=-8.4; ladle hook at left y=-2.8, z 1.98 beside the rope; chain-ring assembly on right y=8.4 hook z 2.55, 5 links to oval ring centre z ~1.95; pier_lantern_right bracket on right post aisle face x=-4.62 at z 2.55, body spans -4.61..-4.33 |
| door lanterns | bracket plate -> entrance wall inner face | upright bracket | plate -> wall y=14.0 at x=+/-3.3, z 2.5; lantern hangs at y=13.86 clear of doors |
| floor clutter (rope coils, chain piles) | underside -> floor | flat/coiled | base -> floor z=0; clear of post bases and reserved aisle (left min x 4.69, right max x -5.29) |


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
  floor clutter, post at 2.8 with floor lantern and pulley; backdrops upright tied bundle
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
  rope coil at foot; hanging cage hanging_left_mid and post_rope_left at -2.8 post; bench_jug_left on left
  bench top. Order: rack > workbench > shelf/wall; post lap hides shelf edge;
  cape rack hides wall rail behind.
- Left stage-left bay (y -8.4 to -2.8): prop table with arch lantern at
  centre, chair aisle side, frames_left_b behind, ladder_left leaning wall,
  crate_left_2 with rope coil, rolled poles leaning wall at stage end, tub
  near them, crate_stage_left near corner, chair_left_2 at 5.75,-7.9 near frames;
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
| A2 | sky fill | world sky through roof windows | outside above, diffuse | weak cool fill (world colour (0.52,0.68,0.95) at strength 1.8 in mock-up) | pale blue-white ~8000K | no direct crisp shadow | soft lift in upper roof, trusses and far corners; outside glass reads bright pale blue-white; no constant interior ambient |
| A3 | afternoon bounce fill | 4 wide spot lights | three at base (-3.2, y -4.5/0.5/5.5, 1.2) aimed at the left bench and shelf front (3.4, y, 0.6), 64 deg cone, 280/280/110 W (the entrance-bay spot trimmed to stop washing the back view); a fourth at (-3.2, 6.2, 1.2) aimed at the left foreground floor (5.5, 6.7, 0.0), 29 deg cone, 1045 W from a small 0.06 radius source (sharper shadows inside the pool; the cone blend sets the pool edge), forming the left floor sun pool, cool neutral (0.75,0.88,1.0) | soft, medium | cool neutral blue-shifted | soft | lifts the left bench, shelf and floor edge as bounced sunlight from the sunlit right-hand floor without washing the wall; aims to bring the back-view mean down to within about +20 per cent while keeping side_left within 10 per cent of its concept |
| A4 | all practicals | off | - | 0 | - | - | flames/lenses/lanterns dark; stage spots dark |

Mist/dust: faint dust haze only in the sun beams from roof windows; no haze
in dark areas. Dark gaps: left mid stage bay, ceiling corners, behind stage
curtain wings, under benches. Reflection: glints on brass/lantern glass,
crystal ball, cabinet glass from window/sky only.

### Evening state (ev)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | low sunset | directional sun | low from -x (hero-right) through right roof-slope windows toward +x/+y, grazing | parallel, weak (0.35 in mock-up) | deep orange ~2000-2500K | yes, thin dim long shafts and narrow patches | dim amber shaft near stage/upper roof and narrow floor/wall patch; matched ev; much weaker than afternoon |
| E2 | sky dusk | world sky through windows | outside, dim | dim blue dusk world fill: colour (0.06,0.11,0.34) at strength 0.20 in mock-up | deep blue ~10000K+ | no crisp shadow | blue window panes and faint blue lift on gable/roof edge; ev | E17 adds 10 cool sky-fill points inside the roof-window band at 54 W each (a physical window source, separate from the dim world fill) |
| E3 | stage spotlights left/right | spot on tripods | tripods (+/-3.15,-10.05,0.55), light points at (+/-2.95,-10.33,1.97), 0.35 m along each aim from the fixture heads at (+/-3.15,-10.05,2.20), fixture aim (+/-1.3,-8.2,1.6) turns each lens to the stage front and hero camera, beam target from the registry (+/-1.1,-13.0,1.45) so the cone axes meet the curtain inside x +/-1.2; ~820 W each in mock-up, warm (0.95,1.0,0.45) | narrow cone ~24 deg, strong warm (relative 1.0), casts sharp shadows | warm ~3000K | yes, crisp prop shadows on curtain/stage | two visible cones on red curtain, armchair and levitation box, warm rim on brass bodies; ev |
| E4 | truss-hung lanterns (5: 3 seen, 1 aisle_b inferred plan, 1 entrance owner addition E14) | point/wide spot | stage apron (0.3,-8.4,~3.95), left of stage centre (1.1,-2.8,~4.15), right mid (-2.8,2.8,~3.75), entrance-centre (0.5,8.4,~3.45), aisle_b (-0.9,2.8,~4.15) | ~wide downward cone/point, stage 15, work 14, entrance 9 W points below the lantern body; aisle_a and aisle_b are downward 46 deg floor-pool spots aimed at (0.6,-3.6,0) at 200 W and (-0.28,3.5,0) at 240 W, shadows yes soft | warm ~2700K | soft | round pools on floor/stage apron, bench side and entrance aisle; three chain-hung lanterns seen in ev plus E5/E14 additions |
| E5 | fourth truss lantern (lighting plan) | point/wide spot | (-0.9, 2.8, ~4.15) | medium warm (relative 0.35), downward 46 deg floor-pool spot at 240 W in mock-up aimed at (-0.28, 3.5, 0) | warm ~2700K | soft | inferred from lighting-plan.md; not visible lit in ev |
| E6 | table candles x3 + table lantern | points (flames) | on fortune table at z ~1.2 (candles), lantern glass z ~0.95 | tiny points (relative 0.04 each candles, 0.12 lantern); 5 W candles, 1.2 W lantern in mock-up | ~1850K candles, ~2400K lantern | small soft/tight shadows | bright specular sparkle on crystal ball, glass cards, tablecloth and brass; ev |
| E7 | workbench lamp | point/desk lamp | above right workbench: warm point at (-6.05, 0.24, 0.88), 19 cm below the bulb and shade rim (shade bottom 1.08), in the clear bay between bench clutter boxes, ~4 W in mock-up | small-medium (relative 0.25) | warm white ~2800K | yes | local pool on bench clutter, boxes and bottles, cabinet side; bench clutter clear under the shade; ev |
| E8 | pier lantern | point | left post y=2.8 (4.08,2.72,2.45) | wide point (relative 0.3), 19 W in mock-up | warm ~2700K | soft | warm pool on cape rack, hats, wall behind; ev |
| E9 | door lanterns left/right | point/wall lantern | fixture (+/-3.3,13.86,2.5); point light 0.5 m in front (+/-3.3,13.35,2.45) | medium (relative 0.2 each), 5 W in mock-up | warm ~2700K | soft | pools on loading doors and entrance wall; inferred from lighting-plan.md, not in pictures |
| E10 | fixtures glow | emissive surfaces | flames, bulbs, lantern glass, spot lenses | emissive strength as source | as above | no | visible bright points and glows at each fixture; ev |
| E11 | bounce and mist | diffuse bounce from pools | reflecting off floor/curtain/props | low relative | warm | soft | warm bounce on nearby surfaces only; dust haze only in sunset shafts and spotlight cones; dark gaps between every pool; ev |
| E12 | floor lantern by right post | point | (-5.77, 4.0, 0.3) just outside the floor lantern glass | small warm (relative ~0.08), 3 W in mock-up | warm ~2400K | soft | small warm pool on floor and wall base by the right post, clear of the post silhouette from the side_right camera (light 0.3 m into the room); lantern glass glows; swr |
| E13 | right-post bracket lantern (owner addition, not in accepted pictures) | point | (-4.08, 2.72, 2.45) on right post y=2.8, mirror of E8 | wide point, 5 W in mock-up | warm ~2700K | soft | warm pool on right workbench side, backdrops and aisle; fixture mesh pier_lantern_right inside frame |
| E14 | entrance tie-beam lantern (owner addition) | point | (0.5, 8.4, 4.95 - 1.5 - 0.68 = 2.77) just below the lantern body hung from y=8.4 tie beam, drop 1.5 | medium, 9 W in mock-up | warm ~2700K | soft | centre/entrance floor pool; lantern z ~3.45 inside hero frame top |
| E15 | left stage-side post bracket lantern (owner addition, not in accepted pictures) | point | (3.70, -8.48, 2.37) on left post y=-8.4 | wide point, 14 W in mock-up | warm ~2700K | soft | warm pool on stage-left flank, cabinet side and rear shelves; lights the back of the hall |
| E16 | right stage-side post bracket lantern (owner addition, not in accepted pictures) | point | (-4.08, -8.48, 2.45) on right post y=-8.4 | wide point, 5 W in mock-up | warm ~2700K | soft | warm pool on side table, trunks and right rear wall |
| E17 | evening sky fill through roof windows | 10 point fills, 54 W cool blue (0.34,0.55,1.0) inside the roof-window band at each bay-centre window (±4.37, y -11.2/-5.6/0/5.6/11.2, 5.5), 0.15 m under the roof plane | no emission mesh; represents sky light entering the windows | cool ~9000 K | soft | cool shafts from the roof windows; the dim blue world fill is E2 |
| E18 | evening bounce fill on the left bench and shelf | point, soft radius 0.35 | base (4.8, 2.4, 1.1), in the aisle in front of the left workbench and shelf | 11 W cool neutral (0.72,0.86,1.0) in mock-up | cool neutral blue-shifted | soft | lifts the left bench, shelf front and trunks as bounced lantern light from the aisle floor pools; measured evening hero channel mean +2.7 per cent against concept (left half -3.9 per cent, right half +9.2 per cent), red-to-blue 1.74 exact |

No constant interior ambient besides the dim dusk sky world fill (E2); E1 minimal; outside through glass in
ev reads deep blue dusk. Mock-up exposure: afternoon 3.05 EV, evening 1.86 EV (AgX Punchy).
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
0. Envelope: low brick side walls top/eaves 2.91 m, post heads 5.2 m, tie
   beams post-to-post. Final frame after x compression S=0.78: 10.92 m wide,
   walls +/-5.46, posts +/-3.744, roof pitch 53.2 deg, slope 9.108 m.
1. Roof windows: built as 15 single round-arched lights per slope (3 per
   bay, 1.34 m wide x 1.93 m along slope, 3x3 panes, 2+2 iron bars) with
   sills on the S22 top chord.
2. Entrance chest table sits outside our earlier 18 mm hero camera frame though
   visible in gh far right; keep at right wall y 12.25 (back view) or move
   hall-ward and adjust cluster? (Current: keep; record.)
3. Braces: upgrade to taller curved Y branches, or accept straight stand-ins
   for flat pass? (Current: straight; record.)
4. Fourth truss-hung lantern is from lighting-plan.md, not ev-a2; keep it or
   use only the three seen lanterns? (Current: keep as inferred plan.)
5. Entrance chest table is a merge of an open chest table and a separate
   square box on a stand; split into two separate items or accept merge?
   (Current: accept merge; record.)
6. Backdrops crate target moves to room side base (-4.15, 2.05), final x -3.53; confirm it
   stays outside reserved aisle final x [-1.285,1.285] and clear of post base. (Current: yes.)
7. Representation tiers for distant/small props (roof-frame straps, shelf
   contents, small jars, wall hardware) are decided after the census: keep
   their rows and choose mesh, instanced copy, card or baked texture at the
   materials stage; confirm the planned background/card treatment.

Other decisions: diamond box faces +y (hero view), gables plain brick,
entrance door fixed/closed.

## 9. Provenance

| Plan id / group | Picture(s) and region | Mock-up registry id | Model id |
| --- | --- | --- | --- |
| S01-S03 floor and brick walls | all views | shell_floor, shell_walls | shell |
| S04 wall plates | gh left/right wall top, swl, swr | shell_trusses | shell |
| S05-S06 posts+braces | gh left/right, swl, swr | shell_trusses | shell |
| S07-S14 trusses/purlins/rafters | gh top, swl top, swr top, vb | shell_trusses | shell |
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
| right entrance cluster | swr right, gh far right, vb | crate_right_2, trunk_h/i, suitcase_b, frames_right, ladder_right, chains_floor_right, chains_right_b, hooks_wall_right, hoop_entrance, entrance_chest_table, birdcage_resting_right | standard/background |
| truss/aisle lanterns | ev for stage/aisle_a/work; lighting-plan for aisle_b | hanging_lantern_stage/aisle_a/aisle_b/work | standard |
| door lanterns | lighting-plan.md (inferred) | door_lantern_left/right | standard |
| floor/wall clutter | gh/swl/swr/ev | rope_floor_left/right, rope_coil_left/right, chains_floor_left/right, hooks_wall_left(_b), chains_left(_b), chains_right_b, post_rope_left | blender |
| cycle-3 post and beam dressing | gh post/beam crops, swl, swr, ev | post_rope, post_rope_left, post_rope_left_stage, post_rope_right_b, post_ladle_left, post_chain_ring_right, beam_rope_left/right, pier_lantern, pier_lantern_right, hanging_lantern_entrance | blender/standard |
| cycle-4 evening post lanterns (owner addition) | owner cycle-4 evening brightness feedback | pier_lantern_left_stage, pier_lantern_right_stage | standard |
| cycle-3 hanging and resting cages | gh left/right post crops, swl, swr, ev | birdcage_hanging_left_entrance/left_mid/right, birdcage_resting, birdcage_resting_right | standard |
| cycle-3 cluster inventories (card/texture later) | swl/swr/gh shelf, bench, cabinet crops | wall_shelf_left_a/b/right_a_contents, workbench_left/right_top_clutter, workbench_left/right_lower_contents, vanishing_cabinet_curios, prop_table_boxes, entrance_chest_contents, hook_rail_chains_*_pieces, truss_joint_straps | background/card-texture/shell |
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
curios, prop table boxes, entrance chest contents, hook-rail chains) still
each has its own registry item and plan row.


## Item box check — audit snapshot at the earlier 28 mm camera (1280x720, tolerance 25 px)

This table is the cycle-5 audit snapshot at the earlier 28 mm / eye 1.65 m camera; the fitted 24 mm camera residuals are in the projection table above.

From audit-cycle5/hero-audit.md section 6 (snapshot before the crate_right_1 move to base (-2.8, 4.8), which is expected to clear its +49/+82 px residual). Every FAIL row is an open cycle-5 round-2 blocker until re-projected and re-measured.

| Item | Concept box (l,t,r,b) | Projected box / centre | Residual (l,t,r,b) px | Verdict |
| --- | --- | --- | --- | --- |
| trunk stack a/b/c | (0–195, 536–720 cut) | (-10–185, 518–810 cut) | top -18 | pass |
| suitcase_a upright | (141–238, 639–720) | (134–239, 629–810) | top -10 | pass |
| cape_rack | (198–292, 362–648) | (169–317, 363–627) | -25…+25; width 94 vs 148 | pass but wide (H-33) |
| workbench_left | (310–424, 452–586) | (293–418, 461–575) | -17,-9,-6,-11 | pass |
| crate_left_3 | (296–346, 552–601) | (233–301, 525–584) | -63,-55,-45,-17 | FAIL — move right/toward stage (H-12, note below) |
| crate_left_2 + rope coil | crate (413–466, 506–548); coil (421–456, 494–503) | crate (368–405, 460–490); coil (376–397, 454–462) | +45…+61 x, +46…+58 y | FAIL H-08 |
| crate_right_1 + rope coil | crate (865–965, 529–607); coil (873–941, 519–560) | crate (863–977, 578–689); coil (887–951, 564–594) | crate top +49, bottom +82; coil top +45 | FAIL H-07 |
| birdcage_hanging_left_entrance | (104–155, 303–374) | (100–150, 305–376) | ≤ 4 | pass |
| birdcage_hanging_left_mid | (325–362, 341–395) | body (≈330–352, 346–395) | ≤ 5 | pass (anchor H-27) |
| birdcage_hanging_right | (950–991, 351–390) | (≈965–990, 246–302) | top -105, bottom -88 | FAIL H-01 |
| post_rope_left | (381–400, 372–426) | (411–430, 385–404) | +30 x, +13/-22 y | borderline pass H-28 |
| post_ladle_left | (365–376, 374–417) | (417–424, 359–378) | -50 x, -15/-39 y | FAIL/borderline H-28 |
| arch_lantern | (416–442, 407–447) | (408–428, 411–440) | -10,+4,-14,-7 | pass |
| prop_table | (413–461, 447–520) | (396–437, 438–487) | -17,-9,-24,-33 | pass |
| chair_left | (471–505, 452–507) | (441–470, 432–482) | +30,+25,+20,+25 | pass/border H-36 |
| rolled_poles_left | (444–469, 383–499) | (405–428, 361–479) | +30,+20 | pass/border H-36 |
| diamond_box | (763–806, 431–466) | (784–804, 404–471) | +10,-35 | pass |
| side_table | (807–852, 463–520) | (851–884, 435–473) | +44,-28,+32,-47 | border H-36 |
| vanishing_cabinet | (832–906, 365–518) | (881–918, 376–487) | left **+49**, width 37 vs 74 | FAIL H-09 |
| backdrops_bundle (new pos) | (958–1096, 346–611) | (≈990–1074, 349–575) | -32,+3,+22,-36 | pass (text H-23) |
| workbench_right | (898–993, 481–532) | (942–1053, 449–534) | +44,-32,**+60**,+2 | FAIL H-10 |
| wall_shelf_right_a | (941–988, 395–452 visible, lower hidden) | centre (944, 428), top 367 | -21, -28 top | pass |
| ladder_right_b | (1129–1190, 372–~500) | centre (1105, 478); top (1104, 402) | **-55…-68 x**, +27…+58 y | FAIL H-04 |
| hoop_right | (1176–1240, 367–452) | centre (1212, 344) | +5 x, **-66 y**; size 0.55 vs 0.8 | FAIL H-05 |
| entrance_chest_table | table (1160–1280+, 425–560) | top (1235, 490), base (1237, 589) | +15/+17 x, +20/+44 y | pass; merge FAIL H-06 |
| box_on_stand (M-02) | (1090–1158, 436–533) | no row | n/a | MISSING H-06 |
| fortune table / ball | ball centre (1135, 565) | ball centre (1143, 570) | +8,+5 | pass |
| candlestick a (left-front) | base (1041, 590) | (1059, 576) | +18,-14 | pass |
| candlestick c (left-back) | (1072, 590) | (1123, 587) | +51,-3 | border H-24 |
| candlestick b (right-back) | (1189, 590) | (1190, 584) | +1,-6 | pass |
| table_lantern | (1236, 570) | (1167, 568) | **-69**,-2 | FAIL H-24 |
| frames_right_b | (1038–1085, 370–500) and (811–838, 381–470) | (968–994, 432–506) | **+156** | FAIL H-03 |
| pulley_right | (1062–1085, 306–378) | anchor (1030, 270), block (1032, 355), hook (1032, 393) | **-43/-45 x**, y good | FAIL/edge H-02 |
| wallshelf_left_a | (120–207, ≈390–545) | centre (181, 452) | +18 centre; length 1.2 vs ≈2.0 m | H-21 |
| post_rope_left_stage | (468–485, 385–416) | (470–483, 379–402) | ≤ 14 | pass |

## Exact child inventory: left side (x positive)

### 1. Supports and zones in scope (placement census)

| support / zone | in-scope extent | pieces standing, hanging or leaning on it | empty / clear places | source |
| --- | --- | --- | --- | --- |
| left brick wall, entrance bay (y 5.5 to 14) | wall face final x 5.46, z 0..2.91, brick with lime mortar; S25 pilasters at truss lines | entrance hook/chain rail (6 hooks, 5 loaded), wall shelf_b (steel, 4 boards, 11 pieces on/beside it), leaning wooden wall frame behind trunk_d | brick strip left of entrance rail is cut by the gh frame edge | gh_G, gh_H, gh_AD, gh_V, gh_I, swl_G, swl_BJ |
| left brick wall, mid bay (y -2.8 to 5.5) | same wall face | mid hook/chain rail (8 hooks, 8 loaded; hidden behind cape rack in gh), wall lantern on hook above shelf_a (swl), wall shelf_a (steel, 4 boards, 11 visible pieces), leaning plank right of shelf_a | brick strips between rail and lantern; brick above rails clear to S04 plate bottom z 2.46 | swl_H, swl_M, swl_U, swl_V, swl_W, gh_M, gh_AG |
| left brick wall, stage bay (y -8.4 to -2.8) | same wall face, S21 wall recess behind stage-left post, S25 pilaster | leaning frames_left_b group (4 panels), ladder_left, shorter leaning ladder, leaning easel rails at post y = -8.4, rolled poles group (3) | wall area above z 2.0 plain brick | swl_P, swl_N, swl_AC, swl_S, swl_O, gh_S, gh_T |
| inboard posts, left row | 3 posts in scope: y 2.8, y -2.8, y -8.4; final x 3.744, 0.281 (x) x 0.36 (y), base block 0.39 x 0.5 x 0.16 | post y 2.8: pier lantern on bracket (ev only); post y -2.8: iron ladle + rope hank on peg; post y -8.4: pale rope hank on peg, leaning easel rails, slatted crate at foot | post y 2.8 plain in gh/ac/swl (no lantern visible there in gh) | gh_P, gh_Z, swl_T, ev_AM, ev_AO, swl_O, swl_AC |
| overhead beams in scope | S22 blocked post-line girder above left row, S22 post-line plate, common rafter y 0.9, y 2.8 tie beam | birdcage_hanging_left_entrance (bent wire hook over beam), birdcage_hanging_left_mid (chain on rafter y 0.9), beam_rope_left (y 2.8 tie, plan), ev truss-hung lanterns left of centre | remaining spans plain timber | gh_BC, gh_Z, swl_T, ev |
| floor, entrance-left foreground | y 6 to 12, x 1.8 to 5.46 | trunk stack a/b/c, suitcase_a, trunk_d, trunk_g, frames_left group, crate_left_3, drawer cabinet, tall chest, red upright case | floor between stack and cape rack base (gh_BD) plain boards; no hatbox, no floor chain coil found | gh_J, gh_BD, swl_BB, gh_AA |
| floor, bench bay | y -1 to 5, x 1.8 to 5.46 | workbench_left (4 legs, lower shelf), crate_left_3, crate_left_2 + rope coil, rope-tied light crate + rope coil, brown leather trunk, prop table, dark stave bin, 3 chain floor runs with 3 padlocks, chair_left, chair_left_2 | aisle side of bench clear of items to reserved aisle | gh_N, gh_BA, gh_R, swl_L, swl_R, swl_Q, swl_AD |
| floor, stage-left bay | y -9.6 to -1, x 3.6 to 5.46 | prop table foot items, rolled poles bases, ladders, frames, chains, easel, slatted crate, stage front-left corner | stage top calm except crate_stage_left on front-left corner | swl_AC, swl_O, ev_AO, gh_S |

---

### 2. Child-row table (one row per piece)

Column key: `pos` = measured picture box at 2720 px (or plan/layout world
position as marked); `size` = metres from plan/layout or derived from a
measured pixel span and a named anchor; `method` = how the row was measured
(`plan`, `layout`, `crop`, `scanline`, `proj`, `inv` = hero-camera inverse
projection of a measured floor pixel; inv world values carry the hero-camera
residual and stay open until the concept camera is calibrated).

#### 2.1 Left wall structure references (in scope boundary)

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-S01 | structure | left brick side wall, entrance-to-stage-left segment | 1 | wall inner face final x 5.46, y -9.6..14, z 0..2.91 | 0.5 thick, top 2.91 | vertical, along y | on floor; top seats S04 wall plate | red-brown brick, pale lime mortar, soot and damp low | gh_E, swl_M, swl_F | plan section 2, S02; visible in gh and swl |
| L-S04 | structure | wall plate on left wall | 1 | final x 5.46, z 2.46..2.72 | 0.203 wide, 0.26 high | along y | in wall rebate | dark oak timber | swl_F, gh_E | plan final-frame reference |
| L-S25a | structure | brick pilaster at y 2.8 | 1 | final x 5.46 wall face, y 2.8 | 0.273 wide x 0.117 deep, full wall height | vertical | engaged on wall | brick | swl_M, swl_H | plan S25, visible swl_M |
| L-S25b | structure | brick pilaster at y -2.8 | 1 | final x 5.46, y -2.8 | 0.273 wide x 0.117 deep | vertical | engaged on wall | brick | swl_M, swl_T | plan S25, visible swl_M |
| L-S25c | structure | brick pilaster at y -8.4 | 1 | final x 5.46, y -8.4 | 0.273 wide x 0.117 deep | vertical | engaged on wall | brick | swl_E, swl_AC | plan S25 |
| L-S05a | structure | left inboard post y 2.8 | 1 | final x 3.744, y 2.8, z 0..5.2 | 0.281 (x) x 0.36 (y), base block 0.39 x 0.5 x 0.16 | vertical | base block on floor; head under tie beam | dark oak, worn hand-height patch | gh_L, gh_AH, swl_H | plan; visible |
| L-S05b | structure | left inboard post y -2.8 | 1 | final x 3.744, y -2.8 | same | vertical | same | dark oak | gh_P, swl_T | plan; visible |
| L-S05c | structure | left inboard post y -8.4 | 1 | final x 3.744, y -8.4 | same | vertical | same | dark oak | gh_S, swl_O, ev_AO | plan; visible |
| L-S06 | structure | post braces at each post head | 2 per post | at z 4.3..5.2 on each post, both y faces | run 1.287, rise 0.90, 35.0 deg | sloped | post to tie beam | dark oak | swl_T, swl_F, ev | plan final-frame reference |
| L-S21 | structure | wall recess behind stage-left post | 1 | left wall, y -9..-7, z 0..2.2 | recess 1.17 x 2.9 (plan S21) | vertical opening | cut in brick wall | dark shadowed recess, brick edge | swl_E, swl_O, swl_AC | plan S21; visible swl_E |
| L-S22 | structure | post-line plate over left posts | 1 | final x 3.744, z 4.82 | 0.203 wide | along y | on post heads under tie beams | dark oak | swl_F, gh roof crops | plan |
| L-S23 | structure | eaves braced girder left | 1 | final x 5.008 upper chord z 3.28; lower chord x 5.46 | strut run 0.452, rise 0.43, 43.6 deg | along y | wall to upper chord | dark oak | swl_F, gh_F | plan; visible |
| L-S07 | structure | y 2.8 tie beam over left bay | 1 | y 2.8, z 4.95..5.25, from left post to right post | span 7.488 post-to-post | across hall | on post heads | dark oak | gh top, ev top | plan |
| L-BRG | structure | beam_rope_left hook and rope loop | 1 | plan anchor (2.6, 2.8, 4.95) base -> final (2.03, 2.8, 4.95) | 0.24 x 0.16 x 0.72 | hangs down | iron hook under tie beam y 2.8 | iron hook, rope loop, tail | gh beam crop, ev top | plan row; bay inferred, hook seen |

#### 2.2 Entrance-left wall rail (gh far left; plan `chains_left_b` + `hooks_wall_left_b`)

Visible in gh at 2720 px x 0..205, y 795..1020 (1280 px x 0..96, y 374..480).
The picture shows ONE wooden board carrying 6 iron hooks; the plan splits
the same wall stretch into two rail rows. Left end of the board is cut by the
gh frame edge (blocker for total length and any hook left of x = 0 px).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-RB-00 | L-RB | wall rail board, entrance-left | 1 | gh px x 0..205, y 800..835; wall face final x 5.46 | visible length 1.05 m (0.49 m at 1280 px x 0..96); board height 0.14 | horizontal along y, flat on wall | on iron pegs into brick; left end off-frame | dark stained wood board, 6 iron hooks | gh_G, gh_W1, gh_W2 | crop measure; 1280->2720 scale 2.125 |
| L-RB-01 | L-RB-00 | iron hook 1 (leftmost) | 1 | gh px x 15..30, y 800..830 | hook reach 0.06 | up-turned J hook | on rail board | blackened iron | gh_W1 | crop |
| L-RB-02 | L-RB-00 | iron hook 2 | 1 | gh px x 40..52, y 800..830 | hook reach 0.07 | on rail | on rail board | blackened iron | gh_W1 | crop |
| L-RB-03 | L-RB-02 | chain A on hook 2, long strand | 1 | gh px x 38..55, y 828..955 | 7 oval links, link 0.045 long | hangs vertical | hook 2 eyes | blackened iron | gh_W1 | crop link count |
| L-RB-04 | L-RB-02 | chain B on hook 2, short strand with pendant | 1 | gh px x 50..72, y 845..930 | 4 oval links + flat leaf pendant 0.10 x 0.06 | hangs vertical, pendant behind chain A | hook 2 | iron chain, flat leaf plate | gh_W1 | crop |
| L-RB-05 | L-RB-02 | round disc weight on chain A | 1 | gh px x 42..68, y 925..960 | 0.07 dia, 0.012 thick | face to room | bottom of chain A | iron disc with incised ring | gh_W1 | crop |
| L-RB-06 | L-RB-00 | iron hook 3 | 1 | gh px x 72..86, y 800..830 | hook reach 0.07 | on rail | rail board | blackened iron | gh_W1 | crop |
| L-RB-07 | L-RB-06 | bent iron hasp / S-hook | 1 | gh px x 70..92, y 835..955 | length 0.26 | hangs vertical | hook 3 | hand-forged iron, curled top | gh_W1 | crop |
| L-RB-08 | L-RB-06 | leaf/teardrop pendant on hasp | 1 | gh px x 78..98, y 895..955 | 0.10 long x 0.07 wide | flat face to room | bottom of hasp | flat iron plate, incised line | gh_W1 | crop |
| L-RB-09 | L-RB-00 | iron hook 4 | 1 | gh px x 106..118, y 800..830 | hook reach 0.07 | on rail | rail board | blackened iron | gh_W1 | crop |
| L-RB-10 | L-RB-09 | chain on hook 4 | 1 | gh px x 100..118, y 828..950 | 6 oval links | vertical | hook 4 | blackened iron | gh_W1 | crop link count |
| L-RB-11 | L-RB-09 | almond/leaf-shaped padlock on hook 4 chain | 1 | gh px x 104..130, y 915..980 | 0.13 long x 0.075 wide | flat face to room, loop handle bottom | chain bottom | flat iron padlock body with ridge, eye at bottom | gh_W1 | crop |
| L-RB-12 | L-RB-00 | iron hook 5 | 1 | gh px x 138..150, y 800..830 | hook reach 0.08 | on rail | rail board | blackened iron | gh_W2 | crop |
| L-RB-13 | L-RB-12 | long chain on hook 5 | 1 | gh px x 130..150, y 825..1000 | 9 oval links | vertical | hook 5 | blackened iron | gh_W2 | crop link count |
| L-RB-14 | L-RB-12 | large flat oval ring on hook 5 chain | 1 | gh px x 125..165, y 975..1040 | 0.15 long x 0.13 wide, band 0.03 | face to room | chain bottom | forged flat iron ring | gh_W2 | crop |
| L-RB-15 | L-RB-00 | iron hook 6 | 1 | gh px x 170..182, y 800..830 | hook reach 0.08 | on rail | rail board | blackened iron | gh_W2 | crop |
| L-RB-16 | L-RB-15 | thick iron ring on hook 6 | 1 | gh px x 152..190, y 810..900 | 0.13 dia, band 0.035 | face to room | hung directly on hook 6 | thick forged iron ring, worn face | gh_W2 | crop |
| L-RB-17 | L-RB-15 | chain bundle on hook 6 | 1 | gh px x 160..195, y 880..1015 | 3 short strands, 4 to 6 links each, small ring ends | hangs vertical | hook 6 under ring | blackened iron chain, 4 small end rings | gh_W2 | crop |
| L-RB-18 | L-RB | rail right end termination | 1 | gh px x 195..210, y 830..838 | 0.07 | horizontal | on wall | wood board end, iron peg | gh_G | crop |

#### 2.3 Mid-left wall rails (swl; plan `chains_left` + `hooks_wall_left`)

Visible in swl behind the cape rack: source px x 340..830, y 840..1120 (in
the swl picture). The gh hero view hides this stretch behind the cape rack,
shelf and bench.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-RM-00 | L-RM | wall rail board, mid-left | 1 | swl px x 340..830, y 840..885; wall final x 5.46 | visible length 2.1 m (swl px 490 span); board height 0.13 | horizontal along y, flat on wall | on iron pegs into brick | dark stained wood, 8 iron hooks | swl_U, swl_V | crop; swl scale uncalibrated |
| L-RM-01 | L-RM-00 | iron hook U1 (entrance-side segment, left of rack) | 1 | swl px x 362..380, y 880..905 | hook reach 0.07 | on rail | rail board | blackened iron | swl_U | crop |
| L-RM-02 | L-RM-01 | looped chain on hook U1 | 1 | swl px x 358..390, y 890..1040 | double loop, each leg 0.50, lower eye loop | hangs vertical, loops doubled | hook U1 | iron chain links, lower eye | swl_U | crop |
| L-RM-03 | L-RM-00 | iron hook U2 | 1 | swl px x 415..428, y 880..905 | hook reach 0.07 | on rail | rail board | blackened iron | swl_U | crop |
| L-RM-04 | L-RM-03 | chain on hook U2 | 1 | swl px x 415..432, y 900..1030 | 6 oval links | vertical | hook U2 | blackened iron | swl_U | crop |
| L-RM-05 | L-RM-03 | iron ring on hook U2 chain | 1 | swl px x 420..445, y 1010..1070 | 0.12 dia | face to room, partly behind cape | chain bottom | forged flat iron ring | swl_U | crop |
| L-RM-06 | L-RM-00 | iron hook U3 | 1 | swl px x 440..452, y 880..905 | hook reach 0.06 | on rail | rail board | blackened iron | swl_U | crop |
| L-RM-07 | L-RM-06 | chain on hook U3 | 1 | swl px x 440..452, y 900..1000 | 5 visible links, lower part behind robe | vertical | hook U3 | blackened iron | swl_U | crop; hidden part blocker |
| L-RM-08 | L-RM-00 | iron hook V1 (stage-side segment, right of rack) | 1 | swl px x 590..602, y 880..905 | hook reach 0.06 | on rail | rail board | blackened iron | swl_V | crop |
| L-RM-09 | L-RM-08 | chain + leaf pendant on hook V1 | 1 | swl px x 588..606, y 900..1075 | 5 links + leaf padlock 0.12 long | vertical, partly behind top hat and robe | hook V1 | iron chain, flat leaf pendant | swl_V | crop |
| L-RM-10 | L-RM-00 | iron hook V2 | 1 | swl px x 640..655, y 880..905 | hook reach 0.08 | on rail | rail board | blackened iron | swl_V | crop |
| L-RM-11 | L-RM-10 | bent iron hasp on hook V2 | 1 | swl px x 638..662, y 900..1020 | length 0.28, curled hook top, side lug | hangs vertical | hook V2 | hand-forged iron | swl_V | crop |
| L-RM-12 | L-RM-10 | leaf pendant on hook V2 hasp | 1 | swl px x 635..660, y 1000..1070 | 0.12 long x 0.08 wide | flat face to room | bottom of hasp | flat iron plate with incised lines | swl_V | crop |
| L-RM-13 | L-RM-00 | iron hook V3 | 1 | swl px x 680..695, y 880..905 | hook reach 0.07 | on rail | rail board | blackened iron | swl_V | crop |
| L-RM-14 | L-RM-13 | chain on hook V3 | 1 | swl px x 678..700, y 895..1040 | 7 oval links | vertical | hook V3 | blackened iron | swl_V | crop |
| L-RM-15 | L-RM-13 | almond padlock on hook V3 chain | 1 | swl px x 675..710, y 1010..1110 | 0.15 long x 0.08 wide | flat face to room, bottom eye | chain bottom | flat iron padlock body, eye at bottom | swl_V | crop |
| L-RM-16 | L-RM-00 | iron hook V4 | 1 | swl px x 725..740, y 880..905 | hook reach 0.07 | on rail | rail board | blackened iron | swl_V | crop |
| L-RM-17 | L-RM-16 | double-strand chain on hook V4 | 1 | swl px x 718..748, y 895..1080 | 2 strands, 6 links each | vertical, strands parallel | hook V4 | blackened iron | swl_V | crop link count |
| L-RM-18 | L-RM-16 | iron ring on hook V4 chain | 1 | swl px x 715..765, y 1055..1120 | 0.14 dia, band 0.025 | face to room | both strand bottoms | forged iron ring | swl_V | crop |
| L-RM-19 | L-RM-00 | iron hook V5 | 1 | swl px x 775..790, y 880..905 | hook reach 0.08 | on rail | rail board | blackened iron | swl_V | crop |
| L-RM-20 | L-RM-19 | thick iron ring on hook V5 | 1 | swl px x 760..800, y 890..975 | 0.14 dia, band 0.04 | face to room | hung on hook V5 | thick iron ring with raised embossed pattern | swl_V | crop |
| L-RM-21 | L-RM-19 | chain cluster on hook V5 | 1 | swl px x 765..805, y 965..1105 | 3 strands, 4 to 5 links each, small ring ends | vertical | hook V5 under ring | blackened iron, 3 small end rings | swl_V | crop |

Count check: 3 hooks on the entrance-side segment + 5 hooks on the
stage-side segment = 8 hooks, 8 loaded. Plan rows give `chains_left` 6
chains + `hooks_wall_left` 4 hooks = 10 pieces. Mismatch recorded in
section 5.

#### 2.4 Wall shelf left_a (behind workbench; swl) and its pieces

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-SA-00 | L-SA | wall shelf unit left_a | 1 | plan (6.985, 1.6, 0) base -> final (5.45, 1.6, 0), occupies x 5.11..5.46, y 1.0..2.2; swl px frame x 856..1077, y 892..1100+ | 0.45 x 1.2 x 1.95 per plan; 4 shelf boards | back to wall, front to room (-x) | back panel on wall x 5.46; base on floor; front clears bench back | grey steel angle-iron frame, 4 grey steel boards, slotted uprights | swl_W, swl_M, swl_B | plan + swl crop |
| L-SA-01 | L-SA-00 | box, dark wood, top board left-rear | 1 | swl px x 888..941, y 867..896 | 0.22 x 0.20 x 0.12 | lid horizontal, facing room | on top board | dark stained wood box, flat lid | swl_W | crop |
| L-SA-02 | L-SA-00 | box, brown wood with lid seam and small latch, top board front-left | 1 | swl px x 927..999, y 867..917 | 0.30 x 0.22 x 0.16 | lid horizontal, latch to room | on top board in front of L-SA-01 | medium brown wood, dovetail corners, iron latch | swl_W | crop |
| L-SA-03 | L-SA-00 | tan box with dark label and handle cutout, top board right | 1 | swl px x 957..1052, y 856..917 | 0.36 x 0.22 x 0.18 | label to room | on top board | tan card/wood box, dark rectangular label, cutout handle | swl_W, gh_AH | crop |
| L-SA-04 | L-SA-00 | box, dark red-brown leather/wood, shelf 2 left | 1 | swl px x 872..927, y 942..978 | 0.22 x 0.20 x 0.14 | lid horizontal | on shelf board 2 | dark red-brown box, plain lid | swl_W, gh_AD | crop |
| L-SA-05 | L-SA-00 | trunk, brown leather, brass corners and rope handle, shelf 2 centre | 1 | swl px x 924..1020, y 946..992 | 0.40 x 0.22 x 0.20 | front to room, handle forward | on shelf board 2 | brown leather trunk, 4 brass corner caps, 2 brass latches, pale rope handle | swl_W, gh_AD | crop |
| L-SA-06 | L-SA-00 | flat dark portfolio / board, shelf 2 behind trunk stack | 1 | swl px x 970..1041, y 939..949 | 0.32 x 0.20 x 0.03 | flat on shelf | on shelf board 2 behind L-SA-07/08 | dark leather/board folio, edge seam | swl_W, gh_AD | crop |
| L-SA-07 | L-SA-00 | dark leather case, upper of stack, shelf 2 right | 1 | swl px x 1015..1052, y 942..968 | 0.18 x 0.18 x 0.10 | stacked, straps to room | on shelf board 2 | dark blue-grey leather, 2 straps with brass buckles | swl_W, gh_AD | crop |
| L-SA-08 | L-SA-00 | dark leather case, lower of stack, shelf 2 right | 1 | swl px x 1015..1052, y 968..992 | 0.18 x 0.18 x 0.10 | stacked under L-SA-07 | on shelf board 2 | dark blue-grey leather, straps | swl_W, gh_AD | crop |
| L-SA-09 | L-SA-00 | tan/olive box with brass corner caps and latch, shelf 3 centre | 1 | swl px x 932..1002, y 1015..1081 | 0.30 x 0.22 x 0.26 | latch to room | on shelf board 3 | olive-tan leather/wood box, 4 brass corner caps, brass latch | swl_W, gh_AD | crop |
| L-SA-10 | L-SA-00 | dark trunk with brass corners and latch, shelf 3 right | 1 | swl px x 995..1066, y 1017..1078 | 0.30 x 0.24 x 0.24 | front to room | on shelf board 3 | dark brown leather, brass corners, brass latch | swl_W, gh_AD | crop |
| L-SA-11 | L-SA-00 | dark box, shelf 3 left, in shadow | 1 | swl px x 874..938, y 1017..1067 | 0.28 x 0.22 x 0.20 | on shelf | on shelf board 3 | dark wood/leather box | swl_W | crop; dark face, detail blocker |
| L-SA-12 | L-SA-00 | shelf board 4 contents | open | below z 0.5 behind bench | blocker | n/a | hidden by workbench top and back | blocker | none | not visible in any crop; blocker |
| L-SA-13 | L-SA-00 | leaning wooden plank against wall right of shelf_a | 1 | swl px x 1120..1158, y 906..1049 base hidden by bench | 0.04 thick x 0.26 wide x 1.25 tall | leans 10 deg to wall (+x), base on floor | base on floor behind bench stage end; top on brick wall | pale unfinished wood plank | swl_W, swl_AB, gh_M | crop |

Plan row `wall_shelf_left_a_contents` gives count 6; visible count on the
three visible boards is 11 pieces (L-SA-01..11) plus hidden board 4.

#### 2.5 Wall lantern and wall shelf left_b (entrance) cluster

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-WL-00 | L-WL | hurricane / kerosene wall lantern (unlit in swl) | 1 | swl px x 885..920, y 750..840; wall final x 5.46, above shelf_a | 0.20 wide x 0.42 tall (typical kero lantern globe body) | upright, bail handle up | hangs by wire bail from bent iron hook on brick wall; bracket hook in wall | dark tarnished iron base font, clear glass globe with crossed wire guard, 2 side tubes, chimney cap, bail wire | swl_M, swl_B | crop; same lantern type as L-PS-01 in ev; plan records as same fixture as pier_lantern |
| L-SB-00 | L-SB | wall shelf unit left_b | 1 | plan (6.985, 6.8, 0) base -> final (5.45, 6.8, 0), y 6.1..7.5; gh px frame x 250..433, y 858..1140 (base hidden by stack/trunks); swl px x 0..210, y 640..1150 | 0.45 x 1.4 x 2.1 per plan; 4 shelf boards | back to wall, front to room | back on wall; base on floor; lower front hidden | grey steel angle frame, 4 boards, slotted uprights | gh_H, gh_AD, swl_G, swl_BJ | plan + gh/swl crop |
| L-SB-01 | L-SB-00 | wooden box with lid and small latch, top board left | 1 | gh px x 252..340, y 845..890 | 0.28 x 0.22 x 0.15 | latch to room | on top board | medium brown wood, lid seam, iron latch | gh_A, gh_H, swl_G | crop (gh view governs) |
| L-SB-02 | L-SB-00 | tan box with dark label and handle cutout, top board right | 1 | gh px x 340..425, y 842..890 | 0.32 x 0.22 x 0.17 | label to room | on top board | tan card/wood box, dark rectangular label, cutout handle | gh_A, gh_H, gh_AD | crop (gh view governs) |
| L-SB-02x | L-SB-00 | swl variant of top-board boxes (view conflict) | 1 set | swl px x 0..200, y 650..745 | 2 pieces: tan box with dark shield label, wooden crate | lid horizontal | on top board | tan box + dovetail wood crate | swl_G | crop; conflicts with L-SB-01/02 |
| L-SB-03 | L-SB-00 | box, dark red-brown leather/wood, shelf 1 left | 1 | gh px x 262..330, y 895..938 | 0.26 x 0.22 x 0.16 | lid horizontal | on shelf board 1 | dark red-brown leather/wood, plain lid | gh_AD | crop |
| L-SB-04 | L-SB-00 | trunk, brown leather, brass corners and rope handle, shelf 1 centre | 1 | gh px x 325..392, y 892..940 | 0.38 x 0.22 x 0.19 | handle to room | on shelf board 1 | brown leather, 4 brass corner caps, 2 brass latches, rope handle | gh_AD | crop |
| L-SB-05 | L-SB-00 | flat dark portfolio, shelf 1 behind cases | 1 | gh px x 350..425, y 888..900 | 0.30 x 0.20 x 0.03 | flat on shelf | on shelf board 1 | dark folio | gh_AD | crop |
| L-SB-06 | L-SB-00 | dark leather case, upper of stack, shelf 1 right | 1 | gh px x 388..430, y 900..922 | 0.18 x 0.18 x 0.10 | stacked | on shelf board 1 | dark blue-grey leather, straps | gh_AD | crop |
| L-SB-07 | L-SB-00 | dark leather case, lower of stack, shelf 1 right | 1 | gh px x 388..430, y 922..942 | 0.18 x 0.18 x 0.10 | stacked | on shelf board 1 | dark blue-grey leather, straps | gh_AD | crop |
| L-SB-08 | L-SB-00 | tan box with brass corner caps and latch, shelf 2 centre | 1 | gh px x 340..397, y 957..998 | 0.28 x 0.22 x 0.20 | latch to room | on shelf board 2 | olive-tan box, brass caps, brass latch | gh_AD, gh_BF | crop |
| L-SB-09 | L-SB-00 | dark trunk with brass corners and latch, shelf 2 right | 1 | gh px x 390..433, y 956..998 | 0.26 x 0.22 x 0.20 | front to room | on shelf board 2 | dark brown leather, brass corners, brass latch | gh_AD, gh_BF | crop |
| L-SB-10 | L-SB-00 | dark box, shelf 2 left, in shadow | 1 | gh px x 255..330, y 956..998 | 0.28 x 0.22 x 0.20 | on shelf | on shelf board 2 | dark wood/leather | gh_AD | crop; dark |
| L-SB-11 | L-SB-00 | dark crate/box at shelf base | 1 | swl px x 0..130, y 1230..1360; gh px hidden behind trunk_g/stack | 0.35 x 0.30 x 0.30 | on floor/board | at shelf base | dark wood/metal box | swl_G, swl_BJ | crop; candidate for plan crate_left_1, open blocker |

Plan row `wall_shelf_left_b_contents` gives 7; visible pieces in gh are 11
(L-SB-01..10 + base box). The view conflict L-SB-02x shows different top
boxes in swl; the plan gives gh priority for hero composition.

#### 2.6 Items beside shelf left_b (missing from plan)

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-E01 | L-CAB | wooden two-drawer cabinet | 1 | gh px x 356..416, y 1045..1163; inv floor pixel (385, 1162) -> (5.08, 2.36, 0) | gh px width 60 -> 0.30 m using shelf 1.4 m = 185 px depth scale; height 118 px -> 0.58 m | front to room (-x), drawers face aisle | base on floor; back toward shelf/trunk_d | pale oak cabinet, 2 drawers, 2 round metal knobs, brass corner brackets top and bottom | gh_AA, gh_BF, gh_BD | crop + inv; world pos open (hero camera residual) |
| L-E02 | L-CAB | tall light-wood chest | 1 | gh px x 412..451, y 1051..1151; inv floor pixel (432, 1148) -> (5.06, 1.85, 0) | 0.22 x 0.28 x 0.52 | front to room | base on floor beside L-E01 | pale oak chest, lid seam, brass corner cap | gh_AA, gh_BF | crop + inv |
| L-E03 | L-CAB | red-brown leather upright case | 1 | gh px x 398..450, y 975..1053 | 0.26 x 0.12 x 0.40 | stands upright, face to room | base on L-E02 top or floor behind (blocker: contact hidden) | red-brown leather, stitched edges, rounded corners | gh_AA, gh_H | crop; contact open blocker |
| L-FR-E | L-CAB | large wooden framed panel leaning on wall behind trunk_d | 1 | gh px x 20..200, y 965..1130 visible (base hidden behind trunk_d/trunk_g/stack) | frame width 0.75 m; height blocker (base hidden) | leans to wall (+x), yaw 90 | top leans on brick wall; base on floor behind trunks | tan wood frame with mitered corner, board/canvas panel | gh_V, gh_I | crop; exact base blocked by trunks |

#### 2.7 Cape rack cluster

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-CR-01 | cape_rack | base curved leg 1 (front-left) | 1 | plan (3.88, 5.73, 0) base -> final (3.03, 5.73); gh px foot 455, 1320 (+/-8 px) | reach 0.45, foot dia 0.04 | splays out, curves down to foot | foot on floor; top under ring stretcher | turned dark wood, curved | gh_K, gh_BH | plan + crop |
| L-CR-02 | cape_rack | base curved leg 2 (front-centre) | 1 | gh px foot 505, 1335 (+/-8 px) | reach 0.45 | splays to room | foot on floor | dark wood, curved | gh_K, gh_BH | crop; 3 of 4 legs visible, 4th hidden |
| L-CR-03 | cape_rack | base curved leg 3 (right) | 1 | gh px foot 600, 1290 (+/-8 px) | reach 0.45 | splays to stage-side | foot on floor | dark wood, curved | gh_K, gh_BH | crop |
| L-CR-04 | cape_rack | base curved leg 4 (back) | 1 | hidden behind pole/garments in gh and swl | blocker | splays to wall side | foot on floor (plan 4-foot base) | dark wood | none visible | plan; blocker |
| L-CR-05 | cape_rack | circular ring stretcher near base | 1 | gh px x 470..570, y 1245..1285 | 0.36 dia, 0.03 thick | horizontal ring around pole at z 0.10 | joined to 4 legs | bent dark wood ring | gh_BH | crop |
| L-CR-06 | cape_rack | turned central pole | 1 | plan final (3.03, 5.73), z 0..1.86; gh px x 500..540, y 800..1300 | 0.07 dia at base, 1.86 tall to finial base | vertical | foot on floor inside leg hub | turned dark wood, ring collar at z 0.14 | gh_K, gh_L | plan + crop |
| L-CR-07 | cape_rack | ball finial | 1 | gh px x 515..535, y 745..770 | 0.10 dia sphere on short neck | vertical | on pole top | turned dark wood | gh_L | crop |
| L-CR-08 | cape_rack | curved crossbar with scroll ends | 1 | gh_L px x 430..610, y 780..830 | span 0.75, 0.05 dia, ends curl up | along x, perpendicular to wall | fixed to pole at z 1.62 | dark wood, curved ends | gh_L, gh_AH | crop |
| L-CR-09 | cape_rack | scroll hook 1 (left upper) | 1 | gh_L px x 465..505, y 850..900 | 0.12 reach | scroll out to room, curls up | fixed on pole | dark wood | gh_K, gh_L | crop |
| L-CR-10 | cape_rack | scroll hook 2 (right upper) | 1 | gh_L px x 550..600, y 850..900 | 0.12 reach | scroll out to room, curls up | fixed on pole | dark wood | gh_K, gh_L | crop |
| L-CR-11 | cape_rack | scroll hook 3 (left lower) | 1 | gh_K px x 455..500, y 1050..1100 | 0.10 reach | scroll out | fixed on pole | dark wood | gh_K | crop |
| L-CR-12 | cape_rack | scroll hook 4 (right lower) | 1 | gh_K px x 555..600, y 1050..1100 | 0.10 reach | scroll out | fixed on pole | dark wood | gh_K | crop |
| L-CR-13 | cape_rack | top hat 1 (left) | 1 | gh_L px x 425..525, y 725..860; concept box cape_rack 1280px x 198..292 | brim 0.34 x 0.30, crown 0.19 tall, ribbon 0.035 | tilted 25 deg to left, resting on left crossbar perch | brim underside on crossbar arm | black silk plush, satin ribbon band, curled brim | gh_L, gh_AH | crop |
| L-CR-14 | cape_rack | top hat 2 (right) | 1 | gh_L px x 540..640, y 730..850 | same build | tilted 20 deg to right, on right crossbar perch | brim underside on crossbar arm | black silk plush, ribbon band | gh_L | crop |
| L-CR-15 | cape_rack | long black coat/cape, far left | 1 | gh_K px x 400..470, y 870..1290; hangs to z 0.42 | length 0.95, hem width 0.28 | hangs vertical from hook 1 | shoulder on hook 1; clear of base legs by 0.08 | black wool/velvet, stitched shoulder seam | gh_K, gh_BH | crop |
| L-CR-16 | cape_rack | black cape, centre-left | 1 | gh_K px x 465..525, y 850..1260 | length 0.90, hem width 0.26 | hangs vertical from hook/arm | on hook area | black cloth | gh_K | crop |
| L-CR-17 | cape_rack | narrow dark garment behind pole | 1 | gh_L px x 520..560, y 860..1250 | length 0.85 | hangs vertical, behind pole | on centre hook | black cloth | gh_L, gh_K | crop; partly hidden |
| L-CR-18 | cape_rack | dark robe with red-purple lining on wooden hanger | 1 | gh_L px x 555..640, y 850..1330; swl_H shows same | length 1.05, width 0.30 | hangs from wooden clothes hanger on right hook | hanger hook over scroll hook 2; collar below crossbar | black velvet outer, red-purple satin lining and hood, pink hem | gh_K, gh_L, swl_H | crop |
| L-CR-19 | cape_rack | wooden clothes hanger | 1 | gh_L px x 585..645, y 855..900 | 0.24 wide, 0.02 thick | diagonal, hook on scroll hook | on scroll hook 2 | pale wood hanger with metal hook | gh_L, swl_V | crop |
| L-CR-20 | cape_rack | leather case/box behind rack base on floor | 1 | gh_BH px x 590..650, y 1210..1300 | 0.30 x 0.25 x 0.22 | on floor, behind right leg | on floor | brown leather box, edge wear | gh_K, gh_BH | crop; same as L-N05 brown trunk? open blocker (one object near prop table) |

Plan `cape_rack` lists 2 hats, 2 capes and 1 robe (5 pieces) and a 4-foot
base; pictures show 2 hats and 4 hanging garments (L-CR-15..18) plus 4
scroll hooks and the ring stretcher.

#### 2.8 Trunk stack, suitcase_a, trunk_d, trunk_g, frames_left, resting cage

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-TS-01 | trunk_stack | trunk_a (bottom) | 1 | plan (3.15, 9.0, 0) base -> final (2.46, 9.0, 0), z 0..0.55; gh px x 0..205, y 1235..1530 (cut left and bottom) | 0.85 x 0.55 x 0.55 per plan | yaw 12; front to room | underside on floor; top carries trunk_b | dark green-black leather, 4 brass corner caps, brass edge bands, 2 brass vertical straps, central brass lock plate with keyhole, leather side handle | gh_J, swl_BJ | plan + crop |
| L-TS-02 | trunk_stack | trunk_b (middle) | 1 | plan (3.15, 9.0, 0.55), z 0.55..0.81; gh px x 0..205, y 1160..1270 | 0.80 x 0.52 x 0.26 per plan; visible height at gh 0.35 | yaw -8 | underside on trunk_a top; top carries trunk_c | brown leather, 4 large brass corner caps, brass edge bands, 2 brass latches, brass ring lock plate, leather handle with brass ends, stitched piping | gh_J, swl_BJ | plan + crop; height vs plan conflict (visible band height 0.35 m) |
| L-TS-03 | trunk_stack | trunk_c (top suitcase) | 1 | plan (3.15, 9.0, 0.81), z 0.81..1.05; gh px x 0..195, y 1139..1235 | 0.62 x 0.44 x 0.24 per plan | yaw 14; handle to room | underside on trunk_b top | red-brown leather, rounded leather corners, 2 brass latches, leather handle with brass mounts, lid seam piping | gh_J, swl_BJ | plan + crop |
| L-TS-04 | suitcase_a | upright suitcase | 1 | plan (2.41, 9.25, 0) -> final (1.88, 9.25); gh px 300..506, y 1358..1530 | 0.42 x 0.22 x 0.65 per plan | yaw 10, standing on narrow side edge, face to camera | base edge on floor at stack room side; clear of stack | brown leather, stitched edge, handle top, 2 round studs near top, brass corner wear | gh_J, swl_BB | plan + crop |
| L-TD-01 | trunk_d | tall dark leather trunk | 1 | plan (5.05, 6.95, 0) yaw -6 -> final (3.94, 6.95); gh px x 0..150, y 1010..1215 | 0.85 x 0.55 x 1.10 per plan | front to room, yaw -6 | on floor; clear of trunk_g | dark brown leather, 3 light-tan leather vertical straps, 2 iron/brass latches, rounded lid edge | gh_V, gh_A, swl_BB | plan + crop |
| L-TG-01 | trunk_g | dark flight-case trunk under resting cage | 1 | plan (5.33, 5.5, 0) -> final (4.16, 5.5); gh px x 150..310, y 1020..1215 | 0.85 x 0.55 x 0.95 per plan | yaw 6 front to room | on floor; top at z 0.95 carries resting cage | black leather body, aluminium/silver edge trim, 4 aluminium corner caps, front recessed handle, 2 front latches, rivets | gh_I, gh_BF | plan + crop; swl_Z shows brass/brown straps and brass latch instead of silver (view conflict) |
| L-TG-02 | trunk_g | resting birdcage | 1 | plan (5.33, 5.5, 0.95) -> final (4.16, 5.5, 0.95); gh px x 190..310, y 925..1045 | 0.40 dia x 0.62 tall per plan | upright, no chain | base ring on trunk_g top z 0.95 | brass wire: top ring + ball finial, dome ribs, vertical bars (15 to 18 visible front bars by scanline peak count), 2 hoop bands, tall brass base band; interior dark, no inner object confirmed | gh_Y, swl_A, swl_Z | plan + crop + scanline; total bar count blocker |
| L-FL-01 | frames_left | leaning aluminium-framed panel, back | 1 | plan base (4.78, 5.25, 0) yaw 90 lean 8.5 to +x -> final (3.73, 5.25); gh px 175..270, y 1005..1215 | 0.55 x 0.14 x 0.95 per plan | leans back to trunk_g face, yaw 90 | base edge on floor; top back edge on trunk_g face x 4.905 at z 0.95 | silver aluminium frame with corner protectors and rivets, dark slate/black face panel | gh_I, gh_BF | plan + crop |
| L-FL-02 | frames_left | leaning aluminium-framed panel, front | 1 | gh px 205..305, y 1010..1215 | 0.50 x 0.12 x 0.90 | leans against L-FL-01, face to room | base on floor; back on L-FL-01 | aluminium frame, corner protectors, rivets, black face with faint chalk marks | gh_I, gh_BF | crop |
| L-FL-03 | frames_left | thin wooden board behind/inside panels | 1 | gh px 160..200, y 1010..1215 | 0.30 wide x 0.75 tall x 0.03 | leans with panels | base on floor; leans on trunk_g | pale wood board | gh_I, gh_BF | crop |
| L-FL-04 | frames_left | thick framed stub panel behind front panel (extra sliver) | 1 | gh px 175..215, y 1030..1215 left of L-FL-02 | 0.10 wide visible | leans with panels | base on floor | dark frame with silver edge corner | gh_BF | crop; may be side return of L-FL-01, open blocker |

#### 2.9 Workbench left: structure, top items, chains, lower shelf

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-WB-01 | workbench_left | bench top | 1 | plan (3.72, 3.0, 0) -> final (2.90, 3.0); concept box 1280px (310..424, 452..586); gh px 659..901, y 960..1245 z top 0.92 | 0.85 x 2.2 x 0.08 top board | long axis y; room edge at x local -0.435 | on 4 legs; carries top items | dark worn oak, chipped edges, light wear at edge | gh_M, gh_N, swl_BG | plan + crop |
| L-WB-02 | workbench_left | legs | 4 | gh px legs at 648..666 and 850..870, y 990..1180 | 0.08 x 0.08 x 0.84 | vertical | feet on floor; top under board | dark oak square legs | gh_N, gh_BA, swl_K | crop |
| L-WB-03 | workbench_left | lower shelf board | 1 | gh px y 1115..1150, swl_K y 1090..1110 | 0.72 x 1.90 x 0.05 at z 0.28..0.33 | horizontal | between legs; carries lower items | dark oak board | gh_O, swl_K | plan + crop |
| L-WB-04 | workbench_left | rounded-top red-brown box with iron latch | 1 | gh px x 630..705, y 925..990 (entrance end of top) | 0.32 x 0.24 x 0.14 | long axis y, latch to room | base on bench top z 0.92 | red-brown leather/wood over rounded lid, iron hasp latch | gh_M, gh_BB, swl_M | crop (plan clutter lump) |
| L-WB-05 | workbench_left | dark wooden box behind L-WB-04 | 1 | gh px x 650..695, y 905..955 | 0.22 x 0.18 x 0.14 | on top, rear | on bench top behind L-WB-04 | dark wood box, lid | gh_AJ, swl_I | crop |
| L-WB-06 | workbench_left | small brass cube lock box | 1 | swl_J px x 890..935, y 1005..1045 | 0.09 x 0.09 x 0.08 | on top centre-left | on bench top | brass/iron cube box with hinged lock | swl_J, swl_AB | crop |
| L-WB-07 | workbench_left | red velvet-lined open case/tray with raised lid | 1 | swl_J px x 940..1010, y 980..1035 | 0.28 x 0.20 x 0.12 | open lid upright facing room | on bench top, stage half | wood case, red velvet lining, lid open | swl_J, swl_AB | crop |
| L-WB-08 | workbench_left | galvanised kettle with tall arched bail handle (plan workbench_kettle_left) | 1 | plan (3.86, 3.45, 0.92) -> final (3.01, 3.45, 0.92); gh px 735..775, y 925..980; swl_AB px 1015..1055, y 1000..1045 | 0.22 dia x 0.24 body; bail handle rises 0.14 above body | upright, spout to left | base on bench top | pale galvanised/zinc sheet metal, rounded body, tall arched iron bail handle | gh_M, gh_AL, swl_AB, swl_J | plan + crop; plan says iron/brass, picture shows galvanised |
| L-WB-09 | workbench_left | galvanised metal jug/canister (plan bench_jug_left) | 1 | plan (3.95, 3.75, 0.92) -> final (3.08, 3.75, 0.92); swl_J px 1055..1095, y 1005..1045; gh px 775..800, y 940..975 | 0.17 dia x 0.20 | upright | base on bench top beside kettle | galvanised sheet metal cylinder, rolled rim, side handle/lug | gh_M, gh_AL, swl_J, swl_AB | plan + crop |
| L-WB-10 | workbench_left | small grey rectangular tin box with lid | 1 | swl_AB px 1095..1120, y 1015..1045 | 0.10 x 0.08 x 0.07 | lid horizontal | on bench top behind jug | grey tin/metal box | swl_AB, gh_AL | crop |
| L-WB-11 | workbench_left | flat iron tool (plane/shoe-shaped) with knob | 1 | swl_AB px 1065..1105, y 1040..1055; gh px 745..775, y 975..995 | 0.16 x 0.08 x 0.04 | flat on top, long axis diagonal | on bench top front edge | dark iron body, rounded nose, small knob | swl_AB, gh_M, gh_AL | crop; plan bench_tools count 5 tools per bench not matched (1 tool visible here) |
| L-WB-12 | workbench_left | chain heap strand 1 on top | 1 | gh px x 640..710, y 985..1035 | 4-link heap + large oval ring/hook 0.12 x 0.08 | lies flat, ring toward room | on bench top at room-side edge | blackened iron links, large oval ring/hook | gh_BB, gh_M | crop |
| L-WB-13 | workbench_left | chain heap strand 2 on top | 1 | gh px x 700..770, y 990..1030 | 4-link heap + clasp/swivel | lies flat | on bench top at room-side edge | blackened iron | gh_BB, swl_J | crop |
| L-WB-14 | workbench_left | chain heap strand 3 on top | 1 | gh px x 770..860, y 985..1035 | 4-link heap, runs to edge | lies flat | on bench top at room-side edge | blackened iron | gh_BB, swl_AB | crop |
| L-WB-15 | workbench_left | chain drape 1 (entrance half) | 1 | gh px x 780..797, y 1015..1180; plan y 2.38 base | 11 links per plan; hang z 0.92 to 0.05 | hangs vertical on room-side face | top links from heap L-WB-12 over edge at local x -0.435; bottom on floor | blackened iron links | gh_N, gh_BA, swl_BA | plan link count + crop |
| L-WB-16 | workbench_left | chain drape 2 (centre) | 1 | gh px x 800..813, y 1015..1180; plan y 3.05 base | 10 links per plan | hangs vertical | heap L-WB-13 over edge; bottom on floor | blackened iron | gh_N, gh_BA, swl_BA | plan + crop |
| L-WB-17 | workbench_left | chain drape 3 (stage half) | 1 | gh px x 853..883, y 1015..1190; plan y 3.70 base | 9 links per plan | hangs vertical | heap L-WB-14 over edge; bottom on floor | blackened iron | gh_N, gh_BA, swl_AB | plan + crop |
| L-WB-18 | workbench_left | floor coil 1 | 1 | gh px x 745..790, y 1195..1230; plan (3.145, 2.38, 0) final x 2.45 | 0.24 dia, 0.05 high | coiled flat on floor | on floor at bench foot | blackened iron chain coil | gh_BA, swl_BA | plan + crop |
| L-WB-19 | workbench_left | floor coil 2 | 1 | gh px x 800..840, y 1165..1215; plan (3.105, 3.05, 0) final x 2.42 | 0.24 dia | coiled flat, extends as floor chain run to right | on floor at bench foot | blackened iron | gh_BA, swl_BA | plan + crop |
| L-WB-20 | workbench_left | floor coil 3 | 1 | gh px x 855..895, y 1170..1215; plan (3.065, 3.70, 0) final x 2.39 | 0.24 dia | coiled flat | on floor at bench foot | blackened iron | gh_BA, gh_N | plan + crop |
| L-WB-21 | workbench_left | padlock 1 (flat heart/oval body + curved shackle) | 1 | gh px x 724..753, y 1223..1246; plan (3.085, 2.42, 0.06) final x 2.41 | 0.12 long x 0.09 wide x 0.04 | lies flat on floor | end of drape 1 | dark forged iron padlock body and shackle | gh_BA, swl_BA | plan + crop |
| L-WB-22 | workbench_left | barrel padlock (cylindrical body, top shackle) | 1 | gh px x 800..822, y 1172..1194; plan (3.085, 3.09, 0.06) final x 2.41 | 0.08 dia x 0.07 tall | stands flat, shackle up | end of floor chain from drape 2 | dark forged iron cylindrical lock, loop shackle | gh_BA, swl_BA | plan + crop |
| L-WB-23 | workbench_left | padlock 3 (flat ring/clasp weight) | 1 | gh px x 824..871, y 1163..1194 | 0.14 long x 0.09 wide | lies flat | joined by heavy links to L-WB-22; near drape 3 foot | dark forged iron flat lock/clasp body | gh_BA, swl_BA | crop (plan gives 2 padlocks; visible 3) |
| L-WB-24 | workbench_left | open-lid wooden box on stage end of top | 1 | gh px x 820..861, y 955..1000 | 0.20 x 0.16 x 0.14 box; lid raised 0.12 | hinged lid open upward | on bench top right end | dark wood box, hinged lid, brass pin/hinge | gh_AB, gh_AJ, gh_AL, swl_AB | crop |
| L-WB-25 | workbench_left | curved wooden bow / bentwood frame piece | 1 | gh px x 831..879, y 945..1060 (base hidden behind bench/prop table) | bow length 0.85, width 0.05, curved arc | leans diagonally against bench right end boxes | base on floor behind bench stage end; upper arc leans on stacked boxes | pale bent wood, small joint peg near top | gh_M, gh_AB, gh_AL, swl_R, swl_T | crop |
| L-WB-26 | workbench_left | wooden crate with chain/rope coil, lower shelf left | 1 | gh px x 615..700, y 1055..1125; swl_K px 700..800, y 1100..1180 | 0.34 x 0.28 x 0.18 | on lower shelf | on lower shelf board | dark wood crate | gh_AK, gh_O, swl_K | crop |
| L-WB-27 | workbench_left | chain/rope coil on L-WB-26 | 1 | gh px x 655..700, y 1050..1080 | 0.22 dia | coiled flat | on L-WB-26 top | dark iron chain / thick rope coil | gh_AK, swl_K | crop |
| L-WB-28 | workbench_left | wooden box/crate, lower shelf centre | 1 | swl_K px 830..960, y 1110..1190 | 0.30 x 0.28 x 0.20 | on lower shelf | on lower shelf board | brown wood box with slat front | swl_K, gh_O | crop |
| L-WB-29 | workbench_left | black box with brass corners and latch, lower shelf centre-right | 1 | swl_K px 950..1040, y 1110..1180; gh_O px 760..800, y 1085..1125 | 0.22 x 0.20 x 0.18 | latch to room | on lower shelf | black painted wood/metal box, brass corners, brass clasp | swl_K, gh_O | crop |
| L-WB-30 | workbench_left | tan wooden box with drop handle and latch, lower shelf right | 1 | swl_K px 1040..1140, y 1105..1185 | 0.26 x 0.24 x 0.20 | front to room | on lower shelf stage end | pale tan wood, leather drop handle, brass latch | swl_K, swl_L | crop |
| L-WB-31 | workbench_left | wooden slatted box behind lower shelf right | 1 | swl_K px 1090..1180, y 1110..1200, behind L-WB-30 | 0.24 x 0.20 x 0.20 | on lower shelf rear | on lower shelf | pale wood slats | swl_K | crop; partly occluded |

Plan `workbench_left_top_clutter` count 10 lists "3 boxes/cases, 4
bottles/jars, 2 cups, 1 chain coil": no bottles, jars or cups appear on the
left bench top in gh, swl, ac, ev or vb. Visible top items are
L-WB-04..14 and L-WB-24 (14 pieces). Lower shelf visible 6 pieces
(L-WB-26..31); plan count 5. Floor padlocks visible 3; plan 2.

#### 2.10 Crates and floor props near bench and prop table

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-C3-01 | crate_left_3 | rope-tied wooden box | 1 | plan (3.25, 5.10, 0) -> final (2.535, 5.10); concept box 1280px (296..346, 552..601); gh px x 620..732, y 1177..1240 | 0.48 x 0.40 x 0.30 from pixel span against bench leg 0.84 m | front to room, yaw -8 | on floor at bench entrance-end room corner | pale/brown wood box, rope tied vertically over top with two front ends, leather tab | gh_N, gh_BA, swl_L, swl_BB | plan + crop |
| L-C3-02 | crate_left_3 | rope loop/handle on L-C3-01 | 1 | gh px x 650..700, y 1160..1200 | 0.16 dia loop | lies over top, ends front | on box top | thick pale rope coil/tie | gh_N, swl_L | crop |
| L-C2-01 | crate_left_2 | strapped wooden/leather chest | 1 | plan (2.82, 2.52, 0) -> final (2.20, 2.52); concept box 1280px (413..466, 506..548); gh px x 878..990, y 1060..1164 | 0.85 x 0.55 x 0.52 from pixel span | front to room (-x), yaw -15 | on floor at bench stage-end room side | dark wood body, 3 vertical leather straps with brass studs, brass latch; not a slatted crate as plan says | gh_R, swl_R, gh_BA | plan + crop; plan calls it slatted crate 0.65 x 0.5 x 0.5, mismatch |
| L-C2-02 | crate_left_2 | rope coil on chest top | 1 | plan (2.82, 2.52, 0.5); concept box 1280px (421..456, 494..503); gh px x 888..953, y 1045..1078 | 0.36 dia per plan | coiled flat | on L-C2-01 top z 0.52 | pale brown rope coil | gh_R, swl_R | plan + crop |
| L-RT-01 | L-RT | rope-tied light wooden crate near prop table | 1 | gh px x 991..1050, y 1080..1140; swl_Q px x 1430..1566, y 1211..1360; inv floor pixel (1022, 1138) -> (1.91, 1.45, 0) | 0.40 x 0.34 x 0.30 | front to room, diagonal yaw | on floor, in front of prop table and stage-ward of L-C2-01 | pale pine box, rope tied over top with vertical rope handle/loop, rope ends front | gh_R, swl_Q, swl_P, swl_C | crop + inv; MISSING from plan/layout |
| L-RT-02 | L-RT | rope coil on floor beside L-RT-01 | 1 | gh px x 1012..1050, y 1118..1150; swl_Q px x 1430..1537, y 1271..1360 | 0.30 dia, 0.07 high | coiled flat | on floor right/front of L-RT-01 | thick pale brown rope | gh_R, swl_Q, swl_P | crop; nearest plan row is rope_floor_left at final x 2.57, y 1.9 (position mismatch) |
| L-BT-01 | L-BT | brown leather trunk with lid seam and studs | 1 | gh px x 882..947, y 1018..1068; swl_AD px x 1566..1659, y 1147..1204; inv floor pixel (914, 1068) -> (3.30, -2.30, 0) | 0.50 x 0.38 x 0.28 | front to room | on floor in front of/under prop table, behind L-C2-01 | brown leather, rivet/stud rows on lid seam and corners, dark latch | swl_AD, swl_Q, gh_R, gh_AB | crop + inv; MISSING from plan/layout |

Note: `rope_floor_left` (plan final (2.34, 2.16, 0) 0.34 dia) has no
separate coil in the pictures at the bench stage-end foot; the only floor
coil in that area is L-RT-02 beside L-RT-01 (inv (1.91, 1.45)). Recorded
as contradiction. `crate_left_1` (plan final (4.33, 6.40)) and
`chains_floor_left`
(plan final (3.82, 6.30)) are not visible in any left-side crop: floor
between trunk stack and cape rack is bare boards (gh_BD), floor beside
entrance shelf is hidden by trunks (swl_BB). Candidate for crate_left_1 is
the dark base box L-SB-11 inside the shelf.

#### 2.11 Prop table, arch lantern, rolled poles, chairs, ladders, frames, stage-left

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-PT-01 | prop_table | wooden prop table | 1 | plan (5.0, -5.8, 0) -> final (3.90, -5.8); concept box 1280px (413..461, 447..520); gh px 878..980, y 950..1105 | plan 0.6 x 1.4 x 0.85; picture top appears 0.60 x 0.85 (swl_N px 500..570 wide), 4 legs, plain apron | long axis y; top at 0.85 | 4 legs on floor; top carries arch lantern, wire pile | dark warm brown wood, square legs with inner chamfer, plain apron, no lower shelf in swl_N | gh_R, gh_AE, swl_N, swl_P | plan + crop; plan length 1.4 vs visible shorter, open blocker |
| L-PT-02 | prop_table | arch lantern | 1 | plan (5.0, -5.8, 0.85) -> final (3.90, -5.8, 0.85); concept box 1280px (416..442, 407..447); gh_AE px x 881..955, y 880..976 | plan 0.40 x 0.30 x 0.55; body 0.34 x 0.26 x 0.50, base plate 0.42 x 0.30 x 0.02 | front arched face to room (y + side toward camera); upright | on flat grey metal base plate; base plate on table top z 0.85 | black lacquered arch-top box; front brass-gold Gothic arch frame with 2+2 rectangular panels, arched central dark opening, black keyhole column; flat grey/steel base plate (plan/cyl base conflict) | gh_AE, gh_R, swl_N, ev_AN | plan + crop |
| L-PT-03 | prop_table | wire coil / spring pile on table right of lantern | 1 | swl_N px x 1483..1520, y 1093..1120; gh_AE px x 955..970, y 965..978 | 0.15 x 0.08 x 0.06 | lies flat, stacked spiral wires | on table top right of base plate | grey iron wire rings/springs cluster | swl_N, gh_AE, ev_AN | crop; MISSING from plan |
| L-PT-04 | prop_table | dark stave bin/tub under table | 1 | swl_AD px x 1501..1563, y 1107..1171; swl_Q px x 1505..1570, y 1100..1180 | 0.28 dia x 0.36 tall; vertical staves | upright, under table left-centre | on floor under table | dark brown/black stave-built bin, vertical staves, rim board with small block on top | swl_AD, swl_Q, swl_N, swl_P | crop; plan tub_left located at (5.15, -7.35) 0.5 dia x 0.45, conflict |
| L-PT-05 | prop_table | brown leather trunk (see L-BT-01) | 1 | swl_AD px x 1566..1659, y 1147..1204 | 0.50 x 0.38 x 0.28 | on floor front-right of table | on floor | brown leather, studs | swl_AD, swl_Q | same piece as L-BT-01 |
| L-PT-06 | prop_table | rope-tied light crate and floor rope coil (see L-RT-01/02) | 1 set | swl_Q px x 1430..1566, y 1211..1360 | as L-RT-01/02 | on floor front of table | on floor | pale wood, rope | swl_Q | same pieces as L-RT-01/02 |
| L-PO-01 | rolled_poles_left | cream/tan canvas roll with two dark tie bands | 1 | gh px x 948..985, y 865..1075; swl_P px source x 1627..1680, y 867..1120; plan base (5.90, -7.1, 0) -> final (4.602, -7.1) | 2.4 long x 0.17 dia | leans 25 deg to wall (+x), base on floor | base on floor; top rests on wall/top contact x 6.91 base | cream canvas, dark painted line motif, two dark tie bands | swl_P, swl_N, swl_AC, gh_T | plan + crop |
| L-PO-02 | rolled_poles_left | brown/tan roll behind L-PO-01 | 1 | swl_P/AC px source x 1645..1690, y 900..1120; gh px x 975..1000, y 880..1075 | 2.3 long x 0.16 dia | leans with L-PO-01, supported on bundle | base on floor, rests on L-PO-01 | brown/tan canvas roll with strap band | swl_AC, swl_P, gh_S | plan + crop |
| L-PO-03 | rolled_poles_left | third darker roll/pole (partly visible) | 1 | swl_T px source x 1690..1730, y 900..1080; gh_S px x 935..955, y 880..1060 | 2.2 long x 0.14 dia | leans with bundle | base on floor, against wall/post bundle | dark brown canvas/wood pole | swl_T, gh_S, gh_T | plan count 3; 2 rolls clear + 1 partly occluded, blocker |
| L-CH-01 | chairs | chair_left (at prop table, aisle side) | 1 | plan (4.7, -6.4, 0) yaw -35 -> final (3.67, -6.4); concept box 1280px (471..505, 452..507); gh px 1001..1073, y 960..1077 | 0.50 x 0.50 x 0.95 per plan | faces table (yaw -35) | 4 feet on floor | warm wood armless chair, curved crest rail, 3 vertical back slats, flat seat, 4 legs with side stretchers | gh_S, swl_S, swl_O | plan + crop |
| L-CH-02 | chairs | chair_left_2 (second wooden chair near poles/frames) | 1 | plan (5.75, -7.9, 0) yaw 25 -> final (4.49, -7.9); swl px source x 1710..1787, y 1023..1120; gh px 965..1010, y 965..1080 | 0.50 x 0.50 x 0.95 per plan | yaw 25, back toward wall | 4 feet on floor, behind L-CH-01 | wood chair, curved crest rail, slat back, seat, legs | swl_S, swl_AC, gh_S, gh_D | plan + crop |
| L-LD-01 | ladders | tall wooden ladder leaning wall near prop table | 1 | plan ladder_left base (6.537, -4.55, 0) -> final (5.10, -4.55) yaw 90 lean 10; swl_AC px source x 1698..1740, y 847..1057 | 0.50 wide x 0.14 x 2.45 per plan; 6 rungs visible (plan 7) | yaw 90 (width along wall), leans 10 deg to +x wall | feet on floor; rail tops on wall x 5.46 at z 2.41 | dark aged wood rails, 6 visible rungs | swl_AC, swl_S, gh_T, gh_D | plan + crop; rung count 6 vs 7 open |
| L-LD-02 | ladders | shorter wooden ladder leaning in front of L-LD-01 | 1 | swl_AC px source x 1657..1703, y 897..1057 | 0.40 wide x 2.0 tall, 4 to 5 rungs | leans toward wall, in front of L-LD-01 | feet on floor; top on wall/frames | pale wood rails, 4 to 5 rungs | swl_AC, swl_S | crop; MISSING from plan |
| L-LD-03 | ladders | leaning wooden easel / trestle rails at stage-left post | 1 | swl_AC/O px source x 1867..1920, y 953..1120; gh_S/T px 1010..1060, y 880..1075 | 2 rails 2.2 tall, 0.06 wide, cross peg at z 1.2 | leans against stage-left post aisle face | feet on floor; rails lean on post y -8.4 face | pale wood rails, horizontal peg/hook, dark boss at peg | swl_AC, swl_O, gh_S, gh_T | crop; MISSING from plan |
| L-FR-01 | frames_left_b | wooden-framed canvas panel, entrance side of prop table (front) | 1 | swl_P px source x 1493..1571, y 812..980 | 0.80 x 0.15 x 1.55 | yaw 90, leans to wall | base on floor; top on wall | pale wood frame with vertical stile, grey-brown canvas panel | swl_P, swl_N | crop; plan says 3 panels 0.75 x 0.18 x 1.05 |
| L-FR-02 | frames_left_b | wooden frame/panel behind L-FR-01 | 1 | swl_P px source x 1550..1600, y 830..1000 | 0.70 x 0.12 x 1.40 | leans with L-FR-01 | base on floor; rests on L-FR-01 | pale wood rectangular frame | swl_P, swl_N | crop |
| L-FR-03 | frames_left_b | dark grey canvas panel, stage side of prop table | 1 | swl_AC px source x 1647..1713, y 900..1053 | 0.55 x 0.12 x 1.35 | leans to wall | base on floor; top on wall | dark wood frame, grey canvas face | swl_AC, swl_S | crop |
| L-FR-04 | frames_left_b | wooden slatted frame/panel with blue sticker | 1 | swl_AC px source x 1723..1797, y 927..1053 | 0.65 x 0.10 x 1.15 | leans to wall, behind ladders | base on floor; top on wall | light brown wood frame with horizontal slats and blue label | swl_AC, swl_S, gh_AG? | crop; MISSING/conflict vs plan frames_left_b |
| L-FR-05 | frames_left_b | two wooden trellis/lattice frames leaning wall behind workbench | 2 | gh px x 653..745, y 803..1000 (front) and x 620..692, y 798..980 (back) | each 0.42 wide x 0.10 x 1.15 | lean on brick wall behind bench | base on floor behind bench; top on wall | pale wood, 2 stiles each, 3 to 4 crossbars, square lattice | gh_AG, gh_AJ, gh_M, gh_P | crop; MISSING from plan; conflicts with shelf_a wall bay |
| L-SC-01 | stage_left | small slatted wooden crate at stage-left post foot | 1 | swl_AC/O px source x 1820..1880, y 1087..1120+ (base cut) | 0.30 x 0.28 x 0.26 | slot handles on two faces | on floor beside post y -8.4 room side | pale wood slatted crate, cutout handles | swl_AC, swl_O, swl_S | crop; MISSING from plan |
| L-ST-01 | stage_left | crate_stage_left chest | 1 | plan (3.35, -10.0, 0.55) yaw 12 -> final (2.61, -10.0, 0.55); ev_AO px full 1125..1180, y 880..945 | 0.65 x 0.45 x 0.50 per plan | yaw 12, front to room | on stage deck z 0.55 at stage front-left corner | grey-green painted chest, pale metal corner straps and edge bands, brass latch, pale flat item/lid ridge on top | ev_AO, swl_D, gh_U, gh_AI | plan + crop |
| L-ST-02 | stage_left | stage_spotlight_left (tripod brass spotlight) | 1 | plan (3.15, -10.05, 0.55) -> final (2.457, -10.05, 0.55) aim (1.3, -8.2, 1.6) beam target (1.1, -13.0, 1.45); ev_AO px | 0.75 x 0.75 x 1.7 per plan | tripod legs on stage; barrel aimed at curtain | 3 iron legs on stage deck; head on stand | brass barrel with lens (lit warm ev), iron yoke, brass stand, 3 legs | ev_AO | plan + crop |
| L-ST-03 | stage_left | stage curtain left drape, tie-back and gold tassel | 1 set | stage left edge x final +2.535.., y -13.85..-9.6; gh_AI px | curtain z 0.55..3.35 per plan | pleated, gathered by cord tie-back with tassel | hangs from rail; drape pools on stage | crimson velvet pleats, gold cord tie-back, gold tassel | gh_AI, ev_AO | plan S18-S19 + crop |
| L-ST-04 | stage_left | armchair (hero stage) edge | 1 | plan (1.1, -11.0, 0.55) -> final (0.86, -11.0, 0.55); gh_AI px x 1200..1360 | 0.95 x 0.85 x 1.35 per plan | faces +y | on stage deck | carved dark wood frame, red velvet tufted back/seat, gold carved crest | gh_AI | plan + crop (mostly outside left region) |
| L-ST-05 | stage_left | left-of-centre truss-hung lit lantern (ev) | 2 | ev full px: stage apron lantern left of centre; aisle lantern centre; plan anchors (0.3, -8.4, 4.95) drop 1.0 and (1.1, -2.8, 4.95) drop 0.8 | 0.35 dia per plan | hangs vertical from tie beams | chain top on tie beam underside z 4.95 | brass cap, glass globe, flame/bulb, base, chain | ev full, ev left | plan rows hanging_lantern_stage, hanging_lantern_aisle_a; visible lit in ev |

#### 2.12 Posts y 2.8, -2.8, -8.4 with hanging items and cages

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L-PS-01 | post y 2.8 | pier lantern on bracket | 1 | plan (4.47, 2.8, 2.55) -> final (3.49, 2.8, 2.55); ev px full x 550..625, y 617..760 | 0.28 x 0.28 x 0.42 per plan; bracket arm 0.15; wall plate 0.05 x 0.12 | hangs by wire bail from curved iron bracket arm; arm plate on post aisle face | bracket plate bolted to post face; lantern body hangs beside post | dark iron: wall plate, curved arm with loop hook; lantern with round base font, clear glass globe, 2 crossed wire guards, 2 side tubes, chimney top cap, wire bail handle; lit warm in ev, absent in gh/ac/swl post view | ev_AM, ev full | plan + crop |
| L-PS-02 | post y -2.8 | post_ladle_left (iron dipper) | 1 | plan (4.59, -2.8, 1.98) -> final (3.58, -2.8, 1.98); concept box 1280px (365..376, 374..417); gh_P px 776..799, y 795..886 | handle 0.28 long, bowl 0.11 dia x 0.06 deep | hangs vertical, handle up, round bowl at bottom facing out | iron hook plate on post room face; ladle handle hooked at top | blackened iron, S-curved flat handle, shallow round bowl with rim | gh_P, gh_Z, swl_T | plan + crop |
| L-PS-03 | post y -2.8 | post_rope_left (rope hank on peg) | 1 | plan (4.59, -2.8, 1.55) -> final (3.58, -2.8, 1.55); concept box 1280px (381..400, 372..426); gh_P px 810..850, y 791..905 | 5 to 6 loops, hank 0.24 wide x 0.52 tall | hangs vertical on peg | thick iron peg with round head on post face, right of ladle; loops over peg | thick pale-brown twisted rope, 5 to 6 loops, knot ends | gh_P, gh_Z, swl_T | plan + crop |
| L-PS-04 | post y -8.4 | post_rope_left_stage (pale rope hank on peg) | 1 | plan (4.59, -8.4, 1.55) -> final (3.58, -8.4, 1.55); concept box 1280px (468..485, 385..416); swl_T px source 1845..1875, y 855..935 | 6 loops, hank 0.20 wide x 0.50 tall | hangs vertical on peg | peg on post room face | pale thin rope, 6 loops, hanging tail | swl_T, swl_AC, swl_O, gh_T, gh_S | plan + crop |
| L-CG-01 | birdcage_hanging_left_entrance | bent iron wire hook over beam | 1 | gh_BC px x 275..345, y 540..700; plan anchor (5.71, 4.75, 3.15) -> final (4.45, 4.75, 3.15) | wire 0.30 long, 0.006 dia, twisted two-strand end | bent over beam underside, hook down | wraps beam edge; carries ring | grey iron wire | gh_BC, swl_X | plan + crop |
| L-CG-02 | birdcage_hanging_left_entrance | cage upper ring + ball finial | 1 | concept box 1280px (104..155, 303..374); gh px 215..340, y 645..790; swl px 365..475, y 640..760 | ring 0.05 dia; finial ball 0.03 | upright | top ring through wire hook | brass ring and ball finial | gh_X, swl_X | plan + crop |
| L-CG-03 | birdcage_hanging_left_entrance | dome ribs and vertical bars | 1 set | same cage body; gh_X | cage 0.42 dia x 0.62 tall per plan; 15 to 18 bars visible across front by scanline peak count | vertical bars, ribbed dome top | join shoulder hoop to base band | brass wire, 2 horizontal hoop bands, tall brass base band | gh_X, swl_H, swl_X | plan + scanline; total bar count blocker |
| L-CG-04 | birdcage_hanging_left_entrance | cage door frame | 1 | gh_X px x 222..280, y 755..790 | 0.12 wide x 0.20 tall | rectangle, lower-left front, hinged | set into bars above base band | brass wire door frame with hinge loops | gh_X | crop; MISSING from plan description |
| L-CG-05 | birdcage_hanging_left_entrance | small brass padlock/clasp on base band | 1 | gh_X px x 310..338, y 770..798 | 0.06 x 0.05 x 0.03 | hangs on right side of base band | base band right side | brass block clasp | gh_X | crop; MISSING from plan description |
| L-CG-06 | birdcage_hanging_left_mid | chain from rafter | 1 | gh_Z px chain above ring y 690..730; swl_T px source 1300, y 720..820 | 4 visible links in gh, 6 in swl; link 0.05 long | vertical | top on rafter underside y 0.9; bottom on cage ring | blackened iron chain links, connecting ring | gh_Z, swl_T | plan anchor (4.84, 0.9, 4.97) + crop; link count view difference |
| L-CG-07 | birdcage_hanging_left_mid | cage body (dome, bars, bands, base) | 1 | concept box 1280px (325..362, 341..395); gh_Z px x 682..800, y 700..860 | 0.42 dia x 0.62 per plan; 15 to 17 bars visible front by scanline peak count; 3 scalloped feet under base | vertical | hangs from chain; clears rack and bench | brass wire, ring + ball finial, dome ribs, 2 hoop bands, tall base band, scalloped base feet | gh_Z, swl_T, swl_Y | plan + scanline |
| L-CG-08 | birdcage_hanging_left_mid | inner grey object on cage floor | 1 | gh_Z px x 735..765, y 790..815 | 0.08 wide x 0.05 tall | sits on cage floor centre | on cage bottom | pale grey lump/feeder cup, matte | gh_Z | crop; MISSING from plan; identity open blocker |
| L-CG-09 | birdcage_resting | cage body (dome, bars, bands, base, top ring + finial) | 1 | plan (5.33, 5.5, 0.95) -> final (4.16, 5.5, 0.95); gh_Y px x 190..310, y 925..1045 | 0.40 dia x 0.62 per plan; 15 to 18 bars visible front by scanline peak count | upright, no chain | base ring underside on trunk_g top z 0.95 | brass wire, ball finial + ring, ribbed dome, 2 hoop bands, tall brass base band | gh_Y, swl_A, swl_Z | plan + scanline; interior appears empty, inner detail blocker |

Bar count method: a vertical luminance profile averaged over the straight body
of each cage (full-res 2720 px) was peak-counted (spacing 5 to 8 px, cage
width 118 to 128 px); counts match visual counting on the 5x crops
(15 to 18 bars visible across the front half). The rear half is hidden; the
total circumference count is an open blocker, not doubled here.

---

### 3. Cluster expansions (summary views)

#### 3.1 Wall shelf left_b (entrance, gh view governs) - 11 pieces
- Top board: wooden box with latch (L-SB-01); tan box with label/handle (L-SB-02).
- Shelf 1: dark red-brown box (L-SB-03); brown leather trunk with brass
  corners and rope handle (L-SB-04); flat dark portfolio (L-SB-05); dark
  leather case upper (L-SB-06); dark leather case lower (L-SB-07).
- Shelf 2: tan/olive box with brass caps (L-SB-08); dark trunk with brass
  corners (L-SB-09); dark box left in shadow (L-SB-10).
- Base: dark crate/box (L-SB-11), candidate for crate_left_1.
- Beside shelf on floor: 2-drawer cabinet (L-E01), tall light chest
  (L-E02), red-brown upright case (L-E03, contact open).

#### 3.2 Wall shelf left_a (swl view) - 11 visible pieces + 1 hidden board
- Top board: dark wood box (L-SA-01); brown wood box with latch (L-SA-02);
  tan box with dark label (L-SA-03).
- Shelf 2: dark red box (L-SA-04); brown leather trunk with rope handle
  (L-SA-05); flat portfolio (L-SA-06); 2 stacked dark leather cases
  (L-SA-07, L-SA-08).
- Shelf 3: tan/olive box with brass caps (L-SA-09); dark trunk (L-SA-10);
  dark box in shadow (L-SA-11).
- Shelf 4: hidden behind the bench (L-SA-12, blocker).
- Leaning plank right of shelf (L-SA-13).

#### 3.3 Left workbench top - 14 pieces
- Entrance half: rounded-top red-brown box with iron latch (L-WB-04); dark
  wooden box behind it (L-WB-05); small brass cube lock box (L-WB-06).
- Centre: red velvet-lined open case/tray (L-WB-07); chain heap strands 1,
  2, 3 (L-WB-12..14) with large oval ring/hook and clasp.
- Stage half: galvanised kettle with tall bail handle (L-WB-08);
  galvanised jug/canister (L-WB-09); grey tin box (L-WB-10); flat iron tool
  (L-WB-11); open-lid wooden box on bench end (L-WB-24).
- No bottles, jars or cups appear on the left bench top in any picture.

#### 3.4 Workbench chains and floor locks - 3 drapes, 3 floor coils, 3 padlocks
- Drape 1 (entrance half, plan 11 links) -> floor coil 1 (L-WB-18) -> flat
  heart/oval padlock 1 (L-WB-21).
- Drape 2 (centre, plan 10 links) -> floor coil 2 (L-WB-19) -> floor chain
  run -> barrel padlock (L-WB-22) -> heavy links -> flat ring/clasp lock 3
  (L-WB-23).
- Drape 3 (stage half, plan 9 links) -> floor coil 3 (L-WB-20) near lock 3.
- Plan gives 2 padlocks; pictures show 3 locks (heart padlock, barrel
  padlock, ring/clasp lock) joined by heavy floor links.

#### 3.5 Lower shelf of workbench_left - 6 pieces
- Left: wooden crate (L-WB-26) with dark chain/rope coil on top (L-WB-27).
- Centre: wooden box/crate (L-WB-28); black box with brass corners and latch
  (L-WB-29).
- Right: tan wooden box with drop handle and latch (L-WB-30); slatted box
  behind (L-WB-31).

#### 3.6 Cape rack
- Base: 4 curved splayed legs (L-CR-01..04), 4th hidden; circular ring
  stretcher (L-CR-05); turned pole (L-CR-06); ball finial (L-CR-07); curved
  crossbar with scroll ends (L-CR-08); 4 scroll hooks (L-CR-09..12).
- Headwear: 2 black silk top hats tilted left and right (L-CR-13, L-CR-14).
- Garments: 4 (long black coat far left, black cape centre-left, narrow dark
  garment behind pole, dark robe with red-purple lining on pale wood hanger
  L-CR-19). Plan lists 3 garments (2 capes + 1 robe).

#### 3.7 Prop table cluster
- Table (L-PT-01) with arch lantern on grey metal base plate (L-PT-02),
  wire coil pile right of lantern (L-PT-03).
- Under table: dark stave bin (L-PT-04).
- In front/right on floor: brown leather trunk (L-BT-01 = L-PT-05) and
  rope-tied light crate + floor rope coil (L-RT-01, L-RT-02 = L-PT-06).

#### 3.8 Stage-left bay leaning group
- Ladder_left with 6 visible rungs (L-LD-01); shorter ladder in front
  (L-LD-02); easel/trestle rails on post y -8.4 (L-LD-03).
- 4 leaning panels: 2 wooden-framed canvas panels entrance-side of prop
  table (L-FR-01, L-FR-02); dark grey panel (L-FR-03); slatted wooden panel
  with blue sticker (L-FR-04).
- 2 wooden trellis frames leaning on wall behind workbench (L-FR-05).
- Small slatted crate at post foot (L-SC-01).

#### 3.9 Wall rails piece counts (all left wall rails)
- Entrance rail visible in gh: 1 board + 6 hooks + 17 hanging pieces
  (chains, weights, hasps, leaf pendants, padlocks, rings, chain bundle) =
  24 pieces.
- Mid-left rail visible in swl: 1 board + 8 hooks + 16 hanging pieces = 25
  pieces.

---

### 4. Missing from the plan and layout (visible pieces with no row)

| # | missing piece | visible evidence | nearest plan row | note |
| --- | --- | --- | --- | --- |
| M1 | Rope-tied light wooden crate on floor near prop table (L-RT-01) | gh_R, swl_Q, swl_P, swl_C, swl_C | none (nearest is crate_left_2 or crate_left_3, both are other boxes) | distinct box with vertical rope handle, pale wood |
| M2 | Brown leather trunk with lid seam and studs on floor in front of prop table (L-BT-01) | swl_AD, swl_Q, gh_R, gh_AB | none | not in layout |
| M3 | Wooden two-drawer cabinet beside shelf_b (L-E01) | gh_AA, gh_BF, gh_BD | none | 2 drawers, round knobs |
| M4 | Tall light-wood chest beside L-E01 (L-E02) | gh_AA, gh_BF | none | |
| M5 | Red-brown leather upright case above/behind L-E02 (L-E03) | gh_AA, gh_H | none | |
| M6 | Large wooden framed panel leaning on wall behind trunk_d (L-FR-E) | gh_V, gh_I | frames_left (leans on trunk_g instead) | separate panel toward entrance |
| M7 | Leaning wooden plank against wall right of shelf_a (L-SA-13) | swl_W, swl_AB, gh_M | none | |
| M8 | Two wooden trellis/lattice frames leaning wall behind workbench (L-FR-05) | gh_AG, gh_AJ, gh_M, gh_P | none | conflicts with shelf_a wall bay |
| M9 | Curved wooden bow / bentwood piece at bench stage end (L-WB-25) | gh_M, gh_AB, gh_AL, swl_R, swl_T | none | |
| M10 | Open-lid wooden box on bench stage end (L-WB-24) | gh_AB, gh_AJ, gh_AL, swl_AB | bench clutter aggregate count 10 | no row |
| M11 | Shorter ladder in front of ladder_left (L-LD-02) | swl_AC, swl_S | ladder_left only | |
| M12 | Leaning easel/trestle rails at post y -8.4 (L-LD-03) | swl_AC, swl_O, gh_S, gh_T | none | |
| M13 | Small slatted crate at post y -8.4 foot (L-SC-01) | swl_AC, swl_O, swl_S | none | |
| M14 | 2 extra leaning panels in stage bay (L-FR-01/02/03/04 total 4 vs 3) | swl_P, swl_AC | frames_left_b count 3, size 0.75 x 0.18 x 1.05 | visible panels taller 1.15 to 1.55 m |
| M15 | Wire coil / spring pile on prop table (L-PT-03) | swl_N, gh_AE, ev_AN | none | |
| M16 | Dark stave bin under prop table (L-PT-04) | swl_AD, swl_Q, swl_N, swl_P | tub_left placed at (5.15, -7.35) 0.5 dia | relocated under table, smaller 0.28 dia |
| M17 | Inner grey object inside birdcage_hanging_left_mid (L-CG-08) | gh_Z | none | identity open |
| M18 | Cage door frame and small brass padlock on entrance cage (L-CG-04/05) | gh_X | none | |
| M19 | Ring stretcher at cape rack base (L-CR-05) | gh_BH, gh_K | base cross feet only | |
| M20 | 4th hanging garment on cape rack (L-CR-17 or L-CR-15..18 total 4) | gh_L, gh_K | 2 capes + 1 robe | |
| M21 | Chain/rope coil on lower-shelf crate (L-WB-27) | gh_AK, swl_K | none | |
| M22 | Small grey tin box on bench (L-WB-10) | swl_AB, gh_AL | none | |
| M23 | Red velvet-lined open case on bench (L-WB-07) | swl_J, swl_AB | none | |
| M24 | Small brass cube lock box on bench (L-WB-06) | swl_J, swl_AB | none | |
| M25 | Barrel padlock and ring/clasp lock on floor (L-WB-22, L-WB-23) | gh_BA, swl_BA | 2 padlocks per bench | visible 3 locks |
| M26 | Per-piece child rows for both shelf contents (22 visible pieces), bench top, lower shelf and both wall rails | gh_AD, swl_W, swl_K, gh_W, swl_V | plan has aggregate rows only; plan section 9 notes child rows open | open T-01 |
| M27 | Dark crate/box at shelf_b base (L-SB-11) | swl_G, swl_BJ | crate_left_1 (5.55, 6.4) | candidate only, unverified |

---

### 5. Plan contradictions and count comparison

#### 5.1 Count comparison (visible pictures vs plan rows vs layout)

| item group | visible count (this inventory) | plan / layout count | verdict |
| --- | --- | --- | --- |
| entrance wall rail hooks and pieces | 6 hooks, 5 loaded, 17 pieces on 1 board | chains_left_b 6 chains + hooks_wall_left_b 4 hooks = 10 pieces (2 rails) | visible 17 hanging pieces on 1 board; plan gives 10 pieces across 2 rails (chains_left_b and hooks_wall_left_b) and splits one visible board into two rails; gh shows 1 board with 6 hooks |
| mid wall rail hooks and pieces | 8 hooks, 8 loaded, 16 pieces on 1 board | chains_left 6 chains + hooks_wall_left 4 hooks = 10 pieces | visible 8 hooks vs plan 10 pieces; 1 board in swl |
| wall shelf left_a contents | 11 visible + board 4 hidden | 6 | plan under-counts by 5 visible pieces |
| wall shelf left_b contents | 11 visible | 7 | plan under-counts by 4 pieces |
| workbench_left top items | 14 | 10 ("3 boxes/cases, 4 bottles/jars, 2 cups, 1 chain coil") | count mismatch; bottle/jar/cup classes absent; box/case/kettle/jug/tool/red tray present |
| workbench_left lower shelf | 6 | 5 | mismatch |
| workbench_left chain floor locks | 3 locks + 3 coils | 2 padlocks + 3 coils | mismatch |
| workbench_left tools | 1 flat iron tool | bench_tools set of 5 tools per bench | mismatch on left bench |
| cape rack garments | 4 garments | 2 capes + 1 robe = 3 | mismatch |
| cape rack hats | 2 | 2 | match |
| cape rack base feet | 3 visible, 4th hidden | 4-foot cross base | match (hidden) |
| birdcage bars (each of 3 cages) | 15 to 18 visible front bars | 8 bars | builder has 8 bars; visible front alone exceeds 8 |
| birdcage_hanging_left_entrance extra parts | door frame + brass padlock | none listed | missing |
| birdcage_hanging_left_mid inner object | 1 grey object | none listed | missing |
| prop table length | visible top 0.60 x 0.85 (swl_N px) | 0.6 x 1.4 x 0.85 | length conflict, open blocker |
| arch lantern base | flat grey metal plate 0.42 x 0.30 | builder wood cylinder base 0.24 dia | mismatch |
| tub_left | dark stave bin 0.28 dia x 0.36 under prop table | 0.5 dia x 0.45 standing floor (5.15, -7.35) | mismatch in size and place |
| frames_left_b | 4 panels, heights 1.15 to 1.55 | 3 panels 0.75 x 0.18 x 1.05 | mismatch |
| frames_left | 2 aluminium panels + 1 wooden board + 1 extra panel sliver | 3 panels | count matches if sliver is frame return (open blocker) |
| ladder_left rungs | 6 visible | 7 | open blocker (occlusion) |
| rolled_poles_left | 2 clear + 1 partial | 3 | unverified third |
| crate_left_2 | strapped chest 0.85 x 0.55 x 0.52 | slatted crate 0.65 x 0.5 x 0.5 | type and size mismatch |
| trunk_b height | visible band 0.35 m (swl_BJ 330 px over stack) | 0.26 | mismatch |
| hatbox_left_entrance | removed from the registry and builder (not visible in any crop) | - | dropped from the scene |
| chains_floor_left | not visible in any crop | 1 at (4.9, 6.3) | unsupported by pictures; blocker |
| crate_left_1 | not visible; candidate dark base box L-SB-11 | 1 at (5.55, 6.4) | unverified; blocker |
| rope_floor_left | floor coil beside rope-tied crate near prop table (L-RT-02) | coil at bench foot (2.34, 2.16) | place recorded |

#### 5.2 View conflicts inside the pictures
1. Shelf_b top boxes: gh shows wooden box with latch + tan box with label;
   swl shows tan box with dark shield label + dovetail wooden crate
   (L-SB-02x). gh governs hero composition per plan.
2. Shelf_b and shelf_a contents repeat the same arrangement in gh and swl_W
   (red box, brown trunk with rope handle, stacked dark cases, tan box);
   swl_G shows shelf_b with 2 red-brown cases on shelf 2 and a drawer box on
   shelf 3. Recorded as picture inconsistency.
3. trunk_g trim: silver/aluminium edges and corner caps in gh; brass/brown
   straps and large brass latch in swl_Z.
4. swl shows an invented extra timber post directly behind the prop table
   (swl px source x 1573..1627) between the real post y -2.8 (ladle and rope)
   and post y -8.4 (pale rope hank); gh shows only posts y -2.8 and -8.4 in
   this bay. Matches plan note that swl invents wall depth.
5. swl shows an unlit hurricane wall lantern on the brick wall above
   shelf_a; ev shows the same lantern type lit on a bracket on post y 2.8
   (L-PS-01). Plan treats them as one fixture in two positions; recorded,
   no second lantern built.
6. gh/ac/ev show two trellis frames leaning the wall behind workbench where
   swl shows shelf_a; plan keeps shelf_a and omits the trellis frames
   (L-FR-05 missing row).
7. Birdcage_hanging_left_mid chain: 4 links visible in gh_Z, 6 links with
   connecting ring visible in swl_T.
8. vb mirrors and rearranges the left cluster (cape rack, bench, cages,
   shelf, rails, trunk stack, prop table all present but reordered);
   structure and count cross-check only.

#### 5.3 Placement contradictions against the plan hero camera

`proj.py` projects final-frame points with the plan hero camera. Landmark
residuals in the plan check reach 85 px (1280px); the near-left entrance
cluster falls outside the frame.

| item | plan layout final pos | projected centre 2720 px | visible concept box 2720 px | residual / verdict |
| --- | --- | --- | --- | --- |
| wall_shelf_left_b | (5.45, 6.8, 0) | (-391, 1376) | (250..433, 845..1140) visible shelf | off-frame left; visible shelf matches shelf_a projection (381 x) not shelf_b |
| wall_shelf_left_a | (5.45, 1.6, 0) | (381, 1142) | concept visible shelf (250..433, 845..1140) | lands on the concept's entrance shelf box; shelf_a is hidden behind the cape rack in concept geometry |
| chains_left_b | (5.40, 8.6, 1.75) | (-994, 802) | entrance rail (0..205, 795..1020) | off-frame; visible rail matches chains_left projection (112, 787) |
| hooks_wall_left_b | (5.37, 9.45, 1.95) | (-1472, 687) | same entrance rail | off-frame |
| chains_left | (5.40, 4.3, 1.9) | (112, 787) | entrance rail (0..205, 795..1020) | projected where the concept shows the entrance rail, not the mid rail |
| hooks_wall_left | (5.37, 5.2, 1.95) | (-15, 768) | left frame edge | at/over left frame edge |
| trunk_g | (4.16, 5.5, 0) | (244, 1288) | resting cage/trunk (150..310, 925..1215) | x close, y lower than concept by 70 px at base |
| trunk_d | (3.94, 6.95, 0) | (65, 1388) | (0..150, 1010..1215) | close |
| crate_left_1 | (4.33, 6.4, 0) | (48, 1345) | not visible | hidden behind stack in concept; off-frame area |
| hatbox_left_entrance | removed | - | - | dropped from the scene |
| post_rope_left | (3.58, -2.8, 1.55) | (894, 858) | (810..850, 791..905) | +44 px x (plan check lists borderline +30 x in 1280 = +64 in 2720) |
| post_ladle_left | (3.58, -2.8, 1.98) | (894, 819) | (776..799, 795..886) | +95 px x (plan check FAIL -50 px in 1280) |
| rolled_poles_left | (4.60, -7.1, 1.2) | (886, 892) | (944..997, 814..1060) | -58 px x |
| chair_left | (3.67, -6.4, 0.5) | (968, 968) | (1001..1073, 960..1077) | -33 px x, close |
| arch_lantern | (4.29, -5.8, 1.15) | (888, 900) | (884..939, 865..950) | passes |
| prop_table | (4.29, -5.8, 0.45) | (887, 978) | (878..980, 950..1105) | passes |
| workbench_left | (2.90, 3.0, 0.5) | (770, 1079) | (659..901, 960..1245) | inside box |
| cape_rack | (3.03, 5.73, 1.2) | (528, 969) | (421..620, 769..1377) | inside box |
| crate_left_3 | (2.57, 5.3, 0.3) | (687, 1198) | (629..735, 1173..1277) | inside box (concept box for crate_left_3 was measured at 1280px 296..346, 552..601; plan check gave FAIL -63 px using its earlier box 296..346, 552..601 because projection is (323, 601) in 1280) |
| crate_left_2 | (2.20, 2.52, 0.35) | (932, 1098) | (878..990, 1075..1164) | inside box |
| birdcage_hanging_left_entrance | body centre (4.45, 4.75, 2.1) | (279, 724) | (221..329, 644..795) | inside box |
| birdcage_hanging_left_mid | body centre (3.78, 0.9, 2.0) | (724, 786) | (691..769, 725..839) | inside box |
| post_rope_left_stage | (3.58, -8.4, 1.55) | (1013, 855) | (995..1031, 818..884) | passes |
| crate_stage_left | (2.61, -10.0, 0.55) | (1124, 945) | stage front-left corner | passes |

Consequence: with the current layout positions, the hero camera cannot show
wall_shelf_left_b, the entrance rail, or the entrance trunk group at the
concept boxes; the hero render instead shows shelf_a and chains_left in that
wall stretch. The plain fixed offset of hall x by 0.78 pushes the near-left
wall off-frame (half-FOV 36.9 deg at 24 mm; lateral 5.45 m at depth 6.65 m
is 39.3 deg off axis). This must be resolved by the plan owner (camera,
hall width, or cluster y positions); this inventory only records the
measured conflict.

#### 5.4 Other plan wording conflicts
- Plan row `workbench_left_top_clutter` lists bottles, jars and cups on the
  left bench top; none appear in any of the five pictures.
- Plan row `bench_tools` lists 5 tools per bench; left bench shows 1 flat
  iron tool plus chain rings/clasps.
- Plan row `arch_lantern` lists "round ornament" and the builder uses a
  round wood base; pictures show a flat grey metal base plate and no round
  ornament on front (the front is a brass arch frame with 4 panels and
  arched opening).
- Plan row `tub_left` is placed at (5.15, -7.35) standing 0.5 dia; no tub
  stands there in swl or gh; the dark stave bin sits under the prop table.
- Plan rows `chains_floor_left` has no picture
  evidence in the five left crops; `crate_left_1` has only the candidate
  dark base box L-SB-11.

---

### 6. Unmeasurable blockers (open rows)

| id | blocker | why it stays open | what would close it |
| --- | --- | --- | --- |
| B1 | entrance rail left end and any hook left of gh frame edge | board is cut by gh frame x = 0 px | wider crop of gh or swl entrance view; calibrated swl camera |
| B2 | wall_shelf_left_b shelf 4 / base contents behind trunk stack | hidden by trunk_g, trunk_d and stack in gh; swl shows shelf edge cut | side or back camera view |
| B3 | wall_shelf_left_a shelf 4 contents | hidden behind bench in swl; hidden behind cape rack/post in gh | side camera from stage-left |
| B4 | total bar count around each birdcage (rear half) | rear bars hidden by cage interior and brick; only front half countable | model rule with front count + cage diameter; or close-up of another cage |
| B5 | inner object identity in birdcage_hanging_left_mid | 0.08 m pale grey lump, no surface detail at 2720 px | closer concept crop or owner call |
| B6 | rest cage inner detail and entrance cage interior | dark, bars hide depth | close-up |
| B7 | cape rack 4th leg and hook count behind garments | hidden by garments in gh and swl | side view |
| B8 | contact of red upright case L-E03 (on chest vs floor behind) | base line hidden behind tall chest | side view |
| B9 | base of leaning wooden frame L-FR-E behind trunk_d | hidden by trunk_d, trunk_g, stack | side view |
| B10 | 3rd rolled pole L-PO-03 | occluded by front roll and post | stage-left view without rolls shifted |
| B11 | ladder_left rung count (6 visible vs 7 plan) | top/bottom rung occluded by chair/frames | side view |
| B12 | prop table exact top size and leg spacing | swl_N shows 0.60 x 0.85 top; gh perspective compresses length; plan says 1.4 long | calibrated camera measurement or top-down view |
| B13 | world coordinates of all unplanned floor items (L-RT, L-BT, L-E01..03, L-PT-04, L-SC-01) | inv through plan hero camera carries 50 px landmark residual and off-frame near-left error; swl camera not calibrated | calibrated concept cameras from plan recovery |
| B14 | exact link counts of bench chains (plan 11, 10, 9) | individual links merge at 2720 px on drapes (readable in swl_AB for the right drapes only) | close-up or keep plan counts with measured pixel length |
| B15 | crate_left_1, chains_floor_left | not found in any left crop | confirm from another view or drop as picture-unsupported; hatbox_left_entrance removed from the scene |
| B16 | frames_left extra sliver L-FL-04 | 0.10 m dark/silver edge may be side return of L-FL-01 | close-up or 3D rule |
| B17 | dark shelf-3-left box L-SA-11 and L-SB-10 details | in shadow behind bars/stack | brightened crop |

---

### 7. Provenance of this inventory

- Hard rules read: `/Users/ram/dev/3d-objects-textures-aaa-skill/3d-objects-textures-aaa/references/scene-plan.md`, section "Hard rules: exact inventory, no approximations (owner ruling, 2026-12-17)".
- Plan and layout read: `/Users/ram/dev/tandoor/local/concepts/warehouse/scene-plan.md` (765 lines), `/Users/ram/dev/tandoor/local/warehouse/layout.json` (107 items), `/Users/ram/dev/tandoor/local/warehouse/build_mockup.py` (builder handlers for each cluster).
- Projection: `/Users/ram/dev/tandoor/local/warehouse/exact-inventory/proj.py` (hero camera from `/Users/ram/dev/tandoor/local/warehouse/inventory/camera-hero.json`).
- Crops (66 files): `/Users/ram/dev/tandoor/local/warehouse/exact-inventory/left-crops/` (full views `full_gh/ac/ev/vb/swl.png`, section crops `gh_A..F`, `swl_A..F`, item zooms `gh_G..BM`, `swl_G..BG`, `ac_left_full`, `ev_left_full`, `vb_right_*`).
- No edits were made to the plan, layout, builder or renders.

## Exact child inventory: right side (x negative)

### Method and coordinates

- Source pictures are 2720 x 1530 px (vb 2720 x 1520 px). All pixel boxes below
  are full-resolution pixels `(x0..x1, y0..y1)` read on the named crop. Crop
  files sit in `/Users/ram/dev/tandoor/local/warehouse/exact-inventory/crops-right/`.
- Every crop was read alone at the listed zoom. Counts are made by eye at 1:1
  or higher zoom, except where a pixel scan is named.
- Hero camera model check: `inventory/camera-hero.json` (pos 0,13.45,2.10;
  target 0,-9,2.10; lens 24 mm; width 1280 -> scale 2.125 to 2720; x_scale
  0.78 applied to world x). Projection of plan positions with x_scale 0.78
  lands on the table centre, cabinet and posts within 10-85 px horizontally;
  the fitted vertical landmarks sit within tolerance (tie beam residuals
  +11.6/-10.4 px). World heights below are still taken from the plan rows,
  not read back from pixels.
  Horizontal "plan-frame" positions are given only where the plan already
  states them, and are checked against the visible pixel box.
- Length scale on the hero table plane: crystal ball diameter 134 px
  (2330..2464 px, ev/gh) and leftmost candlestick total height ~213 px. With
  the plan's 0.27 m ball, 1 m = 496 px on the table; with the plan's 0.38 m
  candlestick, 1 m = 560 px. Cards measure 100-125 px long on that plane,
  i.e. 0.18-0.25 m at that scale: the concept draws oversized cards relative
  to the plan's 0.058 x 0.088 m card size (blocker B-01).
- No picture hides the fact that the five pictures disagree on the right side.
  Conflicts are recorded in section 6 and are not averaged away.

### Summary of counts (visible in the right-side crops)

| cluster | pieces counted | plan count (layout.json + scene-plan.md) | status |
| --- | --- | --- | --- |
| fortune table cluster | table + cloth/fringe (1), crystal ball (1), stand (4 legs + ring + post), 3 candlesticks + 3 candles, 1 oil lantern (7 parts), 1 card stack + 4 face-up cards in gh/ac/ev, 5 laid cards + stack in vb, 2 bead clusters (~24 + ~10 beads, unresolvable exact), 0 key visible | 10 ids: table, ball, 3 candlesticks, lantern, 9 cards, beads+key | key missing; card count wrong; beads split into 2 clusters; card stack count open |
| rolls (backdrops) | 8 distinct rolls in swr (8 tops, 5-6 bases visible); 6 in gh; 4 rolls + 1 pale slat in vb | 6 tied upright rolls, heights 1.80-2.04, footprint 1.28 x 0.36 | built six-roll bundle matches gh and plan; swr shows extra rolls behind the post |
| right workbench (swr build) | top: 20 pieces + 1 chain heap + 1 padlock + 4 chain runs; lower shelf: 10 pieces; floor: 2 iron pieces + chain hook | 10-item generic clutter cluster + 5 lower + 1 lamp + 1 kettle + 1 tools set | plan cluster is generic; swr top count is 20 pieces, not 10 |
| right workbench (gh/ac/ev build) | table + 8 top pieces (different from swr) + ev-only gooseneck lamp | same id | the same id carries two different top arrangements across pictures |
| entrance chest table (gh/ac/ev) | table + drawer + 2-3 trunks/chest + contents + 1 crate + 1 sack + 1 round basket under | 1 merged set + 3 contents | box-on-stand is separate, not merged; extra under-table objects missing |
| black box on stand (gold panel) | 1 box + stand + 1 leaning ladder/trestle with rope + leaning boards | merged into entrance_chest_table | missing as its own 1.5 m object |
| diamond box group | box + stand + top cylinder + leaning arched panel + open flat case + red bowl + 2 trunks + straps pile | 1 diamond box + 3 trunks/suitcase | trunks not stacked (2 on floor); leaning panel, open case, bowl, straps pile, top cylinder missing |
| side table (stage corner) | table + 5-8 top objects + 1 leaning ladder + 2-3 leaning boards | 1 side table + 1 book | top clutter and ladder/boards missing or generic |
| cabinet | cabinet + crown + 2 glass shelves + 2 lower doors; shelf 1: 7 pieces; shelf 2: 8-9 pieces; shelf 3: 5 pieces; 1 long brass wand spanning shelves | 8 curios + 1 clock (9) | visible count 20-21 pieces + 4 card/vitrine items; plan count 8-9 |
| wall shelf right_a | shelf unit + 10 visible items (swr) / 8-9 (gh, vb) | 6 (generic) | count understated; items itemised |
| wall hook rail right | 1 plank + 6 hooks + 5 hanging chain/weight/ring assemblies (1 hook empty) | 1 rail + 6 pieces | matches count of 6 pieces; hook and piece shapes itemised |
| wall hoop(s) | 1 double-band brass/iron hoop over bench (swr), 1 multicolour-banded hoop over entrance table (gh/ac/ev, 5 colour bands) | hoop_right (2 bands) + hoop_entrance (1 plain iron ring 0.55) | entrance hoop is multicolour and 0.78 dia by pixel; plan says plain iron 0.55 |
| birdcages | hanging cage right (brass, 24 visible front bars, pale object inside in swr, empty-looking in gh) + resting cage on trunk (swr) + resting cage on low table (vb) + hanging cage visible in vb above shelf | 1 hanging + 1 resting | one extra resting cage in vb; inner object conflict |
| pulley | 1 wooden sheave + 2 rope strands + 1 iron hook (+ beam hook) | 1 block + ropes + hook | matches; block is single sheave |
| floor lantern | 1 lantern at swr post foot; not visible in gh hero frame | 1 | position hidden in hero by rolls/crate |
| post chain | post y=8.4 (swr): 1 hook + 1 chain (5-6 links) + 1 flat disc weight + 1 pear weight; plus rope coil on post by cabinet | 1 chain + oval ring | disc and pear weights are two pieces, not one ring |
| resting/entrance trunks | swr: 2 stacked trunks under shelf + 2 upright brown trunks + 1 black flight case + leaning black panel + drawer chest + wooden trunk + red-lined open chest + small red trunk; gh: 2 trunks on entrance table; vb: 2 trunks near diamond box on stool | trunk_h/i stack + suitcase_b + crate_right_2 + frames_right + ladder_right + hoop_entrance | gh/vb show the entrance wall mostly empty; swr shows a dense trunk cluster; conflicts listed |
| totes/crates | crate_right_1 + rope coil + trailing rope + rope handle; crate_right_2 only in swr-area; crate under entrance table; crate under side table in swr | 2 crates | crate under tables missing |

### Child-row table

Position: full-res concept pixel box on the named source picture, or the crop
carrying the measurement. Size: measured px width x height in that picture,
then derived metres where an anchor exists (method column). "Plan pos" is the
plan-frame value from scene-plan.md/layout.json for comparison only.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-FT-00 | hero-right | Fortune table cluster | 1 set | gh x 2040..2718, y 1235..1530; vb x 0..470, y 1050..1520 | dia 675 px (0.95 m at plan scale) | centre (-2.32, 9.6) plan; round top | floor | cloth, wood pedestal hidden | gh-fortune-table, gh-right-grid, vb-left-grid | outline measured on 1:1 grid |
| R-FT-01 | R-FT-00 | Round table with draped cloth | 1 | gh top ellipse x 2040..2718, y 1235..1420; cloth to bottom edge 1530 | top dia 675 px; cloth drop 430 px visible in vb to hem | round; cloth falls to floor | underside on floor | tan/olive woven cloth, dark wood pedestal hidden | gh-fortune-table, gh-table-edge, vb-table-all | ellipse edges read on grid crop |
| R-FT-02 | R-FT-00 | Cloth hem fringe | 1 band | gh x 2095..2310, y 1455..1530; vb x 0..470, y 1460..1520 | tassel length 55 px gh (0.10 m) | hem at floor | sewn to cloth hem | braided tassels, 40+ visible, wall of fringe | gh-table-edge, vb-left-grid | counted tassels per 100 px = 14 (gh) |
| R-FT-03 | R-FT-00 | Crystal ball | 1 | gh x 2330..2464, y 1135..1260; ev x 2343..2477, y 1135..1260 | dia 134 px (0.27 m plan anchor) | sphere centred on stand ring | rests in stand socket | clear glass, double reflection of room/windows | ev-ballstand, gh-fortune-table | circle fit on ev-ballstand at 7x |
| R-FT-04 | R-FT-03 | Brass stand | 1 | gh x 2318..2475, y 1230..1338 | 157 px wide x 108 px tall | 4 legs in square, ring stretcher | legs on cloth; socket under ball | 4 S-scroll legs with scroll feet, 1 circular ring stretcher, 1 centre post with socket | ev-ballstand | counted legs 4 (2 front, 2 rear) and ring at 7x |
| R-FT-05 | R-FT-00 | Candlestick 1 (leftmost) | 1 | gh x 2178..2246, y 1083..1348 | base 67 px dia (0.12 m plan), total height 265 px | upright, left of ball | base on cloth | silver/pewter ornate scalloped foot; brass baluster stem; brass cup; no bobeche ring | ev-cardstack, gh-rolls-zoom | box measured at 14x/8x; base has 8 scallop ribs counted |
| R-FT-06 | R-FT-05 | Candle 1 | 1 | gh x 2198..2224, y 1083..1265 | dia 26 px (0.05 m at 500 px/m), length 182 px (0.34 m) | upright, slight lean left | socketed in cup | white/ivory wax, dark wick; lit in ev (flame 24 px) | ev-table, gh-rolls-zoom | box at 8x |
| R-FT-07 | R-FT-00 | Candlestick 2 (centre-left) | 1 | gh x 2250..2318, y 1072..1348 | base 68 px dia, total ~276 px | upright, between stick 1 and ball | base on cloth | brass stepped circular foot, baluster stem, brass cup | gh-rolls-zoom, ev-cardstack | box at 8x |
| R-FT-08 | R-FT-07 | Candle 2 | 1 | gh x 2270..2296, y 1072..1262 | dia 26 px, length 190 px | upright | socketed | white wax, dark wick; lit in ev (flame 26 px) | ev-table, gh-rolls-zoom | box at 8x |
| R-FT-09 | R-FT-00 | Candlestick 3 (right of ball) | 1 | gh x 2490..2562, y 1088..1352 | base 72 px dia, total 264 px | upright | base on cloth | brass stepped circular foot, baluster stem, brass cup | ev-table, gh-cards-cd | box at 8x |
| R-FT-10 | R-FT-09 | Candle 3 | 1 | gh x 2510..2540, y 1088..1270 | dia 30 px, length 182 px | upright | socketed | white wax, dark wick; lit in ev (flame 28 px) | ev-table | box at 8x |
| R-FT-11 | R-FT-00 | Brass oil lantern | 1 | gh x 2564..2686, y 1088..1354 | 122 px wide x 266 px tall | upright, right rim | base on cloth; base overhangs rim? see C-04 | brass, glass globe, wire guard | ev-table, gh-fortune-table | box at 8x |
| R-FT-12 | R-FT-11 | Lantern base reservoir | 1 | gh x 2580..2670, y 1290..1354 | 90 x 64 px | horizontal disc with raised rim and filler cap left-front | supports chimney and globe | brass; round oil font; filler cap knob on front-left shoulder | ev-table | parts read at 7x |
| R-FT-13 | R-FT-11 | Lantern glass globe | 1 | gh x 2590..2665, y 1190..1300 | 75 x 110 px | bulbous cylinder | sits on font ring | clear glass, dark warm in ev with flame | ev-table | parts read at 7x |
| R-FT-14 | R-FT-11 | Lantern wire guard | 1 set | gh x 2586..2668, y 1195..1300 | 2 crossing wires + 2 side springs | X on front face | clipped to side tubes | galvanised wire X and vertical guide wires | ev-table | counted crossing wires at 7x |
| R-FT-15 | R-FT-11 | Lantern side tubes | 2 | gh x 2576..2592 and 2660..2676, y 1210..1330 | 16 px each | vertical, left and right | base to burner head | brass air tubes | ev-table | counted 2 at 7x |
| R-FT-16 | R-FT-11 | Lantern burner/chimney | 1 | gh x 2596..2658, y 1140..1210 | 62 x 70 px | cylindrical, perforated row | above globe | brass chimney with vent holes, ring collar | ev-table | holes counted: 5 visible front |
| R-FT-17 | R-FT-11 | Lantern top cap | 1 | gh x 2584..2670, y 1108..1145 | 86 x 37 px | domed, vented | on chimney | brass domed cap with 4 vent slots, knob | ev-table | parts read at 7x |
| R-FT-18 | R-FT-11 | Lantern bail handle | 1 | gh x 2568..2680, y 1088..1330 | 112 x 242 px | arch over cap, hinged both sides | hinges at side tubes | brass wire handle, loop at top centre | ev-table | parts read at 7x |
| R-FT-19 | R-FT-00 | Card stack (deck) | 1 stack | gh x 2185..2282, y 1287..1318; ev x 2177..2277, y 1294..1330; vb x 228..300, y 1197..1228 | 97 x 31 px gh (top face 97 x 18, side 14 px thick); thickness 14 px = ~0.028 m at 496 px/m, ~12 mm world height | long side along screen x, top card face-down, rotated ~8 deg | rests flat on cloth | paper cardstock; face-down top card: slate-blue back with pale border and centre emblem | gh-stack-16x, ev-stack-16x, vb-stack-zoom | pixel boxes; exact layer count not resolvable (B-02) |
| R-FT-20 | R-FT-00 | Face-up card A (left, green/cream floral) | 1 | gh x 2215..2345, y 1332..1392; ev 2224..2341, 1341..1391 | 130 x 60 px (= ~0.26 x 0.12 m at 496 px/m) | flat, tilted ~15 deg, left of B | cloth | white border; interior busy green/red/cream garland/floral field | ev-cards-all, gh-cards-ab | box at 6x; design read in ev 5x |
| R-FT-21 | R-FT-00 | Face-up card B (centre-left, pale blue figure) | 1 | gh x 2315..2445, y 1345..1408; ev 2322..2441, 1358..1408 | 130 x 63 px | flat, straight, tilted ~5 deg | cloth | white border; pale blue-grey field, brown/red figure lying horizontally | ev-cards-all, gh-cards-ab | box at 6x |
| R-FT-22 | R-FT-00 | Face-up card C (yellow field) | 1 | gh x 2410..2530, y 1325..1395; ev 2422..2527, 1358..1397 | 120 x 55 px | flat, tilted ~-10 deg | cloth | white border; yellow/gold field, dark brown creature/figure centre | ev-cards-all, gh-cards-cd | box at 6x |
| R-FT-23 | R-FT-00 | Face-up card D (blue field) | 1 | gh x 2500..2625, y 1310..1388; ev 2522..2624, 1355..1391 | 125 x 50 px | flat, tilted ~12 deg | cloth | white border; blue field with pink/red figure and landscape | ev-cards-all, gh-cards-cd | box at 6x |
| R-FT-24 | R-FT-00 | Face-up cards seen only in view-back | 5 | vb x 15..385, y 1180..1245 (laid) | each ~110 x 45 px in vb | flat | cloth | blue, yellow, brown/cream, blue-tan, gold/cream faces (each white border) | vb-table-all, vb-table-L | counted 5 laid cards in vb; 3 of them (blue, yellow, brown) | 
| R-FT-25 | R-FT-00 | Bead cluster left | 1 | gh x 2298..2352, y 1266..1287 | 54 x 21 px (0.11 m) | heap between stick 2 and stand, 3 loose beads left | cloth | small dark red/burgundy beads (2-4 px each) | ev-beadsL2, gh-table-beadsL | pixel specks; ~24 specks; exact count blocker B-03 |
| R-FT-26 | R-FT-00 | Bead cluster right | 1 | gh x 2440..2478, y 1273..1291 | 38 x 18 px (0.08 m) | heap right of stand foot | cloth | pink/red small beads | ev-beadsR2, gh-table-beadsR | ~10 specks; exact count blocker B-03 |
| R-FT-27 | R-FT-00 | Key / brass ornament on table | 0 visible | none in gh, ac, ev, vb | none | none | none | none | ev-table, gh-tabletop-L/R, vb-table-all | searched all table surface at 4-9x in 4 views: no key found (B-04) |
| R-RL-01 | hero-right | Roll 1: tall blue-green scenic roll | 1 | swr x 1890..1948 (top 1902..1941, y 721..738; base 1890..1948, y 1272..1296); gh x 2035..2160, y 744..1303 | dia 65 px swr (~0.12 m); length 550 px (2.35 m at 234 px/m swr) | leans ~10 deg right (top toward post), base on floor in front of post | floor; upper body against post left face | painted canvas: blue sky top, cherub/figure, red-pink flesh, green landscape, cream rolled edge | swr-rolls-zoom, gh-rolls-zoom | top and base boxes at 3x; pattern read |
| R-RL-02 | hero-right | Roll 2: grey/cream tied roll (front-left) | 1 | swr x 1774..1893, y 804..1170 visible (top 1847..1893, y 804..820; base hidden behind crate below y 1170) | dia 60 px; length 500 px (2.14 m) | leans ~12 deg right | floor; rests on roll 1 and post | grey-cream canvas, faded stains, twine cord tied at mid with bow (2 turns + bow) | swr-rolls-zoom, vb-rolls | box and cord read at 3x |
| R-RL-03 | hero-right | Roll 3: pink/cream scenic roll (front-left centre) | 1 | swr x 1829..1900, y 900..1237 (top 1852..1893, y 900..925; base 1829..1876, y 1220..1237) | dia 55 px; length 515 px | leans ~8 deg | floor; rests on rolls 1-2 | pink/rose patterned canvas with cream figure/column | swr-rolls-zoom | box at 3x |
| R-RL-04 | hero-right | Roll 4: cream roll top behind roll 1 | 1 | swr x 1885..1907, y 747..803 (visible top only) | dia 45 px | leans behind roll 1 | hidden below; leans on post/roll 1 | pale grey/cream canvas | swr-rolls-zoom | visible top count |
| R-RL-05 | hero-right | Roll 5: brown/tan scenic roll (back-left) | 1 | swr x 1817..1842, y 810..1160 visible (top 1817..1842, y 810..850) | dia 45 px; length ~430 px | leans right behind roll 2 | floor; behind roll 2 | ochre/brown painted canvas, orange-brown edge | swr-rolls-zoom, vb-rolls | visible top and base count |
| R-RL-06 | hero-right | Roll 6: pink/rose short roll (centre-right) | 1 | swr x 1937..1978 base, top 1945..1988, y 906..1296 (top y 906..930) | dia 55 px; length 470 px | leans ~6 deg right | floor; in front of roll 7, against post right | pink/salmon scenic canvas, darker rose bands | swr-rolls-zoom | box at 3x |
| R-RL-07 | hero-right | Roll 7: grey/cream tied roll (right) | 1 | swr x 1975..2101, y 811..1289 (top 1975..2024, y 811..827; base 2022..2101, y 1265..1289) | dia 60 px; length 490 px | leans ~12 deg right | floor; rests on post right side | grey-cream canvas, twine tied at mid with bow | swr-rolls-zoom, gh-rolls-zoom | box and cord read at 3x |
| R-RL-08 | hero-right | Roll 8: dark-blue-topped teal scenic roll (right, behind 7) | 1 | swr x 1985..2014 top, y 803..820; body 1997..2085, y 820..1275 | dia 50 px; length 480 px | leans ~12 deg right | floor; behind roll 7 | dark blue/teal painted top, ochre/teal scenic body | swr-rolls-zoom, gh-rolls-zoom | top and lower body matched by lean line |
| R-RL-09 | hero-right | Roll count, view-back | 4 (+1 slat) | vb x 330..590, y 680..1340 | roll A brown, B grey tied, C pink/cream, D blue-green tall | lean on post both sides | floor | as listed | vb-rolls | 4 roll tops counted; 1 narrow pale slat left of roll A (uncertain if rolled or board, B-05) |
| R-CR-01 | hero-right | Crate right (crate_right_1) | 1 | gh x 1940..2200, y 1120..1305; swr x 1775..1990, y 1125..1335; vb x 560..860, y 1140..1355 | 200 x 185 px swr (0.65 m plan); 4 slat rows front, 4 slats side | upright square; front face angled | floor; in front of rolls | dark wood slatted crate, corner posts, rope handle loop on left side (gh: front-right face) | swr-E-rolls, gh-bench-zoom, vb-crate-rope | slat rows counted 4; rope handle loop counted 1 |
| R-CR-02 | R-CR-01 | Rope coil on crate top | 1 | swr x 1815..2060, y 1130..1215; gh x 1975..2180, y 1128..1190 | 245 x 85 px swr | 3 coiled turns + cross loop | rests on crate top | thick hemp rope ~14 px dia | swr-E-rolls, ac-bench-table | turns counted 3 coils |
| R-CR-03 | R-CR-02 | Rope trailing tail | 1 | swr x 1880..2100, y 1180..1340 (down front-right to floor); gh x 1930..2070, y 1180..1300; vb x 780..900, y 1230..1360 | length ~330 px (1.4 m) | falls over front-right corner, loops on floor | hangs from coil, rests on floor | hemp rope, whipped end | swr-E-rolls, vb-crate-rope | path traced |
| R-WB-00 | hero-right | Right workbench (swr build) | 1 | swr x 1108..1615, y 1015..1345 (top y 1015..1045) | 507 px long (2.2 m plan at 230 px/m), top height 92 px (0.92 m) | long axis along wall; left=stage end, right=entrance end | 4 legs + lower shelf on floor | dark wood top, legs, lower shelf at y 1225 | swr-C-mid, swr-D-bench | box on grid; legs 4 counted |
| R-WB-01 | R-WB-00 | Brass horn/bugle | 1 | swr x 1133..1167, y 1029..1052 | 34 x 23 px (bell 18 px dia) | lying, bell to left, tube loop right | bench top | brass, flared bell, rolled tube, mouthpiece right | swr-bench-top-L, swr-benchframe-rope | box at 4.2x |
| R-WB-02 | R-WB-00 | Thick dark ledger/case behind horn | 1 | swr x 1169..1208, y 1007..1031 | 39 x 24 px visible | flat, tilted ~15 deg | bench top | dark brown leather/wood slab, pale page block edge | swr-bench-top-L | box at 4.2x |
| R-WB-03 | R-WB-00 | Large iron weight | 1 | swr x 1208..1249, y 985..1040 | 41 x 55 px | upright; domed top with lifting eye; base square | bench top | grey cast iron, bell/block body, ring handle on top | swr-bench-top-L, swr-benchframe-rope | box at 4.2x |
| R-WB-04 | R-WB-00 | Dark olive bottle with cork | 1 | swr x 1280..1299, y 968..1024 | dia 19 px, height 56 px (0.08 x 0.24 m at 230 px/m) | upright behind cups | bench top | dark green glass, tall neck, cork | swr-bench-top-L, swr-bench-cups | box at 6x |
| R-WB-05 | R-WB-00 | Small brass pear-shaped bell/bottle | 1 | swr x 1257..1273, y 1010..1037 | 16 x 27 px | upright, knob on top | bench top, left of yellow cup | aged brass/brown metal, pear body with top loop | swr-bench-top-L, swr-bench-cups | box at 6x |
| R-WB-06 | R-WB-00 | Yellow/olive cylindrical jar with handle | 1 | swr x 1277..1293, y 1015..1043 | 16 x 28 px | upright | bench top | yellow-ochre ceramic/brass mug, small spout/handle right | swr-bench-cups | box at 6x |
| R-WB-07 | R-WB-00 | Small brass ring/finial ornament | 1 | swr x 1302..1319, y 1012..1031 | 17 x 19 px | standing, looped top | bench top, behind curved tool | brass, ring loop on stem | swr-bench-cups | box at 6x |
| R-WB-08 | R-WB-00 | Curved iron/steel tool (shoe-horn/cleat shape) | 1 | swr x 1297..1330, y 1030..1060 | 33 x 30 px | lying flat, curved arc up | bench top | dark steel, curved U/horn shape | swr-bench-cups | box at 6x |
| R-WB-09 | R-WB-00 | Pewter cup 1 (tall, ribbed) | 1 | swr x 1327..1339, y 1018..1042 | 12 x 24 px | upright | bench top | pewter, ribbed cylinder, flared rim | swr-bench-cups | counted 2 silver cups at 6x |
| R-WB-10 | R-WB-00 | Pewter cup 2 (shorter, wide) | 1 | swr x 1342..1357, y 1019..1043 | 15 x 24 px | upright | bench top | pewter, flared rim, ring base | swr-bench-cups | counted 2 silver cups at 6x |
| R-WB-11 | R-WB-00 | Brass tumbler 1 | 1 | swr x 1364..1382, y 1011..1042 | 18 x 31 px | upright | bench top | brass, tapered cylinder, banded base | swr-bench-cups | counted 2 tall brass tumblers |
| R-WB-12 | R-WB-00 | Brass tumbler 2 | 1 | swr x 1387..1402, y 1012..1042 | 15 x 30 px | upright | bench top | brass, tapered cylinder, banded base | swr-bench-cups | counted 2 tall brass tumblers |
| R-WB-13 | R-WB-00 | Short copper/amber cup/box | 1 | swr x 1404..1420, y 1035..1044 | 16 x 9 px | upright | bench top, right of tumblers | copper/amber, low cylinder with lid rim | swr-bench-cups | box at 6x |
| R-WB-14 | R-WB-00 | White papers/envelopes on bench | 2 | swr x 1348..1402, y 1045..1057 | 54 x 12 px overall | flat overlapping, one with ring postmark | bench top | white paper, red wax/ribbon on right one | swr-bench-cups, swr-bench-top-R | sheets separated by edge line: 2 |
| R-WB-15 | R-WB-00 | Small dark flat object (knife/pen) | 1 | swr x 1407..1427, y 1050..1057 | 20 x 7 px | flat | bench top | dark horn/wood handle, metal blade | swr-bench-cups | box at 6x |
| R-WB-16 | R-WB-00 | Red-brown leather case/suitcase on bench | 1 | swr x 1423..1600, y 976..1048 | 177 x 72 px | upright on long edge, front to room | bench top | red-brown leather, stitched edge, leather handle, 2 brass latches, brass corner caps, 1 brass keyhole plate | swr-bench-top-R, swr-D-bench | box at 4.2x |
| R-WB-17 | R-WB-16 | Small wooden box on case | 1 | swr x 1464..1564, y 950..976 | 100 x 26 px | upright, long side parallel | rests on leather case top | light wood slatted box, 2 plank faces | swr-bench-top-R | box at 4.2x |
| R-WB-18 | R-WB-00 | Chain heap on bench top | 1 heap | swr x 1421..1600, y 1036..1069; left run x 1133..1440, y 1040..1058 | heap 179 x 33 px; run 307 px | coiled heap at right, single run across top to horn | bench top | dark iron oval-link chain, links 10-14 px | swr-bench-top-L, swr-bench-top-R, swr-bench-chains-R | heap counted as 1 coil; run traced |
| R-WB-19 | R-WB-00 | Padlock | 1 | swr x 1190..1219, y 1111..1156 | 29 x 45 px | hanging from short chain loop over front edge | hangs on bench front edge | brass/steel body, shackle, keyhole on front | swr-bench-chains-L | box at 4x; keyhole counted 1 |
| R-WB-20 | R-WB-00 | Left vertical hanging chain with floor hook | 1 | swr x 1238..1254, y 1040..1322 | 282 px long, 11 links visible | vertical over front edge to floor | top on bench heap, bottom hook on floor | iron oval links, S-hook at bottom | swr-bench-chains-L | links counted 11 |
| R-WB-21 | R-WB-00 | Right U-loop chain | 1 | swr x 1508..1559, y 1040..1330 | loop 51 px wide, 290 px drop, 23 links | hangs from two points on top heap, loops on floor | top on bench heap, bottom rests on floor | iron oval links | swr-bench-chains-R | links counted 11 left + 12 right |
| R-WB-22 | R-WB-00 | Floor chain hook/ring (left chain end) | 1 | swr x 1230..1265, y 1305..1330 | 35 x 25 px | flat on floor | floor | iron S-hook through ring | swr-bench-chains-L | box at 4x |
| R-WB-23 | R-WB-00 | Floor large iron ring | 1 | swr x 1260..1318, y 1330..1358 | 58 x 28 px | flat on floor, oval | floor | dark iron oval ring | swr-bench-floor | box at 3.2x |
| R-WB-24 | R-WB-00 | Floor wedge iron weight with tail | 1 | swr x 1298..1408, y 1318..1356 | 110 x 38 px | lying on side, chain/hook tail to right | floor | iron wedge block, hook tail | swr-bench-floor | box at 3.2x |
| R-WB-25 | R-WB-00 | Lower shelf wooden crate with handle slot | 1 | swr x 1175..1315, y 1156..1217 | 140 x 61 px | front face to room | lower shelf | light wood crate, horizontal handle slot, lid seam | swr-bench-lower | box at 3.2x |
| R-WB-26 | R-WB-00 | Dark object on crate top | 1 | swr x 1212..1305, y 1128..1160 | 93 x 32 px | lying | on crate top | black iron/leather mass (exact identity blocker B-06) | swr-bench-lower | box at 3.2x |
| R-WB-27 | R-WB-00 | Dark amber bottle with red-brown cap | 1 | swr x 1326..1351, y 1147..1217 | 25 x 70 px | upright | lower shelf | dark amber glass, ribbed label band, red-brown cap | swr-bench-lower | box at 3.2x |
| R-WB-28 | R-WB-00 | Small red-brown box at back | 1 | swr x 1355..1385, y 1162..1205 | 30 x 43 px | upright | lower shelf, behind bottles | red-brown wood/tin box | swr-bench-lower | box at 3.2x |
| R-WB-29 | R-WB-00 | Green glass bottle | 1 | swr x 1381..1403, y 1130..1206 | 22 x 76 px | upright | lower shelf | dark green glass, tall neck, cork | swr-bench-lower | box at 3.2x |
| R-WB-30 | R-WB-00 | Small dark tin | 1 | swr x 1350..1385, y 1185..1215 | 35 x 30 px | upright front | lower shelf | grey metal tin with lid | swr-bench-lower | box at 3.2x |
| R-WB-31 | R-WB-00 | White bottle with red cap | 1 | swr x 1403..1422, y 1172..1217 | 19 x 45 px | upright | lower shelf | pale ceramic/glass bottle, red-orange cap, orange label | swr-bench-lower | box at 3.2x |
| R-WB-32 | R-WB-00 | Wooden open box with cloth/paper | 1 | swr x 1411..1479, y 1153..1216 | 68 x 63 px | upright | lower shelf | light wood box, dark cloth and pale paper inside | swr-bench-lower | box at 3.2x |
| R-WB-33 | R-WB-00 | Square wicker basket with cloth | 1 | swr x 1479..1548, y 1158..1214 | 69 x 56 px | upright | lower shelf | woven wicker, horizontal ribs, dark cloth inside | swr-bench-lower | box at 3.2x |
| R-WB-34 | R-WB-00 | Slatted crate behind lower shelf | 1 | swr x 1286..1417, y 1100..1136 | 131 x 36 px visible | upright at back | on floor behind shelf | pale wood slatted crate, 2 horizontal gaps | swr-bench-lower, swr-D-bench | box at 3.2x |
| R-WB-35 | hero-right | Right workbench (hero/ac/ev build) table | 1 | gh x 1878..2115, y 945..1120; ac same; ev same | 237 px visible top | long axis along wall, left end visible | 4 legs on floor | wood table, plain apron, legs | ac-bench-table, gh-bench-zoom | box at 4.5x |
| R-WB-36 | R-WB-35 | Dark leather satchel/bag at back-left of bench | 1 | gh/ac x 1965..2010, y 955..1000 | 45 x 45 px | upright, behind wooden box | bench top | black/dark leather, soft body, top lid edge | ac-bench-table | box at 4.5x |
| R-WB-37 | R-WB-35 | Wooden box (cube, open top) | 1 | gh/ac x 1992..2042, y 960..1008; ev same | 50 x 48 px | upright | bench top | light brown wood, square box, open top with rim | ac-bench-table, ev-bench-table | box at 4.5x |
| R-WB-38 | R-WB-35 | Metal clamp/vice and small fitting | 1 set | gh/ac x 1940..1985, y 978..1002 | 45 x 24 px | lying, C-frame clamp + 2 small fittings | bench top, left front | steel clamp with screw handle; 2 dark small pieces | ac-bench-table | box at 4.5x |
| R-WB-39 | R-WB-35 | Flat hand tools (tongs/strip) | 2 | gh/ac x 1965..2035, y 995..1018 | 70 x 23 px | lying flat, crossed/fanned | bench top front | dark steel flat tongs; silver flat strip | ac-bench-table | 2 tool bodies separated |
| R-WB-40 | R-WB-35 | Dark wooden open box/chest with lid | 1 | gh/ac x 2050..2110, y 955..1045 | 60 x 90 px | upright, lid standing open behind | bench top, right | dark wood box, hinged lid open, dark red-brown inner lid | ac-bench-table | box at 4.5x |
| R-WB-41 | R-WB-40 | Leather strap/belt hanging from chest | 1 | gh/ac x 2028..2055, y 985..1035 | 27 x 50 px | looped over box corner, hanging | hangs on box front-left | dark leather strap with buckle/holes | ac-bench-table | traced strap |
| R-WB-42 | R-WB-35 | Brass gooseneck work lamp (ev only) | 1 | ev x 1955..2050, y 870..1005 | arm + dome shade, shade dia 62 px | clamped/mounted at bench back-right; arm rises right, arches left, shade points down | mounted on bench top / behind boxes | brass, dome shade, 2-segment arm with elbow joint, warm bulb inside (lit) | ev-bench-table, ev-right-mid | box at 4.5x; absent in gh/ac (A-01) |
| R-VB-01 | hero-right | View-back table (right workbench from other end) | 1 | vb x 575..800, y 1020..1150 | top 225 px | table with legs, lower stretcher | floor | pale wood table | vb-table-cabinet | box at 3.3x |
| R-VB-02 | R-VB-01 | Large wooden box with dark strap | 1 | vb x 590..715, y 960..1070 | 125 x 110 px | upright, lid slightly raised, strap draped over front-left | table top | brown wood box, dark leather strap over lid | vb-table-cabinet | box at 3.3x |
| R-VB-03 | R-VB-01 | Smaller wooden box | 1 | vb x 650..735, y 1010..1075 | 85 x 65 px | upright | table top, right of large box | wood box | vb-table-cabinet | box at 3.3x |
| R-VB-04 | R-VB-01 | Red-brown cup/tin | 1 | vb x 735..760, y 1030..1065 | 25 x 35 px | upright | table top | red-brown metal/ceramic | vb-table-cabinet | box at 3.3x |
| R-VB-05 | R-VB-01 | Flat tools + chain on table | 1 set | vb x 655..760, y 1058..1085 | 2 flat tools + 1 chain | lying flat; chain drapes over left edge to floor | table top; chain hangs | steel tools; iron link chain 6+ links hanging | vb-table-cabinet | box at 3.3x |
| R-ST-01 | hero-right | Diamond box | 1 | gh x 1623..1711, y 925..994; swr x 80..235, y 1020..1115 | 88 px wide x 100 px high gh (0.48 x 0.52 m at 180 px/m? see note); swr 155 x 95 px | front face to camera (+y in plan); rotated slight | on stand top | warm walnut wood box, brass corner caps (4 front, 2 side), brass diamond moulding around black diamond face (gh/ac/ev/swr); swr/gh side panel plain wood | gh-diamond-zoom, swr-farleft | box measured 4.5x/4x |
| R-ST-02 | R-ST-01 | Cylinder object on box top | 1 | gh x 1650..1672, y 892..925 | 22 x 33 px | tilted ~25 deg, upright on top left-rear | rests on box top | silver/dark metal tube, rolled paper or cylinder (identity blocker B-07) | gh-stage-right, gh-diamond-zoom | box at 4.5x |
| R-ST-03 | R-ST-01 | Diamond box stand | 1 | gh x 1638..1710, y 994..1105; swr x 60..250, y 1115..1300 | 4 legs; total stand height 111 px gh (0.62 m?) | 4 tapered curved legs, X/H stretcher | legs on floor | black-painted wood, curved saber legs, square frame top, cross stretcher | swr-farleft, gh-diamond-zoom | legs counted 4 (2 front, 2 rear) |
| R-ST-04 | R-ST-01 | Arched framed panel leaning on stand | 1 | gh x 1612..1660, y 990..1085 | 48 x 95 px | leaning ~12 deg against stand left-front leg, top arched | base on floor; top on stand leg | dark red-brown wood frame, arched top, gold ornament centre, convex profile | gh-diamond-zoom, gh-stageright-left | box at 4.5x |
| R-ST-05 | hero-right | Open flat hinged case on floor | 1 | gh x 1592..1642, y 1064..1086 | 50 x 22 px | lying flat, lid open, left of lean panel | floor | brown leather/wood flat case, hinged lid, two halves | gh-diamond-zoom, gh-stageright-left | box at 4.5x |
| R-ST-06 | R-ST-05 | Red bowl/hat in open case | 1 | gh x 1608..1632, y 1066..1078 | 24 x 12 px | sitting in case half | inside open case | red lacquer/wool, shallow oval bowl/hat shape | gh-stageright-left | box at 5x |
| R-ST-07 | hero-right | Large dark trunk (trunk_e) | 1 | gh x 1674..1779, y 1042..1117; swr x 180..330, y 1235..1310 | 105 x 75 px gh | upright on floor, front to room; NOT stacked | floor | dark brown/black leather, 2 vertical straps, brass corner caps, central drawbolt lock, 2 latches, top handle | gh-diamond-zoom, swr-A-stage | box at 4.5x; ground line measured |
| R-ST-08 | hero-right | Small brown leather suitcase/trunk (suitcase_c) | 1 | gh x 1645..1738, y 1072..1128; swr x 150..260, y 1310..1370 | 93 x 56 px gh | on floor in front-left of trunk_e, long side across; NOT on trunk_e | floor | red-brown leather, stitched, top handle, 2 brass latches, brass corners | gh-diamond-zoom, swr-A-stage | box at 4.5x; gap to trunk_e measured 12 px |
| R-ST-09 | hero-right | Leaning ladder behind side table | 1 | gh x 1728..1770, y 872..985; swr x 330..450, y 1070..1260 | 42 x 113 px gh | leaning ~15 deg on wall, one rail visible | wall/floor | light wood, 2 rails, 3 rungs visible | gh-sidetable-zoom | rungs counted 3 |
| R-ST-10 | hero-right | Side table | 1 | gh x 1712..1790, y 968..1068; swr x 280..500, y 1005..1260 | top 78 px wide gh, height 100 px | against wall, long axis y | 4 legs on floor | dark wood table, apron, 4 square legs | gh-sidetable-zoom, swr-sidetable2 | box 6x |
| R-ST-11 | R-ST-10 | Clutter on side table: papers/sheets | 1 pile | gh x 1728..1770, y 962..978 | 42 x 16 px | flat, fanned | table top | white/grey papers, 3 sheets visible | gh-sidetable-zoom | sheets counted 3 edges |
| R-ST-12 | R-ST-10 | Silver objects/pistol-like flat items | 1 set | gh x 1730..1778, y 955..972 | 48 x 17 px | flat/lying | table top | 2-3 grey metal objects (possibly pistol + tools; identity blocker B-08) | gh-sidetable-zoom | pixel cluster unresolved |
| R-ST-13 | R-ST-10 | Dark bottle/inkwell behind papers | 1 | gh x 1745..1765, y 950..970 | 20 x 20 px | upright | table top | dark glass/metal with lighter band | gh-sidetable-zoom | box 6x |
| R-ST-14 | R-ST-10 | Wooden box with radio-like front (swr build) | 1 | swr x 305..400, y 950..1010 | 95 x 60 px | upright, long side to room, 2 arched top handles | table top (swr) | dark ribbed wood box, 2 leather loop handles on top | swr-sidetable2 | box at 3.8x |
| R-ST-15 | R-ST-10 | Metal tools on side table (swr) | 1 set | swr x 245..345, y 972..1000 | 3 flat steel tools + small tin | lying | table top | 2 flat blade/tool bars, 1 small silver box, 1 flat round plate | swr-sidetable2 | shapes counted 4 |
| R-CAB-00 | hero-right | Vanishing cabinet | 1 | swr x 537..865, y 665..1270 (body top 715); gh x 1775..1930, y 770..1120 | 328 px wide (1.0 m plan), body 555 px tall (2.05 m plan); swr 271 px/m | yaw -90, glass front to room, back to wall; on 4 bracket feet | floor against wall | walnut wood; carved acanthus crest/cartouche on top; cornice; front glass door with arched corner spandrels, brass hinges + keyhole; glazed side panels both sides; red velvet back; 2 glass shelves; lower cupboard with 2 raised-panel doors, one keyhole + hinges; cutout apron feet | swr-cab-full, swr-B-cabinet | box at 2.2x; crown, doors, shelves counted |
| R-CAB-01 | R-CAB-00 | Ornate brass hand-mirror / round-head wand with long shaft | 1 | swr x 592..660, y 745..1085 (head 600..625, 790..835; shaft 615..660, 840..1085) | head 25 px dia; shaft 4 px, visible 245 px long | leans ~8 deg from vertical, head on top shelf left, shaft crosses middle shelf in front of items to bottom shelf left | head rests on shelf 1; shaft leans on shelf edges/back | brass; round filigree head with beaded rim, collar, long thin shaft | swr-cab-s1L, swr-cab-s2L, swr-cab-s3 | traced 3 crops; counted 1 |
| R-CAB-02 | R-CAB-00 | Small pale/silver saucer dish | 1 | swr x 591..615, y 848..858 | 24 x 10 px | flat | shelf 1 surface, left of mirror head | pale silver/ceramic shallow dish | swr-cab-s1L | box at 8x |
| R-CAB-03 | R-CAB-00 | Clear glass decanter with stopper | 1 | swr x 646..676, y 800..865 | 30 x 65 px | upright | shelf 1, on ornate metal base/coaster | clear faceted/frosted glass, tall stopper, embossed body; silver base ring | swr-cab-s1L | box at 8x |
| R-CAB-04 | R-CAB-00 | Round gold/brass lidded box | 1 | swr x 683..712, y 828..864 | 29 x 36 px | upright cylinder | shelf 1 centre | gilt brass, embossed band, fitted lid | swr-cab-s1L, swr-cab-top | box at 8x |
| R-CAB-05 | R-CAB-00 | Small flat brass trinket in front of gold box | 1 | swr x 675..705, y 860..870 | 30 x 10 px | lying flat, elongated | shelf 1 front | brass, elongated key/latch shape | swr-cab-s1L | box at 8x; identity blocker B-09 |
| R-CAB-06 | R-CAB-00 | Ribbed amber/gold glass tumbler | 1 | swr x 730..740, y 837..870 | 10 x 33 px | upright | shelf 1, right of gold box | amber glass/brass, vertical ribs, footed | swr-cab-s1R | box at 8x |
| R-CAB-07 | R-CAB-00 | Large silver goblet on dark plinth | 1 | swr x 730..775, y 790..868 | 45 x 78 px | upright | shelf 1 right; on dark square plinth with brass foot | silver/pewter, tall fluted goblet with ring stem; dark square plinth, ornate brass base edge | swr-cab-s1R | box at 8x |
| R-CAB-08 | R-CAB-00 | Flintlock pistol | 1 | swr x 604..671, y 946..966 | 67 x 20 px | lying horizontal, muzzle left, grip right | shelf 2 left, resting on a dark low plinth/stand | steel barrel, dark wood full stock, brass lock plate, trigger guard, hammer | swr-cab-s2L | box at 8x; 1 pistol counted |
| R-CAB-09 | R-CAB-00 | Dark low plinth/stand under pistol | 1 | swr x 604..672, y 962..974 | 68 x 12 px | flat | shelf 2 | black-painted wood/leather, rectangular base | swr-cab-s2L | box at 8x |
| R-CAB-10 | R-CAB-00 | Dark upright box/case at back | 1 | swr x 646..730, y 920..982 | 84 x 62 px | upright, square to front | shelf 2 back wall | black/dark wood box, thin raised border line | swr-cab-s2L | box at 8x |
| R-CAB-11 | R-CAB-00 | Small brass rectangular lidded box | 1 | swr x 667..690, y 962..984 | 23 x 22 px | upright | shelf 2 front centre | brass/gilt top, red-brown sides | swr-cab-s2L | box at 8x |
| R-CAB-12 | R-CAB-00 | Small gold double-figurine ornament | 1 | swr x 676..698, y 952..976 | 22 x 24 px | standing | shelf 2 behind brass box | gilt metal, 2 small figures/knobs | swr-cab-s2L | box at 8x |
| R-CAB-13 | R-CAB-00 | Small upright brass stem/finial | 1 | swr x 705..716, y 942..972 | 11 x 30 px | upright | shelf 2, on red case | brass, small stem with knob | swr-cab-s2L | box at 8x |
| R-CAB-14 | R-CAB-00 | Red velvet elongated case with gold trim | 1 | swr x 682..728, y 970..990 | 46 x 20 px | lying flat | shelf 2 front right | red velvet/leather, gold trim/ribbon at left end | swr-cab-s2L, swr-cab-s2R | box at 8x |
| R-CAB-15 | R-CAB-00 | Framed icon/picture | 1 | swr x 742..782, y 928..995 | 40 x 67 px | leaning at back, slight tilt | shelf 2 right, against back | dark wood frame, grey/blue monochrome figure image, white border | swr-cab-s2R | box at 8x |
| R-CAB-16 | R-CAB-00 | Pale carved figurine/ornament | 1 | swr x 738..780, y 968..996 | 42 x 28 px | sitting in front of framed icon | shelf 2 right front | cream/ivory carved material, folded/ribbed form | swr-cab-s2R | box at 8x; identity blocker B-10 |
| R-CAB-17 | R-CAB-00 | Wooden vitrine/dispaly case with ornament inside | 1 | swr x 588..660, y 1028..1090 | 72 x 62 px | upright, glass front to room, flat top | shelf 3 left | light brown wood box, glass pane front, 1 silver/pewter curved ornament inside (looks like small candelabra/wire form) | swr-cab-s3, swr-cab-s3b | box at 7x; inner object 1 |
| R-CAB-18 | R-CAB-00 | Leaning playing card 1 (front-left, red motif) | 1 | swr x 668..688, y 1075..1092 | 20 x 17 px | leaning ~30 deg, front | shelf 3 centre | white card, red circular motif, dark suit corners | swr-cab-s3b | counted 3 cards at 9x |
| R-CAB-19 | R-CAB-00 | Leaning playing card 2 (middle, dark pattern) | 1 | swr x 684..702, y 1066..1092 | 18 x 26 px | leaning, behind card 1 | shelf 3 centre | white card, dark/grey suit pattern | swr-cab-s3b | counted 3 cards at 9x |
| R-CAB-20 | R-CAB-00 | Leaning playing card 3 (right, court figure) | 1 | swr x 696..718, y 1064..1090 | 22 x 26 px | leaning ~10 deg | shelf 3 centre-right | white card, red figure/court card | swr-cab-s3b | counted 3 cards at 9x |
| R-CAB-21 | R-CAB-00 | Dark square bottle with stopper | 1 | swr x 716..745, y 1030..1088 | 29 x 58 px | upright, behind cards | shelf 3 | black/dark green glass, square body, tall neck, ball stopper | swr-cab-s3b, swr-cab-mid | box at 9x |
| R-CAB-22 | R-CAB-00 | Dark frame/box behind platter | 1 | swr x 752..775, y 1035..1090 | 23 x 55 px | upright | shelf 3 back right | dark wood/black rectangle | swr-cab-s3b | box at 9x; identity blocker B-11 |
| R-CAB-23 | R-CAB-00 | Oval pewter platter on edge | 1 | swr x 748..790, y 1032..1094 | 42 x 62 px | standing on edge, tilted ~20 deg, face to front-left | shelf 3 right, leaning on dark box | silver/pewter, oval, embossed figure relief, rolled rim | swr-cab-s3b | box at 9x |
| R-SH-01 | hero-right | Wall shelf unit right_a | 1 | swr x 2090..2195, y 760..1040 (partly behind post); gh x 2028..2105, y 815..1000; vb x 580..735, y 850..1100 | 105 px wide swr (1.3 m plan), 4 levels | against wall, back to brick; grey-blue steel angle frame, 4 posts, 4 shelves | floor / wall | blue-grey painted steel uprights with bolt holes, shelf boards dark steel/wood | swr-shelf-entr, gh-shelf-behind, vb-table-cabinet | shelf levels counted 4; posts 4 |
| R-SH-02 | R-SH-01 | Top shelf: brown leather/wood box with brass latch | 1 | swr x 2100..2165, y 770..830 | 65 x 60 px | upright | shelf 1 | brown leather/wood box, brass latch plate front | swr-shelf-entr | box at 6x |
| R-SH-03 | R-SH-01 | Top shelf: tall dark box/trunk behind | 1 | swr x 2155..2190, y 772..832 | 35 x 60 px | upright, partly hidden | shelf 1, behind R-SH-02 | dark brown wood/leather box | swr-shelf-entr | visible part counted |
| R-SH-04 | R-SH-01 | Shelf 2: dark leather bag/flask ornament | 1 | swr x 2108..2140, y 862..915 | 32 x 53 px | upright | shelf 2 left | dark brown leather, loop handle, brass studs | swr-shelf-entr | box at 6x |
| R-SH-05 | R-SH-01 | Shelf 2: silver/pewter cup | 1 | swr x 2135..2150, y 895..918 | 15 x 23 px | upright | shelf 2 | silver/pewter cup | swr-shelf-entr | box at 6x |
| R-SH-06 | R-SH-01 | Shelf 2: red cylindrical tin/box | 1 | swr x 2150..2172, y 878..912 | 22 x 34 px | upright | shelf 2 | red painted tin, round, silver top rim | swr-shelf-entr | box at 6x |
| R-SH-07 | R-SH-01 | Shelf 2: brown box behind red tin | 1 | swr x 2165..2185, y 880..918 | 20 x 38 px | upright | shelf 2 back | brown/gold box | swr-shelf-entr | box at 6x |
| R-SH-08 | R-SH-01 | Shelf 3: pale tan leather case | 1 | swr x 2102..2140, y 992..1040 | 38 x 48 px | upright | shelf 3 left | tan leather, stitched, small clasp | swr-shelf-entr | box at 6x |
| R-SH-09 | R-SH-01 | Shelf 3: dark leather suitcase with brass fittings | 1 | swr x 2140..2192, y 982..1040 | 52 x 58 px | upright | shelf 3 right | dark brown leather, brass latches, front handle | swr-shelf-entr | box at 6x |
| R-SH-10 | R-SH-01 | Bottom shelf: round grey hatbox/tin | 1 | swr x 2112..2160, y 1042..1072 | 48 x 30 px | upright cylinder | shelf 4 | grey/silver round box with lid and band | swr-shelf-entr | box at 6x |
| R-SH-11 | R-SH-01 | Bottom shelf: small grey box | 1 | swr x 2100..2120, y 1055..1072 | 20 x 17 px | upright | shelf 4 left | small grey box | swr-shelf-entr | box at 6x |
| R-SH-12 | R-SH-01 | gh shelf contents (visible items) | 8-9 | gh x 2028..2098, y 815..953 | top box 43 x 27 px; mid 65 x 63 px; lower 69 x 64 px | same 4-level shelf | shelf boards | brown box; pale tin; red-brown box; tan book/box; dark box; wooden crate-box; 2 dark boxes | gh-shelf-behind | counted per level: 2 + 3 + 3-4 |
| R-WW-01 | hero-right | Wall hoop over bench (hoop_right) | 1 | swr x 1290..1450, y 700..848; gh hidden behind post/rolls | 160 px dia (0.78 m plan) | hangs from iron hook + leather loop strap at top centre; flat on wall | wall hook/strap | 2 concentric bands: outer yellow-brass wood/brass, inner dark iron band; gap 12 px | swr-C-mid, swr-D-bench | bands counted 2; hook + strap counted 1 each |
| R-WW-02 | hero-right | Wall hoop over entrance table (hoop_entrance) | 1 | gh/ac x 2515..2640, y 755..900; ev dim | 125 px dia x 145 px (oval in projection); 0.72 m at 180 px/m | hangs from wall peg, flat on wall | wall; above entrance table | 2 bands? outer painted multicolour ring: yellow, red, purple, blue, green segments; inner dark iron ring + brass inner wire | gh-farright-zoom, ac-right-far, ev-right-far | 5 colour sectors counted on outer band |
| R-WW-03 | hero-right | Leaning boards/frames behind bench left (swr) | 5 | swr x 880..1030, y 790..1160 | 150 x 370 px group | leaning on wall, layered | floor, wall | 1 light tall plank (x 895..940), 1 large dark panel (x 930..1030), 1 dark framed panel, 1 slatted frame with 5 slats (x 960..1030), 1 dark board behind | swr-frames-left, swr-stool | pieces counted 5 at 4.5x |
| R-WW-04 | hero-right | Round wooden stool by bench | 1 | swr x 930..1000, y 1060..1190 | seat 70 px dia, height 130 px | 3 splayed legs, round seat | floor | dark wood, round seat with, 3 legs + stretchers | swr-stool | legs counted 3 |
| R-WW-05 | hero-right | Wooden ladder/trestle frame with rope (bench-side ladder) | 1 | swr x 1085..1195, y 770..1130 | 110 px wide x 360 px tall | 2 rails, 2 rungs (top + bottom), leaning on wall behind bench | floor + wall | light/dark wood, square rails, 2 tenoned rungs | swr-benchframe-rope, swr-C-mid | rungs counted 2; rails 2 |
| R-WW-06 | R-WW-05 | Twisted rope hung on ladder left rail | 1 | swr x 1108..1125, y 785..935 | 17 x 150 px (0.6 m) | hangs vertical from top rung, coiled/looped around rail | on rail, hangs free | dark twisted rope, 2 loops + tail | swr-benchframe-rope | traced at 4.2x |
| R-WW-07 | hero-right | Hanging birdcage right | 1 | swr x 1624..1764, y 620..845; gh x 2015..2087, y 690..822 | swr 140 px dia x 225 px tall (0.42 x 0.68 m plan); gh 72 x 132 px | hangs vertical from beam hook under post-line plate; finial ring + hook at top | hangs; clears post by ~5 px | brass; dome ribs, 3 horizontal rings + base band, bottom finial, 24 vertical body bars visible on front, 24 dome ribs | swr-cage-full, swr-birdcage-hang, gh-pulley-cage | bar peak scan y=700: 23 peaks; visual count 24 front bars; exact total circumference count blocker B-12 |
| R-WW-08 | R-WW-07 | Inner object in hanging cage | 1 | swr x 1688..1728, y 760..800 | 40 x 40 px | sits on cage floor right of centre | rests on cage floor | pale cream/white object with knob/head, scale-like body (small bird figurine or carved object; identity blocker B-13); absent/not visible in gh | swr-cage-full, swr-cage-zoom | box at 7.5x |
| R-WW-09 | hero-right | Ceiling pulley block | 1 | gh x 2245..2285, y 600..785; swr x 1905..1945, y 545..800 | block 40 px dia x 58 px gh; swr 40 x 90 px | hangs vertical beside post; round wooden sheave in rope sling; iron hook below | rope top on beam hook; hook free | wood sheave with dark iron/wood centre groove, rope sling, forged iron hook | gh-pulley-cage, swr-pulley, vb-rolls | parts counted: 1 sheave, 1 hook, 2 rope strands |
| R-WW-10 | R-WW-09 | Pulley ropes | 1 set | gh x 2250..2285, y 560..690; swr x 1905..1947, y 470..690 | 2 parallel strands above, 1 down to hook | vertical; top tied in knot at beam hook | beam hook -> block -> hook | hemp rope, 2 turns, knot at top | swr-pulley, gh-pulley-cage | strands counted 2 |
| R-WW-11 | hero-right | Floor lantern | 1 | swr x 2095..2185, y 1105..1300 | 90 px dia x 195 px tall (0.3 x 0.42 m plan) | upright on floor left of entrance post base | floor; beside post base | brass oil lantern: round base reservoir, glass globe, X wire guard, 2 side tubes, perforated chimney, domed vent cap with wire loop, bail handle | swr-floor-lantern, swr-trunks-entr | parts counted 7; not visible in gh (hidden behind rolls/crate) |
| R-WW-12 | hero-right | Post chain with disc and pear weights | 1 set | swr x 2178..2232, y 665..950 (on entrance post face) | chain 6 links 120 px; disc 50 px dia; pear 45 x 75 px | hangs vertical on post face from hook | hook on post face; weights hang from links | iron hook plate, chain 6 links, flat round disc weight with centre hole, flat pear/teardrop weight | swr-post-chain, swr-F-entrance | count 1 chain + 2 weights (not 1 ring) |
| R-WW-13 | hero-right | Rope coil hanging on post by cabinet | 1 | swr x 463..537, y 770..940; gh x 1925..1990, y 800..890; vb x 360..400, y 640..760 | 4 loops + tail; swr 74 x 170 px | hangs on post hook beside cabinet; 4 elongated loops, 2 tails below | hook on post | hemp rope, 4 loops, whipped tail | swr-sidetable2, gh-stage-right, ac-right-mid | loops counted 4 |
| R-WW-14 | hero-right | Leaning framed panels + boards behind post | 3 | gh x 2250..2340, y 760..1000 | 90 x 240 px group | leaning on wall right of post | floor, wall | 2 dark framed panels (one with wide border, one dark board), 1 pale board | gh-pulley-cage, gh-rolls-zoom | 3 boards counted |
| R-MW-01 | hero-right | Leaning black-board panel (aluminium frame) | 1 | swr x 2280..2380, y 1030..1300; gh x 2480..2530, y 880..1130 | 100 x 270 px swr | leaning ~15 deg against flight trunk | base on floor; top on trunk | black panel, silver aluminium extrusion frame, 4 chrome corner caps, 2 butterfly latches | swr-postright, swr-openchest-entr | box at 3.4x |
| R-MW-02 | hero-right | Black flight trunk with aluminium edging | 1 | swr x 2340..2560, y 1040..1310 | 220 x 270 px | upright, long side to room | floor against wall | black laminate trunk, silver aluminium frame and corner caps, steel latches, lid seam | swr-postright, swr-openchest-entr | box at 3.4x |
| R-MW-03 | hero-right | Resting birdcage (swr) | 1 | swr x 2450..2540, y 1075..1210 | 90 px dia x 135 px tall | upright, no chain | rests on top of black flight trunk | brass, dome top, finial ring, 2 bands, base band, vertical bars | swr-rails-entr, swr-cage-full area | box at 4.5x |
| R-MW-04 | hero-right | Two upright brown trunks behind leaning panel (left of flight trunk) | 2 | swr x 2320..2440, y 995..1290 | 60 x 295 px each | upright on floor, side by side, slightly staggered | floor; lean against each other | brown leather, straps, brass latches, scuffed fronts | swr-postright, swr-trunks-entr | 2 distinct bodies counted |
| R-MW-05 | hero-right | Open red-velvet-lined chest | 1 | swr x 2585..2720, y 940..1180 | 135 x 240 px | lid up against wall, open | on top of wooden chest R-MW-07 | dark red wood shell, red velvet interior, brass latch at lid top | swr-farright, swr-openchest-entr | box at 4.5x |
| R-MW-06 | hero-right | Wooden two-drawer chest | 1 | swr x 2560..2690, y 1080..1300 | 130 x 220 px | upright on floor; 2 drawers front with brass pulls + brass corner caps | floor | golden-brown wood, 2 drawers with shell pulls, brass corner straps, 2 white corner protectors | swr-farright, swr-openchest-entr | drawers counted 2 |
| R-MW-07 | hero-right | Second large wooden trunk (right, in front of red chest) | 1 | swr x 2620..2720, y 1100..1320 | 100+ x 220 px (cut at frame edge) | upright on floor, long side to room | floor | warmer wood, wide metal band/edge at seams, top handle | swr-farright | box at 4.5x |
| R-MW-08 | hero-right | Small dark red-brown leather trunk | 1 | swr x 2670..2720, y 1250..1390 | 50+ x 140 px (cut) | upright on floor in front | floor | dark red leather, brass latch, brass corner caps | swr-farright, swr-openchest-entr | box at 4.5x |
| R-MW-09 | hero-right | Two stacked trunks under shelf (left of entrance post) | 2 | swr x 2060..2200, y 1150..1250 | 140 x 50 px each | stacked 2 high, flat on floor | floor; bottom trunk on floor, top on bottom | top: brown leather with handle + brass latch; bottom: black/dark blue leather with brass latch + handle | swr-trunks-entr, swr-floor-lantern | 2 trunks counted |
| R-MW-10 | hero-right | Wall hook rail (right entrance) | 1 | swr x 2438..2672, y 766..817 | 234 px long (1.3 m plan) | horizontal plank on brick wall, 6 iron hooks spaced 42 px | wall pegs; hooks project | dark wood plank, 6 black iron hooks (2 sizes: 5 small J-hooks + 1 large C-hook at right) | swr-rails-entr, swr-F-entrance | hooks counted 6 |
| R-MW-11 | R-MW-10 | Hook 1 (left) | 0 hanging | swr x 2436..2471, y 781..800 | hook 35 px | J-hook bent left | on rail | iron | swr-rails-entr | empty |
| R-MW-12 | R-MW-10 | Hook 2: chain, 7 links | 1 | swr x 2486..2500, y 783..922 | 7 links, 139 px | hangs vertical | on hook 2 | iron oval links, small end link | swr-rails-entr | links counted 7 |
| R-MW-13 | R-MW-10 | Hook 3: chain, 4 links + flat pear weight | 1 | swr x 2510..2530, y 789..911 | chain 4 links 98 px; weight 17 x 27 px visible above cage | hangs vertical | on hook 3 | iron chain, flat teardrop iron weight with ring top | swr-rails-entr | links counted 4 |
| R-MW-14 | R-MW-10 | Hook 4: chain, 6 links + round flat weight | 1 | swr x 2548..2577, y 778..916 | chain 6 links 106 px; weight 26 px visible dia (behind cage top) | hangs vertical | on hook 4 | iron chain, round flat iron weight with ring (partly behind cage top) | swr-rails-entr | links counted 6 |
| R-MW-15 | R-MW-10 | Hook 5: long chain, 10 links + large oval ring | 1 | swr x 2579..2621, y 776..1007 | chain 10 links 175 px; ring 42 x 56 px | hangs vertical | on hook 5 | iron chain, heavy oval ring | swr-rails-entr | links counted 10 |
| R-MW-16 | R-MW-10 | Hook 6: large C-hook + big ring + double chain, 6 links + T-ring | 1 | swr x 2617..2659, y 766..950 | C-ring 42 x 87 px; double chain 6 links 122 px | hangs vertical | on hook 6 | large iron ring/loop + doubled chain + narrow T-shaped end ring | swr-rails-entr | counted ring 1 + double strand 6 links |
| R-WB2-01 | hero-right | Entrance chest table | 1 | gh x 2468..2720, y 1019..1205; swr x 1530..1735, y 865..1130 (mid-wall position, see C-09) | top 252 px visible gh; apron with 1 drawer + round knob | against wall, right foreground; long axis x in hero | 4 square legs on floor | dark wood table, apron drawer with knob, square legs, lower stretcher? | gh-entrtable-zoom, ac-behind-ladder, swr-chest-mid | box at 4.5x; drawer counted 1 |
| R-ENT-01 | R-WB2-01 | Dark leather trunk on table (front) | 1 | gh x 2524..2662, y 983..1025 | 138 x 42 px | lying flat on table, front to room | table top | dark brown leather, top handle, 2 brass latches, brass corner studs | gh-entrtable-zoom | box at 4.5x |
| R-ENT-02 | R-WB2-01 | Open chest on table (lid raised) | 1 | gh x 2600..2720, y 950..1021 | 120+ x 71 px (cut at frame) | open lid upright at back, compartment front | table top | dark wood/leather chest, dark red-brown lid interior (red velvet in swr) | gh-entrtable-zoom, swr-chest-mid | box at 4.5x; lid counted 1 |
| R-ENT-03 | R-ENT-02 | Contents inside open chest | 5 visible | gh x 2600..2715, y 1008..1040 | cluster 115 x 32 px | inside chest | in chest | dark round object (hat/box) at left; pale rag/paper; 2-3 small dark objects; 1 silver-glint item | gh-entrtable-zoom | pieces counted as far as visible: 5; hidden contents blocker B-14 |
| R-ENT-04 | R-WB2-01 | Crates/box under table left leg | 1 | gh/ac x 2440..2507, y 1103..1190 | 67 x 87 px | upright on floor, slatted | floor under/left of table | slatted wooden crate, 3 slats, dark contents inside | gh-farright-zoom, ac-behind-ladder | slats counted 3 |
| R-ENT-05 | hero-right | Dark sack/bag beside crate under table | 1 | gh x 2485..2525, y 1080..1130 | 40 x 50 px | leaning against table leg | floor/table leg | dark fabric/leather bag | ac-behind-ladder | box at 4.5x |
| R-ENT-06 | hero-right | Round woven/stucco object under table | 1 | gh/ac/ev x 2556..2600, y 1103..1130 | 44 px dia | upright round, leaning under table | under table on floor | pale grey-tan round woven basket or round stone (identity blocker B-15) | gh-entrtable-zoom, ac-right-far | box at 4.5x |
| R-ENT-07 | hero-right | Black box with gold-framed panel on tall stand (box-on-stand) | 1 | gh/ac x 2340..2448, y 920..1095; ev same; swr x 1135..1218, y 900..990 (behind bench) | box 108 x 75 px; stand 95 px tall | box on 4 dark legs with H stretcher; front panel faces room | floor | black-lacquered box, brass/gold rectangular moulded panel on front face, curved carry handle on top; stand black 4 tapered legs with cross stretchers | gh-farright-zoom, ac-behind-ladder, swr-benchframe-rope | box at 4.5x; separate from entrance table (C-01) |
| R-ENT-08 | hero-right | Leaning wooden ladder/trestle with rope behind table | 1 | gh/ac x 2450..2525, y 830..1090 | 75 x 260 px | A-frame/trestle, 2 rails, top batten, leaning wall | floor + wall | dark wood; 2 rails, 1 top horizontal batten, twisted rope hanging down centre | gh-farright-zoom, ac-behind-ladder | rails 2, batten 1, rope 1 |
| R-ENT-09 | R-ENT-08 | Rope/twist hanging on ladder | 1 | gh/ac x 2475..2495, y 900..1000 | 20 x 100 px | hanging vertical, twisted | hangs from ladder top | dark twisted rope/strap, wavy | gh-farright-zoom, ac-behind-ladder | traced |
| R-ENT-10 | hero-right | Leaning boards left of box-on-stand | 2 | gh/ac x 2295..2345, y 880..1090 | 50 x 210 px | leaning wall | floor, wall | 1 pale plank, 1 dark board | ac-behind-ladder | 2 boards counted |
| R-EV-01 | hero-right | Hanging lantern work (ev) | 1 | ev x 1985..2040, y 610..690 | 55 x 80 px body; chain 70 px above | hangs from chain under tie beam; 6-sided glass lantern with tapered glass panels, brass cap ring, base ring, finial; lit warm | chain to beam; hangs free | brass + glass, chain links ~7 | ev-right-mid | parts counted; absent in gh/ac |
| R-EV-02 | hero-right | Stage spotlight right (ev/gh stage front-right) | 1 | ev x 1555..1625, y 715..860; gh not lit | barrel dia 45 px; tripod 140 px tall | tripod on stage front-right floor, barrel aimed left-up to curtain | tripod feet on deck | brass barrel with visor, yoke, 3 iron legs (tripod), lit warm in ev | ev-right-mid, gh-right-grid | legs counted 3 |
| R-VB-10 | hero-right | Low sideboard/table against wall near fortune table (vb) | 1 | vb x 0..200, y 985..1130 | 200 x 145 px | against right wall | floor | dark wood, lower shelf with dark boxes, top surface | vb-leftwall | box at 3.5x |
| R-VB-11 | R-VB-10 | Brown box with round brass pull | 1 | vb x 45..135, y 930..995 | 90 x 65 px | upright on sideboard top | sideboard | red-brown leather/wood box, brass ring pull centre, lid seam | vb-leftwall | box at 3.5x |
| R-VB-12 | R-VB-10 | Resting birdcage on sideboard (vb) | 1 | vb x 190..290, y 845..980 | 100 px dia x 135 px | upright, finial ring | sideboard top; next to pale box | brass/dark metal, dome, 2 bands, base band, vertical bars | vb-leftwall | box at 3.5x |
| R-VB-13 | R-VB-10 | Pale wooden box beside cage | 1 | vb x 270..310, y 930..990 | 40 x 60 px | upright | sideboard top | pale wood box | vb-leftwall | box at 3.5x |
| R-VB-14 | R-VB-10 | Dark object on box | 1 | vb x 140..190, y 925..945 | 50 x 20 px | lying | on box top / behind | dark metal, elongated | vb-leftwall | box at 3.5x |
| R-VB-15 | hero-right | Leaning dark plank against wall (vb) | 1 | vb x 75..120, y 810..985 | 45 x 175 px | leaning on wall | floor/wall | dark wood plank | vb-leftwall | box at 3.5x |
| R-VB-16 | hero-right | Leaning pale frames/panels under sideboard (vb) | 2 | vb x 215..300, y 1000..1130 | 85 x 130 px | leaning | under/against sideboard | pale wood frames, white edges | vb-leftwall | 2 frames counted |
| R-VB-17 | hero-right | Diamond box on round stool (vb) | 1 | vb x 1030..1120, y 965..1065 (box); stool y 1065..1140 | 90 x 100 px box, 75 x 75 px stool | box upright on round wooden stool with curved legs; front shows diamond cutout with pointed/star frame (no brass); small brass knob top-right | box on stool seat; stool on floor | golden wood box, diamond cutout black interior; 3-legged round wooden stool; small curved object on top | vb-stage-right | box at 4x |
| R-VB-18 | hero-right | Dark trunk + small brown suitcase (vb) | 2 | vb x 975..1045, y 1100..1180 | 70 x 80 px | on floor, small case in front-left | floor | dark trunk with brass latches; brown leather suitcase with handle | vb-stage-right | 2 trunks counted |
| R-VB-19 | hero-right | Dark straps pile on floor (vb & gh) | 1 pile | vb x 1090..1140, y 1125..1165; gh x 1685..1840, y 1148..1190; swr x 1105..1180, y 1300..1340 | swr 75 x 40 px; gh 155 x 42 px | flat heap with loops and buckle | floor | dark leather straps/belts, buckles, 1 hook | gh-floor-pile, gh-diamond-zoom, vb-stage-right, swr-C-mid | loops counted 5 + 1 buckle |
| R-VB-20 | hero-right | Long pole/strap from stool to floor (vb) | 1 | vb x 1070..1120, y 1095..1150 | 50 x 55 px | curves from stool base to floor | floor | dark rope/pole (identity blocker B-16) | vb-stage-right | box at 4x |
| R-MISC-01 | hero-right | Right post y=2.8 (big foreground post) | 1 | gh x 2110..2200, y 400..1160; swr x 2195..2300, y 480..1300 | 90 px wide gh | vertical square timber | floor to tie beam | dark oak, chamfered arrises, weathered | gh-right-grid, gh-rolls-zoom, swr-F | box on grid |
| R-MISC-02 | hero-right | Right post y=-2.8 (cabinet side) | 1 | gh x 1922..1960, y 380..1060; swr x 505..560, y 480..1300 | 38 px wide gh | vertical square timber | floor to tie beam | dark oak | gh-right-grid, swr-sidetable2 | box on grid |
| R-MISC-03 | hero-right | Right post-line plate/brace joint with iron straps | 1 set | swr x 1880..2100, y 430..700; gh top x 2050..2330, y 400..600 | straps 10-16 px wide, 1-3 bolts each | bolted on timber faces | on truss timbers | blackened iron straps with round bolt heads, 4 straps visible in this cropped zone | swr-E-rolls, gh-right-upper | straps counted 4, bolts 2-3 each |
| R-MISC-04 | hero-right | Hanging rope loop / hook under beam (pulley top) | 1 | gh x 2255..2270, y 555..600 | 15 x 45 px | hanging | beam hook | iron hook + rope knot | gh-pulley-cage | box |
| R-MISC-05 | hero-right | Wall shelf leaning boards right of post (gh) | 2 | gh x 2255..2340, y 760..1000 | see R-WW-14 | leaning | floor/wall | dark frames | gh-rolls-zoom | same as R-WW-14, not duplicated |
| R-MISC-06 | hero-right | Low sideboard in vb not visible in gh/swr | 1 | vb x 0..200, y 985..1130 | see R-VB-10 | | | | vb-leftwall | conflict item C-12 |

### Cluster expansions

#### Fortune table (hero foreground right; gh/ac/ev + vb)
1. Table (round, 675 px dia in gh; cloth to floor; fringe hem 14 tassels per 100 px = 40+ visible).
2. Crystal ball (134 px dia) + stand: 4 S-scroll legs, 1 ring stretcher, 1 centre post/socket.
3. Candlestick 1: silver scalloped 8-rib foot, brass baluster stem, brass cup, white candle 182 px, wick. Lit in ev (flame 24 px).
4. Candlestick 2: brass stepped foot, baluster stem, brass cup, white candle 190 px (tallest). Lit in ev (flame 26 px).
5. Candlestick 3: brass stepped foot, baluster stem, brass cup, white candle 182 px. Lit in ev (flame 28 px).
6. Lantern: base font with filler cap, glass globe, X wire guard + guide wires, 2 side air tubes, perforated burner chimney (5 front holes), domed vent cap, bail handle. Lit in ev (flame visible through globe).
7. Deck stack: 1 stack, top card face-down slate-blue back, pale border, 97 x 31 px box, side thickness 14 px (~12 mm => 12-25 cards by 0.5-1.0 mm card stock; exact layer count blocker B-02). In vb the stack shows a blue face-up top card and ~6 visible edge lines.
8. Face-up cards in gh/ac/ev: exactly 4 (A floral green/cream; B pale blue figure; C yellow field; D blue field).
9. Face-up cards in vb: 5 laid (blue, yellow, brown/cream, blue-tan, gold/cream) + stack. Reconciliation: at least 5 distinct laid cards exist; hero's low angle plus the candlestick bases and stand can hide the 5th at 2360-2470 px, y 1240-1280 (not confirmed).
10. Bead cluster left: heap 54 x 21 px (~24 specks), 3 loose beads to the left; dark red/burgundy.
11. Bead cluster right: heap 38 x 18 px (~10 specks); pink/red.
12. Key/brass ornament: 0 visible in gh, ac, ev, vb; plan id `table_key` has no picture support.

#### Rolls (8 in swr; 6 visible gh; 4 in vb)
- R1 tall blue-green scenic (top 1868..1930, y 760; base 1795..1890, y 1250).
- R2 grey/cream tied, front-left (top 1790..1860, y 810; twine 2 turns + bow).
- R3 pink/cream scenic (top 1850..1920, y 905).
- R4 pale cream top behind R1 (top 1815..1858, y 800; sliver only).
- R5 brown/tan scenic back-left (top 1770..1815, y 840).
- R6 pink/rose short (top 1940..2010, y 970).
- R7 grey/cream tied right (top 1985..2060, y 835; twine 2 turns + bow).
- R8 dark-blue-topped teal scenic behind R7 (top 1975..2050, y 815).
- gh: D(R1), C(R6 in front), E(R4 sliver), G(R7), H(R8), plus 1 brown sliver left = 6 visible.
- vb: A brown, B grey tied, C pink/cream, D blue-green tall = 4 (+1 pale slat R-VB, uncertain).

#### Right workbench, swr build (every bench item)
Top, left to right:
1. Brass horn/bugle (bell left).
2. Thick dark ledger/case behind horn.
3. Big cast-iron weight with ring handle.
4. Dark olive bottle with cork.
5. Small brass pear-shaped bell/bottle with top loop.
6. Yellow-ochre cylindrical jar/mug with spout-handle.
7. Small brass ring/finial ornament.
8. Curved steel tool (shoe-horn/cleat).
9. Pewter cup 1 (tall, ribbed).
10. Pewter cup 2 (short, wide).
11. Brass tumbler 1.
12. Brass tumbler 2.
13. Short copper/amber cup/box.
14. Paper 1 (with ring postmark).
15. Paper 2 (with red wax/ribbon).
16. Small dark flat tool/knife.
17. Red-brown leather case (handle, 2 latches, 2 corner caps, keyhole plate).
18. Wooden slatted box on the case.
19. Chain heap on top right (1).
20. Long chain run across top from horn to heap (1 run).
21. Short chain loop with brass padlock over front edge (1 loop + 1 padlock).
22. Long vertical chain to floor with S-hook (11 links).
23. Long U-loop chain, right (11 + 12 links).
Extra top chain = 5 chain objects (heap, run, padlock loop, vertical, U-loop).
Lower shelf, left to right:
1. Wooden crate with handle slot.
2. Dark iron/leather object on crate top.
3. Dark amber bottle with red-brown cap.
4. Small red-brown box behind.
5. Green glass bottle.
6. Small grey tin.
7. White bottle with red cap.
8. Wooden open box with cloth/paper.
9. Wicker basket with cloth.
10. Slatted crate behind the shelf.
Floor under bench:
1. S-hook + ring at left chain foot.
2. Large iron oval ring.
3. Iron wedge weight with chain/hook tail.
Wall above bench:
1. Double-band hoop (outer brass/yellow, inner dark iron) on hook + strap.
2. Ladder/trestle frame (2 rails, 2 rungs) + twisted rope on left rail.
3. 5 leaning frames/boards at left.
4. Round 3-leg stool.
5. Small black iron kettle/teapot (on the mid table next to the open chest, swr).
6. Side table at bench's right in swr: open wooden chest + dark chain pile inside + dark leather trunk in front + black kettle + lower-table red-brown case + draped silver chain.
7. Box with gold-framed square panel on tall stand behind bench (R-ENT-07).

#### Right workbench, gh/ac/ev build
1. Dark leather satchel (back-left).
2. Wooden cube box (open top).
3. Steel clamp/vice + 2 small fittings.
4. Flat tongs + flat silver strip.
5. Dark wooden open box/chest with hinged lid.
6. Leather strap over chest front-left.
7. Cabinet and rolls enclose the right side; no horn/cups/case on the visible part.
8. Ev-only brass gooseneck lamp with dome shade (lit); absent in gh/ac.
vb build: large wooden box + strap, smaller wooden box, red-brown cup/tin, 2 flat tools, hanging chain at table edge.

#### Cabinet (every curio)
Top glass shelf:
1. Ornate brass round-head hand mirror/wand with long shaft (spanning all 3 shelves).
2. Small pale silver saucer.
3. Clear glass decanter with stopper on metal base.
4. Round gold/brass lidded box.
5. Small flat brass trinket.
6. Ribbed amber glass tumbler.
7. Silver goblet on dark plinth.
Middle glass shelf:
8. Flintlock pistol (muzzle left).
9. Dark low plinth under pistol.
10. Dark upright box/case.
11. Small brass rectangular lidded box.
12. Small gold double-figurine ornament.
13. Small upright brass stem/finial.
14. Red velvet elongated case with gold trim.
15. Framed icon/picture.
16. Pale carved figurine/ornament.
Bottom shelf:
17. Wooden vitrine box with glass front + 1 silver curved ornament inside.
18. Leaning card 1 (red medallion).
19. Leaning card 2 (dark pattern).
20. Leaning card 3 (court figure, red).
21. Dark square bottle with stopper.
22. Dark frame/box behind platter.
23. Oval pewter platter on edge.
Cabinet body parts: carved acanthus crest/cartouche, cornice, walnut carcass, front glass door (arched spandrels, brass hinges + keyhole), 2 glazed sides, red velvet back, 2 glass shelves, lower cupboard 2 raised-panel doors (1 keyhole, hinges), moulded base with bracket feet.

#### Wall hook rail (every hook and piece)
- Rail plank 245 px, 6 hooks: 5 J-hooks + 1 large C-hook.
- Hook 1: empty.
- Hook 2: chain 7 links.
- Hook 3: chain 4 links + flat pear weight.
- Hook 4: chain 6 links + round flat weight.
- Hook 5: chain 10 links + large oval ring.
- Hook 6: large C-ring + double chain 6 links + T-ring end.
All black iron. In front of rail: resting brass birdcage on black flight trunk.

#### Wall shelf right_a (every item, swr)
Top: 1 brown leather/wood box with brass latch; 1 tall dark box behind.
Shelf 2: 1 dark leather bag/flask; 1 silver cup; 1 red round tin; 1 brown box behind.
Shelf 3: 1 tan leather case; 1 dark leather suitcase with brass fittings.
Bottom: 1 round grey hatbox/tin; 1 small grey box.
(gh view adds: pale tin, red-brown box, tan book/box, wooden crate-box, 2 dark boxes; vb view shows 1 tan box with bottle cutout, 1 brown chest, 1 dark case, 1 red-brown suitcase, 3 brown trunks/cases.)

#### Birdcage details
Hanging cage right: brass; top finial + ring + hook + rope/chain; dome with 24 visible ribs; upper rim ring; 2 mid bands; wide fluted base band; bottom bell finial; 24 vertical body bars visible on front (pixel peak scan y=200/730 found 23-24 peaks across 140 px; spacing 6.5 px); 1 pale inner object on cage floor (swr only).
Resting cage (swr): same cage shape, no chain, 90 px dia.
Resting cage (vb): dark brass, 100 px dia on low sideboard.

#### Pulley
1 wooden sheave (40-58 px) in rope sling; 1 iron hook below on short rope; rope: 2 strands up to beam hook/knot; top hook on beam.

### Missing from plan (ids absent in scene-plan.md / layout.json)

1. Leaning arched framed panel on the diamond box stand (gh R-ST-04) and open flat case + red bowl on floor (R-ST-05, R-ST-06).
2. Small cylinder on top of diamond box (R-ST-02).
3. Second trunk beside trunk_e is on the floor in front, not stacked: plan's `trunk_f` at z 0.48 contradicts the pictures (C-02).
4. Floor straps/belts pile near cabinet (R-VB-19) — no plan id.
5. Leaning ladder behind side table (R-ST-09) and 2-3 leaning boards (gh/swr) — no plan id.
6. Side table top items beyond 1 book: papers (3), silver objects/pistol-like set, bottle (R-ST-11..13); in swr: ribbed wooden radio-like box with 2 handles, 3 flat tools, small tin (R-ST-14, R-ST-15).
7. Cabinet curios: plan lists 8 curios + 1 clock; visible pieces are 20-23 (list in cluster expansion), including the flintlock pistol, framed icon, 3 cards, pewter platter, wooden vitrine, silver goblet, decanter, 2 weights, red case, etc. No clock is visible on any shelf in swr (C-11).
8. Roll count 8, not 5 (C-03).
9. Right workbench top: 20 pieces in swr (not 10 generic), including horn/bugle, ledger, iron weight, bottle, bell, jar, ornament, curved tool, 2 pewter cups, 2 brass tumblers, copper cup, 2 papers, knife, leather case, wooden box, chain heap, 3 chain drapes + padlock; lower shelf 10 pieces (not 5 generic); floor ring + wedge weight + hook; wall above bench ladder/trestle + rope + 2-band hoop. In gh/ac/vb the same table shows a different 8-item set and the ev-only gooseneck lamp (R-WB-42). None of these individual items is a plan row.
10. Entrance chest table: under-table crate (slatted, with dark contents), dark sack, round woven/stucco object (R-ENT-04..06); open chest contents (5 visible) itemised only as "3 folded papers/ledger + 1 brass item" in plan.
11. Black box on tall stand with gold-framed rectangular panel (R-ENT-07): plan merges it into entrance_chest_table (Q5), but in gh it stands alone on its own 4-leg stand 0.5 m left of the table, in swr it stands behind the workbench, in vb near the doors. It is a separate 1.5 m object.
12. Leaning ladder/trestle + twisted rope behind the entrance table (R-ENT-08, R-ENT-09).
13. Entrance hoop is painted multicolour (5 colour sectors) and double-band, not a plain iron 0.55 ring (C-08).
14. Low sideboard/table with brown box (brass pull), resting birdcage, pale box, dark object, leaning plank, 2 pale frames in vb near fortune table (R-VB-10..16): no plan id; second resting birdcage (C-07).
15. View-back right-workbench table arrangement (large box + strap, small box, red cup, tools, hanging chain) — no id.
16. Bench-side ladder/trestle frame with rope (R-WW-05, R-WW-06) — plan has only leaning frames_right_b in that area.
17. Wall border/trim? none.
18. Hanging lantern work and ev gooseneck lamp exist in plan as inferred; the hanging lantern shape is a 6-panel tapered glass lantern on chain — plan parts list says brass cap, glass, flame, base, chain (OK, add facet count 6).
19. Wall shelf right_a contents (10 items) — plan row is 6 generic pieces.
20. Bench-side small black kettle on the swr mid table (6th item of the open-chest table) not in plan.
21. Hanging rope coils: 1 on post by cabinet (R-WW-13, plan `post_rope` right y=-2.8 approximate), 1 on post visible in vb.
22. Trunk/case cluster in swr right-of-post: 2 upright brown trunks, black flight trunk with aluminium edging, resting birdcage on it, leaning blackboard, 2-drawer wooden chest, second large wooden trunk, red-lined open chest, small red leather trunk, 2 stacked trunks under shelf (R-MW-01..09). Plan only has trunk_h/i, suitcase_b, frames_right, ladder_right, hoop_entrance, birdcage_resting_right.
23. No key/brass ornament on fortune table in any view (B-04): `table_key` unsupported.
24. No wooden chair or rolled poles at stage-right in any of the five right-side pictures (only the 3-leg round stool at the bench and the stool under the diamond box in vb).

### Plan contradictions

| # | plan statement | what pictures show | evidence |
| --- | --- | --- | --- |
| C-01 | entrance_chest_table merged with square box stand (Q5), "square wood box with brass plate on the same table" | black box with gold rectangular panel on a separate tall 4-leg stand, 0.5 m left of the table in gh/ac/ev; behind workbench in swr; near doors in vb | gh-farright-zoom, ac-behind-ladder, swr-benchframe-rope, vb-stage-right |
| C-02 | trunk_e/f stacked, trunk_f on trunk_e z 0.48; suitcase_c | only 2 trunks visible at stage-right: large dark trunk on floor + smaller brown leather case on floor in front-left (gap 12 px, lower top below trunk_e top); no third, nothing stacked | gh-diamond-zoom, swr-A-stage |
| C-03 | backdrops_bundle | six tied upright rolls, heights 1.80-2.04, footprint 1.28 x 0.36, upright and tied; built and verified | - |
| C-04 | table_lantern base overhangs rim by 0.16 m; plan table 0.95 dia | lantern base sits inside the visible cloth rim in gh/ac/ev; table top ellipse is wider than 0.95 m at the picture scale (675 px / 496 px/m = 1.36 m) or the picture camera is closer; exact rim contact cannot be reconciled without camera fit | gh-fortune-table, ev-table |
| C-05 | tarot_cards count 9, size 0.058 x 0.088 | gh/ac/ev show 1 deck stack + 4 face-up; vb shows 5 face-up + stack; card length 100-125 px vs ball 134 px (cards ~0.18-0.25 m at ball scale); stack layer count open | ev-cards-all, vb-table-all |
| C-06 | workbench_right top clutter = 10 items (2 boxes, teal/brass props, 4 bottles/jars, iron jug, chain coil) + kettle + tools | swr bench top = 20 pieces including horn, iron weight, ledger, leather case, wooden box, 2 pewter cups, 2 brass tumblers, copper cup, 2 papers, 5 chains + padlock; gh/ac bench top = different 8-piece set (satchel, cube box, dark open box, clamp, tools, strap); ev adds gooseneck lamp | swr-bench-top-L/R, swr-bench-cups, ac-bench-table, ev-bench-table |
| C-07 | birdcage_resting_right on trunk_i at (-6.1, 9.4, 0.88), one resting cage | swr shows resting cage on black flight trunk at wall hook rail; vb shows another resting cage on a low sideboard near the fortune table; hero shows neither (off frame) | swr-openchest-entr, vb-leftwall |
| C-08 | hoop_entrance: iron ring 0.55 dia plain | hero/ac/ev entrance hoop is 125 x 145 px in projection, double-band, outer band painted 5 colour sectors (yellow, red, purple, blue, green); swr bench hoop is 160 px dia double band brass/iron | gh-farright-zoom, ac-right-far, swr-D-bench |
| C-09 | entrance_chest_table at (-6.7, 4.25) right foreground; workbench_right at (-6.0, 0.2) | relative wall order differs: gh = workbench, post+rolls+crate, entrance table at far right; swr = workbench, open-chest table, rolls, post, shelf/trunk stack, hook rail, wooden chests; the swr open-chest table sits directly right of the bench (full x 1550..1735), yet shares the hero entrance table's drawer, open chest and dark trunk | gh-right-grid, swr-C-mid, swr-chest-mid |
| C-10 | wall_shelf_right_a at (-6.985, -4.4) behind cabinet/side table; contents 6 boxes/cases | swr shelf stands left of the y=2.8 post (between workbench side and rolls) and holds 10 visible items; gh places it behind hanging cage left of big post; vb shows shelf behind the bench with 8+ items | swr-shelf-entr, gh-shelf-behind, vb-table-cabinet |
| C-11 | cabinet_clock at middle shelf z 1.12; 8 curios | no clock is visible on any shelf in swr; the middle shelf right has a framed icon + pale figurine; 20-23 pieces itemised | swr-cab-s2R, swr-cab-full |
| C-12 | post_chain_ring_right: 5 links to an oval ring 0.17 dia | swr post chain has 6 links + flat round disc weight + separate pear/teardrop weight (2 weights) | swr-post-chain |
| C-13 | hanging birdcage right "same cage on chain/rope 0.42 dia x 0.62" | swr cage 140 x 225 px = 0.42 x 0.68 m; inner pale object present in swr, absent in gh | swr-cage-full, gh-pulley-cage |
| C-14 | hanging_lantern_work anchor (-2.8, 2.8, 4.95), drop 1.2 | ev shows the lit lantern hanging at x ~1985..2040 (just left of y=2.8 post), consistent; shape is 6-panel tapered glass, not round globe | ev-right-mid |
| C-15 | workbench_lamp at (-6.05, 0.04, 0.92) "in clear gap between clutter boxes" | ev lamp is a brass gooseneck with dome shade mounted behind/right of the wooden box on the table, shade hanging over the table left-centre; absent from gh/ac/swr | ev-bench-table |
| C-16 | plan frame x for fortune table cluster: candlestick_a (-2.05), c (-1.97) project to 2252/2272 px but picture sticks sit at 2178..2246 and 2250..2318 | a/c x values should be ~-2.2 and ~-2.05; crystal ball projects to x 2432 vs visible centre 2397 | projection via camera-hero.json with x_scale 0.78 vs ev-ballstand/ev-table boxes |
| C-17 | view-back treated as a consistent reverse view | vb places fortune table in foreground near the camera, rolls around the near post, resting cage on a sideboard, diamond box on a round stool near the doors; hero/swr place diamond box at stage corner on a tall 4-leg stand. vb is a different furniture arrangement and its right-side rows cannot be merged 1:1 with hero | vb-left-grid, vb-stage-right vs gh-stageright-left |
| C-18 | entrance area (trunk h/i, suitcase_b, ladder_right 1.8-2.4 m, frames_right, hoop_entrance, chains rail) | gh hero frame shows only from the entrance table rightward: entrance table, hoop, ladder/trestle, box-on-stand, crate; trunks h/i, suitcase_b, ladder_right, frames_right, wall chains rail are outside the hero frame (swr only) | gh-farright-zoom, swr-F-entrance |

### Unmeasurable blockers (values kept open, not guessed)

- B-01 Card size vs anchor scale: cards measure 100-125 px long against 134 px ball dia and 213-270 px candlestick height. At the plan's 0.27 m ball the card is 0.20-0.25 x 0.10-0.12 m; at the plan's 0.38 m candlestick the card is 0.18-0.22 m. Either the cards are oversized or the ball/candlestick scale is wrong. Needs owner or camera-fit ruling before plan sizes are fixed.
- B-02 Deck stack layer count: stack side is 14 px (gh) / 19 px (vb) at 2720 px; card edges blur to 2-3 px each; 5-6 edge lines are visible, not separable. Exact card count needs a higher-resolution reference or owner ruling.
- B-03 Bead counts: each bead is 2-4 px on the 2720 px concept; left cluster ~24 specks, right ~10 specks. Exact bead count and whether they form one broken strand cannot be measured from these pictures.
- B-04 Key/brass ornament on the fortune table: 0 visible in four views of the table top; plan id `table_key` has no picture evidence. Either missing from all concept pictures or hidden under the card stack/candlestick base (no visible edge in any view).
- B-05 View-back pale slat left of roll A (vb x 330..360, y 720..1100): rolled canvas or flat board; only 25 px wide, cannot separate.
- B-06 Dark object on lower-shelf crate top (swr x 1200..1290, y 1130..1170): silhouette unclear at 3.2x; identity open.
- B-07 Cylinder on diamond box top (gh x 1650..1672, y 892..925): 22 x 33 px; rolled paper, telescope or handle; identity open.
- B-08 Side table clutter (gh x 1728..1778, y 955..978): grey metal cluster 48 x 17 px; pistol-like shape and 2-3 tools not separable.
- B-09 Small flat brass trinket on cabinet shelf 1 (swr x 675..705, y 860..870): identity open (key, latch or ornament).
- B-10 Pale carved figurine on cabinet shelf 2 (swr x 738..780, y 968..996): cream carved form, subject unclear.
- B-11 Dark frame/box behind platter on cabinet shelf 3 (swr x 752..775, y 1035..1090): only dark edge visible.
- B-12 Birdcage total bar count: 23-24 vertical bars counted on the front elevation (pixel peak scan y=700, 1618..1772); rear bars overlap in projection; exact circumferential bar count open. Counts on the resting cage (front only) likewise.
- B-13 Pale inner object in hanging cage (swr x 1688..1728, y 760..800): small pale figurine with knob, species/identity open; not visible in gh.
- B-14 Open chest contents on entrance table: only the top 5 pieces are visible above the chest front; depth hidden.
- B-15 Round object under entrance table (gh x 2575..2615, y 1080..1125): woven basket or round stone; pixels silhouette only.
- B-16 Curved item from vb stool base to floor (vb x 1070..1120, y 1095..1150): pole, strap or rope; 50 x 55 px.
- B-17 World coordinates for swr and vb items: no camera JSON exists for side-wall-right.png or view-back.png; positions are reported in full-res pixels only. World placement waits for a camera recovery.
- B-18 Vertical world heights in gh: the hero reference camera was refitted to fit the vertical landmarks (eye 2.10 m, level, 24 mm); all heights in this inventory are pixel heights from the pictures, not world z.
- B-19 Right workbench build conflict: the same plan id `workbench_right` carries two different top arrangements (swr 20-piece set vs gh/ac/vb 8-piece set + ev lamp). Owner or plan must choose which picture governs before one item list is written.
- B-20 View-back furniture conflict: vb shows the fortune table near camera, diamond box on a stool near the doors, and a second resting birdcage on a sideboard. These cannot be merged with the hero/swr layout without a governing-view decision.

## Exact child inventory: side and back views

### 1. Camera derivations

#### 1.1 swl (side-wall-left-v2.png) - fitted pinhole camera

`fitcam.py` (pure Python, 6-parameter Gauss-Newton with bounded coordinate refinement, eye height free near 1.6 m) was fitted to structural landmarks readable on the crops:

| landmark (final frame; final x = 0.78 base x) | 2720 px | target px | residual px |
| --- | --- | --- | --- |
| left post y=2.8 room face, bracket centre z 4.62 | (598.6, 280.3) | (580, 292) | (18.6, -11.7) |
| left post y=-8.4 room face, bracket centre z 4.62 | (1815.0, 605.6) | (1873, 667) | (-58.0, -61.4) |
| stage front-left top corner (2.886, -9.6, 0.55) | (1964.1, 1052.4) | (1978, 1044) | (-13.9, 8.4) |
| stage front-left bottom corner (2.886, -9.6, 0.0) | (1966.2, 1113.5) | (1978, 1105) | (-11.8, 8.5) |
| left stair flight upper tread front-left corner (1.911, -9.0, 0.3667) | (2042.5, 1081.9) | (2028, 1068) | (14.5, 13.9) |
| left stair flight upper tread front-right corner (1.131, -9.0, 0.3667) | (2135.9, 1086.8) | (2132, 1068) | (3.9, 18.8) |
| lower tread front-left corner (1.911, -9.0, 0.0) | (2044.1, 1125.6) | (2028, 1117) | (16.1, 8.6) |
| lower tread front-right corner (1.131, -9.0, 0.0) | (2137.8, 1132.1) | (2132, 1117) | (5.8, 15.1) |
| lower riser top front-left (1.911, -9.0, 0.1833) | (2043.3, 1103.7) | (2028, 1100) | (15.3, 3.7) |

Result: `C_swl = pos (-4.598, 6.241, 1.521)`, yaw -0.809 rad (-46.3 deg from +x toward -y; horizontal forward (+0.690, -0.724)), pitch +0.100 rad, focal length 1800 px (full-frame equivalent 26.6 mm), principal point (1360, 765). RMS 23.2 px over the 9 landmarks (2.1% of frame width in y; x residual under 1.5%).
Validation and limits:
- The right-row post near the camera appears at the right frame edge (px 2630..2720, full height), consistent with the fitted position: the camera stands about 0.9 m stage-side of that post (base x -4.80, y=2.8) and 0.85 m off its room face.
- The middle left post y=-2.8 is predicted at px 1404 but its bracket is drawn at px 1222 (residual ~180 px): the painting spaces the three visible posts almost equally (580, 1222, 1873 px) although pinhole spacing must compress with distance. The fit therefore uses the near post, the far post and the stage/stair block; it is a best-fit paint-space camera, not an exact measured lens.
- Back-projection of floor contact pixels through this camera gives errors up to 1-2 m in x for near-floor pixels (camera height/pitch trade-off); floor-contact world coordinates in the table below are therefore not used. Positions in the table are anchored to plan base positions where at least two views agree, plus the pixel box in swl; positions of pieces not in the plan are given from their neighbours in the image and marked "derived (swl relative)".
- Height check: cape rack top pixel (553, 790) -> z = 2.01 m in the fitted camera, against the plan 1.90 m (the rack base pixel used is hidden); post y=2.8 bracket pixel -> z = 4.38 m against the plan bracket centre 4.62 m. Vertical scale on near props is about +5% and +6% low; heights in the table quote plan heights where a plan size exists and pixel heights otherwise.

#### 1.2 swr (side-wall-right.png) - pinhole fit fails; wall-row linear map used

A 5-parameter bounded pinhole fit was attempted against two independent landmark sets:
- structural posts (right row, base x -4.8, bracket/brace level z 4.0 at y -8.4, 2.8, 8.4, px x 500/1958/2222) plus the cabinet corner: best RMS 94.9 px, camera pushed to (5.2, -5.24, 1.83), f 1200; post residuals +/-70 to +/-115 px.
- right-wall items whose positions the hero camera validates (cabinet corner, workbench top corners and feet, side-table corner) plus post-x constraints: best RMS 59.9 px at yaw 3.79 (camera looking backwards) or 113.7 px with pitch bounded under 0.1 rad; no camera inside the hall fits the right-wall perspective and the post positions at the same time.
Evidence of the painted perspective inside swr itself:
- Right-row post widths are nearly equal at px 455..563 (108 px), 1930..2010 behind the rolls (visible ~80-120 px; left part hidden by the blue roll) and 2190..2300 (110 px), yet their horizontal spacing is 862 px and 290 px.
- The vertical timber at px 1345..1395 meets the wall plate on top of the brick wall (ends at orig y 470) and never reaches the floor (swr_T_tall1369.png); it is a wall/eaves strut, not a floor post. Only two floor posts are drawn on the right row in swr: px ~505 and px ~2240.
- The hoop hook, chair, workbench and cabinet sizes shrink only slowly across the wall, while the horizontal spacing collapses at the entrance end.
Consequence: swr is not a single-view projection. A pinhole camera cannot be recovered from it. The tables below use an explicit empirical map for right-wall rows:
- Wall-row y map anchored on the two drawn floor posts (px 500 = y -8.4, px 2240 = y +8.4): `y = -8.40 + (px - 500) / 103.27` metres. This puts the cabinet at y -6.5..-5.1 (plan -6.1..-5.1), the workbench centre at y -0.1 (plan +0.2), the entrance trunk pair at y 8.8..9.6 (plan 9.4) and the hook rail at y 9.7..11.2 (plan rail y 8.9, hoop y 10.3). It does NOT fit the middle post at px 1930 (map gives y 5.4; the plan puts a post at 2.8 there) and it under-states spacing between cabinet and bench; every y value derived from it carries +/-0.8 m.
- Where the map and the plan disagree by more than 1 m, both values are printed and the row is listed in section 6.1.
- Lateral (x_base) is read from depth order and local feet/legs: wall-mounted items sit at x_base -6.95..-6.6; floor items against the wall -6.6..-6.1; aisle-side floor items -5.9..-4.5; the workbench front face at -5.55 (plan).

#### 1.3 vb (view-back.png) - painted reverse view; no world position can be derived

- The camera stands near the stage front looking +y toward the entrance doors; image right = +x (left wall side, hero left cluster), image left = -x (right wall side, hero right cluster). Doors and gable are read with these landmarks: door floor line y=1040 px, door head frame top y=778 px (plan arch top 3.4 m -> 77 px/m vertical); left-image door opening x 1172..1320 (147 px), right-image door opening x 1402..1602 (200 px); door centre separation 1502 - 1246 = 256 px for 2.184 m plan separation -> 117 px/m horizontal. Vertical and horizontal scales differ by a factor 1.52 and the two doors differ in width by 36%: vb is a wide-angle painted view, not a projection.
- Cluster order is reversed in depth: the fortune table, rolls, rope crate, table-with-chest, shelf and cabinet (hero right-wall items) and the cape rack, workbench, shelf and trunk stack (hero left-wall items) are all drawn in the foreground close to the camera, while the door wall beyond carries only small stands and a ladder. vb is used for: door and gable construction, entrance-wall fixtures, item identity and counts, and cross-checks; vb positions are recorded as picture-relative slots only and never converted to base coordinates.
- Scale inside vb: usable only relative to the door plane (77 px/m vertical at the door wall) and to neighbouring items in the same foreground depth band (foreground props are 2-3x larger per metre than the doors). Sizes in the vb table are pixel spans, with a derived metre value only where the item matches a plan size in another view.

#### 1.4 ac / ev cross-check camera
ac and ev share the hero camera family (layout.json camera `hero`: pos (0, 13.45, 2.10), target (0, -9.0, 2.10), 24 mm; 1280 px report scaled x 2.125 to 2720 px; x_scale 0.78). The plan's own projection report gives residuals up to 85 px (1280 scale; tie post) on landmark x and 11.6 px on landmark y. ac/ev rows below therefore only confirm presence, count, parts and left/right order; they do not add coordinates.

### 2. Child-row table: side-wall-left-v2 (swl)

One row per piece. "Pixel box" is on side-wall-left-v2.png (2720x1530). Source crop names are in `crops-side-back/`.

| id | parent | item | count | position (base frame; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-W-001 | S05 post | left-row post y=2.8 | 1 | base (4.80, 2.80, 0..5.2); px stem 562..640 (y 300..760), head 560..640 (y 120..300) | 0.36 x 0.36 x 5.2 plan | vertical | floor to tie/plate head | dark oak, adzed faces; iron L-plate below | swl_post28_head.png | plan pos + px span; bracket at px 552..607, y 260..322 (0.20 x 0.34 m) with 3 bolts |
| SB-W-002 | SB-W-001 | post_bracket L-plate on post y=2.8 | 1 | base (4.80, 2.80, 4.45..4.79); px 552..607, y 260..322 | 0.20 x 0.03 x 0.34 | flat on room face | bolted, proud 0.03 | blackened iron; 3 round-headed bolts in vertical row | swl_post28_head.png | measured px over known post height; 3 bolts read at (571,267),(595,286),(600,312) |
| SB-W-003 | S05 post | left-row post y=-2.8 | 1 | base (4.80, -2.80, 0..5.2); px stem 1195..1258, head 1200..1265 (y 160..420) | 0.36 x 0.36 x 5.2 plan | vertical | floor to tie/plate head | dark oak | swl_K_post_rope.png, swl_postm28_top.png | plan pos + px span |
| SB-W-004 | SB-W-003 | post_bracket L-plate on post y=-2.8 | 1 | base (4.80, -2.80, 4.45..4.79); px vertical plate 1205..1245, y 466..523; diagonal strap 1205..1250, y 390..465 | plate 0.20 x 0.03 x 0.34 | bolted on room face + diagonal tie strap | bolted, proud 0.03 | blackened iron; 3 bolts vertical plate, 5 bolts diagonal strap | swl_postm28_brk.png | measured px |
| SB-W-005 | S05 post | left-row post y=-8.4 | 1 | base (4.80, -8.40, 0..5.2); px 1852..1898 (y 660..1100), head 1830..1870 (y 500..650) | 0.36 x 0.36 x 5.2 plan | vertical | floor to plate/tie head; base hidden by crate/chair | dark oak | swl_postm84_top.png, swl_Q_poles_ladder2.png | plan pos + px span |
| SB-W-006 | SB-W-005 | post_bracket L-plate on post y=-8.4 | 1 | base (4.80, -8.40, 4.45..4.79); px 1858..1888, y 645..690 | 0.20 x 0.03 x 0.34 | bolted on room face | bolted, proud 0.03 | blackened iron; 3 bolts | swl_postm84_top.png | measured px |
| SB-W-007 | S05 post | right-row post at right frame edge (near camera, y=2.8) | 1 | base (-4.80, 2.80, 0..5.2); px 2630..2720 full height (cut by frame) | 0.36 x 0.36 x 5.2 | vertical | floor; base block visible px 2580..2620, y 1310..1370 | dark oak; stepped plinth block 0.50 x 0.50 x 0.16 plan | swl_S_stage_right.png, swl_T_fg_right.png | px edge; identity from C_swl camera position beside the post |
| SB-W-008 | S06 braces | inward brace at post y=2.8 | 1 | from (base 4.8, z 4.15) to (base 3.15, z 5.05); px diagonal 610,130..930,320 | 0.16 x 0.20 x 1.57 plan | 35.0 deg | mortised post to tie beam | dark timber; iron strap at top px 610..660, y 150..230 | swl_post28_head.png | plan angle; px ends |
| SB-W-009 | S06 braces | outward brace at post y=2.8 | 1 | post base (4.8, z 3.60) to roof underside (5.50, z 4.28); px 640..760, y 520..400 | 0.16 x 0.20 x 0.85 plan | 51.2 deg | post to roof underside | dark timber | swl_post28_head.png | plan; px visible |
| SB-W-010 | S06 braces | braces at post y=-2.8 (2) | 2 | inward: px 1258,470..1380,560; outward: px 1190,520..1100,600 | 0.16 x 0.20 | 35.0 / 51.2 deg | post to tie/roof | dark timber; diagonal iron strap at joint | swl_postm28_brk.png | plan angles; both branches visible |
| SB-W-011 | S06 braces | braces at post y=-8.4 (2) | 2 | inward: px 1770,760..1850,650; outward: px 1910,720..2000,600 | 0.16 x 0.20 | 35.0 / 51.2 deg | post to tie/roof | dark timber | swl_postm84_top.png | plan angles; both branches visible |
| SB-W-012 | S07 tie beam | tie beam at y=-8.4 (bay truss) | 1 | left post head to right row; px beam run 1190..2720, y 180..260 | 0.26 x 0.30 x 7.49 final | horizontal across hall | on posts | dark timber; iron strap/bolts | swl_roof_L.png, swl_roof_R.png | px run; member by truss line |
| SB-W-013 | S23 girder | eaves girder upper chord along left wall | 2 chords | upper chord z 3.28 centre, px beam band y 520..590 (x 600..1000), rounded end px 990..1010, y 555..590 | 0.26 x 0.26 full length | horizontal along wall | housed into principal rafters | dark timber | swl_plate_mid.png | px band; rounded/chamfered end visible at px 990..1010 |
| SB-W-014 | S23 girder | eaves girder spacer blocks (visible bay) | 2 visible | between lower/upper chord; px 700..760, y 600..660; px 880..940, y 620..675 | 0.22 x 0.22 x 0.59 | 36.6 deg | block seat on plate to chord | dark timber; iron strap at upper end | swl_plate_mid.png | px blocks counted in visible span (roof agent holds full 55) |
| SB-W-015 | S04 plate | wall plate on left brick wall | 1 | along wall x_base 7.0, z 2.46..2.72; px band y 640..700 at x 600..900 | 0.26 x 0.26 full length | horizontal | seated on brick rebate | dark timber | swl_post28_head.png, swl_plate_mid.png | px band top/bottom |
| SB-W-016 | S21 recess | blind brick arch recess at stage flank | 1 | left wall y -11.2; px dark opening 1898..2050, y 900..1040 | 1.5 x 2.9 plan | vertical, recessed 0.14 | cut in brick | dark brick, arched head | swl_R_stageleft_post.png | px opening; plan id S21 |
| SB-W-017 | S15 window | roof window bays visible over left wall | 5 twin lights | bays 1..5; px bay1 150..330, bay2 560..760, bay3 920..1170, bay4 1190..1380, bay5 1420..1530 | 1.2 x 2.2 plan | in roof slope | timber frame set in deck | timber frame, iron bars, clear glass; each light 2 cols x 4 rows + arched head panes | swl_roof_L.png, swl_roof_R.png | each bay read; roof agent holds counts |
| SB-W-018 | SB-W-017 | roof window lights per twin bay (iron glazing grid) | 2 per bay | as above | 0.6 wide x 2.2 plan | vertical to roof slope | in timber frame | 1 central mullion, 3 horizontal bars + curved arch bar per light (8 panes + arch panes) | iron bars, glass | swl_roof_L.png | counted panes per light on 3 nearest bays |
| SB-W-019 | wall_shelf_left_b | steel shelf unit left_b | 1 | base (6.985, 6.80, 0); px unit x 0..228, y 755..1240 (left part cut by frame) | 0.45 x 1.4 x 2.1 plan; px visible 228 x 485 | against left wall, facing room | back on wall x_base 7.0; base on floor | grey steel angle frame: 2 uprights (front-right upright px 200..225 full height), 4 shelf boards (px y 888, 1000, 1105, 1215), dark back board | swl_A1_shelf_b_zoom.png | frame boards counted; px; plan size |
| SB-W-020 | SB-W-019 | shelf_b level 1 box with dark shield/silhouette panel | 1 | on top board z ~1.75..2.1; px 0..150, y 758..888 | px 150 x 130 | upright, front facing room | rests on top board | wooden box, tan front, dark arch/shield-shaped inset | swl_A1_shelf_b_zoom.png | px box; level from board y 888 |
| SB-W-021 | SB-W-019 | shelf_b level 1 wooden crate (ac/ev cross-check) | 1 | top board right of SB-W-020 (cut in swl by frame right?); ac/ev show dovetail crate | plan 0.35 x 0.3 x 0.25 | upright | rests on top board | pale wood dovetail box | ac_left.png (px 1060..1130, y 330..430 in 2x crop) | cross-check; swl shows sliver at px 150..200 |
| SB-W-022 | SB-W-019 | shelf_b level 2 leather case left | 1 | on board y 1000; px 15..100, y 928..1000 | px 85 x 72 | front facing room | rests on board | red-brown leather, brass latch centre, dark edging | swl_A1_shelf_b_zoom.png | px box |
| SB-W-023 | SB-W-019 | shelf_b level 2 leather case right | 1 | px 100..195, y 925..1000 | px 95 x 75 | front facing room | rests on board | red-brown leather, brass latch, strap marks | swl_A1_shelf_b_zoom.png | px box |
| SB-W-024 | SB-W-019 | shelf_b level 3 wooden chest with two brass knobs | 1 | px 5..190, y 1035..1105 | px 185 x 70 | front facing room | rests on board | wooden chest, two round brass knob/escutcheons at (35,1070) and (125,1070), centre lock plate | swl_A1_shelf_b_zoom.png | px box; 2 knobs counted |
| SB-W-025 | SB-W-019 | shelf_b level 4 dark trunk/box | 1 | px 0..190, y 1110..1215 | px 190 x 105 | front facing room | rests on bottom board | dark leather/wood trunk, brass edge studs | swl_A1_shelf_b_zoom.png | px box |
| SB-W-026 | wall rail | left wall batten board behind cape rack (one continuous board) | 1 | base x 6.92 (proud 0.06 on wall 7.0), rail y span 1.9..6.3 derived; px 355..815, y 848..877, 10 px thick | 0.06 x 0.03 x 1.4 plan rail id; px length 460 -> ~2.4 m at wall scale | horizontal on brick wall | iron pegs into brick | dark wood batten; 8 iron hooks | swl_A2_rails_cape.png | board counted as one; hooks counted 8; plan splits into chains_left + hooks_wall_left |
| SB-W-027 | SB-W-026 hook 1 | hanging chain assembly 1 (ring + chain + ring) | 1 | hook px 360; assembly px 355..392, y 850..1000 | px 37 x 150 | hangs vertical | on hook 1 | top oval iron ring (px 355..390, y 850..900), 6 chain links (px 365..385, y 895..982), lower ring px 360..385, y 980..1000 | swl_A2_rails_cape.png | links counted 6; lower part behind hat/cape |
| SB-W-028 | SB-W-026 hook 2 | hanging chain assembly 2 (chain + large ring) | 1 | hook px 438; px 432..480, y 868..1020 | px 48 x 152 | hangs vertical | on hook 2 | 8 chain links (px 432..450, y 870..982), large oval iron ring px 442..480, y 982..1020 | swl_A2_rails_cape.png | links counted 8; ring partly behind garment |
| SB-W-029 | SB-W-026 hook 3 | hanging chain assembly 3 | 1 | hook px 485; px 476..496, y 868..976 | px 20 x 108 | hangs vertical | on hook 3 | 5 chain links, small end ring (hidden behind hat brim) | swl_A2_rails_cape.png | links counted 5 |
| SB-W-030 | SB-W-026 hook 4 | hanging chain assembly 4 (chain + spoon pendant) | 1 | hook px 628; px 618..650, y 855..976 | px 32 x 121 | hangs vertical | on hook 4 | 5 chain links, flat spoon/leaf-shaped iron pendant (px 630..642, y 902..976) + small ring | swl_A2_rails_cape.png | links counted 5; pendant shape read |
| SB-W-031 | SB-W-026 hook 5 | hanging chain assembly 5 (chain + heart shield weight) | 1 | hook px 662; px 655..680, y 852..976 | px 25 x 124 | hangs vertical | on hook 5 | 5 chain links, heart/shield-shaped flat iron weight (px 655..679, y 905..976) with hole | swl_A2_rails_cape.png | links counted 5 |
| SB-W-032 | SB-W-026 hook 6 | hanging chain assembly 6 (chain + big ring) | 1 | hook px 700; px 690..728, y 862..1020 | px 38 x 158 | hangs vertical | on hook 6 | 8 chain links, large oval ring (px 690..728, y 978..1020) | swl_A2_rails_cape.png | links counted 8 |
| SB-W-033 | SB-W-026 hook 7 | hanging chain assembly 7 (chain + big oval ring) | 1 | hook px 742; px 730..770, y 860..1010 | px 40 x 150 | hangs vertical | on hook 7 | 5 chain links, large oval ring (px 730..770, y 958..1010) | swl_A2_rails_cape.png | links counted 5 |
| SB-W-034 | SB-W-026 hook 8 | hanging ring + chain assembly 8 | 1 | hook px 790; px 778..820, y 852..996 | px 42 x 144 | hangs vertical | on hook 8 | twisted iron top loop/ring (px 778..818, y 852..915), 6 chain links (px 785..805, y 912..996) | swl_A2_rails_cape.png | loops/links read |
| SB-W-035 | pier_lantern | unlit hurricane wall lantern above shelf left_a | 1 | base (4.47, 2.8, 2.55) per plan post lantern; swl wall position px 902..940, y 765..832 (brick wall above shelf_a) | px 38 x 67 (~0.28 x 0.42 plan) | upright, wall bracket | iron bracket into brick | blackened iron frame, clear glass globe (dull), curved side tubes, bail handle, flat chimney | swl_roof_mid.png | px box; plan conflict row 237 (same fixture on post in ev) |
| SB-W-036 | birdcage_hanging_left_entrance | hanging brass birdcage (entrance) | 1 | base (5.71, 4.75, 3.15) anchor per plan; body px 370..462, y 660..822; chain px 418..432, y 600..660 (continues up out of crop) | 0.42 dia x 0.62 plan; px 92 x 162 | vertical, hangs | chain from hook arm under eaves girder | brass: dome with ring finial (px 415..425, y 655..670), 14 visible front vertical bars, 2 horizontal hoops (y 700, 810), 8 dome ribs, brass base band (y 806..822), dark interior | swl_roof_mid.png | bars counted front half; plan size |
| SB-W-037 | birdcage_resting | resting brass birdcage on trunk_g | 1 | base (5.33, 5.50, 0.95) per plan; px 378..470, y 928..1035 | 0.40 x 0.60 plan; px 92 x 107 | vertical, resting | base band on trunk_g top z 0.95 | brass: dome, ring finial, 14 front bars, 2 hoops, base band; no chain; dark interior | swl_B_cape_trunks.png | bars counted; sits on trunk top px y 1035 |
| SB-W-038 | trunk_g | dark steam trunk left wall | 1 | base (5.33, 5.50, 0) plan; px 375..535, y 1035..1240 (bottom hidden by crate_left_3) | 0.85 x 0.55 x 0.95 plan | front facing room, yaw 6 plan | on floor | dark green-black leather/wood trunk, brass corner caps, 2 brass side handles, large brass latch centre (px 430..448, y 1082..1102), rivet rows along lid seam | swl_E_trunkg.png | px box; plan size |
| SB-W-039 | cape_rack | cape/coat and top-hat stand | 1 | base (3.88, 5.73, 0) plan; pole px 555..572, y 790..1310; crossbar px 505..640, y 845..895; feet px 460..640, y 1270..1335 | 0.95 x 0.95 x 1.9 plan; pole height px 520 | vertical, freestanding | 4-foot cross base on floor (3 feet visible: left px 465..535, centre 555..580, right 600..635; 4th hidden) | dark polished wood; turned pole with ball finial (px 555..578, y 785..808), scrolled crossbar with 4 curved hooks; brass ring at base | swl_B_cape_trunks.png, swl_cape_zoom.png | px; plan size; feet counted 3 visible |
| SB-W-040 | SB-W-039 | top hat left | 1 | hangs on left crossbar hook; px 465..537, y 800..868 | px 72 x 68 (~0.25 dia) | tilted, crown up-left | on left scroll hook | black silk/velvet top hat, curled brim | swl_B_cape_trunks.png | px; no base position (parent) |
| SB-W-041 | SB-W-039 | top hat right | 1 | hangs on right crossbar hook; px 565..638, y 793..866 | px 73 x 73 | tilted, crown up-right | on right scroll hook | black silk/velvet top hat, curled brim | swl_B_cape_trunks.png | px |
| SB-W-042 | SB-W-039 | garment 1: long black cape (left) | 1 | hangs from left shoulder hook; px 430..482, y 884..1232 | px 52 x 348 | hanging vertical | on rack hook, drapes free | black heavy cloth cape, narrow shoulder, long folds | swl_cape_zoom.png | px; garment count in vb/E: swl shows 4 |
| SB-W-043 | SB-W-039 | garment 2: dark cloak behind | 1 | px 468..518, y 888..1262 | px 50 x 374 | hanging vertical | on rack hook behind garment 3 | near-black wool cloak | swl_cape_zoom.png | px; partly occluded by G3 |
| SB-W-044 | SB-W-039 | garment 3: red/magenta lined hooded robe | 1 | px 500..578, y 882..1322; hood/collar px 505..552, y 882..925; lining edges along front | px 78 x 440 | hanging, front to ±y? faces room (+y) | on hanger on rack hook | black velvet robe, magenta/crimson velvet hood, collar and vertical lining trim, magenta cuffs (px 505..525, y 1100..1120) and hem edging (y 1300..1322) | swl_cape_zoom.png | px; lining colour read |
| SB-W-045 | SB-W-039 | garment 4: black robe with wide lapel (right) | 1 | px 558..628, y 878..1250 | px 70 x 372 | hanging vertical | on rack hook | black cloth robe, wide sleeve/lapel | swl_cape_zoom.png | px; 4th garment (plan says 3: left-side M20) |
| SB-W-046 | trunk_d | tall dark leather trunk | 1 | base (5.05, 6.95, 0) plan; px 655..735, y 1075..1250 | 0.85 x 0.55 x 1.10 plan; px 80 x 175 visible | front facing room, yaw -6 plan | on floor; lower part behind crate_left_3 and cape rack | dark brown leather, brass latch centre (px 688..702, y 1110..1128), lid seam, corner studs | swl_F_trunkd.png | px; plan size |
| SB-W-047 | frames_left | leaning wooden board/panel beside trunk_d | 1 | px 655..697, y 1020..1078 (top edge behind trunk_d) | visible px 42 x 58 | leaning to wall (+x) | base hidden behind trunk_d/cape rack | dark wood board, plain face | swl_F_trunkd.png | px visible; left-side M6 |
| SB-W-048 | frames_left | leaning framed panel with paper label by bench leg | 1 | px 697..732, y 1110..1242 | px 35 x 132 | leaning, face toward room | foot hidden by bench leg; back on wall/trunk | wooden frame with pale printed label sheet at bottom (px 705..728, y 1210..1238) | swl_F_trunkd.png | px; label sheet counted 1 |
| SB-W-049 | crate_left_3 | rope-tied light wooden crate right of cape rack | 1 | base (3.30, 5.30, 0) plan; px 630..845, y 1245..1385 | 0.55 x 0.45 x 0.45 plan; px 215 x 140 | yaw -8 plan, front toward room | on floor | pale wooden slatted box, corner posts; rope coil on top (px 660..800, y 1245..1285) and rope end hanging over right face to px y 1340 | swl_G_crate1_area.png | px; plan size; rope counted 1 coil + 1 tail |
| SB-W-050 | trunk_a/b/c | left foreground trunk stack (cut by frame bottom-left) | 1 stack | plan (3.15, 9.0, 0); only top corner visible px 0..250, y 1375..1530 | plan .85x.55x.55 + .80x.52x.26 + .62x.44x.24 | stacked upright | on floor | top brown suitcase edge; lower stack cut | swl_left_lower.png | px sliver; full stack in ac/ev; not measurable in swl |
| SB-W-051 | workbench_left | left workbench frame | 1 | base (3.72, 3.0, 0) plan; top px 745..1285, y 1055..1105; left front leg px 755..790, y 1105..1420; right front leg px 1195..1225, y 1095..1370 | 0.85 x 2.2 x 0.92 plan | long axis y | 4 legs on floor; lower shelf | dark aged wood; thick plank top, square legs, apron, lower shelf board at px y 1245..1265 | swl_I_bench_low.png, swl_H_bench_top.png | px; plan size |
| SB-W-052 | workbench_left top | red-brown wooden chest/case (left bench end) | 1 | on bench top z 0.92; px 770..935, y 1040..1095 | px 165 x 55 (~0.42 x 0.25 x 0.22) | long axis y, front to room | rests on bench top | red-brown painted wood, dark top strip, large iron/brass hasp latch centre (px 855..872, y 1058..1085), corner wear | swl_H_bench_top.png | px; left-side L-WB list |
| SB-W-053 | workbench_left top | brass cube lock-box | 1 | px 975..1010, y 1068..1095 | px 35 x 27 (~0.09 cube) | upright, keyhole face room | on bench top | brass cube with keyhole/escutcheon on front and top edge ring | swl_H_bench_top.png | px; left-side L-WB-06 |
| SB-W-054 | workbench_left top | iron ring/curved clasp | 1 | px 995..1040, y 1075..1092 | px 45 x 17 | lying flat | on bench top | blackened iron curved ring/clasp with hinge | swl_H_bench_top.png | px |
| SB-W-055 | workbench_left top | flat dark metal tool (trowel/spatula shape) | 1 | px 1015..1070, y 1080..1100 | px 55 x 20 | lying flat | on bench top | dark iron blade with handle | swl_H_bench_top.png | px; left-side bench_tools |
| SB-W-056 | workbench_left top | grey metal kettle/jug with bail handle | 1 | px 1058..1100, y 1035..1095; handle arc px 1058..1100, y 1018..1055 | px 42 x 60 (~0.22 dia x 0.25) | upright, spout left | on bench top | galvanised/grey iron kettle body, large arched wire bail handle, small knob | swl_H_bench_top.png | px; plan workbench_kettles |
| SB-W-057 | workbench_left top | dark square tin box | 1 | px 1090..1115, y 1072..1095 | px 25 x 23 | upright | on bench top | dark tinned sheet box, lid seam, small label | swl_H_bench_top.png | px; left-side M22 |
| SB-W-058 | workbench_left top | crimson velvet-lined open case | 1 | px 1030..1105, y 1035..1082 | px 75 x 47 | open, hinged lid behind | on bench top, behind kettle | wood case, bright crimson velvet interior, open lid standing | swl_H_bench_top.png | px; left-side M23 |
| SB-W-059 | workbench_left top | chain heap along bench front edge | 1 heap | px 795..1160, y 1080..1115 | px 365 x 35 | lying in heap/drape | on bench top over front edge | iron chain links, 2 large iron rings at left (px 800..840, y 1090..1115), 2 padlocks (px 848..872, y 1085..1110; px 1000..1015, y 1085..1100) | swl_H_bench_top.png | px; pieces counted 2 rings + 2 locks in heap |
| SB-W-060 | workbench_left top | chain drape 1 over bench front edge | 1 | px 845..868, y 1095..1130+ | 4 links visible | vertical drape | from top heap over edge to floor | iron chain links | swl_H_bench_top.png | links visible 4 |
| SB-W-061 | workbench_left top | chain drape 2 over bench front edge | 1 | px 925..950, y 1095..1130+ | links visible 4 | vertical drape | over edge | iron chain | swl_H_bench_top.png | links 4 |
| SB-W-062 | workbench_left top | chain drape 3 over bench front edge (right bench end) | 1 | px 1125..1150, y 1095..1130+ | links visible 3 | vertical drape | over edge | iron chain | swl_H_bench_top.png | links 3 |
| SB-W-063 | workbench_left top | chain drape 4 over bench front edge (far right) | 1 | px 1185..1212, y 1095..1130+ | links visible 3 | vertical drape | over edge | iron chain | swl_H_bench_top.png | links 3 |
| SB-W-064 | workbench_left top | dark chain/strap heap right end | 1 heap | px 1110..1245, y 1060..1098 | px 135 x 38 | lying | on bench top | black iron chain and straps | swl_H_bench_top.png | px |
| SB-W-065 | wall_shelf_left_a | steel shelf unit left_a (behind bench) | 1 | base (6.985, 1.60, 0) plan; frame px 865..1025, y 900..1105 (lower cut by bench) | 0.45 x 1.2 x 1.95 plan | against wall, facing room | back flush on wall; base floor behind bench | grey steel angle frame: uprights px 865..878 and 1015..1028, shelf boards at px y 933, 990, 1045, (4th hidden) | swl_H_bench_top.png, swl_J_shelf_a.png | frame/boards counted; plan size |
| SB-W-066 | SB-W-065 | shelf_a level 1 wooden crate | 1 | on top board z ~1.75..1.95; px 930..985, y 895..933 | px 55 x 38 | upright | rests on board | pale wood crate, slatted lid | swl_J_shelf_a.png | px |
| SB-W-067 | SB-W-065 | shelf_a level 1 tan box with dark shield label | 1 | px 985..1030, y 895..933 | px 45 x 38 | upright | rests on board | tan/ochre wood box, dark arch/shield label, small brass latch | swl_J_shelf_a.png | px |
| SB-W-068 | SB-W-065 | shelf_a level 2 dark red box | 1 | px 895..950, y 948..990 | px 55 x 42 | upright | on board y 990 | dark red-brown wooden box | swl_J_shelf_a.png | px |
| SB-W-069 | SB-W-065 | shelf_a level 2 brown leather suitcase with handles | 1 | px 950..1015, y 945..990 | px 65 x 45 | upright | on board | brown leather, brass latches (2), leather handle, strap | swl_J_shelf_a.png | px |
| SB-W-070 | SB-W-065 | shelf_a level 2 black leather case (upper) | 1 | px 1015..1040, y 945..968 | px 25 x 23 | stack | on board | black leather rounded case | swl_J_shelf_a.png | px |
| SB-W-071 | SB-W-065 | shelf_a level 2 black leather case (lower) | 1 | px 1015..1040, y 968..990 | px 25 x 22 | stack under SB-W-070 | on board | black leather rounded case | swl_J_shelf_a.png | px |
| SB-W-072 | SB-W-065 | shelf_a level 2 flat black portfolio/folder | 1 | px 985..1035, y 940..948 | px 50 x 8 | lying flat on cases | on cases | black leather board/folder | swl_J_shelf_a.png | px |
| SB-W-073 | SB-W-065 | shelf_a level 3 small wooden trunk with latch | 1 | px 885..950, y 1000..1045 | px 65 x 45 | upright | on board y 1045 | wooden trunk, brass latch centre, stencil marks | swl_J2_shelf_a_low.png | px |
| SB-W-074 | SB-W-065 | shelf_a level 3 dark trunk with brass corners | 1 | px 950..1010, y 998..1045 | px 60 x 47 | upright | on board | dark leather/wood trunk, brass corner caps and latch | swl_J2_shelf_a_low.png | px |
| SB-W-075 | wall | leaning plank right of shelf_a | 1 | px 1088..1126, y 955..1090; base behind bench | px 38 x 135 | leaning +x to wall | foot hidden by bench; top on wall | tall pale wooden plank, plain | swl_H_bench_top.png, swl_K_post_rope.png | px; left-side M7 |
| SB-W-076 | post_ladle_left | iron pan/ladle on hook on post y=-2.8 | 1 | base (4.59, -2.80, 1.98) plan; px 1138..1180, y 898..962 | px 42 dia x 64 (~0.12 x 0.3) | hangs flat on post face | hook on post room face above rope | blackened iron round flat pan/ladle with long handle hook | swl_K_post_rope.png | px; plan size; shape is round pan with handle |
| SB-W-077 | post_rope_left | rope coil on post y=-2.8 | 1 | base (4.59, -2.80, 1.55) plan; px 1210..1278, y 878..1000 | 0.30 x 0.30 plan; px 68 x 122 | hangs vertical | on iron hook on post room face | pale/tan rope, 7 loops + hanging tail with knot (px 1240..1250, y 975..1015) | swl_K_post_rope.png | loops counted 7; plan size |
| SB-W-078 | prop_table | left prop table | 1 | base (5.5, -5.8, 0) plan; top px 1420..1640, y 1046..1075; legs px 1425..1445 and 1595..1615, y 1075..1190 | top visible 0.60 x 0.85 (left-side B12); 0.6 x 1.4 x 0.85 plan | long axis y | 4 legs on floor | dark wood table, thick top, square legs, apron | swl_N_archlantern_chairs.png | px; plan size; length conflict open (left-side B12) |
| SB-W-079 | prop_table | arch_lantern prop | 1 | base (5.5, -5.8, 0.85) plan; body px 1500..1585, y 935..1050; base plate px 1500..1592, y 1045..1052 | 0.4 x 0.3 x 0.55 plan; px 85 x 115 | upright, front toward room | rests on flat grey metal base plate on table top | black arched-top box; arched front with gold/cream tracery: 4 dark panes (2 left, 2 right), central black arched niche, narrow centre column with tiny lettering; rounded cornice top; flat silver-grey rectangular base plate (not round wood base) | swl_frames_zoom.png | px; panels counted 4 + niche; base plate counted |
| SB-W-080 | prop_table | wire coil / spring pile on table | 1 | px 1615..1668, y 1028..1052 | px 53 x 24 | lying flat | on table top right of arch lantern | iron wire rings, 8 coils stacked | swl_frames_zoom.png | coils counted 8; left-side M15 |
| SB-W-081 | prop_table | wooden crate/box under table | 1 | under table px 1468..1600, y 1175..1250 | px 132 x 75 | on floor under table | floor under prop table | pale wooden crate/box, rope tied around | swl_underprop.png | px |
| SB-W-082 | prop_table | dark trunk under/behind crate | 1 | px 1460..1565, y 1150..1190 | px 105 x 40 | under table | on floor / on crate | dark wood trunk with brass lock | swl_underprop.png | px |
| SB-W-083 | prop_table | black metal oil-can/jerrycan container under table | 1 | px 1485..1557, y 1108..1162 | px 72 x 54 | upright | sits on crate/trunk under table | black sheet metal can, curved top, handle, side spout cap | swl_underprop.png | px |
| SB-W-084 | prop_table | dark stave bin under table (left-side tub_left relocation) | 1 | px 1492..1545, y 1105..1140 behind can | px 53 x 35 | upright | under table | dark wooden stave cylinder with fitted lid | swl_N_archlantern_chairs.png | px; left-side M16/SB notes two dark cylinders under table; both listed |
| SB-W-085 | frames_left_b | leaning dark narrow board (stage bay) | 1 | px 1408..1438, y 935..1055 | px 30 x 120 | leaning to wall +x | foot hidden behind trunk stack | dark wooden board/frame | swl_frames_zoom.png | px; left-side M14 lists 4 panels |
| SB-W-086 | frames_left_b | leaning wooden rail/stretcher frame | 1 | px 1432..1480, y 862..1100 | px 48 x 238 | leaning to wall, yaw near wall plane | foot behind stack | wooden frame: 2 rails (px 1437 and 1474), 4 rungs at px y 880, 938, 995, 1050 | swl_frames_zoom.png | rungs counted 4 |
| SB-W-087 | frames_left_b | leaning large framed canvas panel (beige) | 1 | px 1455..1548, y 862..1065 | px 93 x 203 | leaning to wall | foot behind prop table | wooden frame with vertical mullion at px 1500; beige canvas face, lower tan panel | swl_frames_zoom.png | mullion counted 1 |
| SB-W-088 | frames_left_b | leaning panel behind arch lantern | 1 | px 1525..1600, y 880..1020 (partly hidden) | px 75 x 140 visible | leaning to wall | foot hidden | wooden frame, dark centre, top rail | swl_frames_zoom.png | px visible |
| SB-W-089 | prop_table cluster | stacked dark boxes/trunks left of prop table (tower) | 1 tower + rows | px 1290..1418, y 972..1108 | 2 cols x 3 rows | stacked upright | on floor behind strapped trunk | see children SB-W-090..095 | swl_mid_ladders2.png | rows/cols counted from crop |
| SB-W-090 | SB-W-089 | top-left dark case | 1 | px 1320..1370, y 972..1005 | px 50 x 33 | upright | on SB-W-092 | dark leather/wood case | swl_mid_ladders2.png | px |
| SB-W-091 | SB-W-089 | top-right dark suitcase with pale label | 1 | px 1355..1418, y 972..1000 | px 63 x 28 | upright | on SB-W-093 | dark case, pale rectangular label at px 1368..1388, y 982..996 | swl_mid_ladders2.png | px |
| SB-W-092 | SB-W-089 | middle-left black trunk | 1 | px 1300..1360, y 1000..1060 | px 60 x 60 | upright | on SB-W-094 | black leather trunk, studs | swl_mid_ladders2.png | px |
| SB-W-093 | SB-W-089 | middle-right brown trunk with two latches | 1 | px 1360..1418, y 1000..1060 | px 58 x 60 | upright | on SB-W-095 | brown leather trunk, 2 brass latches, leather trim | swl_mid_ladders2.png | px; 2 latches counted |
| SB-W-094 | SB-W-089 | bottom-left dark box | 1 | px 1300..1360, y 1060..1108 | px 60 x 48 | upright | on floor | dark box/trunk | swl_mid_ladders2.png | px |
| SB-W-095 | SB-W-089 | bottom-right ribbed wooden trunk | 1 | px 1360..1418, y 1060..1108 | px 58 x 48 | upright | on floor | wooden/leather trunk, vertical ribbing, stencil mark | swl_mid_ladders2.png | px |
| SB-W-096 | SB-W-089 | leaning long poles/rolls against box tower | 3 | px 1262..1332, y 930..1092 | 3 poles ~18-25 px dia | leaning +x against tower | feet on floor behind strapped trunk; tops on tower | (a) light wood pole px 1265..1288; (b) dark patterned canvas roll px 1280..1303; (c) thick wooden pole px 1298..1322 | swl_mid_ladders2.png | 3 rods counted |
| SB-W-097 | SB-W-089 | curved wooden bow / bentwood piece | 1 | px 1240..1312, y 1015..1108 | px 72 x 93 | leaning, arc facing room | foot on floor, back against tower | honey-coloured bent wood, curved C-profile with carved inner edge | swl_mid_ladders2.png | px; left-side M9 |
| SB-W-098 | crate_left_2 | strapped dark chest with rope coil (bench stage end) | 1 | base (2.82, 2.52, 0) plan; px 1240..1448, y 1155..1300 | plan 0.85 x 0.55 x 0.52 (left-side); px 208 x 145 | long axis y, front to room | on floor right of bench | dark olive-brown leather-covered chest, 3 vertical leather straps with brass studs (px 1290, 1345, 1400), 3 brass latches across lid, brass corner caps | swl_L_between_bench_prop.png | px; left-side L-C2-01 confirms strapped chest not slatted crate |
| SB-W-099 | crate_left_2 | rope coil on chest top | 1 | px 1278..1362, y 1138..1178 | px 84 x 40 (0.36 dia plan) | coiled flat | rests on chest top | pale brown rope coil, 4 turns | swl_L_between_bench_prop.png | px; plan rope_coil_left |
| SB-W-100 | floor trunk pair | brown leather upright trunk behind chest (upper) | 1 | px 1335..1452, y 1095..1132 | px 117 x 37 | upright, front to room | stacked on SB-W-101 | brown leather trunk, brass latches | swl_L_between_bench_prop.png | px |
| SB-W-101 | floor trunk pair | brown leather trunk (lower) | 1 | px 1335..1452, y 1128..1175 | px 117 x 47 | upright | on floor | brown leather trunk, strap, latch | swl_L_between_bench_prop.png | px |
| SB-W-102 | floor stack | dark trunk with red-brown top box and silver flask | 1 stack | px 1380..1470, y 1020..1080 | px 90 x 60 | stacked | behind SB-W-100/101 | dark trunk (px 1380..1470, y 1055..1080), red-brown box on top (y 1038..1058), silver flask/object (px 1420..1440, y 1022..1040) | swl_L_between_bench_prop.png | 3 pieces read |
| SB-W-103 | rope-tied crate (L-RT-01) | pale wooden crate with rope coil and rope handle | 1 | base near prop table, derived (5.6, -7.2, 0); px 1470..1620, y 1180..1300 | px 150 x 120 (~0.5 x 0.45 x 0.4) | upright | on floor left of prop table | pale wooden box/crate, rope coil on top (px 1480..1600, y 1150..1185), vertical rope handle loop (px 1540..1560, y 1150..1200) | swl_L_between_bench_prop.png | px; left-side M1 L-RT-01; derived position from neighbour prop_table (5.5,-5.8) and crate_left_2 |
| SB-W-104 | leather trunk (L-BT-01) | big dark brown riveted leather trunk right foreground | 1 | px 1590..1662+, y 1150..1300 (cut by crop right/chair) | px 72 x 150 visible (~0.8 x 0.5 x 0.5) | upright, front to room | on floor near prop table right end | dark brown leather trunk, riveted seam rows, small brass studs, lid seam at y 1175 | swl_underprop.png, swl_Q_poles_ladder2.png | px; left-side M2 L-BT-01 |
| SB-W-105 | rolled_poles_left | thick tan canvas/paper roll with twine tie | 1 | base near (5.9, -7.1, 0) plan; px 1635..1700, y 875..1170 | 0.15 dia x 2.3 plan; px 65 x 295 | leaning to left wall, top toward +x | base on floor; upper part leans on wall/frames | tan canvas/paper roll, twine band at px y 980..1010 | swl_ladders_zoom.png, swl_Q_poles_ladder2.png | px; plan size |
| SB-W-106 | rolled_poles_left | dark thin roll/pole behind | 1 | px 1668..1700, y 885..1110 | px 20 dia x 225 | leaning | on adjacent roll | darker rolled canvas/pole | swl_ladders_zoom.png | px; left-side says 2 clear + 1 partial |
| SB-W-107 | rolled_poles_left | third partial roll at left of bundle | 1 | px 1628..1658, y 895..1150 | px 30 visible | leaning | adjacent | pale roll, partially behind lantern/table | swl_frames_zoom.png | px visible; left-side B10 open |
| SB-W-108 | ladder_left | tall dark wooden ladder leaning at wall | 1 | base near (6.537, -4.55) plan; px rails 1700..1770, top y 855, foot behind chair y 1050 | 0.5 wide x 2.45 plan; px 70 x 200 visible | leaning 10 deg to wall, width along wall | feet floor; top on wall | dark wood, 2 rails, 5 visible rungs (px y 885, 917, 958, 1002, 1042) | swl_ladders_zoom.png | rungs counted 5 visible (plan 7, left-side B11) |
| SB-W-109 | ladder_left | second lighter wooden ladder in front of ladder_left | 1 | px rails 1680..1735, top y 912, foot y 1100 | px 55 x 190 | leaning at slightly different angle | feet floor; back on frames/wall | light wood, 2 rails, 4 visible rungs (px y 955, 1000, 1045, 1082) | swl_ladders_zoom.png | left-side M11; rungs 4 |
| SB-W-110 | ladder_left | third short ladder/easel behind roll | 1 | px 1658..1702, y 930..1105 | px 44 x 175 | leaning | feet floor | light wood rails, 3 visible rungs (px y 962, 996, 1036) | swl_ladders_zoom.png | rungs 3; left-side M11/M12 candidate |
| SB-W-111 | ladder_left | leaning framed board with blue square label | 1 | px 1765..1808, y 940..1105 (behind chair) | px 43 x 165 | leaning to wall | foot floor behind chair | wooden panel/frame with blue square label px 1748..1762, y 1000..1016 | swl_ladders_zoom.png | px |
| SB-W-112 | chair_left | wooden armchair at prop table | 1 | base (4.7, -6.4, 0) plan; px 1725..1815, y 1040..1215 | 0.5 x 0.5 x 0.95 plan; px 90 x 175 | yaw -35 plan, facing table | 4 legs on floor | dark wood; back posts and 5 vertical spindles (px 1740..1800, y 1045..1085), arms, seat (y 1095..1105), 4 legs with stretchers | swl_ladders_zoom.png, swl_Q_poles_ladder2.png | spindles counted 5; plan size |
| SB-W-113 | chair_left_2 | second wooden chair behind/right of chair_left | 1 | base (5.75, -7.9, 0) plan; px 1800..1852, y 1035..1150 | 0.5 x 0.5 x 0.95 plan; px 52 visible | yaw 25 plan | legs floor, partly hidden | dark wood chair back and arm slats | swl_Q_poles_ladder2.png | px visible |
| SB-W-114 | crate near post | small slatted wooden crate at post y=-8.4 foot | 1 | px 1780..1848, y 1092..1158 | px 68 x 66 (~0.35 cube) | upright | on floor between chair and post | pale wood slatted crate, rope side handles | swl_Q_poles_ladder2.png | px; left-side M13 |
| SB-W-115 | easel/trestle | leaning wooden easel rails at post y=-8.4 | 1 | px 1858..1922, y 928..1105 | px 64 x 177 | leaning against post | foot floor; top against post/brick | 2 long wooden rails + crossbar, rectangular open frame | swl_Q_poles_ladder2.png | px; left-side M12 |
| SB-W-116 | post_rope_left_stage | pale rope hank hung on post y=-8.4 | 1 | base (4.59, -8.4, 1.55) plan; px 1846..1886, y 862..986 | 0.3 x 0.3 x 0.5 plan; px 40 x 124 | hangs vertical | on iron hook on post room face | pale rope, 6-7 loops, hooked at top | swl_Q_poles_ladder2.png | loops counted 6-7 |
| SB-W-117 | floor | framed panel lying flat on floor near chairs | 1 | px 1618..1762, y 1148..1188 | px 144 x 40 | lying flat | on floor | wooden frame, dark centre panel | swl_Q_poles_ladder2.png | px |
| SB-W-118 | stage | stage platform left end and front | 1 | stage final x +2.886, y -9.6, z 0.55; px top front edge y 1036..1048 from x 1978..2380; skirt px 1978..2380, y 1046..1105 | 4.25 depth x 0.55 height plan | horizontal | on floor | worn timber boards, dark vertical skirt boards | swl_stage_corner.png | plan S16 + px corner |
| SB-W-119 | stage steps | left stair flight (solid block, 2 visible risers/treads) | 1 | final x 1.131..1.911, y -9.0..-9.6, z 0..0.3667; px block 2025..2140, y 1058..1140 | 0.78 wide x 0.6 deep, risers 0.1833, treads 0.3 plan | front faces +y | on floor against stage front | same timber; lower riser face px 2028..2132, y 1103..1118; upper riser px 2038..2132, y 1066..1094; side end cap light wood px 2125..2140, y 1060..1140 | swl_step_zoom.png | 2 risers + 2 treads measured; plan S17 (3rd riser is stage front) |
| SB-W-120 | crate_stage_left | grey-green chest on stage left front corner | 1 | base (3.35, -10.0, 0.55) plan; px 1985..2035, y 988..1038 | 0.65 x 0.45 x 0.50 plan; px 50 x 50 visible | upright | rests on stage top z 0.55 | grey-green painted chest, dark round motifs on face, pale metal corner straps and edge bands, brass latch | swl_R_stageleft_post.png | px; plan size; left agent confirms on stage |
| SB-W-121 | stage | back curtain (crimson velvet, pleated) | 1 | y -13.68, final x ±2.714 plan; px 2140..2605, y 712..1040 | 7.15 x 2.75 base plan | vertical, hanging | from curtain rail z 3.42 behind stage | deep crimson velvet; pleats every ~38-45 px (about 11 pleats visible from this angle); gathering at top under dark rail | swl_S_stage_right.png | pleats counted visible 11; plan 30 pleats over 7.15 m -> 0.24 m pitch (painting draws ~0.5 m) |
| SB-W-122 | stage | crimson side drape left leg | 1 | base x ±3.25, y -10.1 plan; px 2050..2140, y 900..1035 | 0.6 wide x 3.0 tall plan | vertical, hanging | from rail; tie-back | crimson velvet gathered leg, tie-back hidden by chair/chest | swl_R_stageleft_post.png | px; plan S19 |
| SB-W-123 | armchair | Victorian tufted armchair on stage | 1 | base (1.1, -11.0, 0.55) plan; px 2205..2328, y 902..1040 | 0.95 x 0.85 x 1.35 plan; px 123 x 138 visible | facing +y, turned to room | on stage top z 0.55 | carved dark wood frame, cabriole front legs with light wood highlight (px 2210..2240, 2305..2328), rolled arms, red velvet tufted back/seat, brass nail trim | swl_S_stage_right.png | px; plan size |
| SB-W-124 | levitation_box | brass-trimmed sideboard on console table | 1 | base (-0.9, -11.3, 0.55) plan; px box 2415..2618, y 905..975; table top y 968..986; front legs px 2425..2450 & 2508..2532, y 975..1038 | 1.82 x 0.66 x 1.22 plan; px 203 x 70 box | facing +y | on stage top z 0.55; box hangs/rests on console table | dark wood sideboard; 2 front drawers with brass bar pulls (px 2445..2495 and 2505..2555, y 930..952); right side face px 2555..2618 with brass drop handle (px 2580..2605, y 935..952); brass corner strips and top/bottom edge banding (beaded); console table dark wood, 2 front legs + 2 far legs visible, no lower shelf visible | swl_S_stage_right.png | drawers counted 2, handles 2 + side handle 1; plan size |
| SB-W-125 | stage right | tall carved wooden upright with urn finial behind sideboard | 1 | base near stage right end (x base ≈ -3.4, y ≈ -13.4, z 0.55); px 2596..2642, y 775..1040 | px 46 x 265 (~0.3 x 1.7) | vertical | on stage; behind sideboard, in front of curtain | dark wood post/pilaster; turned urn/baluster finial (px 2608..2632, y 775..815), square cornice block (y 810..832), fluted/plain shaft | swl_S_stage_right.png | px; missing from plan (M-SB-18); base position derived from stage-right corner and depth order |
| SB-W-126 | diamond_box | diamond-window box on tall stand | 1 | base (-4.5, -9.3, 0) plan; box px 2470..2595, y 1015..1130; stand legs px 2475..2610, y 1128..1195 | 0.5 x 0.4 x 1.5 plan; px 125 x 115 box | front face to room (-x? faces viewer), diamond on front px 2470..2560 | 4 tall dark legs on floor (leg bottoms at y~1195); cross stretcher px y 1152..1165 | dark wood box, brass corner plates (4 on front), gold double-line diamond frame around black diamond centre (front px 2490..2550, y 1045..1105), small brass knob/latch bottom right px 2540..2552, y 1090..1100; right side face plain dark wood px 2560..2595; black 4-leg stand with stretchers | swl_S_stage_right.png | px; plan size; right-side agent lists extra strap/cylinder (not visible in swl) |
| SB-W-127 | diamond_box | red-brown leather strap hanging from box bottom + floor coil | 1 | px 2475..2522, y 1120..1215; coil px 2445..2522, y 1215..1246 | px 47 x 95 strap; coil 77 x 31 | hangs then lies flat | strap fixed to box underside; coil on floor | red-brown leather strap, brass buckle end, loop at floor | swl_T_fg_right.png | px; right-side lists straps pile |
| SB-W-128 | stage-right floor | dark grey/black trunk at post base | 1 | px 2482..2590, y 1190..1292 | px 108 x 102 (~0.75 x 0.45 x 0.42) | upright, front to room | on floor | dark grey-black leather/wood trunk, brass latches (2), leather handle centre, corner caps | swl_T_fg_right.png | px; missing/conflicts with trunk_e/f rows (listed in section 4) |
| SB-W-129 | stage-right floor | red-brown leather trunk in front | 1 | px 2435..2575, y 1235..1328 | px 140 x 93 (~0.85 x 0.5 x 0.4) | upright, front to room | on floor | red-brown leather trunk, brass corner caps, handle, latch | swl_T_fg_right.png | px; missing/conflict with suitcase_c |
| SB-W-130 | floor foreground | long black leather strap/belt coil on floor near post base | 1 | px 2260..2695, y 1380..1468 | px 435 x 88 (~1.8 x 0.35) | lying flat, looped | on floor | thick braided/rolled dark leather strap, looped multiple turns; iron ring/buckle at px 2470..2500, y 1395..1412 | swl_T_fg_right.png | px; missing from plan (M-SB-16) |
| SB-W-131 | ceiling | hanging chain with hook and padlock from beam left-mid | 1 | anchor under beam z ~? px top 976..990, y 525; bottom hook/weight y 708..746; x 972..1000 | chain ~14 links, drop px 220 (~1.2 m at depth) | vertical hang | from underside of truss/beam at y ~? | iron chain, large hook, small padlock/weight at bottom (px 978..998, y 712..746) | swl_roof_mid.png | links counted 14; missing from plan (M-SB-19) |
| SB-W-132 | birdcage_hanging_left_mid | hanging brass birdcage (left mid) | 1 | plan anchor (4.84, 0.9, 4.97), body px 1295..1372, y 748..890; chain px 1300..1325, y 522..748 | 0.42 dia x 0.62 plan; px 77 x 142 | vertical, hanging | chain from beam/rafter underside | brass: dome with ring, 12 visible front bars, 2 horizontal hoops, brass base band (y 872..890); chain 10 links; interior dark (no inner object visible in swl) | swl_roof_mid.png | bars 12 counted; left-side notes inner object in gh |
| SB-W-133 | roof/beam | iron joint straps and tie plates on visible trusses | set | px: post y=2.8 tie end strap px 496..560, y 238..282 (diagonal with 6 bolts); post y=-2.8 plate strap px 1205..1250, y 390..465; girder strap px 1190..1222, y 400..422; post y=-8.4 girder/plate straps px 1820..1860, y 500..660; ridge/king straps px 1630..1660, y 0..120 | 0.09-0.20 wide, 0.2-0.55 long | bolted on timbers | on post/tie/plate faces, proud 0.03 | blackened iron straps with round-headed bolts (5-6 per strap) | swl_roof_L.png, swl_roof_R.png | straps read in swl; roof agent owns full shell list |
| SB-W-134 | roof | common rafters, purlins, ridge, roof deck (visible slopes) | set | slopes above left aisle and far slope; px rafters every ~70-90 px in bays, purlins at px y 90..130 and 460..500, ridge dark beam px 1500..1700, y 0..80 | S11-S14 plan | in roof slopes | on purlins/ridge | dark timber rafters 0.11 x 0.14, purlins 0.14, ridge 0.18, plank deck 0.18 | swl_roof_L.png, swl_roof_R.png | visible member counts: 6-8 common rafters per visible bay slope; full list in roof inventory |

### 3. Child-row table: side-wall-right (swr)

Wall row y from the linear map in section 1.2: `y = -8.40 + (px_x - 500)/103.27` (base metres; +/-0.8 m). x_base: wall-mounted -6.9..-6.6; against wall -6.5..-6.0; floor aisle side -5.9..-4.5; workbench front -5.55 (plan). Pixel boxes are on side-wall-right.png (2720 x 1530).

| id | parent | item | count | position (base frame; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-R-001 | S05 post | right-row floor post at cabinet (y -8.4) | 1 | base x -4.80: (4.80 -> -4.80, y -8.40, z 0..5.2), final x -3.744; px 455..563 full height (y 380..1250) | 0.36 x 0.36 x 5.2 plan | vertical | floor to roof; braces at top | dark oak; iron brackets at top (px 455..500, y 380..470) | swr_V_tall510.png, swr_post_m8p4_top.png | plan + px; mapped y = -8.4 by anchor |
| SB-R-002 | SB-R-001 | rope coil on post y=-8.4 | 1 | base (4.59 -> -4.59, -8.40, 1.55) plan; px 470..524, y 738..975; tail to y 1025 | 0.30 x 0.30 plan; px 54 x 237 | hangs vertical | iron hook on post room face (hook px 504..518, y 728..745) | pale thick rope: 6 loops + tail with knot (px 496..510, y 975..1025) | swr_B_cabinet.png | loops counted 6; plan post_rope_right_b |
| SB-R-003 | S05 post | right-row floor post at entrance (y 8.4) with post chain | 1 | base x -4.80: (-4.80, 8.40, 0..5.2); px 2190..2300 full height (y 0..1150+) | 0.36 x 0.36 x 5.2 plan | vertical | floor to roof, braces at top (px 2170..2320, y 430..570) | dark oak; iron plate strap at top px 2180..2225, y 280..380; hook at (2195..2215, y 625..655) | swr_U_tall2200.png, swr_L_post_top.png | px; mapped y = 8.4 by anchor; plan post_chain_ring_right |
| SB-R-004 | SB-R-003 | chain links from hook (links 1-5) | 5 | px 2185..2222, y 650..770 | ~6 links: 1 oval 35 px + 4 round links | vertical hang | on hook on post room face | blackened iron: large oval link (px 2190..2212, y 650..692), 3 links (y 690..742), end ring (px 2198..2222, y 738..768) | swr_L_post_top.png | links counted 5 |
| SB-R-005 | SB-R-003 | flat disc iron weight with hole | 1 | px 2185..2228, y 768..838; centre mapped y 8.2; z ~1.9 | 0.14 dia x 0.03; px 43 dia | flat plate facing room | hangs from chain via ring | rusty iron disc weight, central hole, pitted | swr_L_post_top.png | diameter px scaled from post width 110 px = 0.36 m -> 0.14 m |
| SB-R-006 | SB-R-003 | pear/kidney-shaped iron weight | 1 | px 2190..2238, y 842..906 | 0.16 tall x 0.13 wide | hangs vertical | on link below disc | rusty grey iron scale weight, loop top, rounded base | swr_L_post_top.png | px scaled |
| SB-R-007 | roof/wall | vertical wall/eaves strut at y=2.8 bay on right wall (not a floor post) | 1 | px 1345..1395, y 0..470; ends on wall plate/brick top y 470 | 0.3 x 0.16 x ~2.7 (from plate to roof) | vertical | stands on wall top/brick, braces to roof both sides | dark timber; 2 iron straps (px 1352..1372, y 105..150 and 415..470) | swr_T_tall1369.png | px full height cut at wall top; proves house painting strut, not post |
| SB-R-008 | S22 plate | longitudinal post-line plate along right row | 1 | final x -3.744, z 4.69..4.95; px beam band y 460..510 across x 900..1950 | 0.26 x 0.26 x full length | horizontal along wall | bolted through post heads | dark timber; iron plate straps at posts | swr_P_upper_mid.png | px band; plan S22 |
| SB-R-009 | vanishing_cabinet | tall glass-fronted cabinet | 1 | base (-6.35, -5.6, 0) plan; px body 545..858, y 705..1255; mapped y -7.7..-6.4 (offset -1.6 m vs plan -6.1..-5.1) | 1.0 x 0.55 x 2.05 plan; px 313 wide | facing room (+x), yaw -90 plan | on floor against right wall | dark carved wood; scrolled crest/crown px 590..755, y 675..735; cornice px 545..858, y 735..765; glass door front px 560..760 (with applied half-spandrels in upper corners), glass side px 760..858; red velvet back lining; 3 glass shelves; 2 lower raised-panel doors px 560..858, y 1100..1245 with 2 brass hinges and centre escutcheon (px 712..722, y 1135..1150); plinth base y 1245..1258 | swr_B_cabinet.png, swr_O_between_cab_bench.png | plan size; px; mapped y -7.7..-6.4 |
| SB-R-010 | SB-R-009 shelf 1 | brass goblet/urn | 1 | px 662..694, y 824..892 | px 32 x 68 | upright | on glass shelf 1 (px y ~893) | brass, fluted body, narrow stem, foot | swr_B_cabinet.png | px |
| SB-R-011 | SB-R-009 shelf 1 | silver glass decanter/bottle | 1 | px 692..712, y 820..892 | px 20 x 72 | upright | on shelf 1 | clear/silver glass, tall neck with stopper | swr_B_cabinet.png | px |
| SB-R-012 | SB-R-009 shelf 1 | brass rectangular box | 1 | px 714..742, y 846..892 | px 28 x 46 | upright | on shelf 1 | brass, domed top, patina | swr_B_cabinet.png | px |
| SB-R-013 | SB-R-009 shelf 1 | glass tumbler | 1 | px 742..754, y 836..892 | px 12 x 56 | upright | on shelf 1 | cut glass cup | swr_B_cabinet.png | px |
| SB-R-014 | SB-R-009 shelf 1 | silver saucer/pedestal dish | 1 | px 648..682, y 866..892 | px 34 x 26 | upright on foot | on shelf 1 | silver plate on stem | swr_B_cabinet.png | px |
| SB-R-015 | SB-R-009 | long brass wand/pointer leaning across shelves | 1 | px from (676, 880) to (702, 1038); mapped spanning shelves 1-3 | px 22 x 158 | leaning diagonal | foot on shelf 3, top on shelf 1 | brass rod with ornamental top (px 668..684, y 872..892) | swr_B_cabinet.png | px; right-side also lists wand |
| SB-R-016 | SB-R-009 shelf 2 | dark rectangular box/clock case | 1 | px 680..719, y 930..982 | px 39 x 52 | upright | on shelf 2 (px y ~984) | dark wood/black box, rectangular front | swr_B_cabinet.png | px; plan cabinet_clock |
| SB-R-017 | SB-R-009 shelf 2 | brass mechanism / key | 1 | px 638..678, y 948..968 | px 40 x 20 | lying | on shelf 2 | brass and iron small mechanism | swr_B_cabinet.png | px |
| SB-R-018 | SB-R-009 shelf 2 | gold trinket (clover-shaped) | 1 | px 652..682, y 944..966 | px 30 x 22 | lying | on shelf 2 | gold/brass trinket | swr_B_cabinet.png | px |
| SB-R-019 | SB-R-009 shelf 2 | red box | 1 | px 698..720, y 958..984 | px 22 x 26 | upright | on shelf 2 | red lacquer small box | swr_B_cabinet.png | px |
| SB-R-020 | SB-R-009 shelf 2 | jewelled/necklace case | 1 | px 676..702, y 944..974 | px 26 x 30 | lying | on shelf 2 | dark case with beads/chain | swr_B_cabinet.png | px |
| SB-R-021 | SB-R-009 shelf 2 | framed picture | 1 | px 716..746, y 928..986 | px 30 x 58 | upright leaning back | on shelf 2 | dark frame, pale/illustrated picture | swr_B_cabinet.png | px |
| SB-R-022 | SB-R-009 shelf 2 | glass/crystal object | 1 | px 746..758, y 952..986 | px 12 x 34 | upright | on shelf 2 | cut glass/white crystal | swr_B_cabinet.png | px |
| SB-R-023 | SB-R-009 shelf 3 | glass display box with brass object | 1 | px 590..668, y 1004..1075 | px 78 x 71 | box, front facing room | on shelf 3 (px y ~1092) | wooden/glass vitrine; dark interior with brass animal/ornament inside | swr_B_cabinet.png | px; right-side describes this |
| SB-R-024 | SB-R-009 shelf 3 | black bottle | 1 | px 712..730, y 1012..1086 | px 18 x 74 | upright | on shelf 3 | dark glass bottle, stopper | swr_B_cabinet.png | px |
| SB-R-025 | SB-R-009 shelf 3 | silver bowl/dish | 1 | px 676..704, y 1044..1086 | px 28 x 42 | upright tilted | on shelf 3 | silver/pewter footed bowl | swr_B_cabinet.png | px |
| SB-R-026 | SB-R-009 shelf 3 | stack of playing cards | 1 stack | px 690..736, y 1056..1092 | px 46 x 36 | fanned flat | on shelf 3 | paper cards with printed backs/faces (3-4 visible) | swr_B_cabinet.png | cards visible 4; right-side notes |
| SB-R-027 | SB-R-009 shelf 3 | small dark figurine/statue | 1 | px 734..750, y 1034..1086 | px 16 x 52 | upright | on shelf 3 | dark bronze/wood figure | swr_B_cabinet.png | px |
| SB-R-028 | SB-R-009 shelf 3 | upright card / card stand | 1 | px 740..754, y 1058..1092 | px 14 x 34 | upright tilted | on shelf 3 | pale paper card | swr_B_cabinet.png | px |
| SB-R-029 | side_table | side table at stage-right corner | 1 | base (-6.55, -9.0, 0) plan; px top 0..410 (left end cut by frame), y 1035..1060; legs px 40..58 and 300..322, y 1060..1150 | 0.6 x 1.2 x 0.8 plan | long axis y, against wall | on floor against wall | dark wood table, thick top, apron, square legs | swr_A_diamond_side.png | plan + px; table left part cut by frame |
| SB-R-030 | SB-R-029 | papers/sheets left | 1 stack | px 35..82, y 1030..1042 | px 47 x 12 | lying flat | on side table | pale paper stack/folded sheet | swr_A_diamond_side.png | px |
| SB-R-031 | SB-R-029 | papers/sheets right | 1 stack | px 224..332, y 1026..1046 | px 108 x 20 | lying flat | on table | several pale/grey letter sheets, curled | swr_A_diamond_side.png | sheets 3-4 visible |
| SB-R-032 | SB-R-029 | small wooden box with label | 1 | px 228..264, y 1012..1042 | px 36 x 30 | upright | on table | pale wood box, dark label plate front | swr_A_diamond_side.png | px |
| SB-R-033 | SB-R-029 | slatted wicker/wood carrier with two arched wire handles | 1 | px 290..378, y 956..1026 | px 88 x 70 (~0.34 x 0.27 x 0.27) | upright, front to room | on table | dark red-brown wooden slatted box, corner posts, 2 arched wire handles on top (px 315..352 and 345..380, y 946..988), small front latch/hasp | swr_A_diamond_side.png, swr_shelf_stage_zoom.png | px; missing from plan side_table row (M-SB-05) |
| SB-R-034 | under side table | round banded wooden box / hatbox | 1 | px 265..338, y 1105..1155 | px 73 dia x 50 (~0.30 dia x 0.22) | upright | on floor under/behind side table | light/dark striped wooden staves, round lid | swr_A_diamond_side.png | px; missing (M-SB-04) |
| SB-R-035 | under side table | slatted wooden crate | 1 | px 45..225, y 1110..1170 | px 180 x 60 | upright | on floor under table | pale slatted crate, label plate at px 140..172, y 1118..1134 | swr_A_diamond_side.png | px; missing (crate under table) |
| SB-R-036 | beside side table | leaning wooden rails/trestle | 1 | px 392..430, y 958..1162 | px 38 x 204 | leaning +x wall | foot floor; back on wall/table | dark wood ladder-like rails with 2 rungs | swr_A_diamond_side.png | px; right-side lists leaning ladder/trestle |
| SB-R-037 | wall shelf stage-side | steel shelf unit behind side table (stage-end shelf) | 1 | px 252..452, y 818..1160; mapped y -7.7..-5.8 (behind side table/cabinet); x wall | 0.45 x 1.3 x 2.2 approx; px 200 wide | against wall, facing room | on floor/wall | grey-blue steel angle frame: uprights px 252..268 and 420..452; 4 boards at px y 836, 910, 1000?, 1028 | swr_shelf_stage_zoom.png | px; NOT in plan as separate shelf (wall_shelf_right_a is at y -4.4) -> M-SB-02 |
| SB-R-038 | SB-R-037 top | tan box with dark shield label | 1 | px 333..396, y 760..836 | px 63 x 76 | upright | on top board | tan wood box, dark shield-shaped label | swr_shelf_stage_zoom.png | px |
| SB-R-039 | SB-R-037 top | brown wooden chest | 1 | px 396..452, y 760..836 | px 56 x 76 | upright | on top board | brown wood chest, plank lines | swr_shelf_stage_zoom.png | px |
| SB-R-040 | SB-R-037 shelf 1 | black cylindrical canister | 1 | px 335..376, y 858..912 | px 41 x 54 | upright | on shelf board y 913 | black leather/metal cylinder with pale bands/label | swr_shelf_stage_zoom.png | px |
| SB-R-041 | SB-R-037 shelf 1 | brown leather suitcase with straps | 1 | px 384..452, y 874..912 | px 68 x 38 | upright | on shelf board | brown leather, 2 straps, brass latches | swr_shelf_stage_zoom.png | px |
| SB-R-042 | SB-R-037 shelf 2 | arched-top dark frame/mirror | 1 | px 322..432, y 944..1022 | px 110 x 78 | upright leaning | behind shelf contents on board y 1024 | dark frame with arched top | swr_shelf_stage_zoom.png | px |
| SB-R-043 | SB-R-037 shelf 2 | wooden box with latch | 1 | px 398..452, y 946..1002 | px 54 x 56 | upright | on shelf | pale wood box, dark label/latch | swr_shelf_stage_zoom.png | px |
| SB-R-044 | SB-R-037 shelf 2 | dark trunk behind | 1 | px 432..470, y 950..1002 (cut by shelf upright) | px 38 visible | upright | on shelf | dark wood/leather trunk | swr_shelf_stage_zoom.png | px |
| SB-R-045 | diamond_box | diamond box on tall stand | 1 | base (-4.5, -9.3, 0) plan; px box 75..256, y 976..1106; stand legs px 88..110, 165..192, 245..272, y 1105..1250+ | 0.5 x 0.4 x 1.5 plan; px 181 x 130 box | front face toward room (+x camera side); diamond on front px 75..222 | 4 dark curved legs on floor (feet below crop bottom ~y 1290); X/H stretchers at px y 1195..1215 | dark wood box; front face px 75..222 with gold double-line diamond frame and black diamond glass centre (px 100..180, y 1000..1075), brass corner plates (8 small L plates on front edges), small brass latch/knob bottom right (px 203..215, y 1082..1094); right side face px 222..256 plain dark wood with brass corners; 4 black curved cabriole legs | swr_A_diamond_side.png | plan size; px; legs partly out of crop |
| SB-R-046 | beside diamond box | dark chest/box at left edge | 1 | px 0..78, y 1000..1045 (part hidden behind diamond box/frame edge) | px 78 x 45 visible | upright | behind diamond box on floor/table | dark wood box/chest with iron fittings | swr_A_diamond_side.png | px sliver |
| SB-R-047 | between cabinet and bench | tall light wooden plank leaning on wall | 1 | px 855..906, y 815..1155 | px 51 x 340 | leaning to wall (-x) | foot floor; top on wall | pale rough-sawn plank, knots | swr_O_between_cab_bench.png | px; frames_right_b candidate |
| SB-R-048 | between cabinet and bench | dark framed panel leaning on wall | 1 | px 900..1012, y 940..1172 | px 112 x 232 | leaning to wall | foot floor behind chair; back on wall | dark wood panel/frame, plain face | swr_O_between_cab_bench.png | px; frames_right_b candidate |
| SB-R-049 | between cabinet and bench | wooden ladder-back chair | 1 | px 880..1032, y 944..1172 | px 152 x 228 (~0.55 x 0.5 x 0.95) | front to room | 4 legs on floor | medium brown wood; 2 back posts, 4 horizontal back slats (px y 955..1060), flat seat px 900..1010, y 1072..1090, 4 legs with lower stretcher | swr_O_between_cab_bench.png | px; missing from plan (M-SB-03) |
| SB-R-050 | stool_right_a | wooden stool with round seat | 1 | base (-6.15, -4.4, 0) plan; px 880..1002, y 1030..1262 | 0.42 dia x 0.5 plan; px seat 122 x 32 at y 1030..1062, legs spread to 1262 | upright | 4 splayed legs on floor, round stretcher at px y 1190..1200 | medium wood; thick round seat, 4 square tapered legs, H stretcher | swr_O_between_cab_bench.png | plan size; px; legs straddle in front of chair |
| SB-R-051 | floor near cabinet | rope coil with dark leather strap tangled | 1 | px 830..1125, y 1280..1362; mapped y -5.2..-2.4 | px 295 x 82 (~1.1 x 0.4) | lying flat | on floor left of bench | thick pale rope coil (5 loops) + dark brown leather strap with folds, trailing ends | swr_S_floor_clutter.png | px; plan rope_floor_right at (-5.45,-5.15) not matching swr mapped y -3.8; missing strap in plan |
| SB-R-052 | workbench_right | right workbench frame | 1 | base (-6.0, 0.2, 0) plan; px top 1078..1620, y 1050..1080; front legs px 1115..1150 and 1585..1625, y 1080..1300 | 0.85 x 2.2 x 0.92 plan | long axis y | 4 legs on floor; lower shelf | aged wood; thick plank top, apron, square legs, deep lower shelf at px y 1205..1230 | swr_E_bench_left.png, swr_F_bench_right.png | plan size; px |
| SB-R-053 | workbench_right top | brass trumpet/horn | 1 | px 1125..1162, y 1028..1056 | px 37 x 28 | lying on side, bell left | on bench top | brass, flared bell, coiled tubing | swr_E_bench_left.png | px |
| SB-R-054 | workbench_right top | grey metal jug/canister with domed lid and knob | 1 | px 1168..1205, y 998..1050 | px 37 x 52 | upright | on bench top | grey galvanised sheet metal, domed lid, ball knob | swr_E_bench_left.png | px |
| SB-R-055 | workbench_right top | dark rag/lid on jug | 1 | px 1184..1212, y 986..1014 | px 28 x 28 | draped | on jug top | dark cloth/leather | swr_E_bench_left.png | px |
| SB-R-056 | workbench_right top | small dark bottle | 1 | px 1220..1240, y 1000..1040 | px 20 x 40 | upright | on bench top | dark glass bottle, cork | swr_E_bench_left.png | px |
| SB-R-057 | workbench_right top | yellow-ochre jar | 1 | px 1236..1262, y 1002..1046 | px 26 x 44 | upright | on bench top | yellow glazed ceramic jar with lid | swr_E_bench_left.png | px |
| SB-R-058 | workbench_right top | dark green wine bottle | 1 | px 1258..1292, y 952..1042 | px 34 x 90 | upright | on bench top | dark green glass bottle, long neck, cork/foil | swr_E_bench_left.png | px |
| SB-R-059 | workbench_right top | small brass tap/pump | 1 | px 1294..1320, y 1000..1036 | px 26 x 36 | upright | on bench top | brass valve/faucet with spout and cross handle | swr_E_bench_left.png | px |
| SB-R-060 | workbench_right top | metal dustpan/scoop | 1 | px 1304..1346, y 1024..1052 | px 42 x 28 | lying, open left | on bench top | tarnished silver/metal scoop with handle | swr_E_bench_left.png | px |
| SB-R-061 | workbench_right top | small grey tin cup | 1 | px 1328..1346, y 1004..1038 | px 18 x 34 | upright | on bench top | grey metal cup | swr_E_bench_left.png | px |
| SB-R-062 | workbench_right top | brass goblet 1 | 1 | px 1344..1358, y 1000..1046 | px 14 x 46 | upright | on bench top | brass flared goblet | swr_F_bench_right.png | px |
| SB-R-063 | workbench_right top | brass goblet 2 | 1 | px 1358..1372, y 1000..1046 | px 14 x 46 | upright | on bench top | brass flared goblet | swr_F_bench_right.png | px |
| SB-R-064 | workbench_right top | papers/sheets on bench | 1 stack | px 1378..1424, y 1044..1062 | px 46 x 18 | lying flat | on bench top | pale paper sheets | swr_F_bench_right.png | px |
| SB-R-065 | workbench_right top | small dark flat tool/lock plate | 1 | px 1396..1422, y 1046..1062 | px 26 x 16 | lying | on bench top | dark iron plate | swr_F_bench_right.png | px |
| SB-R-066 | workbench_right top | red-brown leather suitcase with handle | 1 | px 1420..1582, y 962..1052 | px 162 x 90 (~0.42 x 0.24 x 0.23) | upright, front to room | on bench top | red-brown leather case, brass latches 2 (px 1432..1444, 1540..1552, y 1000..1015), leather handle (px 1462..1502, y 995..1022) | swr_F_bench_right.png | px; right-side lists 20 pieces |
| SB-R-067 | workbench_right top | wooden box on suitcase | 1 | px 1484..1582, y 930..965 | px 98 x 35 | upright | rests on SB-R-066 top | pale wooden box, plank grain, dark end bands | swr_F_bench_right.png | px |
| SB-R-068 | workbench_right top | chain heap on bench | 1 heap | px 1368..1600, y 1038..1072 | px 232 x 34 | lying heap, drape | on bench top, over front edge | dark iron chain links; 2 drapes over edge: px 1498..1522, y 1070..1310 (22 links visible); px 1552..1580, y 1070..1312 (22 links) | swr_F_bench_right.png | links counted 22 each |
| SB-R-069 | workbench_right shelf | wooden crate/box on lower shelf | 1 | px 1150..1292, y 1140..1215 | px 142 x 75 | upright, open top | on lower shelf | pale wood crate/box with dark interior containing cloth/iron tools (px 1180..1235, y 1105..1160) | swr_E_bench_left.png | px |
| SB-R-070 | workbench_right shelf | brown glass bottle with label | 1 | px 1288..1310, y 1158..1216 | px 22 x 58 | upright | on lower shelf | dark brown glass bottle, pale label | swr_F_bench_right.png | px |
| SB-R-071 | workbench_right shelf | red-brown small box | 1 | px 1310..1340, y 1178..1216 | px 30 x 38 | upright | on lower shelf | red-brown painted tin/wood box | swr_F_bench_right.png | px |
| SB-R-072 | workbench_right shelf | dark small jar | 1 | px 1338..1356, y 1176..1216 | px 18 x 40 | upright | on lower shelf | dark jar, cork | swr_F_bench_right.png | px |
| SB-R-073 | workbench_right shelf | green glass bottle | 1 | px 1354..1380, y 1130..1212 | px 26 x 82 | upright | on lower shelf | dark green glass bottle, white label | swr_F_bench_right.png | px |
| SB-R-074 | workbench_right shelf | white label bottle | 1 | px 1388..1410, y 1150..1212 | px 22 x 62 | upright | on lower shelf | pale bottle, white/red label | swr_F_bench_right.png | px |
| SB-R-075 | workbench_right shelf | wooden crate/box (right lower shelf) | 1 | px 1438..1482, y 1146..1212 | px 44 x 66 | upright | on lower shelf | pale wood box, dark interior/cloth | swr_F_bench_right.png | px |
| SB-R-076 | workbench_right shelf | stack of dark papers/cloth in basket | 1 | px 1408..1452, y 1140..1212 | px 44 x 72 | upright | on lower shelf | dark folded sheets/leather, ribbed basket side | swr_F_bench_right.png | px |
| SB-R-077 | bench chains | padlock hanging at bench left front edge | 1 | px 1168..1200, y 1118..1162 | px 32 x 44 | hanging | on chain drape from bench top | iron padlock with shackle | swr_E_bench_left.png | px |
| SB-R-078 | bench chains | long chain drape to floor (left front) | 1 | px 1205..1230, y 1065..1310 | ~28 links | hanging vertical | over bench edge to floor | iron chain links | swr_E_bench_left.png, swr_R_benchfeet.png | links counted visible ~28 |
| SB-R-079 | floor locks | padlock + loose ring on floor near left bench leg | 2 | padlock px 1252..1310, y 1292..1322; loose ring/shackle px 1288..1380, y 1286..1318 | padlock 0.12; ring 0.14 | lying flat | on floor | iron padlock with keyhole plate; separate oval ring and shackle bar | swr_R_benchfeet.png | pieces counted 2 |
| SB-R-080 | bench chains | chain drapes at bench right end (2) | 2 | px 1500..1520 and 1555..1580, y 1050..1312 | 22 links each | hanging | over front edge | iron chains, pads on floor | swr_R_benchfeet.png | counted |
| SB-R-081 | behind bench | leaning straight wooden ladder | 1 | px 1075..1168, y 786..1160 | px 93 x 374 | leaning to wall | feet floor behind bench; back on wall | light wood, 2 rails, 4 visible rungs (px y 800, 850, 900, 950, 1010 partial) | swr_E_bench_left.png | rungs counted 4-5; NOT in plan (ladder_right_b is A-frame at y 2.9) -> M-SB-07 |
| SB-R-082 | behind bench | dark link chain hanging from ladder | 1 | px 1098..1124, y 850..960 | px 26 x 110 | hanging vertical | over ladder rail/peg | black iron chain 6-7 links | swr_E_bench_left.png | links counted 6-7 |
| SB-R-083 | behind bench | dark chest/stand behind bench left end | 1 | px 1120..1190, y 975..1148 | px 70 x 173 | upright | on floor behind bench | dark painted wood/iron chest, visible top and side | swr_E_bench_left.png | px |
| SB-R-084 | behind bench | square framed picture with gold/black frame | 1 | px 1140..1232, y 900..978 | px 92 x 78 | upright on stand | sits on SB-R-083 top | black frame with brass/gold inner border and brown square centre; small brass latch left edge (px 1148..1158, y 935..950); chain/link on right edge | swr_E_bench_left.png | px; matches framed box on stand in ev/ac (M-SB-06) |
| SB-R-085 | hoop_right | double-band wall hoop over bench | 1 | wall x -6.9; px outer ring x 1262..1410, y 762..902; hook/ring above px 1312..1330, y 688..762 | 0.78 dia plan; px 148 dia | flat on wall plane | hangs on iron hook & ring from nail at px (1320, 690) | outer wooden/brass rim, inner dark iron band (2 concentric bands); plan hoop_right at (-6.9, 4.1) maps here to y -8.4+(1336-500)/103.3=0.1 | swr_T_tall1369.png, swr_P_upper_mid.png | px; 2 bands counted |
| SB-R-086 | side table (mid) | narrow wooden table behind bench right | 1 | px top 1555..1705, y 986..1010; legs px 1592..1608 and 1690..1706, y 1010..1160 | px 150 x 174 (~0.6 x 0.7 x 0.8) | long axis y | on floor behind bench | dark aged wood table, square legs, apron | swr_F_bench_right.png | px; maps y 1.8..3.3; nearest plan entrance_chest_table (y 4.25) or table-with-chest in swr (M-SB-06) |
| SB-R-087 | SB-R-086 | open dark chest with lid up (on table) | 1 | body px 1518..1700, y 900..982; lid px 1492..1692, y 868..940 | px 180 x 112 open | open lid hinged at back, tilted up | rests on table | dark wood/leather chest, open interior with dark chain/cloth/brass, front handle & lock plate (px 1584..1622, y 948..974) | swr_F_bench_right.png | px; right-side lists |
| SB-R-088 | SB-R-086 | dark chest behind/under table | 1 | px 1600..1700, y 1040..1160 | px 100 x 120 | upright | on floor under table | dark box/chest visible through legs | swr_F_bench_right.png | px |
| SB-R-089 | leaning frames (right mid) | wooden frames/panels leaning wall right of table | 3 | frame1 px 1676..1730, y 842..1140; frame2 px 1706..1746, y 840..1120; frame3 px 1726..1748, y 880..1080 | px 54 x 298, 40 x 280, 22 x 200 | leaning to wall (-x) | foot floor behind table; top wall | light wood open frames/plain boards | swr_F_bench_right.png, swr_G_backdrops.png | 3 frames counted; plan frames_right_b (3) maps y 2.7..3.4 |
| SB-R-090 | backdrops_bundle | roll 1: brown/beige canvas roll (leftmost) | 1 | base hidden behind crate; px top 1812..1868, y 806..830, body to y 1150 | px 56 dia x 344+ visible | leaning to wall, top to left | base floor (hidden); upper rests on rolls | brown-stained canvas roll, twine? | swr_G_backdrops.png | px top; count of rolls in swr = 8 (matches right-side.md) |
| SB-R-091 | backdrops_bundle | roll 2: off-white roll with twine tie | 1 | px top 1838..1892, y 800; twine at y 1004..1014; base 1798..1862, y 1158 | px 54 dia x 360 visible | leaning left | base floor; rests against rolls | off-white canvas, brown stains, twine tie with hanging tails | swr_G_backdrops.png | px |
| SB-R-092 | backdrops_bundle | roll 3: narrow grey roll behind | 1 | px 1874..1902, y 748..880 (lower hidden) | px 28 dia visible | near vertical | behind roll 4 | grey canvas | swr_G_backdrops.png, swr_Q_post_area.png | px top counted |
| SB-R-093 | backdrops_bundle | roll 4: tall blue/teal painted roll (tallest) | 1 | top px 1890..1956, y 726..750; base px 1888..1958, y 1245..1300 | px 68 dia x 574 (2.7 m at local scale) | near vertical, slight lean | base floor; overlaps post | painted canvas: blue/teal sky, rose/blue figure scene, cream bands, mottled | swr_Q_post_area.png, swr_G_backdrops.png | px full length |
| SB-R-094 | backdrops_bundle | roll 5: rose/cream painted roll (left of blue) | 1 | top px 1856..1916, y 884..900; base 1842..1902, y 1295..1310 | px 60 dia x 420 | leaning left | base floor; rests on rolls | painted canvas: cream with rose/pink bands and illustration | swr_G_backdrops.png | px full |
| SB-R-095 | backdrops_bundle | roll 6: pink/mauve painted roll (right of blue) | 1 | top px 1918..1966, y 880..895; base 1918..1976, y 1300..1312 | px 56 dia x 420 | near vertical | base floor | painted canvas: mauve/pink bands with figure | swr_G_backdrops.png | px full |
| SB-R-096 | backdrops_bundle | roll 7: white/grey roll with twine tie and dark blue top edge | 1 | top px 1966..2012, y 803..820; twine y 1018..1030; base 2008..2058, y 1268..1300 | px 52 dia x 490 | leaning right | base floor; rests on roll 8/post side | white/grey canvas, brown marks, twine tie; dark blue inner edge visible at top (y 803..812) | swr_H_post_left.png | px full |
| SB-R-097 | backdrops_bundle | roll 8: dark olive/brown roll behind roll 7 | 1 | px 2024..2066, y 820..1250 (partly hidden) | px 42 dia visible | leaning right | behind roll 7 | dark olive/brown canvas | swr_H_post_left.png | px partial; 8th roll counted |
| SB-R-098 | crate_right_1 | wooden slatted crate with rope | 1 | base (-2.8, 4.8, 0) plan vs swr mapped y 2.5..3.6; px 1598..1758, y 1146..1300 (front face 1598..1700, side 1700..1758) | 0.65 x 0.5 x 0.5 plan; px 160 x 154 (~0.7 x 0.5 x 0.55) | upright, front face to room, corner at camera | on floor, stage-side of rolls (left of bundle in swr) | pale wood slatted crate, corner posts, rope side-handle loop on left face (px 1612..1648, y 1192..1242) | swr_G_backdrops.png | px; plan row says room side of rolls and conflict table row 230 notes (-4.15, 2.05); swr map gives y ~2.6..3.6 |
| SB-R-099 | crate_right_1 | rope coil on crate top | 1 | px 1625..1750, y 1134..1178 | px 125 x 44 (0.36-0.45 dia) | coiled flat, one tail over right corner down to floor | rests on crate top z 0.5 plan | thick pale rope, 4-5 loops, tail hangs down front-right to floor loop px 1552..1692, y 1300..1362 | swr_G_backdrops.png, swr_R_benchfeet.png | loops counted 5; rope_coil_right |
| SB-R-100 | floor near crate | rope coil on floor right of crate | 1 | px 1552..1692, y 1300..1362 | px 140 x 62 | coiled flat on floor | floor | pale rope, 3 loops, tied to crate tail | swr_R_benchfeet.png | px; missing separate row (listed in M list) |
| SB-R-101 | birdcage_hanging_right | hanging brass birdcage near post y=2.8 | 1 | plan anchor (-4.8, 2.38, 4.69); body px 1608..1700, y 590..800; mapped y -8.4+(1654-500)/103.3=2.77 | 0.42 dia x 0.62 plan; px 92 x 210 | vertical, hangs | chain/rope from overhead beam/plate (px 1645..1660, y 500..590) | brass cage: dome with ring, 16 visible front bars, 2 horizontal hoops (px y 690, 770), wide brass base band (px y 772..798), dark bottom dome; inside darker; small pale object? (not resolved) | swr_G_backdrops.png, swr_P_upper_mid.png | bars counted 16; plan size |
| SB-R-102 | pulley_right | wooden pulley block on rope over roll bundle | 1 | plan anchor (-5.3, 2.95, 3.0); px sheave 1898..1938, y 622..676; rope up y 380..622, rope down y 676..760; mapped y 5.0 (offset +2 m vs plan) | 0.2 x 0.2 x 2.08 plan; sheave px 40 x 54 | vertical hang | rope tied over beam/S22 plate above; hook below sheave | wooden oval sheave with groove, iron strap/pin, coarse rope single strand above and below, iron hook at px 1908..1925, y 676..720 | swr_Q_post_area.png, swr_post_2p8_top.png | px; plan size; position conflict (M-SB-24) |
| SB-R-103 | pulley_right | pale grey tied weight/sack hanging below pulley rope | 1 | px 1890..1935, y 690..760 | px 45 x 70 | hangs vertical | on rope below hook | pale grey/white bundled sack or stone weight, tied neck, dark band | swr_roof_R.png | px; not in plan (M-SB-24) |
| SB-R-104 | wall shelf entrance | steel shelf unit behind post y=8.4 (entrance-side shelf) | 1 | px frame 2128..2205, y 800..1045; mapped y -8.4+(2166-500)/103.3=7.7; against wall x_base -6.9 | 0.45 x 0.45 visible width x ~1.2 tall; px 77 wide | against wall, facing room | on floor behind trunks/post | grey steel angle frame: uprights px 2128..2144 and 2184..2196; shelf boards at px y 840, 908, 1002, 1042 (4 levels) | swr_shelf_ent_zoom.png | px; plan wall_shelf_right_a claims swr right third near y -4.4 -> conflict (M-SB-02) |
| SB-R-105 | SB-R-104 top | wooden box with brass latch | 1 | px 2128..2186, y 768..840 | px 58 x 72 | upright | on top board | brown wood box, brass latch plate centre front | swr_shelf_ent_zoom.png | px |
| SB-R-106 | SB-R-104 shelf 1 | dark iron/leather bellows-shaped object | 1 | px 2128..2156, y 848..900 | px 28 x 52 | upright | on board y 908 | dark iron/leather, curved jaw, brass rivets | swr_shelf_ent_zoom.png | px |
| SB-R-107 | SB-R-104 shelf 1 | red tin can | 1 | px 2150..2172, y 868..900 | px 22 x 32 | upright | on board | red painted tin, pale label | swr_shelf_ent_zoom.png | px |
| SB-R-108 | SB-R-104 shelf 1 | silver metal mug/cup | 1 | px 2154..2172, y 888..906 | px 18 x 18 | upright | on board | silver/pewter cup | swr_shelf_ent_zoom.png | px |
| SB-R-109 | SB-R-104 shelf 1 | small brown box/books | 1 | px 2174..2196, y 860..892 | px 22 x 32 | upright | on board | tan/brown box or book spines | swr_shelf_ent_zoom.png | px |
| SB-R-110 | SB-R-104 shelf 2 | light wooden box | 1 | px 2128..2156, y 955..1002 | px 28 x 47 | upright | on board y 1002 | pale wood box, dark latch/keyhole | swr_shelf_ent_zoom.png | px |
| SB-R-111 | SB-R-104 shelf 2 | dark trunk with brass latches | 1 | px 2154..2196, y 948..996 | px 42 x 48 | upright | on board | dark leather/wood trunk, 2 brass latches, corner brass | swr_shelf_ent_zoom.png | px |
| SB-R-112 | SB-R-104 shelf 3 | grey metal drum/tin | 1 | px 2128..2178, y 1004..1045 (bottom hidden by trunks) | px 50 x 41 | upright | on board y 1042 | cylindrical grey metal tin with lid seam and side handle | swr_shelf_ent_zoom.png | px |
| SB-R-113 | entrance trunks | brown leather suitcase (top of pair under shelf) | 1 | px 2086..2194, y 1034..1094; mapped y 7.0..8.1 | px 108 x 60 (~0.75 x 0.42 x 0.28) | upright, front to room | rests on SB-R-114 | brown leather, 2 brass latches, leather handle, corner caps | swr_I_shelf_entrance.png, swr_H_post_left.png | px; stack here differs from plan trunk_h/i (stacked at 9.4, heights .48/.40) |
| SB-R-114 | entrance trunks | dark large trunk (bottom of pair) | 1 | px 2078..2192, y 1094..1168 | px 114 x 74 (~0.8 x 0.5 x 0.35) | upright | on floor | black/dark brown leather trunk, brass corner caps, 2 latches, handle | swr_I_shelf_entrance.png | px |
| SB-R-115 | floor_lantern | brass oil lantern on floor at entrance post | 1 | px 2174..2246, y 1146..1290; mapped y 7.8..8.5; base x approx -6.05 plan | 0.30 x 0.30 x 0.42 plan; px 72 x 144 | upright | on floor at foot of post y=8.4, left side | brass base tank, clear glass globe, wire guard cage, 2 side tubes, burner, flat chimney cap, wire bail handle arc (px 2180..2240, y 1146..1200) | swr_H_post_left.png, swr_I_shelf_entrance.png | px; plan row floor_lantern places it at y 2.95 beside post y=2.8 -> CONFLICT (mapped y 8.1, at post y=8.4) |
| SB-R-116 | entrance leaning frames | narrow leaning board 1 | 1 | px 2292..2322, y 798..950 | px 30 x 152 | leaning to wall | foot hidden behind trunks; top wall | dark brown wood board | swr_M_trunks_entrance.png | px |
| SB-R-117 | entrance leaning frames | leaning board 2 | 1 | px 2328..2360, y 818..960 | px 32 x 142 | leaning | behind trunks | medium brown board | swr_M_trunks_entrance.png | px |
| SB-R-118 | entrance leaning frames | leaning board 3 | 1 | px 2360..2400, y 874..972 | px 40 x 98 | leaning | behind panel | pale brown board | swr_M_trunks_entrance.png | px |
| SB-R-119 | entrance leaning frames | leaning framed panel/beige canvas (wood frame) | 1 | px 2294..2412, y 956..1036 | px 118 x 80 (~0.5 x 0.45 frame visible) | leaning to wall, face room | on trunks/wall behind | wooden frame with raised border, beige canvas/panel face; dark box behind px 2392..2432, y 968..1026 | swr_M_trunks_entrance.png | px; frames_right count 3 panels vs visible boards+panel (M-SB-08) |
| SB-R-120 | entrance trunks | brown leather trunk A (rounded lid) | 1 | px 2296..2372, y 1024..1250; mapped y 8.8..9.6 | px 76 x 226 (~0.7 x 0.55 x 0.7) | upright, front to room | on floor | brown leather, rounded lid, seam, latch, worn patches | swr_M_trunks_entrance.png | px; trunks drawn side by side, not stacked |
| SB-R-121 | entrance trunks | brown leather trunk B (rounded lid) | 1 | px 2368..2434, y 1024..1258 | px 66 x 234 | upright | on floor | brown leather, latch centre (px 2365..2388, y 1062..1090), rounded lid | swr_M_trunks_entrance.png | px; side-by-side with A |
| SB-R-122 | entrance flight case | black equipment/fight case with silver aluminium edging | 1 | px 2438..2602, y 1042..1268 | px 164 x 226 (~1.1 x 0.6 x 0.75) | upright, front to room | on floor | black painted case, silver aluminium edge strips, corner caps, rivets, top lip, front dark | swr_K_entrance2.png, swr_J_entrance1.png | px; missing from plan (M-SB-09) |
| SB-R-123 | leaning panel | black panel with silver aluminium frame leaning on flight case | 1 | px 2400..2498, y 1054..1266 | px 98 x 212 (~0.6 x 1.2) | leaning against flight case; face room | bottom edge on floor (px y 1260); top against case | black face with silver/aluminium frame, corner caps, two side latches/handles on right edge (px 2478..2500, y 1088..1126) | swr_K_entrance2.png | px; plan frames_right (3 panels) but shape is case lid/board |
| SB-R-124 | birdcage_resting_right | brass resting birdcage on flight case | 1 | plan (-6.1, 9.4, 0.88); body px 2462..2578, y 884..1040; mapped y 10.4..11.5 | 0.40 dia x 0.62 plan; px 116 x 156 | upright, rests | base band on flight case top y 1042 (sits on black case, NOT on leather trunk) | brass: dome with ring finial (px 2512..2530, y 878..900), 16 visible front vertical bars, 2 horizontal hoops, base band px y 1026..1042; door frame on left side? interior empty/dark | swr_rail_zoom.png, swr_J_entrance1.png | px; support conflict vs plan trunk_i (M-SB-09) |
| SB-R-125 | wall hook rail | dark wood hook board on right wall | 1 | wall x_base -6.9; px board 2448..2636, y 772..802; mapped y 10.5..12.4 (plan hooks_wall_right y 8.9) | px 188 x 30 (~0.55 x 0.04 x 0.10) | horizontal on wall, pegs | iron pegs into brick | dark wood batten, chamfered ends | swr_rail_zoom.png | px; 1 board holds all 6 hooks + 5 assemblies (plan splits chains_right_b and hooks_wall_right) |
| SB-R-126 | SB-R-125 hook 1 | hook 1 (leftmost, empty) | 1 | px 2442..2464, y 774..800 | hook 0.10 | iron hook up, pointing left | screwed to board | blackened iron hook | swr_rail_zoom.png | counted empty |
| SB-R-127 | SB-R-125 hook 2 | hook 2 + chain assembly (6 links + ring) | 1 | hook px 2482; chain px 2470..2492, y 800..895; ring y 888..918 | 6 links | hangs vertical | on hook 2 | iron chain 6 links + end ring (partly behind cage) | swr_rail_zoom.png | links counted 6 |
| SB-R-128 | SB-R-125 hook 3 | hook 3 + chain assembly (hook link + 5 links + flat weights) | 1 | hook px 2512; px 2498..2532, y 800..912 | ring + 5 links + 2 flat pendants | hangs vertical | on hook 3 | iron ring at top (px 2500..2520, y 800..825), 5 links, 2 flat leaf-shaped iron weights (px 2500..2522, y 872..910 and 2512..2532, y 870..908) | swr_rail_zoom.png | links counted 5, pendants 2 |
| SB-R-129 | SB-R-125 hook 4 | hook 4 + chain assembly (7 links + large pendant/weight) | 1 | hook px 2542; px 2532..2578, y 800..920 | 7 links + weight | hangs vertical | on hook 4 | iron chain 7 links, flat tear-drop weight px 2535..2578, y 885..920 | swr_rail_zoom.png | links 7 |
| SB-R-130 | SB-R-125 hook 5 | hook 5 + chain assembly (9 links + large oval ring) | 1 | hook px 2572; px 2572..2618, y 800..1006 | 9 links + big ring | hangs vertical | on hook 5 | iron chain 9 links, thick oval ring px 2575..2618, y 948..1006 | swr_rail_zoom.png | links 9 |
| SB-R-131 | SB-R-125 hook 6 | hook 6 + large twisted ring + 2 chain strands + 2 rings | 1 | hook px 2605; ring px 2586..2636, y 770..862; chains px 2608..2660, y 850..958 | big ring + 2 chains (7, 6 links) + 2 rings | hangs vertical | on hook 6 | twisted iron horseshoe ring at top (px 2586..2636), chain 7 links ending ring (px 2606..2642, y 930..958), chain 6 links ending ring (px 2638..2662, y 900..945) | swr_rail_zoom.png | pieces counted |
| SB-R-132 | wall | hoop_entrance (large ring near entrance) | 0 visible | not visible in swr; frame ends at px 2720 near red trunk; no hoop on wall in swr | plan 0.55 dia | - | - | - | swr_K_entrance2.png | absent from swr; present in hero-right views -> conflict (plan places y 10.3, which maps to px 2432 in swr, where the chain rail sits) |
| SB-R-133 | entrance drawers | wooden drawer chest (left unit, 2 drawers) | 1 | px 2596..2660, y 1128..1300; mapped y 11.9..12.5 | px 64 x 172 (~0.55 x 0.5 x 0.7) | upright, front to room | on floor | camel-brown wood case, 2 drawers with recessed fronts and brass pulls (px 2618..2646, y 1172..1186 and 1234..1250), leather/brass edge trim, handle on top (px 2630..2662, y 1108..1126) | swr_N_far_right.png | px; 2 drawers counted; missing from plan (M-SB-10) |
| SB-R-134 | entrance drawers | wooden trunk/box beside drawer chest (right) | 1 | px 2650..2720+, y 1138..1305 (cut by frame right) | px 70+ x 167 | upright | on floor, beside drawer chest | camel-brown wood trunk, leather-bound rounded corners, brass studs, side panel | swr_N_far_right.png | px visible |
| SB-R-135 | entrance red-lined trunk | open red velvet-lined trunk (lid upright) | 1 | lid px 2638..2720+, y 1006..1150; body px 2650..2720, y 1120..1150+; mapped y 12.0+ | lid px 82+ x 144 | open, lid upright, hinged at back; opening faces room | sits on/behind drawer chest | dark wood exterior, deep crimson velvet lining on lid and body, black knob/catch on lid top (px 2688..2700, y 1000..1010), brass hinges | swr_N_far_right.png | px; missing from plan (M-SB-10) |
| SB-R-136 | entrance small trunk | small brown leather trunk/case bottom right | 1 | px 2674..2720+, y 1276..1402 (cut by frame) | px 46+ x 126 | upright, corner to room | on floor | brown leather, brass latch/handle (px 2688..2712, y 1290..1334), leather corner caps, worn edges | swr_N_far_right.png | px; candidate suitcase_b (plan (-5.65, 10.2), size .62x.4x.2) but drawn tall (~0.55 h) -> conflict |
| SB-R-137 | roof/upper | right wall roof structure: principal rafters, braces, king/queen struts, purlins, ridge, deck | set | px trusses at posts 500, 1369, 2220; tie/plate bands y 240..310, 350..440; brick wall top y 470..500 | S08-S14 plan | in roof | on posts/wall plate | dark timber; iron straps at joints | swr_roof_L.png, swr_roof_R.png | visible bays 2.5; roof agent owns full count |

### 4. Child-row table: view-back (vb)

No base-frame position is derivable from vb (painted reverse view; section 1.3). Position column gives the picture slot (left/right half, foreground/midground) and pixel box on view-back.png (2720 x 1520); target base positions stay with the plan rows named in the parent/id column. Sizes: pixel span; metre value only where a plan size exists from another view.

#### 4.1 Entrance wall, doors and gable

| id | parent | item | count | position (picture slot; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-V-001 | S03 gable wall | entrance gable brick wall | 1 | centre background; visible x 0..2720, y 0..1045 (above/beside doors; top roof cut) | brick courses ~7 px high at door plane -> 0.09 m at 77 px/m | vertical, facing camera | on side walls/floor | aged red-brown brick, lime mortar, soot streaks | vb_M_doors_full.png, vb_roof_top.png | px; plain brick, no windows (matches S03) |
| SB-V-002 | S07/tie | long horizontal timber beam across the gable above doors | 1 | px 0..2720? visible run x 0..1650 and 1650..2720 at y 628..662 (continues left/right behind clusters) | ~34 px high (0.44 m at door scale) | horizontal | fixed on wall face / truss | dark timber, iron plate at x 1355..1385, y 600..655 | vb_M_doors_full.png | px band; beam is ~0.15 m above door arches |
| SB-V-003 | S20 arch left | brick segmental arch over left-image door | 1 | arch ring px 1140..1352, y 728..792; crown at y 742; spring at y 790 | span 212 px (~2.75 m); rise 48 px (~0.62 m) | course parallel to arch curve | in brick wall | 2 rows of radial soldier bricks (22 voussoirs per row counted on outer row) with pale mortar joints; brick jambs | vb_H_left_door.png | voussoirs counted 22 outer; arch is segmental (rise/half-span = 0.45), not semicircular (S20 says semicircular radius 0.858) |
| SB-V-004 | S20 door L | left-image door timber frame | 1 | jamb posts px 1168..1178 (left), 1314..1324 (right), y 778..1040; header beam y 775..795 | opening 147 px wide x 262 px high (~1.9 x 3.4 m at 77 px/m) | vertical frame in opening | fixed in brick opening | dark painted timber frame, flat lintel/header | vb_H_left_door.png | px; opening width 147 px vs plan final leaf 1.716 m (diff 12%) |
| SB-V-005 | S20 door L leaf 1 | door left leaf (plank face, vertical boards) | 1 | px 1178..1233, y 792..996 | px 55 x 204 | closed, flush in frame | hinged in frame (hinge side not visible, left) | very dark stained oak planks; vertical plank seams at px 1187, 1200, 1215; horizontal rail seam at px y 950..958 | vb_H_left_door.png | px; no iron vertical strap or horizontal bands visible in vb (S20 says iron vertical strap + 3 horizontal bands) |
| SB-V-006 | S20 door L leaf 2 | door right leaf | 1 | px 1233..1314, y 792..996 | px 81 x 204 | closed | hinged right | dark oak planks; centre stile px 1228..1238 (pale seam); horizontal rails y 948..958; small iron lock/handle plate at px 1245..1255, y 865..885 | vb_H_left_door.png | px |
| SB-V-007 | SB-V-005 | paper note on left leaf | 1 | px 1206..1224, y 852..886 | px 18 x 34 | pasted flat | on leaf face | pale paper sheet with dark lines | vb_H_left_door.png | 1 sheet |
| SB-V-008 | SB-V-005 | pale label strip (lower) | 1 | px 1212..1226, y 896..920 | px 14 x 24 | pasted flat | on leaf face | pale label with dark print | vb_H_left_door.png | 1 |
| SB-V-009 | SB-V-006 | pale paper note on right leaf | 1 | px 1302..1318, y 772..794 | px 16 x 22 | pasted | on leaf upper edge | pale paper | vb_H_left_door.png | 1 |
| SB-V-010 | SB-V-006 | pale label below note | 1 | px 1302..1320, y 852..868 | px 18 x 16 | pasted | on leaf | pale card/label | vb_H_left_door.png | 1 |
| SB-V-011 | S20 door L | bottom kickboard strip with 2 recessed panels | 1 strip + 2 panels | strip px 1178..1318, y 996..1038; panel 1 px 1186..1244, y 1002..1034; panel 2 px 1252..1312, y 1002..1034 | strip 140 x 42 | horizontal, recessed | fixed at door bottom above threshold | medium brown wood; each panel has a pale metal pull/label plate: (px 1210..1226, y 1006..1024) and (px 1290..1306, y 1006..1024) | vb_H_left_door.png | panels 2 counted; plates 2 |
| SB-V-012 | S20 arch right | brick segmental arch over right-image door | 1 | px 1380..1604, y 728..792; crown y 740 | span 224 px; rise 50 px | arch course | in brick wall | 2 rows soldier bricks, pale mortar; brick jambs | vb_I_right_door.png | segmental arch; voussoirs ~24 outer row |
| SB-V-013 | S20 door R | right-image door timber frame | 1 | left jamb px 1400..1412; right jamb px 1600..1615; header y 775..795; opening x 1402..1602, y 778..1040 | opening 200 px wide x 262 px high | vertical | fixed in brick opening | dark painted timber; header | vb_I_right_door.png | opening 200 px wide — 36% wider than left door opening (147 px) -> vb inconsistency |
| SB-V-014 | S20 door R leaf | right door leaf (plank face) | 1 | px 1408..1560, y 792..996 | px 152 x 204 | closed | hinged in frame | dark brown-stained oak planks; vertical seams at px 1420, 1445, 1490, 1530; horizontal rails at px y 890..898 and 960..968; centre stile px 1470..1478 | vb_I_right_door.png | px |
| SB-V-015 | SB-V-014 | paper note | 1 | px 1438..1456, y 826..862 | px 18 x 36 | pasted | on leaf | pale paper sheet | vb_I_right_door.png | 1 |
| SB-V-016 | SB-V-014 | small handle/latch | 1 | px 1478..1490, y 876..900 | px 12 x 24 | projecting | on leaf | pale iron/metal pull | vb_I_right_door.png | 1 |
| SB-V-017 | S20 door R | bottom kickboard strip with 2 panels | 1 strip + 2 panels | strip px 1408..1602, y 996..1038; panel 1 px 1414..1500, y 1002..1034; panel 2 px 1508..1596, y 1002..1034 | strip 194 x 42 | horizontal recessed | in door bottom | medium brown wood; metal pull/latch plates at (px 1436..1454, y 1002..1020) and (px 1518..1540, y 1002..1024) | vb_I_right_door.png | panels 2, plates 2 |
| SB-V-018 | S20 door R | bright open strip / stalled leaf gap at right side of right door | 1 | px 1560..1600, y 785..1005 | px 40 x 220 (~0.52 x 2.85 m) | vertical strip | open gap between door leaf and jamb | bright daylight showing blurred warm interior (stacked planks/bricks); 3 horizontal dark bars across at px y 880, 945; pale vertical edge bars | vb_I_right_door.png | px; S20 says doors fixed/closed outward-opening -> conflict: right door has a 0.5 m bright side gap |
| SB-V-019 | entrance wall | brick pier between the two doors | 1 | px 1320..1400, y 740..1040 | px 80 wide (~1.04 m at 77 px/m); plan 0.6 base (0.47 final) | vertical | bonded to wall | brick, matching courses and mortar | vb_M_doors_full.png | px; plan S20 pier 0.6 m -> vb draws ~0.9-1.0 m |
| SB-V-020 | threshold | door thresholds / floor strips | 2 | left px 1172..1322, y 1038..1048; right px 1402..1604, y 1038..1048 | 4-8 px high | horizontal | floor to jamb | pale stone/threshold strip with dark shadow line under doors | vb_H_left_door.png, vb_I_right_door.png | 2 counted |
| SB-V-021 | S01 floor | floor planks foreground gable bay | 1 | visible x 0..2720, y 1045..1520 (foreground between clusters) | plank width ~26-34 px at y 1100 growing to ~60 px at y 1500 | boards along y (toward camera) | on joists | grey-brown worn timber planks, gaps, scuffs | vb_K_floor_mid.png | visible plank ends along door wall; no sleepers visible; matches S01 |
| SB-V-022 | door lanterns | door_lantern_left / right | 0 visible | not present beside either door in vb | plan 0.26 x 0.26 x 0.4 | - | - | - | vb_M_doors_full.png | absent in vb (plan marks inferred from lighting-plan, not pictures); consistent |

#### 4.2 vb image left half (hero right-wall items; rearranged into foreground)

| id | parent | item | count | position (picture slot; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-V-023 | fortune_table | round draped table | 1 | left foreground; cloth px 0..425, y 1190..1520; table top ellipse px 0..425, y 1185..1300 | top ellipse 425 x 115 px | upright | cloth on floor (pedestal hidden) | tan/khaki cloth with vertical folds, fringe/tassel edge at bottom left px y 1470..1520; dark wood pedestal hidden under cloth | vb_A_left_table.png | px; plan size 0.95 x 0.95 x 0.78 |
| SB-V-024 | fortune_table | crystal ball | 1 | px 165..288, y 1062..1176 | px 123 dia | resting in stand | on brass stand | clear glass sphere, reflections of windows/interior, tiny bubble inclusions | vb_A_left_table.png | px; plan crystal_ball 0.28 dia |
| SB-V-025 | fortune_table | crystal ball brass stand | 1 | px 168..282, y 1124..1228 | px 114 x 104 | 4 curved legs + ring + stem | legs on table cloth | brass: 4 S-scroll legs (feet at px 178, 268, y 1220), ring cup (px 178..270, y 1160..1200), central stem | vb_A_left_table.png | legs counted 4 |
| SB-V-026 | fortune_table | candlestick 1 (left) | 1 | px 58..176, y 1020..1228 | px 118 wide base x 208 tall | upright | base on table | brass candlestick: wide round base, baluster stem, drip pan; white wax candle px 118..132, y 1020..1105 | vb_A_left_table.png | 1 piece + candle |
| SB-V-027 | fortune_table | candlestick 2 (right) | 1 | px 305..368, y 1042..1228 | base px 63 wide; candle px 310..322, y 1042..1107 | upright | base on table | brass candlestick: round base, baluster stem, pan; white wax candle | vb_A_left_table.png | 1 + candle; third candlestick of plan is not visible in vb |
| SB-V-028 | fortune_table | oil lantern | 1 | px 40..142, y 1018..1218 | px 102 x 200 | upright | base on table | brass: round fuel tank base (px 50..130, y 1190..1218), glass globe (px 62..118, y 1095..1185) with wire guard, burner collar, flat chimney cap (px 70..110, y 1052..1072), side tubes, wire bail handle arch (px 55..135, y 1018..1180) | vb_A_left_table.png | parts counted; plan table_lantern |
| SB-V-029 | fortune_table | face-up tarot card 1 | 1 | px 18..106, y 1228..1254 | px 88 x 26 (foreshortened) | flat on cloth, tilted | on table | paper card, pale border, blue/orange illustration | vb_A_left_table.png | 1 |
| SB-V-030 | fortune_table | face-up tarot card 2 | 1 | px 88..166, y 1234..1258 | px 78 x 24 | flat | on cloth | paper card, yellow/ornate illustration | vb_A_left_table.png | 1 |
| SB-V-031 | fortune_table | face-up tarot card 3 | 1 | px 170..236, y 1238..1258 | px 66 x 20 | flat | on cloth | paper card, striped orange/grey back | vb_A_left_table.png | 1 |
| SB-V-032 | fortune_table | face-up tarot card 4 | 1 | px 280..356, y 1228..1246 | px 76 x 18 | flat | on cloth | paper card, ornate illustration | vb_A_left_table.png | 1 |
| SB-V-033 | fortune_table | flat oval silver dish/tray 1 | 1 | px 252..332, y 1184..1216 | px 80 x 32 | flat | on cloth | tarnished silver/pewter oval dish with raised rim | vb_A_left_table.png | 1; missing from plan table set (right-side/VB mismatch; plan lists beads/key, cards) |
| SB-V-034 | fortune_table | flat oval silver dish/tray 2 | 1 | px 330..386, y 1208..1246 | px 56 x 38 | flat | on cloth | tarnished silver/pewter oval dish | vb_A_left_table.png | 1 |
| SB-V-035 | side table (vb) | table behind fortune table with chest and cage | 1 | left midground; top px 0..360, y 1012..1035; legs px 15..35 and 330..350, y 1035..1110 | top px 360 wide (~1.0 m at local scale) | horizontal | on floor | dark wood table, thick top, square legs; grey steel shelf frame visible behind left edge px 0..45, y 1005..1130 | vb_A_left_table.png | px; corresponds to plan side_table / entrance_chest_table grouping in vb order |
| SB-V-036 | SB-V-035 | dark red-brown chest with brass ring pull | 1 | px 70..212, y 962..1030 | px 142 x 68 | upright, lid closed, front to camera | on table top | dark red-brown wood/leather chest, rectangular brass ring pull plate at px 178..196, y 986..1002 | vb_A_left_table.png | 1; plan entrance_chest_contents/chest |
| SB-V-037 | SB-V-035 | brass resting birdcage on chest table | 1 | px 212..308, y 946..1018 | px 96 x 72 | upright, rests | on dark box/table top at px y 1016 | brass dome cage: ring finial, dome with ribs and 13 visible front bars, 2 horizontal hoops, brass base band px y 1006..1018; dark interior | vb_A_left_table.png | bars counted 13; 1 of 4 cages visible in vb |
| SB-V-038 | backdrops (vb) | roll 1: tan/beige roll (leftmost, partly behind table) | 1 | px 350..396, y 852..1130 | px 46 dia x 278 visible | leaning | base hidden behind table | tan canvas roll | vb_B_left_rolls_crate.png | 5-6 rolls visible in vb |
| SB-V-039 | backdrops (vb) | roll 2: brown-patched roll | 1 | px 382..432, y 858..1232 | px 50 dia x 374 | leaning left | base floor, behind crate | brown/tan canvas with darker patch | vb_B_left_rolls_crate.png | px |
| SB-V-040 | backdrops (vb) | roll 3: off-white roll with twine tie | 1 | px 408..466, y 854..1262; twine y 1030..1078 | px 58 dia x 408 | leaning | base floor | off-white canvas, brown stains, twine tie | vb_B_left_rolls_crate.png | px |
| SB-V-041 | backdrops (vb) | roll 4: tall blue/teal painted roll | 1 | px 444..502, y 762..1308 | px 58 dia x 546 | near vertical, slight lean | base floor | painted canvas, teal/blue sky with pink/gold figure scenes | vb_B_left_rolls_crate.png | tallest roll |
| SB-V-042 | backdrops (vb) | roll 5: rose/cream painted roll | 1 | px 464..526, y 918..1312 | px 62 dia x 394 | near vertical | base floor | painted canvas, rose/cream/pink bands with figure/landscape | vb_B_left_rolls_crate.png | px |
| SB-V-043 | backdrops (vb) | roll 6: partial pale roll behind | 1 | px 478..500, y 900..? sliver visible between rolls | px 22 visible | vertical | behind | pale roll edge | vb_B_left_rolls_crate.png | partial; vb count 5 full + 1 partial |
| SB-V-044 | crate (vb) | big rope-tied wooden crate | 1 | px 490..796, y 1156..1332 | px 306 x 176 (~0.9 x 0.55 x 0.5 at local scale) | upright, corner to camera | on floor | pale wood slatted crate: horizontal slats, corner frame, rope side-handle loop on left end (px 560..600, y 1180..1220); rope coiled on top (px 525..700, y 1154..1200) and long rope tail hanging over right front corner to floor loop px 660..820, y 1210..1325 | vb_B_left_rolls_crate.png | px; corresponds to crate_right_1 in vb order; plan size 0.65 x 0.5 x 0.5 understated vs px ratio |
| SB-V-045 | table with chest (vb) | mid wooden table behind crate | 1 | top px 548..752, y 1048..1070; legs px 592..610 and 712..730, y 1070..1160 | px 204 wide | horizontal | on floor | dark wood table, top, apron, 2 square legs (front pair) | vb_B_left_rolls_crate.png | px |
| SB-V-046 | SB-V-045 | dark wooden chest with curved lid/handle on table | 1 | px 558..750, y 928..1046 | px 192 x 118 | upright, long axis along wall | on table | dark wood/leather chest; rounded dark lid/handle arch px 630..680, y 928..960; metal latch/handle px 640..690, y 975..1000; small label/lock | vb_B_left_rolls_crate.png | px; matches swr open chest on table (SB-R-087) |
| SB-V-047 | SB-V-045 | small round red object on table edge | 1 | px 770..792, y 1014..1036 | px 22 dia | upright | on table corner | red-painted round tin/cup | vb_B_left_rolls_crate.png | 1 |
| SB-V-048 | SB-V-045 | round dark tin/cup | 1 | px 672..702, y 1028..1048 | px 30 x 20 | upright | on table | dark metal cup/tin | vb_B_left_rolls_crate.png | 1 |
| SB-V-049 | shelf (vb) | grey steel shelf behind table | 1 | px 588..716, y 842..1010 | px 128 x 168 visible | against wall | floor/wall | grey steel frame, 4 boards visible (px y 880, 950, 1000) | vb_B_left_rolls_crate.png | px; contents partly hidden by rolls/chest; items: dark box px 612..660, y 852..880; brown box px 668..710, y 830..880; wooden box px 616..676, y 900..942; red/brown case px 600..640, y 950..1000 | vb_B_left_rolls_crate.png | corresponds to shelf right entrance (SB-R-104) |
| SB-V-050 | vanishing_cabinet | tall glass-fronted cabinet (vb) | 1 | px 880..1016, y 768..1162 | px 136 x 394 | upright, angled corner to camera | on floor | dark carved wood; carved crest y 768..810; glass front door px 898..975 with red velvet interior and shelves (3 shelves, brass/silver items visible at y 880..930, 950..1000, 1010..1050); glass side px 975..1012; lower paneled doors px 888..1012, y 1052..1145; plinth feet | vb_B_left_rolls_crate.png | px; contents: 2 goblets/silver vessels top shelf, small case/clock mid, red box, card etc.; right-side.md itemises 20-21 curios from swr; vb confirms red lining and glass front |
| SB-V-051 | beside cabinet | small wooden table with box | 1 | px 1014..1106, y 1004..1108; top y 1004..1026 | px 92 wide | horizontal | on floor | dark wood table; small brown box px 1020..1060, y 994..1016 on top | vb_B_left_rolls_crate.png | px; matches SB-R-086/side table |
| SB-V-052 | floor (vb) | dark trunk with brass on floor near table | 1 | px 896..952, y 1140..1300 | px 56 x 160 | upright | on floor | dark wood/leather trunk, brass corners/latches | vb_B_left_rolls_crate.png | px; right-side lists trunks on stool near diamond box |
| SB-V-053 | floor (vb) | dark leather strap on floor | 1 | px 800..902, y 1180..1218 | px 102 x 38 | lying flat | on floor | dark brown leather belt/strap folded | vb_B_left_rolls_crate.png | px; matches swl/SWR strap clutter |

#### 4.3 vb image right half (hero left-wall items; rearranged into foreground)

| id | parent | item | count | position (picture slot; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-V-054 | prop_table (vb) | small table with arched glass lantern | 1 | px 1755..1838, y 994..1092; top y 994..1016; 4 legs | top px 83 wide | horizontal | on floor | pale/dark wood table, square legs, lower stretcher | vb_G_workbench.png | px; plan prop_table 0.6 x 1.4 x 0.85 but vb draws a smaller squarer table |
| SB-V-055 | arch_lantern | arched glass/brass lantern prop (vb form) | 1 | px 1786..1830, y 902..1000 | px 44 x 98 (~0.2 x 0.5 at local scale) | upright, arch facing camera | on prop_table | round-arched lantern with brass frame, glass panes, 3 horizontal bars and central mullion, pale glass, flat base; looks like a tall birdcage lantern | vb_G_workbench.png | shape conflicts with swl black arch-top box SB-W-079 |
| SB-V-056 | rolled poles (vb) | leaning pale roll/canvas | 1 | px 1698..1748, y 898..1134 | px 50 dia x 236 | leaning right | base floor | pale canvas/paper roll with twine tie at y 962..985 | vb_G_workbench.png | px |
| SB-V-057 | box stack (vb) | pale wooden box with brown trunk on top | 2 | box px 1658..1722, y 1128..1188; trunk px 1658..1762, y 1075..1132 | box px 64 x 60; trunk px 104 x 57 | stacked, upright | box on floor; trunk on box | pale wood slatted box; brown leather/wood trunk, brass latch | vb_G_workbench.png | 2 pieces |
| SB-V-058 | box stack (vb) | tilted square wooden box/panel behind | 1 | px 1668..1732, y 1030..1086 | px 64 x 56 | tilted | leaning | pale wood square box/lid with dark label | vb_G_workbench.png | 1 |
| SB-V-059 | box stack (vb) | large dark trunk with dark cloth on top | 1 | px 1742..1856, y 1104..1216 | px 114 x 112 | upright | on floor | dark wood/leather trunk, brass latch, dark cloth bundled on top px 1760..1830, y 1090..1110 | vb_G_workbench.png | px |
| SB-V-060 | workbench_left (vb) | left workbench frame | 1 | px 1812..2100+, y 1042..1260; front leg px 1866..1892, y 1070..1260; right leg px 2084..2110 | top px 288+ wide | long axis y | on floor | aged wood, plank top, apron, square legs, lower shelf px y 1180..1205 | vb_G_workbench.png, vb_D_caperack.png | px; right end hidden by cape rack |
| SB-V-061 | workbench_left (vb) top | grey metal canister/jug with domed lid & knob | 1 | px 1852..1902, y 988..1040 | px 50 x 52 | upright | on bench top | grey galvanised jug/canister with domed cap/knob and band | vb_G_workbench.png | px; kettle/jug |
| SB-V-062 | workbench_left (vb) top | black iron pot/bowl | 1 | px 1828..1870, y 1012..1042 | px 42 x 30 | upright | on bench top | black cast iron bowl with lid handle | vb_G_workbench.png | 1 |
| SB-V-063 | workbench_left (vb) top | chain heap/drapes | set | top heap px 1838..2000, y 1022..1080; drapes px 1872..1898, y 1080..1240 and 1920..1944, y 1080..1300 | 2 drapes of ~14 links visible | lying heap + vertical drapes | on bench top over edge to floor | iron chains, padlock/shackle on floor at px 1795..1835, y 1232..1272 | vb_G_workbench.png | 2 drapes counted; floor lock 1 visible |
| SB-V-064 | workbench_left (vb) top | red-brown leather box/case | 1 | px 1990..2050, y 1010..1082 | px 60 x 72 | upright | on bench top | red-brown leather case, brass latches, handle | vb_D_caperack.png | 1 |
| SB-V-065 | SB-V-064 | wooden box on leather case | 1 | px 1996..2048, y 976..1012 | px 52 x 36 | upright | on SB-V-064 | pale wood box, plank grain | vb_D_caperack.png | 1 |
| SB-V-066 | workbench_left (vb) shelf | wooden crate on lower shelf | 1 | px 1856..1932, y 1108..1182 | px 76 x 74 | upright | on lower shelf | pale wood crate with hand-hole, dark objects | vb_G_workbench.png | 1 |
| SB-V-067 | workbench_left (vb) shelf | box with dark cloth on lower shelf | 1 | px 1930..1992, y 1128..1182 | px 62 x 54 | upright | on lower shelf | pale wood box, dark folded cloth/leather on top | vb_G_workbench.png | 1 |
| SB-V-068 | behind bench (vb) | leaning trellis frames (2) | 2 | frame1 px 1976..2044, y 860..1010; frame2 px 2008..2072, y 852..1000 | px 68 x 150 and 64 x 148 | leaning to wall | foot behind bench; top wall | light wood open grids/panes (4-6 panes each) | vb_D_caperack.png | 2 counted; left-side M8 |
| SB-V-069 | behind bench (vb) | leaning framed wooden door/panel | 1 | px 2048..2108, y 928..1010 | px 60 x 82 | leaning | behind bench | brown wood panel, raised rectangular panels | vb_D_caperack.png | 1 |
| SB-V-070 | behind bench (vb) | small wooden box/hutch on stack | 1 | px 2016..2060, y 970..998 | px 44 x 28 | upright | on stack | pale wood box with dark end | vb_D_caperack.png | 1 |
| SB-V-071 | post / rope (vb) | post with hanging rope coil and iron pan | 1 | post px 1868..1905, y 840..1105; rope coil px 1888..1936, y 850..1010; pan px 1900..1935, y 868..918 | coil px 48 x 160 | post vertical; coil hangs | post on floor; coil on hook | dark timber post; pale rope 6 loops; round black iron pan/ladle with handle | vb_D_caperack.png | matches post_rope_left + post_ladle_left on post y=-2.8 |
| SB-V-072 | hanging cage (vb) | brass birdcage hanging above workbench | 1 | px 1928..2052, y 752..872 (top cut by crop at 820? full extent y ~740..872) | px 124 wide x 130 visible | vertical, hangs | chain from above (cut) | brass: dome, ribs, 15 visible bars, 2 hoops, base band y 852..872; dark interior with small pale bird-like shape? (unresolved) | vb_D_caperack.png | 1 of 4 cages in vb |
| SB-V-073 | cape_rack | cape/coat and top-hat stand (vb form) | 1 | pole px 2196..2212, y 755..1300; crossbar scrolls px 2144..2268, y 840..888; base legs px 2176..2290, y 1220..1340 | pole height px 545 (~1.9 m plan) | vertical, freestanding | curved base on floor (4 legs, 3 fully visible) | brown carved wood: ball finial (px 2200..2212, y 755..790), scroll crossbar with curled hooks, slender pole, 4 curved cabriole legs | vb_E_shelf_b.png | px; plan size |
| SB-V-074 | SB-V-073 | top hat left (vb) | 1 | hangs left crossbar end; px 2062..2142, y 776..866 | px 80 x 90 | tilted, crown up-left | on crossbar hook | black top hat, curled brim | vb_E_shelf_b.png | 1 |
| SB-V-075 | SB-V-073 | top hat right (vb) | 1 | px 2158..2242, y 768..850 | px 84 x 82 | tilted, crown up-right | on hook | black top hat | vb_E_shelf_b.png | 1 |
| SB-V-076 | SB-V-073 | garment 1: red-lined hooded cape (front) | 1 | px 2078..2172, y 876..1304 | px 94 x 428 | hanging vertical | on rack hook | black velvet cape, magenta hood/collar with vertical pleats (px 2080..2168, y 876..928), magenta trim down front and hem; magenta cuff/band px 2150..2172, y 1100..1120 and px 2078..2098, y 1098..1118 | vb_E_shelf_b.png | px; clearly shows red lining |
| SB-V-077 | SB-V-073 | garment 2: dark cloak (middle) | 1 | px 2160..2252, y 884..1292 | px 92 x 408 | hanging | on hook | near-black wool cloak with folds | vb_E_shelf_b.png | 1 |
| SB-V-078 | SB-V-073 | garment 3: dark cape (right) | 1 | px 2242..2332, y 880..1262 | px 90 x 382 | hanging | on hook | dark blue-black cape, wide sleeve/lapel | vb_E_shelf_b.png | 1; vb shows 3 garments vs swl 4 |
| SB-V-079 | wall_shelf_left_b (vb) | grey steel shelf unit (vb) | 1 | px 2324..2462, y 800..1200 | px 138 wide x 400 tall | against wall, angled corner | floor/wall | grey steel angle frame: uprights px 2324..2340, 2436..2452; shelf boards px y 886, 952, 1010, (lower ~1060) | vb_L_rails.png | 4 levels; contents below |
| SB-V-080 | SB-V-079 top | tan box with dark shield label | 1 | px 2316..2380, y 806..896 | px 64 x 90 | upright | on top board | tan wood box, dark shield/arch label | vb_L_rails.png | 1 |
| SB-V-081 | SB-V-079 top | brown wooden chest | 1 | px 2382..2462, y 806..890 | px 80 x 84 | upright | on top board | brown wood chest, plank lines, lid | vb_L_rails.png | 1 |
| SB-V-082 | SB-V-079 shelf 1 | dark leather case | 1 | px 2338..2368, y 896..950 | px 30 x 54 | upright | on board | black leather case, pale labels | vb_L_rails.png | 1 |
| SB-V-083 | SB-V-079 shelf 1 | brown leather suitcase with straps | 1 | px 2354..2424, y 900..954 | px 70 x 54 | upright | on board | brown leather, 2 vertical straps, brass latches, handle | vb_L_rails.png | 1 |
| SB-V-084 | SB-V-079 shelf 1 | brown leather case right | 1 | px 2428..2464, y 920..962 | px 36 x 42 | upright | on board | brown leather case | vb_L_rails.png | 1 |
| SB-V-085 | SB-V-079 shelf 2 | wooden box | 1 | px 2322..2368, y 960..1036 | px 46 x 76 | upright | on board | pale wood box, latch | vb_L_rails.png | 1 |
| SB-V-086 | SB-V-079 shelf 2 | dark trunk | 1 | px 2372..2460, y 958..1040 | px 88 x 82 | upright | on board | dark leather/wood trunk, brass latch | vb_L_rails.png | 1 |
| SB-V-087 | beside shelf (vb) | wooden two-drawer case | 1 | px 2296..2354, y 1062..1192 | px 58 x 130 | upright | on floor | camel wood case, 2 drawers with brass pulls, brass corner trim | vb_L_rails.png | 2 drawers counted |
| SB-V-088 | beside shelf (vb) | wooden chest/case right of drawers | 1 | px 2354..2402, y 1060..1190 | px 48 x 130 | upright | on floor | brown wood case, lid seam | vb_L_rails.png | 1 |
| SB-V-089 | leaning panel (vb) | black panel with silver frame leaning | 1 | px 2402..2500, y 1044..1212 | px 98 x 168 | leaning | foot floor | black face, silver/aluminium frame with corner caps | vb_L_rails.png | 1; matches SB-R-123 |
| SB-V-090 | flight case (vb) | black/silver flight case | 1 | px 2456..2610, y 1036..1142 | px 154 x 106 | upright | on floor | black case, silver metal edges, latch plate px 2560..2592, y 1090..1120 | vb_L_rails.png | 1; matches SB-R-122 |
| SB-V-091 | birdcage resting (vb) | brass resting birdcage on flight case | 1 | px 2484..2580, y 900..1038 | px 96 x 138 | upright, rests | on flight case top z (px y 1038) | brass: ring finial, dome ribs, 16 visible bars, 2 hoops, base band px y 1020..1038; two pale perch/bird shapes inside | vb_L_rails.png | bars 16; 2nd resting cage in vb |
| SB-V-092 | birdcage resting (vb) | brass birdcage hanging over shelf (bronze) | 1 | px 2408..2500, y 700..792 | px 92 x 92 visible (top cut) | hangs | chain/hook above (cut) | bronze/brass dome cage, 14 visible bars, 2 hoops, wide base band y 772..792 | vb_L_rails.png | 3rd cage in vb right half |
| SB-V-093 | wall rail (vb) | dark wood hook board on wall in vb | 1 | px 2548..2720+ (cut by frame), y 806..838 | px 172+ x 32 | horizontal | pegged to brick wall | dark wood batten; iron hooks | vb_L_rails.png | 1 board, continues off-frame right |
| SB-V-094 | SB-V-093 hook 1 | twisted iron ring + chain assembly | 1 | px 2560..2602, y 800..948 | ring + 7 links + lower links | hangs vertical | on hook 1 | large twisted iron oval ring/loop (px 2562..2600, y 800..850), chain 7 links, secondary loop y 880..948 | vb_L_rails.png | 1 |
| SB-V-095 | SB-V-093 hook 2 | chain + ring assembly | 1 | px 2600..2636, y 806..976 | 8 links + ring | hangs vertical | on hook 2 | iron chain 8 links, large oval ring px 2600..2636, y 935..976 | vb_L_rails.png | 1 |
| SB-V-096 | SB-V-093 hook 3 | chain + hook pendant | 1 | px 2638..2672, y 806..930 | 6 links + pendant | hangs vertical | on hook 3 | iron chain, S-hook/curved pendant at bottom | vb_L_rails.png | 1 |
| SB-V-097 | SB-V-093 hook 4 | chain + ring edge | 1 | px 2672..2708, y 806..930 | 6 links + ring | hangs vertical | on hook 4 | iron chain, ring (partly hidden behind drawer chest) | vb_L_rails.png | 1 |
| SB-V-098 | SB-V-093 hook 5 | partial assembly at frame edge | 1 | px 2704..2720, y 840..930 | partial | hangs | on hook 5 (off-frame) | iron chain/ring sliver | vb_L_rails.png | partial |
| SB-V-099 | beside drawers (vb) | brown leather suitcase foreground | 1 | px 2474..2720+, y 1148..1212+ (cut by bottom/right) | px 246+ x 64 visible | upright | on floor | red-brown leather suitcase, brass latches, handle | vb_L_rails.png | px; candidate trunk stack top (a/b/c) in rearranged vb |
| SB-V-100 | trunk stack (vb) | top red-brown leather suitcase | 1 | px 2492..2720, y 1150..1244 | px 228 x 94 | upright, corner to camera | stacked on SB-V-101 | red-brown leather, brass corner caps, 2 brass latches, leather handle | vb_F_trunkstack.png | px; matches plan trunk_c type |
| SB-V-101 | trunk stack (vb) | middle brown leather trunk | 1 | px 2432..2720, y 1220..1376 | px 288 x 156 | upright | stacked on SB-V-102 | brown leather, brass corners, 2 latches, handle, leather straps | vb_F_trunkstack.png | px; matches trunk_b type |
| SB-V-102 | trunk stack (vb) | bottom dark green-black trunk | 1 | px 2376..2720, y 1318..1520 (cut by bottom) | px 344+ x 202 | upright | on floor | dark green-black leather, brass corner caps, brass bands, latches | vb_F_trunkstack.png | px; matches trunk_a type |
| SB-V-103 | trunk stack (vb) | upright brown suitcase leaning at front | 1 | px 2256..2520? visible x 2262..2400, y 1360..1520 (cut by bottom) | px 138+ x 160+ | leaning upright on edge | on floor in front of stack | brown leather suitcase, handle, corner caps, latches | vb_F_trunkstack.png | px; corresponds to suitcase_a (plan upright 0.42 x 0.22 x 0.65) |
| SB-V-104 | entrance wall (vb) | A-frame ladder / trestle at left-image side of doors | 1 | right of right-image door: px 1602..1680, y 880..1125 | px 78 x 245 | A-frame upright, leaning slightly | feet on floor | wooden rails with 3-4 visible rungs/steps, side brace | vb_M_doors_full.png | px; ladder placed beside entrance in vb (plan ladder_right near right entrance / ladder_left mid; vb rearranges) |
| SB-V-105 | entrance wall (vb) | diamond-front box on stand at far left edge | 1 | px 1078..1118, y 964..1012; stand leg px 1080..1105, y 1040..1100 | px 40 x 48 box | upright, box on stand | box on legs; floor | warm wood box with dark diamond/oval opening on face (px 1090..1108, y 978..1004), pale edge trim | vb_M_doors_full.png | px partial at frame left edge; corresponds to diamond_box |
| SB-V-106 | entrance wall (vb) | small stand legs under diamond box | 1 | px 1080..1128, y 1014..1105 | px 48 x 91 | vertical | on floor | dark wood legs, stretchers; red strap/loop on floor px 1080..1130, y 1090..1120 | vb_M_doors_full.png | px partial |

### 5. Cross-check rows: afternoon-clear (ac) and evening-practicals-a2 (ev)

Hero-family camera (section 1.4). Rows record what ac/ev add to, confirm for, or contradict within the swl/swr/vb views. Pixel boxes are on the named 2720-px picture (crop in `crops-side-back/`).

| id | parent / plan id | item | count | position (base frame from hero projection; pixel box) | size | orientation | support / contact | material / parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-C-001 | hooks_wall_left / chains_left / _b | left entrance wall rail (one board, hooks + 8 assemblies) | 1 board + 8 hooks + 8 assemblies | acc. to hero projection rail y 8.6-9.45 falls off-frame; visible rail px 0..205, y 795..1020 | board ~205 px visible | horizontal | pegged to left brick wall | dark wood board, 8 iron hooks; assemblies: chains, flat pear/disc weights, large ring (px 20..185, y 800..960) | ac_left.png (px 0..205, y 790..960), ev_left.png | ac/ev confirm swl's 8 hooks/8 assemblies on one board; plan splits into two ids and gives 10 pieces total |
| SB-C-002 | wall_shelf_left_a | steel shelf unit visible at left entrance in ac/ev | 1 | projected plan shelf_a at px 385, 962; visible unit px 250..433, y 820..1145 | 0.45 x 1.2 x 1.95 plan | against wall | floor/wall | grey steel frame, 4 shelf boards | ac_left.png | matches plan wall_shelf_left_a position, NOT left_b (projects off-frame -381 px): plan swap recorded by left-side.md |
| SB-C-003 | SB-C-002 | shelf top: tan box with dark shield | 1 | px 330..386, y 770..838 | px 56 x 68 | upright | on top board | tan wood box, dark shield label | ac_left.png | 1 |
| SB-C-004 | SB-C-002 | shelf top: wooden dovetail crate | 1 | px 386..433, y 770..838 | px 47 x 68 | upright | on top board | pale wood dovetail box | ac_left.png | 1; in swl cut by frame (SB-W-021) |
| SB-C-005 | SB-C-002 | shelf 2: brown leather suitcase with rope/leather handle | 1 | px 335..420, y 862..915 | px 85 x 53 | upright | on board | brown leather, 2 brass latches, handle | ac_left.png | 1 |
| SB-C-006 | SB-C-002 | shelf 2: stacked dark cases (2) | 2 | px 420..445, y 870..915 | px 25 x 45 | stacked | on board | black leather cases | ac_left.png | 2 counted |
| SB-C-007 | SB-C-002 | shelf 3: dark red box | 1 | px 250..280, y 895..945 | px 30 x 50 | upright | on board | dark red/brown box | ac_left.png | 1; partly hidden by cage/trunk |
| SB-C-008 | SB-C-002 | shelf 3: brown trunk with rope handle | 1 | px 280..350, y 900..950 | px 70 x 50 | upright | on board | brown leather trunk, handle | ac_left.png | 1 |
| SB-C-009 | SB-C-002 | shelf 4: brown leather suitcase with rope handle | 1 | px 330..420, y 960..1020 | px 90 x 60 | upright | on board | brown leather, rope handle | ac_left.png | 1 |
| SB-C-010 | flight case (missing) | black equipment case with silver aluminium trim under resting cage (entrance-left) | 1 | px 240..470, y 1040..1150 | px 230 x 110 (~1.1 x 0.6 x 0.75) | upright | on floor left entrance | black painted case, silver metal edges/corners, front latch plate px 370..400, y 1105..1118 | ac_left.png, ev_left.png | visible in ac/ev and swr right entrance (SB-R-122); NOT in plan (M-SB-09) |
| SB-C-011 | birdcage_resting | brass resting birdcage on the flight case (entrance-left) | 1 | px 380..545? in ac_left: cage px 380..545? read px 383..548, y 835..965? — exact box px 382..548, y 838..968 | px 166 x 130 (larger, closer to camera) | upright | rests on flight case top | brass dome cage, 14+ bars, 2 hoops, base band | ac_left.png, ev_left.png | 1; plan birdcage_resting sits on trunk_g (z 0.95); ac/ev show it on the flight case; trunk_g is at left edge? Conflict recorded (M-SB-09) |
| SB-C-012 | black panel (missing) | black aluminium-framed panel leaning against flight case (entrance-left) | 1 | px 405..520, y 1000..1135 | px 115 x 135 | leaning, face room | bottom on floor; top on flight case | black face, silver aluminium frame, corner caps, side latch | ac_left.png | 1; matches swr SB-R-123; not in plan |
| SB-C-013 | drawer case (missing) | wooden two-drawer case beside flight case (entrance-left) | 1 | px 520..600, y 1030..1145 | px 80 x 115 | upright | on floor | camel wood case, 2 drawers, brass pulls, leather trim | ac_left.png, ev_left.png | 1; matches swr SB-R-133; not in plan |
| SB-C-014 | red-lined case (missing) | crimson velvet-lined open case beside drawer case | 1 | px 590..660, y 950..1135 | px 70 x 185 | upright, open front/face to room | on floor | dark wood exterior, crimson velvet interior/lining filling face | ac_left.png, ev_left.png | 1; matches swr SB-R-135; not in plan |
| SB-C-015 | cape_rack | cape rack with 4 garments and 2 top hats in ac/ev | 1 set | projected px ~527, 1024; visible pole px 655..720? in ac_left crop pole px 640..680, y 730..1300; hats px 610..700 y 760..850 and 780..870 y 760..830 | 1.9 tall plan | vertical | 4-foot base on floor | 2 black top hats; garments: black cape (px 570..650, y 850..1230), dark cloak behind, red-purple lined robe (px 700..800, y 830..1230?), black robe; base curved feet with ring | ac_left.png, ev_left.png | 4 garments counted in ac/ev (confirms swl; plan says 3) |
| SB-C-016 | trunk_d / trunk_g | big brown leather trunks at left entrance (ac/ev) | 2 | px 0..160, y 1000..1150 (trunk A); px 40..140, y 980..1120? | px 160 x 150 each | upright | on floor | brown leather, brass bands/latches, rounded lids | ac_left.png, ev_left.png | 2 side-by-side trunks visible at far left (plan has trunk_d + trunk_g separately); left-side M3-M5 list related boxes |
| SB-C-017 | trunk_a/b/c + suitcase_a | left foreground trunk stack and upright suitcase | 1 stack + 1 case | stack px 0..480, y 1200..1530 (top suitcase px 50..420, y 1195..1300; middle trunk y 1285..1410; bottom trunk y 1390..1520); suitcase_a px 390..560, y 1400..1520 (cut bottom) | top 0.62 x 0.44 x 0.24 plan; middle 0.80 x 0.52 x 0.26; bottom 0.85 x 0.55 x 0.55; suitcase upright 0.42 x 0.22 x 0.65 | stacked; suitcase upright leaning | on floor | top red-brown leather suitcase with 2 brass latches & handle; middle brown leather with brass corners/latches; bottom dark green-black with brass bands; suitcase_a brown leather with handle & latches | ac_left.png, ev_left.png | 3-stack + 1 upright counted; suitcase_a visible in ac/ev (cut in swl) |
| SB-C-018 | floor_lantern | floor oil lantern at right wall | not visible in ac/ev | - | - | - | - | - | ac_right.png, ev_right.png | not in ac/ev crops (hidden by rolls/crate or out of frame); only swr shows it (SB-R-115 at post y=8.4) |
| SB-C-019 | workbench_right | workbench with gooseneck desk lamp and clutter (ac/ev) | 1 | projected px 2110, 1030; visible bench px 2030..2260? ev_right bench px 1960..2260, y 990..1100 | 0.85 x 2.2 x 0.92 plan | long axis y | floor | wood bench; in ev: brass gooseneck lamp with conical shade lit (arm px 2040..2110, y 900..1000; shade px 2010..2060, y 985..1010), wooden box, bottles, teapot/kettle, papers | ev_right.png, ac_right.png | confirms workbench_lamp (lit ev) and bench clutter; swr build differs in top items (right-side.md) |
| SB-C-020 | framed box on stand (missing) | dark box with gold-framed square face on tall dark stand (right mid) | 1 | px 2270..2350, y 955..1095 (box y 955..1025; stand legs y 1025..1095) | px 80 x 140 (~0.55 x 0.35 x 1.1 m) | upright, square face to room | on floor right mid between bench and ladder | dark wood/black box; square gold/tan framed panel on face; 4 dark legs with stretchers | ev_right.png, ac_right.png, swr_E_bench_left.png | visible in ev/ac and swr (behind bench left end SB-R-084); NOT in plan -> M-SB-06 |
| SB-C-021 | ladder_right_b | A-frame step ladder near right mid | 1 | projected px 2349, 1016; visible px 2389..2428, y 800..1000 (ev) | 0.55 x 0.7 x 1.6 plan; px 39 x 200 | A-frame upright | 4 feet on floor | dark wood A-frame: 2 rails each side, 4-5 treads/hardware visible, side brace | ev_right.png, ac_right.png | confirms an A-frame ladder near right mid (y ~2.9); no box seen on step in this view |
| SB-C-022 | hoop_right | double-band hoop on right wall | 1 | projected px 2579, 868; visible px 2450..2561, y 790..920 (ev) / px 2515..2600, y 790..900 (ac) | 0.78 dia plan | flat on wall | hangs on wall hook | outer light wood/brass rim + inner dark iron band (2 concentric rings) | ev_right.png, ac_right.png | 2 bands counted; matches swr SB-R-085 |
| SB-C-023 | backdrops_bundle | painted canvas rolls right mid (ac/ev) | 5-6 visible | px 2040..2200, y 760..1250 | rolls 0.15-0.2 dia x 2.1-2.7 | leaning | on floor, leaning wall/post | teal/blue painted roll tallest, rose/pink roll, cream rolls, twine tie on front white roll | ev_right.png, ac_right.png | ac/ev show 5-6 rolls; swr shows 8; plan 5+3 |
| SB-C-024 | crate_right_1 + rope_coil_right | wooden crate with rope coil right mid | 1 set | projected px 1898, 1178; visible crate px 1840..1980, y 1140..1290 (ev) | 0.65 x 0.5 x 0.5 plan; px 140 x 150 | upright | on floor | slatted pale wood crate, rope coil on top, rope side loops/trailing tail | ev_right.png | 1 set; visible both ac/ev |
| SB-C-025 | entrance_chest_table | table with open dark chest near right wall entrance-mid | 1 set | projected px 2568, 1111; visible px 2487..2610, y 860..1040 (ac/ev) | 0.5 x 0.95 x 0.85 plan | long axis y vs wall | on floor | dark wood table; open dark chest on top with lid upright (lid px y 850..900), metal handle/fittings | ac_right.png, ev_right.png | visible in ac/ev at plan position (contradicts plan note "gh far right only/vb"); chest open and empty-looking in ac/ev (contents not discernible) |
| SB-C-026 | side_table | stage-right side table with chest/papers (ac/ev) | hidden/edge | projected px 1843, 954; left of ac/ev crop (ac_right starts 2000) | plan 0.6 x 1.2 x 0.8 | - | - | - | ac_right.png, ev_right.png | not covered by ac/ev crops; swr covers it |
| SB-C-027 | fortune_table cluster | fortune table with 3 candlesticks, crystal ball, oil lantern, cards, beads | 1 set | visible ev_right px 2180..2720, y 1080..1450; ac_right px 2100..2720, y 1050..1500 | plan sizes | upright | on floor | round cloth table; crystal ball (3-leg brass stand in ac/ev! ac_right shows stand with 3 curved legs vs 4 in vb), 3 brass candlesticks with white candles (2 visible in ac? ac_right shows 2 candlesticks left of ball and 1 right = 3), brass oil lantern right, cards: stack + 5 laid cards (ac/ev) incl. 2 face up, a cluster of red-brown beads beside the ball base (ev/ac px 2430..2470, y 1290..1310), tiny brass key not resolved | ac_right.png, ev_right.png | 3 candlesticks confirmed ac/ev; crystal stand leg count conflict (3 in ac/ev vs 4 in vb); beads present; dishes not visible in ac/ev (cards instead) |
| SB-C-028 | stage right (ac/ev) | stage front right items: diamond box, spotlights, steps | partial | stage at far left of ac/ev; not in side crops | - | - | - | - | ac_right.png, ev_right.png | out of side-crop scope; stage agent covers |
| SB-C-029 | ev lighting on right side | lit gooseneck desk lamp on workbench_right; lit truss lanterns above entrance aisle and mid; no lit floor lantern at post y=2.8 | - | lamp px 2010..2110, y 900..1010 (ev_right) | - | - | - | - | ev_right.png | ev confirms workbench_lamp lit; the 70 W floor lantern E12 at (-6.05,2.95) is NOT visible in ev; no lit point near that spot (only lamp on bench) |
| SB-C-030 | ac daylight right wall | sun patches on right wall/brick and floor | - | patches on brick px 2240..2720, y 640..900 (ac_right); floor sun pools px 0..900, y 1300..1530 (ac_left) | - | - | - | - | ac_right.png, ac_left.png | daylight state cross-check |

### 6. Missing from the plan and layout (visible in swl / swr / vb; no row)

| # | missing piece | view evidence (px, crop) | nearest plan row | note |
| --- | --- | --- | --- | --- |
| M-SB-01 | Second steel shelf on right wall, stage-end behind side table (unit + 8 pieces) | swr px 252..452, y 760..1160 (swr_shelf_stage_zoom.png): tan box w/ shield, brown chest, black canister, brown suitcase, arched frame, wood box, dark trunk | wall_shelf_right_a (one unit at y -4.4) | swr shows two grey steel shelves on the right wall: stage-end (behind side table) and entrance-side behind post y=8.4 (M-SB-02) |
| M-SB-02 | Entrance-side steel shelf contents 8 pieces (plan count 6) | swr px 2128..2205, y 768..1045 (swr_shelf_ent_zoom.png): wood box, bellows/iron shape, red tin, silver cup, brown box, pale box, dark trunk, grey drum | wall_shelf_right_a_contents (6) | same shelf id as M-SB-01 conflict; entrance shelf position maps y ~7.7, not y -4.4 |
| M-SB-03 | Wooden ladder-back chair right of cabinet | swr px 880..1032, y 944..1172 (swr_O_between_cab_bench.png): 4 back slats, seat, 4 legs | none (stool_right_a nearby) | distinct from the 4-leg stool (SB-R-050) in front of it |
| M-SB-04 | Round banded wooden box / hatbox under side table | swr px 265..338, y 1105..1155 (swr_A_diamond_side.png) | none (hatbox_left_entrance is on the opposite wall and unsupported) | 0.30 dia x 0.22, round lid |
| M-SB-05 | Slatted wicker/wood carrier with two arched wire handles + small labelled box on side table | swr px 290..378, y 946..1026; box px 228..264, y 1012..1042 (swr_A_diamond_side.png) | side_table (says red-brown chest with brass band) | no red-brown chest seen on this table; carrier + box + papers present |
| M-SB-06 | Square gold/black framed picture on dark chest/stand behind workbench left end | swr px 1120..1232, y 900..1148 (swr_E_bench_left.png); ac/ev px 2270..2350, y 955..1095 (ev_right.png) | none (merged by right-side.md into entrance_chest_table/box-on-stand discussion; here it is a separate box-on-stand) | 1 framed picture + 1 dark chest/stand |
| M-SB-07 | Straight leaning wooden ladder behind workbench right end + hanging chain | swr px 1075..1168, y 786..1160; chain px 1098..1124, y 850..960 (swr_E_bench_left.png) | ladder_right_b (A-frame, not this) | 2 rails, 4-5 rungs |
| M-SB-08 | Entrance-right leaning boards (3) and framed beige panel | swr px 2292..2412, y 798..1036 (swr_M_trunks_entrance.png) | frames_right (3 panels 0.8 x 0.18 x 1.25) | visible: 3 narrow boards + 1 framed beige panel + dark box behind |
| M-SB-09 | Black silver-trimmed flight case under resting cage + black aluminium-framed panel leaning on it | swr px 2438..2602, y 1042..1268; panel px 2400..2498, y 1054..1266 (swr_K_entrance2.png); ac/ev px 240..520, y 1000..1150 (ac_left.png) | birdcage_resting_right "on trunk_i"; frames_right | resting cage actually sits on the flight case, not on a leather trunk (plan says trunk_i z 0.88) |
| M-SB-10 | Wooden 2-drawer chest + wooden trunk + open red velvet-lined trunk + small tall leather trunk | swr px 2596..2720, y 1006..1402 (swr_N_far_right.png); ac/ev px 520..660, y 950..1145 (ac_left.png) | entrance_chest_table/entrance_chest_contents partially | 4 distinct pieces; drawer chest has 2 drawers with brass pulls |
| M-SB-11 | Second big brown leather trunk drawn side-by-side at entrance right | swr px 2296..2434, y 1024..1258 (swr_M_trunks_entrance.png) | trunk_h/i (2 stacked) | swr draws two rounded-lid trunks side by side on the floor, plus a stacked pair under the entrance shelf (SB-R-113/114) |
| M-SB-12 | Second iron weight on entrance post chain (disc + pear weight) | swr px 2185..2238, y 768..906 (swr_L_post_top.png) | post_chain_ring_right (one oval ring/weight 0.17 dia) | 1 flat disc weight 0.14 dia + 1 pear-shaped weight 0.16 tall below it |
| M-SB-13 | Pale tied sack/stone weight hanging below pulley rope | swr px 1890..1935, y 690..760 (swr_roof_R.png) | none (pulley_right lists block, ropes, hook only) | identity open (weight or sack) |
| M-SB-14 | Floor rope coil at crate tail + leather-strap-and-rope coil near cabinet foot | swr px 1552..1692, y 1300..1362; px 830..1125, y 1280..1362 (swr_R_benchfeet.png, swr_S_floor_clutter.png) | rope_coil_right / rope_floor_right | plan has one rope coil on crate top and one floor coil at cabinet; swr adds a tied floor coil at crate foot and a rope+strap tangle |
| M-SB-15 | Long black leather strap/belt coil on floor in swl right foreground near post base | swl px 2260..2695, y 1380..1468 (swl_T_fg_right.png) | none | ~1.8 m long braided strap looped on floor with iron ring/buckle |
| M-SB-16 | Tall carved wooden upright with urn finial behind levitation box (stage right) | swl px 2596..2642, y 775..1040 (swl_S_stage_right.png) | none | ~1.7 m tall post/pilaster with turned finial, standing on stage in front of curtain |
| M-SB-17 | Hanging chain with hook and padlock from a ceiling beam (left mid) | swl px 972..1000, y 525..746 (swl_roof_mid.png) | none (beam_rope_left/right are rope loops) | 14 links + hook + small padlock/weight |
| M-SB-18 | Wire coil / spring pile on prop table | swl px 1615..1668, y 1028..1052 (swl_frames_zoom.png) | none (left-side M15) | 8 wire rings stacked |
| M-SB-19 | Under-prop-table pieces: oil-can/jerrycan, dark trunk, rope-tied wooden crate, dark stave bin | swl px 1468..1600, y 1105..1250 (swl_underprop.png) | tub_left (different place and size; left-side M16) | 4 pieces; tub_left at (5.15,-7.35) has no support in swl |
| M-SB-20 | Box tower (6 boxes/trunks) + 3 leaning poles/rolls + curved bentwood bow left of prop table | swl px 1240..1418, y 930..1108 (swl_mid_ladders2.png) | none (left-side M9/M1/M2 partly) | 10 pieces total (SB-W-089..097) |
| M-SB-21 | Third short ladder + leaning framed board with blue label behind chair_left | swl px 1658..1702, y 930..1105; px 1765..1808, y 940..1105 (swl_ladders_zoom.png) | ladder_left only (left-side M11/M12) | 3 ladders lean together plus 1 framed board |
| M-SB-22 | Flat framed panel lying on floor near chairs | swl px 1618..1762, y 1148..1188 (swl_Q_poles_ladder2.png) | none | 1.0 x 0.3 m lying flat |
| M-SB-23 | Pale sack/weight + pulley block position | see M-SB-13; pulley px 1898..1938, y 622..760 maps to y ~5.0 | pulley_right y 2.95 | position conflict, see section 7 |
| M-SB-24 | 3 small leaning boards with paint tins / lantern bracket at swl right of prop table (x 1690..1710 etc.) — counted as second/third ladder above | - | - | merged into M-SB-21 |
| M-SB-25 | Door construction parts absent from S20: bottom kickboard strip with 2 recessed panels + 2 pull plates per door; 2 paper notes on left door, 1 note + handle on right door; brick segmental arches (2-row soldier voussoirs) over both doors; long gable beam above doors | vb px 1178..1318, y 996..1038; px 1408..1602, y 996..1038; arches px 1140..1352 and 1380..1604, y 728..792; beam y 628..662 (vb_M_doors_full.png) | S20 (says dark oak leaves with iron vertical strap and 3 horizontal bands; no brick arch, no bottom panels, no notes) | vb shows no iron straps/bands on the leaves at all; S20 hardware is unsupported by vb |
| M-SB-26 | Right door bright side gap / stalled leaf strip | vb px 1560..1600, y 785..1005 (vb_I_right_door.png) | S20 fixed/closed doors | 0.5 m wide bright strip with 3 bars: the right door is drawn partly open or with a glazed sidelight |
| M-SB-27 | Two oval silver dishes/trays on fortune table in vb; beads cluster and 3-leg crystal stand in ac/ev | vb px 252..386, y 1184..1246 (vb_A_left_table.png); ac/ev beads px 2430..2470, y 1290..1310 (ev_right.png) | table_beads_key (beads + key); tarot_cards | vb has 5 cards + 2 dishes (no beads/key seen); ac/ev have cards + beads; key not resolved |
| M-SB-28 | Extra resting cages in vb (on chest table and on flight case) + 2 hanging cages | vb px 212..308, y 946..1018; px 2484..2580, y 900..1038; px 2408..2500, y 700..792; px 1928..2052, y 752..872 (vb_L_rails.png, vb_D_caperack.png) | 3 hanging + 2 resting in plan | vb draws 4 cages all on the left-wall side (2 hanging, 2 resting) |
| M-SB-29 | Small table with box + dark trunk + strap beside cabinet in vb | vb px 1014..1106, y 994..1108; px 896..952, y 1140..1300 (vb_B_left_rolls_crate.png) | none (side_table / trunk_e?) | rearranged vb only |
| M-SB-30 | Large dark trunk with cloth + pale wooden box with brown trunk on top + tilted square box behind, left of prop table in vb | vb px 1742..1856, y 1104..1216; px 1658..1762, y 1075..1188; px 1668..1732, y 1030..1086 (vb_G_workbench.png) | none specific | rearranged vb positions; item types match crates/trunks in left bay |

### 7. Plan rows: missing specifics, approximations and conflicts

#### 7.1 Rows that are missing or too coarse (visible piece counts)

| plan row | plan count / wording | my view count (this inventory) | verdict |
| --- | --- | --- | --- |
| wall_shelf_right_a_contents | 6 generic boxes/cases | 8 pieces on entrance shelf (SB-R-105..112) + 7 visible on stage-end shelf (SB-R-038..044) | under-counted and one shelf missing |
| workbench_right_top_clutter | 10 generic items | 16+ separate pieces counted on bench top (SB-R-053..068) | aggregate only; needs child rows (right-side.md holds the 20-piece list) |
| workbench_right_lower_contents | 5 | 8 pieces (SB-R-069..076) | under-counted |
| vanishing_cabinet_curios | 8 | 20 pieces + brass wand (SB-R-010..028) | under-counted |
| hook_rail_chains_right_b_pieces | 6 chains, rings, padlocks | 6 hooks on 1 board: 1 empty + 6 assemblies (5 loaded hooks, hook 6 carries ring + 2 chains + 2 rings); parts: 4 chains on hooks 2-5 + 2 chains on hook 6, 5 rings, 4 flat iron weights, 2 chain tails | count of 6 assemblies matches; hook/part breakdown differs; plan's hang range z 1.6..2.4 matches px |
| post_chain_ring_right | chain 5 links to oval ring/weight 0.17 dia | hook + 5 links + disc weight 0.14 dia + link + pear weight 0.16 | one weight becomes two |
| birdcage_hanging_left_entrance / _mid / _right, resting / _right | 8 bars each | 12-16 front bars visible per cage (SB-W-036 14, SB-W-037 14, SB-W-132 12, SB-R-101 16, SB-R-124 16, SB-V-037 13, SB-V-091 16, SB-V-092 14) | bar count wrong (left-side notes 15-18 too) |
| frames_left_b | 3 panels 0.75 x 0.18 x 1.05 | 4 leaning panels (SB-W-085..088), heights 1.15-1.85 m; one is an open rung/stretcher frame | under-count and size |
| rolled_poles_left | 3 (0.15-0.2 dia x 2.2-2.4) | 2 full rolls + 1 partial in the bundle (SB-W-105..107) PLUS 3 poles/rolls on the box tower behind prop table (SB-W-096) | two clusters conflated |
| crate_left_2 | slatted crate 0.65 x 0.5 x 0.5 | strapped leather-covered chest 0.85 x 0.55 x 0.52 with 3 straps, 3 latches + rope coil (SB-W-098/099) | type and size wrong (left-side L-C2-01) |
| crate_right_1 | 0.65 x 0.5 x 0.5, rope coil on top | px 160 x 154 (~0.7-0.9 wide) + rope coil + tied floor rope coil (SB-R-098..100) | size understated, extra floor coil |
| side_table | table with red-brown chest with brass band, papers, book | table + 2 paper stacks + small labelled box + slatted wicker carrier with 2 wire handles; no red-brown chest seen (SB-R-029..033) | contents mismatch; book not confirmed |
| side_table_book | ledger on side table | not separable in swr (carrier/papers cover top) | unverified in side views |
| entrance_chest_table | "visible in back view"; merged set | visible in ac/ev at px 2487..2610, y 860..1040 as table + open dark chest (lid upright) (SB-C-025); in swr a second table with open chest appears behind bench (SB-R-086/087) | plan note "not in hero frame" contradicted by ac/ev crops; merge question stays |
| arch_lantern | black arch-top box, gold front, round ornament | black arch-top box with 4 panes + arched niche + centre column, flat rectangular grey base plate, no round ornament (SB-W-079); vb draws an arched glass/brass lantern (SB-V-055) | wording wrong; vb form conflicts |
| prop_table | 0.6 x 1.4 x 0.85 | top px 220 wide (0.60 x 0.85), 4 legs, items underneath (left-side B12) | size open blocker |
| ladder_left | 1 ladder, 7 rungs | 3 leaning ladders (SB-W-108..110) with 5, 4, 3 visible rungs; plus leaning board with blue label (SB-W-111) | count mismatch |
| ladder_right_b | A-frame near right workbench y 2.9 | swr shows a straight leaning ladder behind the bench (SB-R-081), not an A-frame; ac/ev show an A-frame at px 2389..2428 (~y 2.9) (SB-C-021) | picture conflict; A-frame position plan matches ac/ev |
| trunk_h/i | 2 stacked at (-6.1, 9.4), z .48/.40 | swr: 2 rounded-lid trunks side by side on floor (y ~8.8-9.6) + separate stacked pair under the entrance shelf (y ~7-8) (SB-R-113..114, 120..121) | arrangement conflict |
| birdcage_resting_right | on trunk_i top z 0.88 | rests on black/flight case top y 1042 px (SB-R-124); ac/ev left cage also on flight case (SB-C-011) | support conflict |
| frames_right | 3 panels 0.8 x 0.18 x 1.25 leaning wall | swr: 3 narrow boards + framed beige panel + dark box + black alu-framed panel leaning on flight case (SB-R-116..119, 123) | count/shape mismatch |
| trunk_g / trunk_d | leather trunks | swl matches (dark steam trunk + tall leather trunk); ac/ev show two large brown leather trunks side-by-side at left edge (SB-C-016) | partial conflict |
| crate_left_1, hatbox_left_entrance, chains_floor_left | 1 each | not visible in swl, swr, vb or the ac/ev side crops (left-side B15) | unsupported by these views |
| gold/silver dishes on fortune table, beads | table_beads_key mentions beads + key; cards 9 | vb shows 5 cards + 2 oval metal dishes; ac/ev show cards + a red-brown bead cluster; key not resolved (SB-V-029..034, SB-C-027) | dishes missing; card count differs by view |
| cup/stand on diamond box, red bowl, open flat case | not listed (right-side.md notes them) | not visible in swl (box shown without top cylinder; legs plain); swl shows strap with floor coil (SB-W-127) | conflict between views |

#### 7.2 Placement contradictions against the plan (base frame)

| item | plan base position | my measurement / mapping | verdict |
| --- | --- | --- | --- |
| floor_lantern | (-6.05, 2.95, 0) beside post y=2.8 | swr px 2174..2246, y 1146..1290 at the foot of the post carrying post_chain_ring_right, mapped y 7.8..8.5 (post y 8.4); post y=2.8 is at px ~1930 in swr and has no lantern at its foot | CONFLICT: lantern belongs to entrance post y=8.4, not y=2.8 |
| hoops | hoop_right (-6.9, 4.1, 1.55); hoop_entrance (-6.9, 10.3, 2.15) | swr hoop at px 1262..1410 -> mapped y -1.0..0.4 (plan y 4.1 gives px 1793, where the roll bundle is); no hoop at px 2432 (plan y 10.3) - that px is the chain rail; hoop_entrance absent in swr | CONFLICT on both y values; swr suggests hoop at y ~0-1 (above bench) and no entrance hoop |
| wall_shelf_right_a | (-6.985, -4.4, 0) "swr right third, behind cabinet/side table area" | swr stage-end shelf px 252..452 -> mapped y -7.7..-5.8 (behind side table); entrance-end shelf px 2128..2205 -> mapped y 7.4..8.0 (behind post y=8.4: y 8.4 is at px 2222) | plan y -4.4 matches neither; cites "right third" which is the entrance shelf at y ~7.7 |
| vanishing_cabinet | (-6.35, -5.6, 0) | swr px 545..858 -> mapped y -7.7..-6.4; cabinet front corner right edge px 858 is 0.36 m from post y=-8.4 (px 500)*; plan -6.1..-5.1 | offset ~1.3-1.6 m stage-ward in swr mapped frame; camera fit uncertainty +/-0.8 m |
| side_table | (-6.55, -9.0, 0) | swr px 0..410 -> mapped y < -8.4 (stage side of post y=-8.4), consistent with plan; px left end cut | compatible |
| pulley_right | (-5.3, 2.95, 3.0) | swr px 1898..1938 -> mapped y 5.1; hangs over the roll bundle right half | conflict ~2.1 m in swr map; planar ambiguity |
| birdcage_hanging_right | (-4.8, 2.38, 4.69) | swr px 1608..1700 -> mapped y 2.3..2.8 | compatible |
| backdrops_bundle | (-4.65, 4.2, 0) base; roll span y 2.08..2.93 | swr rolls px 1700..2060 -> mapped y 3.2..6.7 | plan's own row inconsistent (centre y 4.2 vs span 2.08-2.93); swr spread ~3.5 m wide |
| crate_right_1 | (-2.8, 4.8, 0) room side of rolls (conflict table says -4.15, 2.05) | swr px 1598..1758 -> mapped y 2.2..3.8, drawn on the stage side (left) of the roll bundle; swr cannot give x_base because painting is non-projective | plan text says room side; swr draws it left of rolls; plan note -4.15,2.05 fits swr y range 2.2-3.8 best |
| entrance trunks | trunk_h/i (-6.1, 9.4) | swr side-by-side pair px 2296..2434 -> mapped y 8.8..9.6; pair under shelf px 2078..2194 -> mapped y 6.8..8.0 | y of main pair compatible; arrangement differs |
| frames_right | (-6.825, 11.2, 0) | swr boards/panel px 2292..2412 -> mapped y 8.7..10.0; alu-framed panel px 2400..2498 -> y 9.8..10.7 | ~1-2 m entrance-ward in swr map |
| chain/hook rail | hooks_wall_right (-6.88, 8.9, 2.0) 0.5 x 0.05 x 0.8; chains_right_b (-6.92, 8.8, 1.7) 1.3 x 0.06 x 0.85 | swr single board px 2448..2636 -> mapped y 10.5..12.4, 6 hooks | ~1.6-3 m entrance-ward; one board vs two rails; board longer (px 188 -> ~1.5 m at post scale) |
| left wall rails (swl) | chains_left (6.92, 4.3, 1.9) + hooks_wall_left (6.88, 5.2, 1.95) | swl single board px 355..815, y 848..877; 8 hooks/8 assemblies; ac/ev entrance rail px 0..205 on one board | one continuous board with 8 hooks; plan's two rails/10 pieces not visible as such |
| shelf left_a / left_b naming | left_a y 1.6; left_b y 6.8 | hero projection: shelf_a projects px ~385 (visible shelf in ac/ev at px 250..433); shelf_b projects off-frame (-381); swl shows a shelf at frame left px 0..228 (shelf_b type) | plan/ac naming mismatch (left-side.md section 5.3) |
| door arch / pier | S20 leaf 1.716 final, centre +/-1.092 final, pier 0.6 base, semicircular head r 0.858 | vb door openings 147 px and 200 px, pier 80 px; at 77 px/m vertical: 1.9, 2.6, 1.04 m; arch rise 48-50 px vs half-span 106-112 px (rise/half-span 0.44 = segmental) | vb inconsistent internally (door widths differ 36%); arch not semicircular; pier ~0.9-1.0 m vs plan 0.6 base |
| stage steps | S17 left flight x final +1.131..+1.911, 2 treads, 3 risers | swl px block 2025..2140 = 115 px; fitted camera puts corners at (1.911,-9.0) and (1.131,-9.0) within 16 px | compatible |
| crate_stage_left | (3.35, -10.0, 0.55) on stage | swl px 1985..2035 on stage top front-left corner | compatible |
| post_rope_left_stage y -8.4 | (4.59, -8.4, 1.55) | swl px 1850..1885 on post px 1852..1898 | compatible |
| post_rope_right_b on post y=-8.4 | (-4.59, -8.4, 1.55) | swr px 470..524 on post px 455..563 | compatible |
| side_table_book / entrance_chest_contents | papers, ledger, 3 contents | swr/ac/ev see papers, small box, wicker carrier, open chest with fittings; ledger and 3 contents not separable | open |

#### 7.3 Approximated or vague wording still in the plan for my rows
- "boxes, bottles, jars, cups" (workbench clusters), "boxes/cases, dark wood and teal tones" (shelf contents), "brass and glass curios" (cabinet): every piece has a pixel box and parts in sections 2-5 above; these rows are not yet expanded to child rows.
- "2-3 trunks/suitcase", "1.84 m / 0.48-0.5" etc. in right-side.md and plan; exact boxes in my sections 3-4.
- S20 "iron vertical strap and 3 horizontal bands": not visible in vb (see M-SB-25); keep open conflict.
- "frames_left_b 0.75 x 0.18 x 1.05", "ladder_left 7 rungs", "hatbox_left_entrance 0.36 x 0.36 x 0.28 at (5.5, 6.2)" are unsupported or contradicted (section 7.1).

### 8. View conflicts between pictures (not averaged away)

| # | conflict | pictures | governing choice recorded |
| --- | --- | --- | --- |
| X-SB-1 | vb is not a literal reverse view: foreground clusters of both walls are drawn near the camera, scale is non-uniform (77 vs 117 px/m at the door wall), the two door openings differ 147 vs 200 px, and the capes/benches/shelf cluster order is reversed in depth | vb vs swl/swr/ac/ev | use vb for doors, gable, entrance wall beam, brick arches, door hardware, and item presence; positions never from vb |
| X-SB-2 | Door surface: vb shows plain plank leaves with centre stiles, bottom kickboard strips with 2 recessed panels and pull plates, paper notes, and a bright open/glazed 0.5 m strip on the right door; S20 says dark oak leaves with iron vertical strap and 3 horizontal bands, fixed/closed | vb vs plan S20 | vb is the only picture of the entrance wall; record S20 hardware as unsupported and the open strip as a conflict; no other view contradicts vb because no other view shows the doors |
| X-SB-3 | floor_lantern: at the foot of entrance post y=8.4 in swr; plan places it at post y=2.8; not visible in ac/ev (ev shows no warm point there) | swr vs plan/ac/ev | swr governs (only picture that shows it; unambiguous px 2174..2246 at post with chain/weights) |
| X-SB-4 | Number of right-wall steel shelves: swr shows two (stage-end behind side table; entrance-end behind post y=8.4); plan has one wall_shelf_right_a; ac/ev show the entrance-side one behind the bench/rolls | swr, ac/ev vs plan | two shelves stand; the plan's y -4.4 fits neither |
| X-SB-5 | Resting birdcage support: swl shows the left resting cage on the dark steam trunk (trunk_g top z 0.95); ac/ev show the left resting cage on a black silver-trimmed flight case; swr shows the right resting cage on a black/silver flight case instead of trunk_i | swl vs ac/ev/swr vs plan | flight case present in ac/ev/swr and swl; plan support (trunk_g for left is consistent with swl, trunk_i for right unsupported) |
| X-SB-6 | Cape rack garments 4 in swl/ac/ev, 3 in vb; plan lists 2 capes + 1 robe | swl/ac/ev vs vb vs plan | 4 garments (left-side M20) |
| X-SB-7 | arch_lantern form: swl/ac/ev black arch-top box with 4 gold tracery panes + arched niche on flat grey base plate; vb a tall round-arched glass/brass lantern | swl/ev vs vb | swl/ev form (both show box) |
| X-SB-8 | Backdrops roll count: swr 8 rolls; vb 5 full + 1 partial; ac/ev 5-6 visible; plan 5 wall-side + 3 room-side = 8 | swr vs others | 8 total in swr; VB/ac/ev occlude rolls |
| X-SB-9 | Fortune table set: vb 5 cards + 2 oval silver dishes, 2 candlesticks visible, 4-leg crystal stand; ac/ev 3 candlesticks, 5 cards + stack, bead cluster, 3-leg crystal stand, no dishes | vb vs ac/ev | ac/ev (hero family) governs table items; vb dishes are extra items only vb draws |
| X-SB-10 | Right entrance trunks: swr draws 2 rounded-lid trunks side-by-side + stacked pair under shelf + flight case + drawer chest + wooden trunk + red-lined open trunk + small tall leather trunk; plan has trunk_h/i stacked 2 + suitcase_b + crate_right_2 + frames_right | swr vs plan | swr is the only near view of the right entrance; record the listed pieces; suitcase_b (0.62 x 0.4 x 0.2 lying) does not match any drawn piece cleanly (small tall trunk px 46+ x 126) |
| X-SB-11 | Left entrance wall rail: 8 hooks on one board in swl/ac/ev; plan splits into chains_left (6) + hooks_wall_left (4) = 10 pieces | swl/ac/ev vs plan | one board, 8 hooks, 8 assemblies |
| X-SB-12 | Right wall hook rail: one board with 6 hooks in swr (1 empty + 5 loaded; 6 assemblies, 4 flat weights, 5 rings); plan splits into chains_right_b (6 chains/padlocks) + hooks_wall_right (4 hooks) | swr vs plan | one board, 6 hooks, 6 assemblies |
| X-SB-13 | Hoop on right wall: swr shows one double-band hoop above the bench/left of workbench (mapped y ~-0.3..0.4); ac/ev show double-band hoop near y ~4-5; plan has hoop_right (y 4.1) + hoop_entrance (y 10.3); vb shows a hoop? none clear on right wall, a multi-band hoop? not visible | swr vs ac/ev vs plan | hoop right = double band; entrance hoop absent in swr; keep plan conflict open |
| X-SB-14 | Left wall ladders: swl 3 leaning ladders near prop table; swr 1 leaning straight ladder behind bench; ac/ev 1 A-frame right mid; vb 1 A-frame beside doors; plan ladder_left + 2 A-frames | all | record each view's pieces; plan under-counts swl |
| X-SB-15 | Left bench top items differ between swl build (large red-brown chest, crimson open case, grey kettle, brass cube, chain heap) and vb build (grey canister, iron pot, red leather box + wood box, chains) | swl vs vb | swl view is nearer; left-side.md holds both lists |
| X-SB-16 | Cabinet position: swr maps y -7.7..-6.4; plan -6.1..-5.1; ac/ev only its right edge enters the frame at px ~2000 (hero projection of plan pos is px 1911) | swr vs hero projection | keep plan y with open +/-1.5 m flag |
| X-SB-17 | Pulley position: swr px maps y ~5.0; plan y 2.95 | swr vs plan | swr is the only picture of the pulley; record conflict |
| X-SB-18 | Pillar bracket lantern: swl shows unlit lantern on brick above shelf left_a (px 902..940, y 765..832); ev shows lit lantern on bracket on post y=2.8 | swl vs ev | plan keeps post lantern; swl wall position recorded (row 237) |

### 9. Unmeasurable blockers (open rows; values not guessed)

| id | blocker | why it stays open | what would close it |
| --- | --- | --- | --- |
| B-SB-01 | Metric world positions of swr floor and wall items | swr fails a pinhole fit (RMS 60-114 px; post spacing 862 vs 290 px for equal bays; two of four floor posts absent; mid "post" is a wall strut ending at brick top). The linear wall map is anchored on two posts only (+/-0.8 m in y, +/-0.5 m in x_base) | owner call on a single camera model for swr, or per-item placement rule closing the gap to the plan anchors |
| B-SB-02 | Any base-frame position from vb | painted reverse view with non-uniform scale (vertical 77 px/m vs horizontal 117 px/m at the door wall; door openings 147 vs 200 px) and rearranged foreground clusters | never convert vb positions; use vb only for item identity/count and door/gable parts |
| B-SB-03 | swl near-floor coordinates and near-prop heights | fitted camera RMS 23 px on structure; middle post y=-2.8 residual 180 px; floor back-projection gave 1-2 m x errors for bench/cape pixels; vertical scale +5-6% low on post bracket | calibrated multi-view bundle or owner-accepted plan coordinates for the left cluster |
| B-SB-04 | Exact sides/bases of items hidden behind other pieces: bases of entrance leaning boards (behind trunks), foot of post y=-8.4, bottom of trunk_d and shelf_b level 4, 4th cape rack foot, cabinet shelf right ends behind stile, under-table contents in swr | occluded in every view | close-up or 3D rule |
| B-SB-05 | Exact chain link counts and birdcage bar counts | links merge below 2720 px on long drapes (5-9 links read per chain; bench drapes 22-28 visible); rear half of every cage hidden; front bars counted 12-16 per cage | model rule: front count x diameter, or a higher-res crop |
| B-SB-06 | Cabinet curios exact identity (which pieces are boxes, clocks, bottles, cards) | glass reflections and dark velvet interior; smallest items 12-24 px | right-side.md cabinet crop; owner identity call for 3-4 ambiguous items (glass object, figurine, red box) |
| B-SB-07 | Frame-edge cut pieces: swl left (shelf_b left half, start of wall board, trunk stack), swl right (post, red-lined trunk cut, drawer chest cut, foreground post base), swr right (red-lined trunk, wooden chest, small leather trunk, hook board end), vb bottom (suitcase SB-V-103, stack bottom, fortune table bottom) | pieces cross the 2720 x 1530 frame | wider-crop concepts or accept partial rows |
| B-SB-08 | Text on door notes/labels, box labels, arch lantern centre column, trunk stencils | glyphs 8-20 px high, not legible at 2720 px | owner text decision or drop (no readable text at camera, plan section 7) |
| B-SB-09 | Backdrops roll count/order ambiguity (roll 3 narrow grey vs roll 8 dark olive; base contacts) | rolls overlap tightly; roll 3 and roll 8 are mostly hidden; bases hidden behind crate | one extra side crop or accept 8 with 2 partial |
| B-SB-10 | Pale hanging object below pulley (sack, stone weight or lamp base) | 45 x 70 px blurry grey shape behind roll tops in swr | closer crop / owner call |
| B-SB-11 | hatbox_left_entrance, chains_floor_left, crate_left_1 | not visible in swl, swr, vb or the ac/ev side crops; nearest similar piece is the round banded box under the right side table (SB-R-034), on the opposite wall | confirm from another view or drop as picture-unsupported (left-side B15) |
| B-SB-12 | Dark brick recess behind post y=-8.4 in swl (px 1898..2050, y 900..1040) | lower/left edge occluded by post, chair, crate; arch top visible | plan S21 gives 1.5 x 2.9 y=-11.2; px confirms a dark arched recess exists on left wall stage flank |
| B-SB-13 | Stage-right carved upright (M-SB-16) exact base and depth | base hidden behind sideboard/curtain/table; only shaft and finial above z~1.0 visible | no other view shows it; position derived from stage-right corner only |
| B-SB-14 | door_lantern_left/right and hoop_entrance presence | absent from vb and swr (both only pictures that would show them); plan marks them inferred from lighting-plan, not pictures | owner-plan decision; leave inferred, not "seen" |
| B-SB-15 | swr side table's book/ledger and entrance chest contents | top clutter hides flat surfaces; open chest interior dark | right-side.md/gh crops; not separable in swr |
| B-SB-16 | Exact size of crate_right_1 (px 306 x 176 in vb vs 160 x 154 in swr) and of entrance leather trunks | painted scale inconsistency between views; no common ruler at that depth | designate governing view (swr) and set exact builder size from plan/right-side.md |

### 10. Provenance

- Hard rules read: `/Users/ram/dev/3d-objects-textures-aaa-skill/3d-objects-textures-aaa/references/scene-plan.md` lines 21-50.
- Plan read: `/Users/ram/dev/tandoor/local/concepts/warehouse/scene-plan.md` (grew from 765 to 1365 lines while this reader worked: sections 1-9 and appended left-side expansions/missing lists read; line citations above refer to the 1365-line file at 14:45).
- Layout read: `/Users/ram/dev/tandoor/local/warehouse/layout.json` (107 items, hall.x_scale 0.78, cameras).
- Camera tools written for this reader: `/Users/ram/dev/tandoor/local/warehouse/exact-inventory/fitcam.py` (pinhole projection + bounded least-squares fit), `backproj.py` (ray/plane back-projection), `crop_grid.py` (ruler crops).
- Crops: `/Users/ram/dev/tandoor/local/warehouse/exact-inventory/crops-side-back/` (overviews `*_overview.png`; section crops swl_A..U, swr_A..V, vb_A..M, ac_left/right, ev_left/right, plus single-item zoom crops named in each row).
- Overlap files read for cross-check: `left-side.md`, `right-side.md` (same folder).
- No edits were made to the plan, layout, builder or renders.

## Exact child inventory: stage and centre

### 0. Frame mapping and scale anchors

- Hero family (gh, ac, ev): same framing. Picture x 1360 is the stage centre line; screen left is world +x (plan frame), screen right is world -x.
- Hero vertical anchor: stage front height 0.55 m = 59 px (stage lip y 963 to floor line y 1022 at stage front) gives 107.3 px/m at the stage front plane. Step risers 19 to 20 px per 0.1833 m give 104 to 109 px/m, consistent.
- Perspective: using the plan's concept-camera recovery (camera y +12.5, stage-front distance 22.1 m) the horizontal/vertical px/m are 101 at armchair/sideboard depth (y -11.0 to -11.3), 91 at the back curtain plane (y -13.7), 244 at the left post y 2.8, 190 at the right workbench. If instead the curtain height is fixed at the plan's 2.75 m, the curtain plane reads 86.2 px/m. Both scales are given where they change the reading; the two give curtain height 2.62 to 2.75 m and tie-back z 1.48 to 1.52 m.
- Foreground fortune table scale cannot be anchored (table diameter not measured); its positions and sizes are recorded in pixels and marked `open blocker` for metres.
- View-back scale: door opening width 168 px = plan final 1.716 m gives 97.9 px/m at the entrance wall; brick course pitch 8 to 9 px = 0.082 to 0.092 m agrees with real brick.
- Stage front plane: stage spans px 1052 to 1668 wide (616 px = 5.74 m). Stage left corner is occluded by the ladder and props in the hero pictures (exact corner px `open blocker`).
- Camera X for vb: image centre 1360; doors midpoint 1370 (10 px right of centre).

---

### 1. Child-row inventory

#### 1.1 Stage platform, steps, stage-top chest (`STG`)

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STG-01 | STG | stage platform body and deck | 1 | hero px x 1052 to 1668, front lip y 963, skirt floor y 1022; world y -13.85 to -9.6, z 0 to 0.55 | 616 px = 5.74 m wide; 59 px = 0.55 m high; depth plan 4.25 m (not visible) | vertical front face, deck horizontal | base on floor z 0; back against curtain plane | worn dark-brown timber boards; deck top with rounded front nosing board; skirt vertical tongue-and-groove boards | rg_gh_stage, gh_floor_stagefront, swl_stage_skirt, ev_stage_deck | pixel scan of lip y 963 and floor line y 1022; height anchor 0.55 m |
| STG-02 | STG-01 | stage front nosing strip (rounded lip board) | 1 | full stage front, y 958 to 966 at front edge | 616 px long = 5.74 m; 8 px = 0.075 m wide face | horizontal, rounded over front edge | fixed on deck front edge | lighter worn wood, scuffed centre | gh_floor_stagefront, rg_gh_stage | ruler overlay y 958 to 966 |
| STG-03 | STG-01 | skirt top rail board | 1 | y 967 to 976 (hero), x 1052 to 1668 | 616 px x 9 px = 5.74 m x 0.084 m | horizontal | nailed/tenoned under nosing, over skirt boards | darker stained timber, worn top edge | rg_gh_stage, swl_stage_skirt | ruler overlay y 967 to 976 |
| STG-04 | STG-01 | skirt vertical boards | 50 (derived); 24 visible between flights | seams between flights at pixels from 1216 to 1500; pitch 12 to 13 px | pitch 12 to 13 px = 0.112 to 0.121 m per board; height y 976 to 1019 = 43 px = 0.40 m | vertical, edges butt-jointed | top under STG-03, bottom on floor line y 1019 to 1022 | stained brown timber, darker streaks, worn lower edge | gh_floor_stagefront, swl_stage_skirt, rg_stepL | counted seam pitch along y 982 to 1014: 24 boards between flights at 1214 to 1507; total derived 5.74 m / 0.115 m = 49.9, recorded 50 |
| STG-05 | STG-01 | left stair flight (world +x) | 1 | px x 1113 to 1215; world x +1.35 to +2.30 m (derived at 107.3 px/m) | width 101 px = 0.94 m; plan final width 0.78 m | rises toward stage along -y | abuts stage front face; bottom riser on floor; no cheek blocks, right side face of top block visible as thin strip at x 1214 to 1215 | same worn timber; top tread and lower tread with lighter worn nosings; two side faces plain | rg_stepL, rg_gh_stage | ruler overlay; corners x 1113/1215, y 987/1006/1022 |
| STG-05a | STG-05 | left flight upper tread | 1 | px x 1116 to 1214, front nose y 986 to 988 | 98 px = 0.91 m wide; visible tread depth 6 to 8 px foreshortened (0.10 to 0.12 m visible of 0.30 m plan) | horizontal | on upper riser; back edge meets stage front face under lip at y 980 to 983 | worn wood, rounded nosing, lighter scuffs at centre | rg_stepL | ruler overlay |
| STG-05b | STG-05 | left flight lower tread | 1 | px x 1113 to 1215, front nose y 1005 to 1007 | 102 px = 0.95 m wide | horizontal | on lower riser; back edge against upper riser | worn wood, rounded nosing | rg_stepL | ruler overlay |
| STG-05c | STG-05 | left flight upper riser | 1 | y 987 to 1005, x 1116 to 1214 | 19 px = 0.177 m high (plan 0.1833) | vertical | under STG-05a nose, behind STG-05b tread | dark stained timber board | rg_stepL | ruler overlay |
| STG-05d | STG-05 | left flight middle riser | 1 | y 1006 to 1021 at left of tread, x 1113 to 1215 | 16 to 17 px visible = 0.15 to 0.16 m (foreshortened lower edge partly hidden by floor light) | vertical | under STG-05b nose, on floor | dark stained timber | rg_stepL | ruler overlay |
| STG-05e | STG-05 | left flight bottom riser edge | 1 | floor contact line y 1021 to 1022, x 1113 to 1215 | contact line 102 px | vertical | bottom edge on floor z 0 | dark timber meets worn floor boards | rg_stepL | ruler overlay |
| STG-06 | STG-01 | right stair flight (world -x), mirror of STG-05 | 1 | px x 1505 to 1604; world x -1.35 to -2.30 m (derived) | width 99 px = 0.92 m; plan final 0.78 m | rises toward stage along -y | abuts stage front face; no cheek blocks | same timber, same 2 treads and 3 risers; worn nosings | rg_gh_stage, ev_stage_deck, swl_stage_deck | ruler overlay of rg_gh_stage: x 1505 to 1604, treads at y 987 and 1006, floor 1022 |
| STG-06a | STG-06 | right flight upper tread and riser | 1 | x 1506 to 1604, nose y 986 to 988, riser to y 1005 | 98 px wide; riser 19 px | horizontal tread, vertical riser | as STG-05a/c | worn timber | rg_gh_stage, gh_floor_stagefront | ruler overlay |
| STG-06b | STG-06 | right flight lower tread and riser | 1 | x 1505 to 1604, nose y 1005 to 1007, floor 1022 | 99 px wide; riser 16 px visible | horizontal tread, vertical riser | as STG-05b/d | worn timber | rg_gh_stage, gh_floor_stagefront | ruler overlay |
| STG-07 | STG-01 | stage deck boards | board count `open blocker` | visible strip y 940 to 958 | plank seams not resolvable at hero scale; front nosing seam line parallel to front edge 10 px behind lip | run along x (parallel to front edge) or along y: not resolvable, `open blocker` | on deck frame | darker scuffed boards, lighter wear strip along centre front (ev pool highlights it) | ev_stage_deck, swl_stage_deck | visual crop; seam contrast too low for exact count |
| STG-08 | STG | stage-top chest (`crate_stage_left`) | 1 | hero px x 1050 to 1098, y 902 to 953; world x centre +2.87 m (derived at 99 px/m), front base 1.4 m behind stage front lip (derived at 7.07 px/m depth); swl px x 2005 to 2070 | 47 px wide = 0.47 m (hero), 65 px = 0.51 m (swl at 126 px/m); height 52 px = 0.52 m; plan size 0.65 x 0.45 x 0.50 | box faces +y; yaw 12 deg (plan) not readable from hero; left side flush with stage left corner in hero px | base on stage deck z 0.55; behind left drape tail? no, in front of left drape at front-left corner | dark grey-green/black painted timber chest | rg_chest, gh_stage_bright, swl_stage_right, rg_swl_furniture | ruler overlay x 1050/1098, y 902/953; swl ruler x 2005/2070 |
| STG-08a | STG-08 | chest front face, painted, with faded stencil | 1 | face x 1050 to 1094, y 908 to 953 | 44 px x 45 px = 0.43 m x 0.45 m | faces +y | part of STG-08 | dark grey-green paint, worn pale patches, illegible pale stencil marks in three lines (reading not possible) | rg_chest, swl_stage_right | ruler overlay |
| STG-08b | STG-08 | chest top/lid with pale worn strip and curved handle | 1 | top edge y 902 to 908; pale strip across top | 47 px wide; 6 px top band | horizontal | on chest body | dark painted lid with pale worn/light strip along top edge; one pale curved carry handle/latch shape on top at x 1066 to 1079, y 899 to 902 (derived 0.13 m wide) | rg_chest | ruler overlay and brightened crop |
| STG-08c | STG-08 | pale metal corner straps on right vertical edge | 3 pieces (top corner bracket, bottom corner bracket, vertical strap with rivets) | right edge x 1088 to 1098, y 903 to 953 | strap 4 to 6 px = 0.05 m wide; brackets 10 px | vertical | fixed on chest right front corner | pale cream/silver worn metal, riveted | rg_chest, swl_stage_right | zoom crop |
| STG-08d | STG-08 | pale metal edge trim on top-left edge | 1 | left top edge x 1051 to 1058, y 903 to 908 | 7 px | horizontal edge | fixed on lid left edge | pale worn metal/wood edge | rg_chest | zoom crop |

#### 1.2 Curtain rail, back curtain, side drapes, tie-backs (`CUR`)

Pleat facts measured on gh; identical geometry in ac and ev (no pleat change seen in the three hero pictures; swl confirms the left drape and rail from the side).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CUR-01 | CUR | upper curtain rail (rod carrying side drapes) | 1 | hero y 668 to 673 (centre 670.5), x 1087 to 1631 | 544 px = 6.0 m at 91 px/m; 5 px dia = 0.055 m | horizontal along x | bracket ends on CUR-03/CUR-04; side drapes hang by rings CUR-11/CUR-21 | dark blackened iron rod, slightly glossy | gh_rail_left_hi, gh_rail_right_hi, ruler_leftdrape_top, ruler_rightdrape_top | pixel profile at x 1220/1300/1400 dips y 670 to 671; end px from rail crops |
| CUR-02 | CUR | lower curtain rail (thin rod carrying back curtain) | 1 | hero y 695 to 699 (centre 697), visible x 1160 to 1610, hidden behind side drapes at both ends | 450 px visible; 3 to 4 px dia = 0.04 m | horizontal along x | ends at CUR-03/CUR-04 or wall pier behind drapes (`open blocker` exact end fixing) | thin dark iron rod | gh_rail_left_hi, gh_scallop_trim, gh_drape_left_hi | pixel profile dips y 697 to 698 at x 1220/1300; ruler crops |
| CUR-03 | CUR | left rail end standard (vertical iron bar) | 1 | hero x 1086 to 1093, y 668 to 952 (stage floor level) | 7 px wide = 0.077 m; length 284 px = 3.12 m at 91 px/m | vertical | top carries rail end CUR-01; stands against left brick pier, foot at stage floor level | dark iron bar/pipe with mottled surface | gh_drape_left_hi, gh_rain_left_hi, swl_stage_right | high-zoom crop; extends full height along brick pier |
| CUR-04 | CUR | right rail end standard | 1 | hero x 1627 to 1634, y 668 to 952 (stage floor level) | 7 px wide; 284 px long | vertical | as CUR-03 at right pier | dark iron bar/pipe | gh_drape_right_hi, gh_rail_right_hi | high-zoom crop |
| CUR-05 | CUR | centre vertical strap above rail | 1 | hero x 1359 to 1365, y 630 to 698 | 6 px wide; 68 px long | vertical | on brick/gable centre behind rail | dark iron strap with small bolts | gh_heading, gh_backcurtain_full_ruler | zoom crop |
| CUR-06 | CUR | pale scalloped lace trim band along back curtain heading | 1 continuous band | hero y 697 to 704, x 1204 to 1516 exposed (continues behind drapes) | height 7 px = 0.077 m; scallop pitch `open blocker` (profile crossings unreliable: 19 threshold crossings across 311 px) | horizontal, hangs under CUR-02, top of back curtain | fixed to curtain top | pale grey/cream lace/trim with scalloped lower edge and tiny eyelet holes; NOT red velvet, NOT a swag valance | gh_scallop_trim, gh_backcurtain_full_ruler, ev_stage_bright | zoom crop; profile scan rejected as blocker |
| CUR-07 | CUR | back curtain cloth panel | 1 | hero cloth top y 703, bottom hem y 940, exposed width x 1204 to 1516; whole cloth hidden behind drapes outside that | exposed 312 px = 3.43 m at 91 px/m; full cloth width from rail span 542 px = 5.96 m (derived, vs plan 5.577); height 237 px = 2.60 m at 91 px/m or 2.75 m at 86.2 px/m | vertical, hangs in folds | top gathered and hooked to CUR-02; bottom hem on stage deck z 0.55 | deep crimson velvet; worn darker lower folds; lighter sheen on ridges | gh_backcurtain_full_ruler, gh_backcurtain_hi, ev_stage_bright | ruler crop; 86.2 px/m alternate from plan curtain height 2.75 m |
| CUR-08 | CUR-07 | back curtain pinch gathers at heading (top tucks) | 12 visible on exposed span | px 1216, 1248, 1275, 1303, 1317, 1345, 1360, 1391, 1415, 1448, 1472, 1496 | spacing 14 to 32 px, dominant 24 to 32 px (derived 0.26 to 0.35 m per gather) | vertical pulls at rod | fabric hooked at CUR-02 | crimson velvet tucks, pale trim dips between | rg_bc1, rg_bc2, rg_bc3 | ruler-overlay crops at 11x; each tuck read individually |
| CUR-09 | CUR-07 | back curtain fold ridges at mid height | 24 visible on exposed span at y 780 to 860; full-cloth total `open blocker` (hidden behind side drapes) | ridge pitch 12 to 13 px (0.13 to 0.14 m at 91 px/m) | vertical folds | in cloth CUR-07 | velvet ridges and shadow valleys; plan claims 30 pleats, not matched by visible 12 gathers | gh_backcurtain_full_ruler, gh_backcurt_L, gh_backcurt_R | visual fold count on 2.8x ruler crop; profile peak detection noisy and rejected |
| CUR-10 | CUR-07 | centre pull cord / weighted cord hank | 1 | hero x 1354 to 1356, hangs from trim y 700 to 716 | 2 px wide; 16 px long = 0.18 m | vertical | hangs from heading/trim at centre seam | pale grey cord with small knotted end | gh_scallop_trim, gh_backcurtain_hi, ev_hl_centre_anchor | zoom crop; visible in gh, ac, ev |
| CUR-11 | CUR-01 | left drape hanging rings/loops on upper rod | 9 visible (10th at edge `open blocker`) | x 1089 to 1201 along y 672 to 678, pitch 11 to 12 px | ring 4 to 5 px = 0.05 m tall | vertical loops | over CUR-01, hold left drape top | dark iron rings/hooks | ruler_leftdrape_top, gh_drape_left_hi | zoom crop count at 7x |
| CUR-12 | CUR | left side drape (world +x) | 1 | top x 1088 to 1201, y 678; swept to tie at (1139, 856); tail below tie to y 952 | top gathered width 113 px = 1.24 m at 91 px/m; height y 678 to 952; plan 0.6 m wide and height 3.0 m, not matched in width | hangs vertical, pulled inward to tie-back at lower 1/3 | top on CUR-11/CUR-01; tied by CUR-14; tail hangs free to stage deck; overlaps back curtain left edge | deep crimson velvet, 7 to 9 folds at top; darker dust low | gh_drape_left_hi, ruler_leftdrape_top, gh_curtain_left, swl_stage_right | 7x zoom with ruler; tie point read from crop |
| CUR-13 | CUR-12 | left drape top gather folds | 8 visible | across x 1088 to 1201 at y 680 to 760 | fold pitch 12 to 15 px | vertical | part of CUR-12 | crimson velvet folds with sheen | ruler_leftdrape_top, gh_drape_left_hi | zoom crop count |
| CUR-14 | CUR-12 | left tie-back cord, knot and tassel | 1 set | cord from anchor (1089, 822) to tie (1139, 856); tassel from tie y 858 to 897 | cord 2 px thick = 0.022 m; cord run 61 px = 0.67 m; tassel head 20 px long, skirt to y 897 (total tassel 39 px = 0.43 m); tie z = 0.55 + 84/91 = 1.47 m (or 1.52 m at 86.2 px/m); plan tie z 1.72 | cord slopes down-inward 34 deg below horizontal; tassel hangs vertical | cord anchored to CUR-03 at (1089, 822); wraps drape at tie point; tassel hangs free against drape tail | gold twisted cord; tassel with gold bullion head and cream-gold skirt | gh_drape_left_hi, gh_curtain_left, swl_drape_tassel (mis-crop) | 7x zoom and ruler reads |
| CUR-15 | CUR-12 | left drape tail below tie-back | 1 | hangs from tie (1139, 856) down to hem y 952, x 1103 to 1150 | tail width at hem 47 px = 0.52 m; length 96 px | vertical gathered tail | hangs free from tie; hem on stage deck | crimson velvet, 3 folds, dark dust at hem | gh_drape_left_hi, gh_stage_wide | zoom crop |
| CUR-16 | CUR-12 | left drape hem folds | 1 (hem) | y 950 to 953, x 1082 to 1150 | hem length 68 px = 0.75 m | horizontal | on stage deck z 0.55 | velvet hem, dusty dark | gh_curtain_left, gh_stage_bright | zoom crop |
| CUR-17 | CUR-01 | right drape rings/loops on upper rod | 9 visible | x 1514 to 1630, y 672 to 678, pitch 11 to 12 px | ring 4 to 5 px | vertical loops | over CUR-01 | dark iron | ruler_rightdrape_top, gh_drape_right_hi | zoom crop |
| CUR-18 | CUR | right side drape (world -x) | 1 | top x 1514 to 1630, y 678; tie at (1581, 854); hem y 952, x 1558 to 1636 | top width 116 px = 1.27 m; height 274 px | hangs vertical, pulled to right tie-back | top rings CUR-17; tie CUR-19; tail to deck; overlaps back curtain right edge | crimson velvet, 7 to 9 top folds | gh_drape_right_hi, ruler_rightdrape_top, gh_curtain_right | 7x zoom with ruler |
| CUR-19 | CUR-18 | right tie-back cord, knot and tassel | 1 set | cord from anchor (1630, 821) to tie (1581, 854); tassel y 856 to 896 | cord run 59 px = 0.65 m; tassel 40 px = 0.44 m | cord slopes down-inward; tassel vertical | anchored to CUR-04 at (1630, 821) | gold cord, tassel with gold head and cream skirt | gh_drape_right_hi, gh_curtain_right | 7x zoom |
| CUR-20 | CUR-18 | right drape tail below tie and hem | 1 | tail x 1558 to 1595, y 854 to 952; hem x 1558 to 1636 | tail width 37 px; hem 78 px | vertical tail, horizontal hem | hangs free; hem on deck | crimson velvet | gh_drape_right_hi, gh_stage_wide | zoom crop |
| CUR-21 | CUR-18 | right drape top gather folds | 8 visible | x 1514 to 1630, y 680 to 760 | fold pitch 12 to 15 px | vertical | part of CUR-18 | crimson velvet | ruler_rightdrape_top | zoom crop |

#### 1.3 Armchair (`CHR`)

Present in gh, ac, ev (identical geometry and placement), swl (seen left-front), absent from swr and vb (out of frame or hidden behind camera).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CHR-01 | CHR | armchair overall | 1 | gh px x 1218 to 1314, y 836 to 953; world x +0.93 m (centre 1266, derived at 101 px/m), y -11.1 m (derived at 7.07 px/m depth projection), z base 0.55 | bbox 96 px wide x 117 px high = 0.95 m x 1.16 m (derived); plan 0.95 x 0.85 x 1.35 (height mismatch 0.19 m) | faces +y (camera); yaw 0 measured from symmetric legs and seat | four feet on stage deck z 0.55 | carved gilded/cream wood frame, crimson velvet upholstery; gold highlights | rg_armchair, gh_armchair_hi, swl_furniture, ev_stage_bright | ruler overlay at 7x; width anchored to 0.95 m plan match (gives 101 px/m) |
| CHR-02 | CHR-01 | backrest frame (cartouche/shield outline) | 1 | px x 1219 to 1283, y 846 to 900 | visible width 64 px = 0.63 m; height 54 px | leans back slightly, faces +y | joins left arm at (1229, 893), right arm at (1272, 888), seat frame below | carved gilded wood with moulded scroll edge, cream/gold worn finish (NOT dark wood) | gh_armchair_hi, rg_armchair | zoom crop |
| CHR-03 | CHR-02 | carved crest (shell/floral openwork medallion) | 1 | px x 1228 to 1250, y 836 to 848; apex (1237, 836) | 22 px wide x 12 px high = 0.22 m x 0.12 m | upright on backrest top centre | fixed on top of CHR-02 | pierced/carved gilded wood floral crest | chair_tufts_hi, rg_armchair | zoom crop |
| CHR-04 | CHR-02 | tufted velvet back panel | 1 | px x 1222 to 1280, y 850 to 905 | 58 px x 55 px visible | vertical padded panel | inside CHR-02 frame, behind arms | crimson velvet diamond-button tufting | gh_armchair_hi, chair_tufts_hi | zoom crop |
| CHR-05 | CHR-04 | tuft buttons (dimples) | 17 visible | row 1 y 855: x 1228, 1237, 1246, 1256; row 2 y 866: x 1233, 1242, 1252, 1262; row 3 y 877: x 1230, 1239, 1248, 1258; row 4 y 887: x 1245, 1255; row 5 y 897: x 1250, 1259; row 6 y 905: x 1251 | button dimple 4 to 5 px = 0.04 to 0.05 m; spacing 9 to 10 px = 0.09 to 0.10 m | in diamond grid, rows offset | stitched into CHR-04 | fabric-covered buttons, deep diamond folds radiating | chair_tufts_hi, rg_armchair | 12x contrast crop; rows 4 to 6 partly hidden behind left arm, hidden count `open blocker` (zero or one per row inferred) |
| CHR-06 | CHR-01 | left arm (screen right = chair's left arm, nearer camera) | 1 | arm pad x 1270 to 1313, y 883 to 893; front scroll x 1300 to 1314, y 886 to 896; support post x 1294 to 1308, y 893 to 921 | pad 43 px long; post 28 px tall | curves forward; pad horizontal | rear end joins backrest (1272, 888); arm support on seat rail at (1300, 921) | crimson velvet arm pad; gilded carved scrolled knuckle and curved support | rg_armchair, gh_armchair_hi | 7x ruler crop |
| CHR-07 | CHR-01 | right arm (screen left = chair's right arm, far side) | 1 | arm pad x 1218 to 1242, y 886 to 894; scroll at (1221, 887); support x 1224 to 1232, y 894 to 918 | pad 24 px projected; support 24 px tall | curves forward | joins backrest at (1229, 893); support on seat rail | velvet pad, gilded scroll and support | rg_armchair, gh_armchair_hi | 7x ruler crop |
| CHR-08 | CHR-01 | seat cushion | 1 | px x 1238 to 1297, y 903 to 920 | 59 px wide x 17 px high = 0.58 m x 0.17 m visible; seat front at y 917 to 920 | horizontal with rolled front edge | sits on seat frame rail; inside arm supports | crimson velvet, worn sheen at front centre | rg_armchair, gh_armchair_hi | 7x ruler crop |
| CHR-09 | CHR-01 | seat frame rail with carved apron | 1 | px x 1237 to 1298, y 920 to 929 | 61 px wide; 9 px tall | horizontal | under seat cushion; legs mount below at four corners | gilded carved wood with floral relief at centre | rg_armchair | 7x ruler crop |
| CHR-10 | CHR-01 | front-left leg (chair's right front, screen left), cabriole | 1 | from rail (1240 to 1247, 927) curving to foot (1239, 951 to 953) | 24 px tall; foot scroll 8 px | cabriole curve, knee out, foot in | top on seat rail; foot on deck | gilded carved wood, scroll foot | rg_armchair, ev_stage_deck | 7x ruler crop |
| CHR-11 | CHR-01 | front-right leg (chair's left front, screen right), cabriole | 1 | from rail (1283 to 1292, 927) curving to foot (1290, 950 to 953) | 24 px tall | cabriole curve | on seat rail; foot on deck | gilded carved wood, scroll foot | rg_armchair, ev_stage_deck | 7x ruler crop |
| CHR-12 | CHR-01 | rear-left leg (straight tapered, darker) | 1 | px x 1224 to 1231, foot y 946 | 20 px tall | slightly splayed back | under seat frame rear; foot on deck | dark wood, plainer than front legs | rg_armchair | zoom crop |
| CHR-13 | CHR-01 | rear-right leg (straight tapered, darker) | 1 | px x 1262 to 1268, foot y 947 | 20 px tall | slightly splayed back | under seat frame rear; foot on deck | dark wood | rg_armchair, ev_stage_deck | zoom crop |
| CHR-14 | CHR-01 | cast shadow on deck and curtain | 1 | gh: shadow falls to left of legs (sun from screen right); ac: shadow falls to right (sun from screen left); ev: soft shadow behind/outward from spotlights and lanterns | - | - | on stage deck and curtain behind | soft-edged shadow | gh_stage_bright, ac_stage_bright, ev_stage_bright | visual |

#### 1.4 Sideboard / levitation box on 4-leg table (`SB`)

Plan id `levitation_box`; present in gh, ac, ev, swl. Geometry identical in the three hero pictures.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SB-01 | SB | sideboard on table, overall | 1 | gh px x 1362 to 1516, y 852 to 953; world x centre -0.68 m (derived at 100 px/m), y -11.2 m (derived), base z 0.55 | bounding 154 px = 1.54 m wide x 101 px = 1.01 m high (hero, derived); swl ratio to armchair width 1.52; plan 1.82 x 0.66 x 1.22 (width and height too big) | front face +y; rotated so the world -x end face (screen right) is visible in hero: yaw non-zero, exact angle `open blocker` (plan yaw 0) | four table feet on stage deck z 0.55 | mahogany/dark walnut; brass trim, brass inlay, gilded pulls | rg_sideboard, gh_sideboard_hi, rg_swl_furniture, ev_stage_bright | ruler overlay at 6x hero and 2x swl; ratio to armchair 0.95 m |
| SB-02 | SB-01 | table top with brass edge moulding | 1 | front edge y 893 to 897, x 1362 to 1516; top surface visible as shallow band y 889 to 893 | 154 px = 1.54 m wide; thickness 4 px = 0.04 m; overhang 4 to 6 px | horizontal; brass bead along front and end edges | carries chest SB-05; rests on apron SB-03 | dark wood top, worn; bright brass edge strip along front and visible end | rg_sideboard, gh_sideboard_hi | ruler overlay |
| SB-03 | SB-02 | table apron rail | 1 | under top, y 897 to 905, x 1368 to 1508 | 6 to 8 px tall | horizontal | under top; legs at corners | dark wood, plain | rg_sideboard | zoom crop |
| SB-04 | SB-03 | table legs | 4 (NOT 6) | front-left x 1360 to 1372 foot y 949; rear-left x 1408 to 1418 foot y 943; front-right x 1468 to 1479 foot y 953; rear-right x 1495 to 1505 foot y 947 | front legs 48 px long = 0.48 m; square section 11 px = 0.11 m; turned collar and small bun foot at bottom | vertical, straight, square tapered; rear pair set back | top under apron; feet on deck; no lower shelf and no stretcher exist | dark stained wood; turned ring moulding above foot; foot slightly lighter | rg_sideboard, gh_sideboard_hi, ev_stage_deck, rg_swl_furniture | ruler overlay; four feet individually read |
| SB-05 | SB-02 | chest body (sideboard carcass) | 1 | front face x 1363 to 1479, y 857 to 893; end face x 1479 to 1516, y 852 to 893 | front face 116 px = 1.16 m projected; height 41 px = 0.41 m; end face projected 37 px | sits on table top; front +y, visible end face world -x | rests on SB-02 | dark walnut; brass-edged top rim; brass corner mounts | rg_sideboard, gh_sideboard_hi | ruler overlay |
| SB-06 | SB-05 | chest top board | 1 | top surface band y 847 to 857, x 1363 to 1516 | depth band 10 px; width 154 px | horizontal | on chest body | dark red-brown wood; worn green-brown patina on right portion; brass rim strip along front edge | gh_sideboard_hi | zoom crop |
| SB-07 | SB-05 | front drawer left | 1 | x 1376 to 1424, y 858 to 884 | 48 px = 0.48 m wide x 26 px = 0.26 m high | faces +y | in chest front | dark wood panel with cream/gold double-line inlay border; brass bail pull | rg_sideboard, gh_sideboard_hi | ruler overlay |
| SB-08 | SB-05 | front drawer right | 1 | x 1428 to 1475, y 858 to 884 | 47 px = 0.48 m wide x 26 px high | faces +y | in chest front | as SB-07 | rg_sideboard | ruler overlay |
| SB-09 | SB-05 | end drawer (visible on world -x end face) | 1 | x 1481 to 1513, y 856 to 884 | 32 px projected = 0.33 m; 28 px high | faces the end direction of the chest (world -x) | in chest end | lighter red-brown wood panel with brass corner mounts at the two outer corners; dark bronze drop-ring pull on round backplate at centre (1495, 872) | gh_sideboard_hi, rg_swl_furniture, swl_stage_right | ruler overlay and swl view |
| SB-10 | SB-05 | opposite end (+x face) | not visible in any picture | - | - | - | - | `open blocker`: whether a matching drawer exists on the world +x end | all crops | occlusion |
| SB-11 | SB-07 | left brass bail pull | 1 | bar x 1385 to 1410, y 870; rosettes at x 1385 and 1410 | bar 25 px = 0.25 m long | horizontal | mounted through drawer front | brass; two round rosette bosses and turned bar ends | rg_sideboard, gh_sideboard_hi | 6x ruler crop |
| SB-12 | SB-08 | right brass bail pull | 1 | bar x 1436 to 1459, y 870; rosettes at 1436 and 1459 | 23 px long | horizontal | mounted on drawer front | brass; rosettes and turned ends | rg_sideboard | 6x ruler crop |
| SB-13 | SB-09 | end drawer drop-ring pull | 1 | centre (1495, 872) | ring 12 px dia = 0.12 m; backplate 12 px | vertical ring on plate | hung on end drawer face | dark bronze ring and round backplate | gh_sideboard_hi, rg_swl_furniture | zoom crop |
| SB-14 | SB-05 | brass inlay borders on two front drawers | 2 rectangles | left: x 1377 to 1423, y 859 to 883; right: x 1429 to 1474, y 859 to 883 | border 2 px wide = 0.02 m | rectangular frames on drawer faces | set in drawer fronts | cream/gold inlay line, double width | rg_sideboard | 6x ruler crop |
| SB-15 | SB-05 | brass corner mounts and edge strips on chest | 4 visible corner mounts (front-top-left, front-top-right, front-bottom-right, end-bottom-right) plus vertical brass stile strips at x 1477 to 1481 and top rim strip | each mount 8 to 10 px corner cap | - | fitted on corners/edges | fixed to carcass | bright brass, worn highlights | gh_sideboard_hi, rg_sideboard | zoom crop |
| SB-16 | SB-01 | cast shadows | 1 | gh: dark leg/box shadows on curtain to left; ac: to right; ev: lit strongly front-left from left spotlight, shadow to right on curtain; swl: shadow on curtain left | - | - | on curtain and table top | - | gh_sideboard_hi, ev_stage_bright, ac_stage_bright, swl_stage_right | visual |

#### 1.5 Diamond box on stand (`DB`)

Floor item beside stage front-right; present in gh, ac, ev, swl, swr, vb (vb shows it at screen-left cluster edge? `open blocker`, not clearly readable in vb). Geometry same in gh/ac/ev.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DB-01 | DB | diamond-window box on tall stand, overall | 1 | box hero px x 1623 to 1712 (front x 1623 to 1668, end face 1668 to 1712), box y 925 to 1017; stand legs continue below crop edge at y 1030; swr px box front x 62 to 210, y 968 to 1101 | hero box front 45 px x 63 px = 0.45 m x 0.63 m (derived at 101 px/m); swr box front 148 px x 133 px (wider than tall in swr, view conflict); plan total 0.5 x 0.4 x 1.5 | front face +y (toward hero camera); yaw 0 in hero; stand legs vertical | box on 4-leg stand; stand feet on floor z 0 | mahogany box; brass corners and edge bands; ebonised stand; red strap | gh_diamond, ev_diamond, swl_stage_right, swr_diamond_stand | 5x zoom hero, 2.4x swr; perspective ratio 101 px/m |
| DB-02 | DB-01 | box body (6 faces) | 1 | front face x 1623 to 1668, y 925 to 988; visible end face x 1668 to 1712 | 45 px front width; depth projected 44 px; height 63 px | front +y | sits on stand top frame | brown mahogany veneer; darker side face | gh_diamond, ev_diamond | zoom crop |
| DB-03 | DB-02 | front diamond window/inlay | 1 | centred on front face: centre (1646, 956); vertices top (1646, 937), right (1662, 956), bottom (1646, 976), left (1630, 957) | diamond 32 px wide x 39 px tall = 0.32 m x 0.39 m | 45-degree diamond | set in front face | black/very dark glossy diamond panel | gh_diamond, ev_diamond, swl_stage_right, swr_diamond_stand | zoom crop |
| DB-04 | DB-03 | cream/gold double border around diamond | 1 | 4 lines parallel to diamond edges, 2 to 4 px inside perimeter | border band 4 px = 0.04 m | diamond | inlaid in front face | pale cream/gold double inlay line | gh_diamond, swr_diamond_stand | zoom crop |
| DB-05 | DB-02 | brass corner mounts | 4 visible on front face (top-left, top-right, bottom-left, bottom-right); 4 on end face top/bottom corners (`open blocker` exact count on hidden faces) | each 6 to 8 px L-shaped cap | 0.07 m each arm | fitted at corners | fixed on box corners | polished brass, worn bright | gh_diamond, swr_diamond_stand | zoom crop |
| DB-06 | DB-02 | brass edge banding strips | front face perimeter 4 strips + top/end edges; end-face perimeter strips | 2 px wide strips | - | along edges | fixed on box edges | worn brass strip | gh_diamond | zoom crop |
| DB-07 | DB-02 | end-face brass escutcheon/keyhole plate | 1 | end face at right edge (1704, 948 to 962) | 3 px x 14 px = 0.03 m x 0.14 m | vertical | fixed on end face | brass keyhole plate | gh_diamond, ev_diamond | zoom crop |
| DB-08 | DB-01 | stand top frame | 1 | directly under box: hero x 1640 to 1712, y 988 to 992; swr px top rails at y 1101 to 1120 | perimeter rails 4 px thick | horizontal rectangle | carries box DB-02 | dark ebonised wood | gh_diamond, swr_diamond_stand | zoom crop |
| DB-09 | DB-08 | stand legs | 4 | hero visible legs x 1645 to 1652 and x 1662 to 1669 from y 992 to floor; swr visible legs at x 150, 175, 210, 235 (crop px) from y 675 to 1000 | hero visible leg length 28 px to crop edge (floor below); swr leg length 325 crop px = 135 orig px; slender square/tapered with slight curve | vertical, slightly splayed | top on frame DB-08; feet on floor | dark ebonised wood, worn edges | gh_diamond, swl_stage_right, swr_diamond_stand | zoom crop |
| DB-10 | DB-09 | stand X stretcher | 1 | swr view between legs near lower third, crop y 950 to 1000 | X-crossed rails 8 to 10 px thick | crossed diagonals in horizontal plane | tenoned into 4 legs | dark wood | swr_diamond_stand, swl_stage_right | 2.4x crop |
| DB-11 | DB-01 | red cloth strap hanging from box underside | 1 | hangs from box bottom front-left corner at (1640, 988) down along front-left leg to floor, ends (1640, 1085); swl view hangs from box front-left corner to floor | strap width 10 px = 0.10 m; length 110 px hero | vertical, slight S fold | top fixed under box corner; bottom at floor | deep red velvet/cloth strap with brass buckle near lower end | gh_diamond, gh_floor_stagefront, swl_stage_right, ev_stage_bright | zoom crops |
| DB-12 | DB-11 | brass buckle/weight at strap lower end | 1 | hero (1638, 1078 to 1090) | 8 px | vertical | on strap end | brass | gh_floor_stagefront | zoom crop |
| DB-13 | DB | small round dark-red case/lid on floor at stand foot | 1 | gh px x 1598 to 1626, y 1080 to 1104 (in front-left of stand) | 28 px dia = 0.27 m at floor plane (`open blocker` scale) | flat on floor | on floor z 0 | dark red-brown round leather/wood case with rim | gh_floor_stagefront | zoom crop; counterpart to swr floor props |

#### 1.6 Stage spotlights on tripods (`SPL`, `SPR`) — present in ev only

Absent from gh, ac, swl, swr, vb (no tripod, pole, drum or lens drawn in those pictures). Positions in ev pixels.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SPL-01 | SPL | left stage spotlight on tripod, overall | 1 | lens centre px (1136, 787); head bbox x 1098 to 1168, y 762 to 820; tripod feet (1096, 946), (1152, 947), (1125, 941) | head 70 px x 58 px; height lens to feet 160 px = 1.62 m above deck (derived at 99 px/m) -> hub z 2.17 m; foot spread 56 px = 0.57 m; plan hub z 1.97, foot spread 0.84 m | drum aims down-right toward armchair/curtain centre-left; lens normal direction (+0.55, -0.45) in picture plane (right and down) | 3 leg feet on stage deck z 0.55; head on yoke on pole | ribbed/fluted metal drum; brass/steel bezel ring; glass lens glowing; U-yoke; brass pole; collars; 3 tube legs | ev_spot_left_hi, ev_tripod_left_full, rg_ev_stage, ev_stage_bright | 5x to 7x crops; lens core located by bright-cluster scan at (1130-1141, 780-795) |
| SPL-02 | SPL-01 | tripod legs | 3 | left foot (1096, 946), right foot (1152, 947), rear foot (1125, 941); collar at (1124, 893) | each leg 55 to 58 px long = 0.56 m; leg section 4 to 5 px = 0.045 m | splayed equally about vertical; left leg to lower left, right leg to lower right, rear leg foreshortened | feet on stage deck; top bolted to collar SPL-04 | brass/dark metal tubes with small feet caps | ev_tripod_left_full, ev_stage_bright | 5x crop reads of foot pixels |
| SPL-03 | SPL-01 | vertical pole with collars | 1 pole, 2 collars | pole x 1124 to 1128, y 818 to 893; head clamp collar at y 810 to 818; tripod collar at y 890 to 898 | pole 4 px dia = 0.04 m; 75 px long = 0.76 m | vertical | bottom on collar SPL-04; top carries yoke clamp | brass pole with two clamping collars and knurled screw | ev_spot_left_hi, ev_tripod_left_full | zoom crop |
| SPL-04 | SPL-01 | U-yoke bracket | 1 | arms from drum side pivots at (1104, 790) and (1150, 800) down to pole clamp (1126, 815) | yoke 52 px wide; 4 px flat bar | U-shape in vertical plane tilted with drum | pivots on drum sides; stem in clamp SPL-03 | dark steel/brass bar; friction pivot bolts | ev_spot_left_hi | zoom crop |
| SPL-05 | SPL-04 | spotlight drum body | 1 | from rear (1100, 768) to bezel (1148, 806) | barrel 50 px long x 36 px dia = 0.50 m x 0.36 m | axis aims down-right toward armchair | pivots in SPL-04 | ribbed/segmented tin or steel drum, warm-lit metallic grey with dusty sheen; rear cap rounded | ev_spot_left_hi, ev_stage_bright | zoom crop |
| SPL-06 | SPL-05 | front bezel ring with brass rim | 1 | around lens at (1136, 787), outer dia 32 px | 0.32 m dia; rim 4 px | faces down-right | on drum front | brass/bronze rim ring, worn bright | ev_spot_left_hi, rg_ev_stage | zoom crop |
| SPL-07 | SPL-06 | glowing glass lens/bulb | 1 | centre (1136, 787), dia 26 px | 0.26 m dia | faces down-right | inside bezel | emissive warm white core, RGB sample (251,241,208) flame core, brightest (253,251,234) top 5% | ev_spot_left_hi, bright-cluster scan | bright warm cluster bbox (1130-1141, 780-795) |
| SPL-08 | SPL-05 | top lever/knob on drum rim | 1 | at (1152, 776) | 8 px long | projects from top-right of bezel | fixed on drum | brass knob/lever | ev_spot_left_hi | zoom crop |
| SPL-09 | SPL-05 | side clamp screw / handle at yoke | 1 | at (1100, 792) | 6 px | - | on pivot | dark knob | ev_spot_left_hi | zoom crop |
| SPR-01 | SPR | right stage spotlight on tripod, overall | 1 | lens centre px (1585, 786); head bbox x 1558 to 1630, y 762 to 820; tripod feet (1570, 946), (1625, 946), (1598, 941) | head 72 px x 58 px; lens-to-feet 160 px = 1.62 m; foot spread 55 px = 0.56 m | aims down-left toward sideboard/curtain centre-right | feet on stage deck z 0.55 | mirror of SPL-01: ribbed drum, bezel, lens, U-yoke, pole, 2 collars, 3 legs | ev_spot_right_hi, ev_tripod_right_full, rg_ev_stage | mirror method; bright cluster at (1582-1591, 778-791) |
| SPR-02 | SPR-01 | right tripod legs | 3 | left foot (1570, 946), right foot (1625, 946), rear foot (1598, 941); collar (1598, 893) | 55 to 57 px long | splayed | feet on deck; top at collar | brass/dark metal tubes | ev_tripod_right_full, rg_ev_stage | 5x crop |
| SPR-03 | SPR-01 | right pole, collars, yoke | 1 set | pole x 1596 to 1600, y 818 to 893; collars y 810-818 and 890-898; yoke arms to pivots (1572, 792) and (1618, 800) | pole 75 px long | vertical | as SPL-03/04 | brass/dark metal | ev_tripod_right_full, ev_spot_right_hi | zoom crop |
| SPR-04 | SPR-01 | right drum, bezel, lens, top knob | 1 set | drum (1560, 768) to bezel (1600, 806); lens centre (1585, 786), dia 26 px; top knob at (1568, 776) | 50 px x 36 px drum; 32 px bezel | aims down-left | pivots in yoke | ribbed metal drum, brass bezel, emissive warm lens, brass knob | ev_spot_right_hi, rg_ev_stage | zoom crop |
| SPR-05 | SPR-04 | right lens colour/emission | 1 | centre (1585, 786) | - | - | - | emissive warm white (bright cluster (1582-1591, 778-791)) | bright-cluster scan | pixel scan |

#### 1.7 Hanging lanterns (`HLL`, `HLC`, `HLR`) — visible in ev only

Three hanging lanterns are visible in ev (hero). Absent from gh, ac, swl, swr, vb. No other hanging lantern is drawn in any accepted picture (plan's aisle_b, entrance, door lanterns, right-post and stage-side post lanterns are not in any picture).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HLL-01 | HLL | left hanging lantern over stage-left (world +x), overall | 1 | px x 1142 to 1171, y 668 to 710; centre (1157, 689); flame hot core (1154-1161, 684-693) | body 29 px wide x 42 px tall = 0.12 m x 0.17 m at 244 px/m? `open blocker` depth: at stage plane 91 px/m = 0.32 m x 0.46 m | hangs vertical | chain top on underside of overhead timber beam at (1158, 580); hangs in front of curtain top/header | brass square pagoda lantern: ring, stacked cap finial, flared pagoda roof, 4 tapered glass panes with corner ribs and corner brackets, stepped base, drop finial; glowing bulb/flame | ev_hl_left_anchor, ev_lantern_hang_left, rg_ev_stage, ev_stage_bright | 8x anchor crop; bbox read from 5x/7x crops |
| HLL-02 | HLL-01 | left lantern chain | 1 | from (1158, 580) down to lantern top ring (1158, 668) | 88 px long; link pitch 6 px -> 15 links (88/6=14.7, recorded 15) | vertical | top fixed under beam (1158, 580); bottom on lantern ring | dark iron oval links | ev_hl_left_anchor, ev_lantern_hang_left | 8x crop; link count read |
| HLL-03 | HLL-01 | left lantern cap, roof, finial | 1 | y 668 to 682, x 1143 to 1171 | 28 px wide roof; 14 px tall | pyramid/square pagoda roof with flared eaves and top ring/finial | on top of body | brass, warm-lit | ev_hl_left_anchor | zoom crop |
| HLL-04 | HLL-01 | left lantern glass body, 4 panes with brass corner ribs and brackets | 4 panes | y 678 to 704 | top width 22 px, bottom width 17 px; height 26 px | square tapering body, wider at top | hangs under roof on base | four amber-warm glowing panes; brass corner ribs and small triangular corner plates | ev_hl_left_anchor, ev_lantern_hang_left | zoom crop |
| HLL-05 | HLL-01 | left lantern base and drop finial | 1 | y 703 to 710 | 18 px wide; 7 px tall | stepped square base | under glass body | brass; small turned finial drop | ev_hl_left_anchor | zoom crop |
| HLL-06 | HLL-01 | left lantern inner bulb/flame emission | 1 | centre (1157, 689) | 8 px hot core | inside glass | - | emissive warm yellow-white core | bright-cluster scan | bbox (1154-1161, 684-693), area 11 at half-res |
| HLC-01 | HLC | centre hanging lantern over stage centre, overall | 1 | px x 1341 to 1380, y 612 to 681; centre (1360, 646); flame core (1356-1365, 634-647) | body 39 px wide x 69 px tall; at 91 px/m = 0.43 m x 0.76 m (at stage plane) | hangs vertical | chain rises out of the top of the crop above y 520; exact anchor `open blocker` (plan: tie beam y -8.4 drop 1.0) | same brass pagoda lantern type, larger in frame; 4 glowing panes; brass corner ribs and corner brackets; roof cap; drop finial | ev_hl_centre_anchor, ev_lantern_hang_centre, rg_ev_stage, ev_stage_bright | 8x crop; bbox read |
| HLC-02 | HLC-01 | centre lantern chain | 1 | visible from y 520 to top ring y 612; extends above frame top | 92 px visible; link pitch 8 px -> 11 links visible | vertical, heavier interlocking curb chain | top `open blocker` above y 520; bottom on lantern ring | dark iron oval/curb chain | ev_hl_centre_anchor | 8x crop |
| HLC-03 | HLC-01 | centre lantern cap/roof/finial | 1 | y 612 to 627, x 1341 to 1380 | 39 px wide; 15 px tall | pagoda roof, flared eaves | on body | brass, warm-lit | ev_hl_centre_anchor | zoom crop |
| HLC-04 | HLC-01 | centre lantern glass body, 4 panes + corner ribs/brackets | 4 panes | y 627 to 660 | top width 33 px, bottom 25 px; height 33 px | square tapering body | under roof | warm glowing panes, brass ribs | ev_hl_centre_anchor, ev_lantern_hang_centre | zoom crop |
| HLC-05 | HLC-01 | centre lantern base and drop finial | 1 | y 660 to 681 | 20 px wide; 21 px incl finial | stepped base with ring and drop | under body | brass | ev_hl_centre_anchor | zoom crop |
| HLC-06 | HLC-01 | centre lantern inner bulb/flame emission | 1 | centre (1360, 640) | hot core 9 px x 13 px | inside glass | - | emissive warm yellow-white | bright-cluster scan | bbox (1356-1365, 634-647) |
| HLR-01 | HLR | right-mid hanging lantern, overall | 1 | px x 1986 to 2041, y 604 to 688; centre (2012, 645); flame core (2008-2017, 652-667) | body 55 px wide x 84 px tall; at 244 px/m? depth elsewhere `open blocker`; nearest lantern so largest in frame | hangs vertical | chain top on curved iron ceiling hook fixed to underside of diagonal rafter/brace at (2000, 423); lantern hangs clear of roof timbers | same brass pagoda lantern type: ring, cap, pagoda roof, 4 panes with corner brackets, base drop finial; glowing very bright pane centre | ev_hl_right_anchor, ev_lantern_right_mid, ev_upper_right | 5x anchor crop and 7x lantern crop |
| HLR-02 | HLR-01 | right chain | 1 | from (2000, 423) to lantern ring (2011, 608) | 186 px long; link pitch 8 px -> 23 links (186/8=23.3, recorded 23) | vertical | top on iron hook at (2000, 423); bottom on lantern ring | dark iron oval links | ev_hl_right_anchor | 5x crop count |
| HLR-03 | HLR-01 | right ceiling hook | 1 | at (2000, 423), curved hook 10 px | 2 px rod | hook bent down from rafter underside | fixed to rafter/brace underside | black iron | ev_hl_right_anchor, ev_upper_right | 5x crop |
| HLR-04 | HLR-01 | right lantern cap, roof, finial, body, base | 1 set | roof y 610 to 632; body y 630 to 676; base/finial to y 688; width x 1986 to 2038 | 52 px roof width; body top 46 px, bottom 34 px | pagoda lantern as HLC | hangs from HLR-02 | brass frame, glass panes glowing amber-warm; bright centre | ev_lantern_right_mid | 7x crop |
| HLR-05 | HLR-01 | right lantern emission | 1 | centre (2011, 659) | hot core 9 px x 15 px | inside glass | - | emissive warm yellow-white | bright-cluster scan | bbox (2008-2017, 652-667) |

#### 1.8 Left-post bracket hurricane lantern (`PL`) — visible in ev only

Plan id `pier_lantern`. Absent from gh, ac, swl, swr, vb. In swl a different unlit lantern sits on the brick wall above shelf_left_a (see WLN-01).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL-01 | PL | bracket lantern on left post y 2.8, overall | 1 | bracket plate x 552 to 558, y 618 to 666; lantern bbox x 574 to 624, y 628 to 751; flame hot core (592-605, 708-727) | lantern 50 px wide x 123 px tall incl bail; body cap-to-base 101 px = 0.41 m at 244 px/m; plan 0.28 x 0.28 x 0.42 | hangs vertical from bracket hook; faces across hall | bracket backplate on post face; lantern hangs from hook by wire bail | brass/bronze hurricane storm lantern; NOT square iron/glass box | ev_pier_bracket, ev_lantern_pier_left, ev_leftmid_big | 7x crop and 2.6x context crop |
| PL-02 | PL-01 | iron wall bracket: vertical backplate | 1 | x 552 to 558, y 618 to 666 | 6 px wide x 48 px high = 0.025 m x 0.20 m | vertical on post face | fixed to post face (left post y 2.8) | black iron plate with two screws (at y 624 and y 655) | ev_pier_bracket | 7x crop |
| PL-03 | PL-01 | bracket arm with scroll brace and hook | 1 | horizontal arm from (558, 628) to hook (604, 628); curved diagonal brace from (558, 660) up to (600, 632); hook loop at (601 to 607, 624 to 634) | arm 46 px = 0.19 m; brace curve 48 px | horizontal arm + curved brace underneath; hook curls down | rear on backplate; hook end free | black iron rod with curled scroll end and tip loop | ev_pier_bracket, ev_leftmid_big | 7x crop |
| PL-04 | PL-01 | wire bail handle | 1 | arch from lantern top yoke (584, 650) up over hook at (602, 629) to right yoke (616, 650) | 34 px wide arch; 25 px tall | inverted U arch | rests on bracket hook PL-03 | black iron wire bail with rolled top loop | ev_pier_bracket | 7x crop |
| PL-05 | PL-01 | chimney cap with vent holes | 1 | x 588 to 612, y 650 to 666 | 24 px dia x 16 px; two tiers with small vent holes | vertical cylinder | on top of glass globe | brass/dark bronze, perforated bands | ev_pier_bracket, ev_lantern_pier_left | 7x crop |
| PL-06 | PL-01 | glass globe | 1 | x 584 to 616, y 661 to 733 | 32 px wide x 72 px tall = 0.13 m x 0.30 m | vertical bulbous cylinder | seated in brass frame and fuel tank | clear glass, lit warm from inside | ev_pier_bracket | 7x crop |
| PL-07 | PL-01 | side guard tubes | 2 | left tube x 582 to 586, y 664 to 733; right tube x 614 to 620, y 664 to 733 | 4 to 5 px thick curved tubes | U-shaped vertical wires outside glass | fixed cap-to-base | brass/bronze tube guards | ev_pier_bracket | 7x crop |
| PL-08 | PL-01 | crossed front wire guard | 2 wires | crossing X over glass front from (587, 690) to (614, 716) and (587, 716) to (614, 690) | 1 to 2 px wires | X across glass front | fixed to frame | thin dark wire | ev_pier_bracket, ev_lantern_pier_left | 7x crop |
| PL-09 | PL-01 | fuel tank base with filler cap | 1 | x 578 to 618, y 723 to 751 | 40 px dia x 28 px tall | round brass tank, stepped top, flared base rim | at bottom of lantern | dark brass/bronze, worn rim; small filler knob lower-left at (586, 740) | ev_pier_bracket | 7x crop |
| PL-10 | PL-01 | flame/burner emission | 1 | hot cores at (592-605, 708-727), bright white-yellow centre | core 13 px x 19 px | inside glass | on burner | emissive warm white core with orange halo in glass | bright-cluster scan, ev_pier_bracket | cluster bbox |

#### 1.9 Workbench desk lamp (`WL`) — visible in ev only

Plan id `workbench_lamp`. Absent from gh, ac, swr, swl, vb (no lamp drawn on the right bench in gh/ac/swr).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WL-01 | WL | articulated brass desk lamp, overall | 1 | shade px x 1959 to 2010, y 901 to 940; elbow (2047, 932); lower arm continues to (2028, 985) behind boxes | shade 51 px dia = 0.27 m at 190 px/m; shade 40 px tall; arm span 95 px = 0.50 m | shade points down-left; upper arm from shade top (1992, 893) to elbow (2047, 932); lower arm from elbow down-left | base hidden behind bench clutter/box (`open blocker` base position); lamp sits on/at right bench | brass; dome shade, cylindrical neck, knob, two tubular arms, round elbow hinge, bright bulb under rim | ev_worklamp_hi, ev_worklamp_wide, ev_rightmid_big | 7x and 5x crops; bright-cluster of lit shade interior at (1962-2005, 930-939) |
| WL-02 | WL-01 | domed brass shade | 1 | x 1959 to 2010, y 902 to 940; rim ellipse at y 934 to 940 | 51 px dia; 35 px dome height | axis pointing down-left 25 deg from vertical | neck WL-03 at top; bulb inside | brass dome with bright specular highlight, warm reflected underside | ev_worklamp_hi, ev_worklamp_wide | 7x crop |
| WL-03 | WL-01 | shade neck/collar and top finial knob | 1 | neck x 1984 to 1996, y 893 to 904; knob at (1992, 888) | neck 12 px dia x 11 px tall; knob 8 px | vertical | on shade top; arm pivots at side | brass | ev_worklamp_hi | zoom crop |
| WL-04 | WL-01 | upper arm | 1 | from (1994, 893) to elbow (2047, 932) | 65 px long; 5 px tube | slopes up-right at 36 deg (rise 39 px over run 53 px) | pivots at shade neck; elbow hinge at far end | brass tube | ev_worklamp_wide | 5x crop |
| WL-05 | WL-01 | elbow hinge disc | 1 | centre (2047, 932) | 12 px dia disc | vertical pivot | joins upper and lower arms | brass disc with screw | ev_worklamp_wide | 5x crop |
| WL-06 | WL-01 | lower arm | 1 | from elbow (2047, 932) down-left to (2028, 986), disappears behind box | 58 px visible; 6 px tube | slopes down-left | top at elbow; bottom behind box | brass tube | ev_worklamp_wide | 5x crop |
| WL-07 | WL-01 | base/clamp | 1 | `open blocker`: not visible, hidden behind cardboard box and bench clutter at (1985 to 2030, 970 to 1010) | - | - | rests on right workbench top or clamp | brass (inferred) | ev_worklamp_wide, ev_rightmid_big | occlusion |
| WL-08 | WL-01 | glowing bulb and rim interior | 1 | bright ellipse under shade x 1962 to 2005, y 926 to 940 (hot band y 930 to 939) | 43 px x 9 px ellipse | faces down | inside shade | emissive warm white; RGB (bright core Y>230); sampled plate (orange-brown) | ev_worklamp_hi, bright-cluster scan | bbox (1962-2005, 930-939), area 50 at half-res |

#### 1.10 Table lights: 3 candlesticks and 1 oil lantern (`CND`, `TLN`)

Present in gh, ac, ev (unlit in gh/ac, lit in ev), visible unlit in vb at screen-left foreground table. Positions in px on the 2720 grid; metres `open blocker` (foreground scale).

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CND-A | CND | candlestick a (left-front), verdigris base | 1 | base x 2198 to 2238, y 1258 to 1283; cup y 1198 to 1205; candle x 2208 to 2220, y 1105 to 1180; flame x 2205 to 2222, y 1062 to 1093 (ev) | total height base-to-candle-top 178 px; candle 12 px dia x 75 px tall; flame 17 px x 31 px | vertical | fluted round foot on tablecloth; candle in socket cup | grey-green verdigris ornate cast base (shell/fluted foot), baluster stem, brass socket; white wax candle with melted drip edge; black wick; ev flame bright yellow-white with orange halo, gh unlit black wick | rg_ev_table, rg_gh_table, ev_candles_table, gh_candles_table | 2.3x ruler crops at 20 px step; flame core from bright scan (2206-2211, 1082-1095) |
| CND-C | CND | candlestick c (left-back), brass | 1 | base x 2264 to 2312, y 1218 to 1272; cup y 1152 to 1162; candle x 2278 to 2292, y 1075 to 1150; flame x 2280 to 2297, y 1040 to 1078 (ev) | total height 195 px; candle 14 px x 75 px; flame 17 px x 38 px | vertical | round stepped foot on tablecloth | brass baluster candlestick with turned stem and knop; white wax candle; lit ev flame, unlit gh | rg_ev_table, rg_gh_table | ruler crops; bright scan (2268-2277, 1058-1083) |
| CND-B | CND | candlestick b (right-back), brass | 1 | base x 2492 to 2540, y 1220 to 1290; cup y 1174 to 1180; candle x 2505 to 2520, y 1078 to 1170; flame x 2510 to 2530, y 1040 to 1080 (ev) | total height 212 px; candle 15 px x 92 px; flame 20 px x 40 px | vertical | round stepped foot on tablecloth | brass baluster candlestick; white wax candle; lit ev flame, unlit gh | rg_ev_table, rg_gh_table | ruler crops; bright scan (2620... see TLN; flame b at 2510-2530) |
| TLN-01 | TLN | brass oil table lantern (plan `table_lantern`) | 1 | base x 2565 to 2677, y 1290 to 1330; glass globe y 1180 to 1272; cap/chimney y 1118 to 1190; bail handle arch x 2556 to 2680, top y 1075; flame hot core (2620-2629, 1242-1263) in ev | body 112 px wide x 212 px tall (base to cap top); with bail 255 px; globe 82 px dia; bail arch 124 px wide | upright; bail handle upright; air tubes left and right; burner knob lower-left | round brass base on tablecloth | brass/bronze: stepped round fuel font base with filler knob at (2585, 1298), burner gallery, clear bulbous glass globe, two vertical brass air tubes at left and right, perforated chimney cap with ring, wire bail handle, crossed thin wire guard over glass front (X); glass clear and dark in gh/ac, lit warm amber-orange with flame and inner glow in ev | rg_ev_table, rg_gh_table, ev_candles_table, gh_candles_table | ruler crops at 2.3x; bright cluster |
| TLN-02 | TLN-01 | table lantern flame/burner emission | 1 | centre (2620, 1250), hot core 9 px x 21 px | - | inside globe | on burner | emissive warm white core (top 5% sample RGB 254,247,215), amber glass glow RGB (226,190,134) | bright-cluster scan, rg_ev_table | bbox (2620-2629, 1242-1263) |

#### 1.11 Other unlit lanterns in side views (`FL`, `WLN`)

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FL-01 | FL | floor oil lantern by right post (`floor_lantern`) | 1 | swr px: lantern at x 2180 to 2290, y 1180 to 1260 (crop swr_patch_floor / swr_floor_lantern) | body 110 px wide x 80 px visible; globe 60 px dia; `open blocker` px/m in swr (side view scale not anchored) | upright on floor, bail handle upright | base on floor beside post base; plan (-6.05, 2.95, 0) | brass/bronze oil lantern, same pattern as TLN-01: round base, clear glass globe, two side air tubes, crossed wire guard, perforated chimney cap, wire bail, top loop; glass clear, unlit, no flame; small filler knob | swr_floor_lantern, swr_patch_floor | 4x crop; daylight state confirmed by unlit glass |
| WLN-01 | WLN | unlit dark lantern hung on brick wall above wall shelf left_a | 1 | swl px: lantern x 742 to 826, y 730 to 852 (crop swl_leftmid_lantern origin 800,650 scale 3) | 84 px wide x 122 px tall; `open blocker` px/m | hangs vertical on an iron hook on brick wall | small iron hook fixed to brick face just left of an engaged brick pilaster | black/dark iron lantern (kettle/box type with curved top and cage/glass), dusty glass, unlit, no flame | swl_leftmid_lantern | 3x crop; plan records as view conflict, not built as second lantern |

#### 1.12 Entrance wall, gable and loading doors (`D`) — view-back

Measured in vb at 97.9 px/m (door opening width 168 px = plan final 1.716 m). Doors present only in vb in this detail; gh shows entrance only out of centre (right foreground). The vb layout of foreground clusters is rearranged, but the door wall itself is read here.

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | D | entrance gable wall (plain brick) | 1 | full width above/around doors; visible brick from y 690 to 1050+ and gable above | - | vertical | on floor/entrance wall plane y +14 | aged red-brown brick, pale lime mortar, soot and white patches; plain, zero windows, zero vents, zero lanterns on wall | vb_gable_upper, vb_doors_wide, vb_archL_hi, vb_archR_hi | whole-wall crops; no windows seen |
| D-02 | D | brick pier between the two doorways | 1 | px x 1347 to 1391 (between door frame jambs), y 780 to 1040 | 45 px = 0.46 m wide (matches plan final 0.468; plan S20 text 0.6 m is base); full height | vertical | bonded brickwork | plain brick, same bond; no hardware | rg_vb_doorL, rg_vb_doorR, vb_door_pier | ruler ticks at x 1347/1345 and x 1392 |
| D-03 | D | left doorway assembly (arch, frame, leaves) | 1 | opening inner x 1174 to 1342, frame outer x 1168 to 1346; head apex y 776; floor/threshold y 1032 | opening inner width 168 px = 1.716 m; height floor to frame apex 256 px = 2.62 m; plan S20 2.2 x 3.4 to arch top (too tall) | faces +y? doors on entrance wall y +14, closed | fixed/closed | dark stained oak leaves, curved timber head frame, brick arch | rg_vb_doorL, vb_door_left, vb_leftdoor_bright | ruler overlay at 5.5x |
| D-04 | D-03 | left doorway brick segmental arch, inner course (soldier/ring voussoirs) | 1 course, 17 visible voussoirs (`open blocker` exact at haunches) | arc from springing (1150, 765) to apex (1256, 743) to (1365, 768) | arch span 215 px = 2.20 m; brick course 9 px deep; joint pitch 13 px = 0.13 m | shallow segmental arch, rise 22 to 25 px = 0.22 to 0.26 m above springing | on brick wall above frame head | red-brown brick with pale mortar joints; radial vertical joints | rg_vb_archL, vb_archL_hi | 7x crop; voussoir count read, haunch blending into wall gives blocker |
| D-05 | D-03 | left doorway brick arch, outer course | 1 course, 17 to 18 visible voussoirs (`open blocker` exact at haunches) | arc outer edge springing (1140, 770) to apex (1255, 730) to (1378, 775) | rise 35 px from springing to apex = 0.36 m; course 10 px deep | segmental arch concentric outside D-04 | on D-04 ring | red-brown brick, pale joints | rg_vb_archL, vb_archL_hi | 7x crop; outer arch apex y 730; arch type is segmental, NOT semicircular |
| D-06 | D-03 | left doorway curved timber head frame | 1 | head arc apex y 776 at x 1258, springing at (1174, 786) and (1342, 786); jambs x 1168 to 1174 and x 1342 to 1348 from y 786 to 1038 | span 168 px; head rise 10 px = 0.10 m; frame face 6 px wide; consists of 2 curved parallel boards with a horizontal seam line visible mid-head | shallow curved header, vertical jambs | jambs on floor; head carries wall above | dark grey-green painted timber; 2-ply curved head board | rg_vb_archL, rg_vb_doorL, vb_leftdoor_bright | 5.5x to 7x ruler crops |
| D-07 | D-03 | left doorway left leaf | 1 | x 1175 to 1259, y 789 to 1032 | 84 px = 0.86 m wide x 243 px = 2.48 m tall | vertical, closed; hinge at left jamb | hinged at left jamb; bottom rail on threshold; meets right leaf at seam D-14 | dark oak vertical boards; 3 vertical board joins at x 1207, 1225 (and jamb); bottom plinth; 3 lit slots; iron strap/hinge strip at left edge x 1177 to 1183 | rg_vb_doorL, vb_leftdoor_bright, vb_ld_bottom | ruler overlay |
| D-08 | D-03 | left doorway right leaf | 1 | x 1263 to 1339, y 789 to 1032 | 76 px = 0.78 m wide x 243 px | vertical, closed; hinge at right jamb | hinge at right jamb; bright daylight gap seam at x 1259 to 1263 to left leaf | dark oak vertical boards with board joins at x 1302, 1311; bottom plinth; 3 lit slots | rg_vb_doorL, vb_leftdoor_bright | ruler overlay |
| D-09 | D-03 | left doorway seam light gap between leaves | 1 | x 1259 to 1263, y 790 to 1032, intermittent at hardware y 915 to 922 and near floor | 4 px = 0.04 m wide | vertical | between leaves | bright exterior daylight showing through | rg_vb_doorL, vb_leftdoor_bright | ruler crop |
| D-10 | D-03 | left doorway left jamb leaf hinge/strap strip | 1 | x 1177 to 1183, y 800 to 965 | 6 px wide x 165 px long = 0.06 m x 1.69 m | vertical | fixed along leaf edge at jamb | dark iron strip with knuckle breaks (hinge strap) | vb_leftdoor_bright, rg_vb_doorL | 6x brightened crop |
| D-11 | D-07 | left leaf lit slot 1 (horizontal slot, lower-left) | 1 | x 1179 to 1191, y 892 to 916 | 12 px x 24 px = 0.12 m x 0.24 m; lit cream with exterior brick/horizontal lines visible | vertical rounded rectangle | opening through leaf | exterior daylight lit | vb_leftdoor_bright, rg_vb_doorL | 6x brightened crop |
| D-12 | D-07 | left leaf lit slot 2 (double vertical slit, mid-centre) | 1 (two bars) | x 1219 to 1229, y 863 to 889; bars at 1219-1222 and 1226-1229 | 10 px x 26 px | vertical, split by mullion | opening through leaf | bright exterior light | vb_leftdoor_bright, rg_vb_doorL | 6x crop |
| D-13 | D-07 | left leaf lit slot 3 (tiny vertical slot near seam) | 1 | x 1237 to 1243, y 884 to 894 | 6 px x 10 px | vertical, rounded top | opening through leaf | dim-warm lit | vb_leftdoor_bright | 6x crop |
| D-14 | D-08 | right leaf lit slot 4 (rounded-top tall slot, upper) | 1 | x 1264 to 1276, y 823 to 850 | 12 px x 27 px = 0.12 m x 0.28 m | vertical rounded-top | opening through leaf | bright cream exterior light | vb_leftdoor_bright, rg_vb_doorL | 6x crop |
| D-15 | D-08 | right leaf lit slot 5 (rectangular slot, mid) | 1 | x 1262 to 1279, y 888 to 903 | 17 px x 15 px | near-square horizontal | opening through leaf | warm tan lit | vb_leftdoor_bright | 6x crop |
| D-16 | D-08 | right leaf lit slot 6 (small rounded slot, lower-right) | 1 | x 1308 to 1315, y 921 to 943 | 7 px x 22 px | vertical rounded | opening through leaf | bright white lit | vb_leftdoor_bright, rg_vb_doorL | 6x crop |
| D-17 | D-03 | left doorway horizontal bottom board (valance rail) | 1 | across both leaves x 1176 to 1340, y 995 to 1003 | 164 px = 1.68 m long x 8 px = 0.08 m tall | horizontal | nailed across both leaves over plinth | lighter worn oak board, wood grain visible | rg_vb_doorL, vb_ld_bottom, vb_leftdoor_bright | 10x bottom crop |
| D-18 | D-07 | left leaf bottom plinth panel with dark lock plate | 1 | plinth y 1003 to 1020, x 1177 to 1258; lock plate x 1197 to 1210, y 1005 to 1017 | panel 81 px x 17 px; plate 13 px x 12 px | horizontal panel | below bottom board; on leaf | dark wood plinth; dark iron lock/latch plate with pale keyhole highlight | vb_ld_bottom | 10x crop |
| D-19 | D-08 | right leaf bottom plinth panel with dark lock plate | 1 | plinth y 1003 to 1020, x 1263 to 1339; lock plate x 1302 to 1314, y 1005 to 1017 | 13 px x 12 px plate | horizontal | below bottom board | dark wood plinth; dark iron plate | vb_ld_bottom | 10x crop |
| D-20 | D-03 | left doorway bottom dark rail | 1 | y 1019 to 1032, x 1174 to 1342 | 168 px wide x 13 px = 0.13 m tall | horizontal | across bottom of both leaves, above threshold | dark wood | vb_ld_bottom, rg_vb_doorL | 10x crop |
| D-21 | D-03 | left doorway threshold daylight strip | 1 | y 1033 to 1038, x 1174 to 1342 | 168 px wide x 5 px = 0.05 m | horizontal | between door bottom and floor | bright exterior daylight leaking under the closed doors | vb_ld_bottom, vb_door_left | 5.5x crop |
| D-22 | D-03 | left doorway top edge light sliver | 1 | y 789 to 792, x 1178 to 1200 and x 1313 to 1338 | 2 to 3 px tall | horizontal at top corners | between leaf top and frame head | bright daylight leak | vb_leftdoor_bright | 6x crop |
| D-23 | D-03 | left doorway hardware lights/knobs at head | 2 | small bright dots at (1215, 789) and (1247, 787), plus faint bracket at (1272, 787) | 3 to 5 px | - | on leaf top edge | metal latch/pivot hardware catching light | vb_leftdoor_bright, rg_vb_doorL | 6x crop |
| D-24 | D | right doorway assembly (arch, frame, leaves, sidelight) | 1 | opening inner x 1398 to 1566; frame outer x 1392 to 1572; head apex y 775; floor/threshold y 1032 | opening 168 px = 1.716 m; height to frame apex 257 px = 2.63 m | closed | fixed | dark stained oak, curved frame, brick segmental arch, narrow glazed sidelight strip at right | rg_vb_doorR, vb_door_right, vb_rightdoor_bright | ruler overlay 5.5x |
| D-25 | D-24 | right doorway brick segmental arch, inner course | 1 course, 17 visible voussoirs (`open blocker` at haunches) | springing (1374, 768) to apex (1482, 743) to (1590, 768) | span 216 px = 2.21 m; rise 25 px = 0.26 m | segmental arch | above frame head | brick, pale mortar | rg_vb_archR, vb_archR_hi | 7x crop |
| D-26 | D-24 | right doorway brick arch, outer course | 1 course, 17 to 18 visible voussoirs (`open blocker` at haunches) | outer springing (1362, 773) to apex (1482, 730) to (1600, 776) | rise 43 px = 0.44 m | segmental arch outside D-25 | on D-25 | brick | rg_vb_archR, vb_archR_hi | 7x crop; apex y 730; segmental, NOT semicircular |
| D-27 | D-24 | right doorway curved timber head frame and jambs | 1 | head apex y 775 at x 1482, springing (1398, 786) and (1566, 786); jambs x 1392 to 1398 and x 1566 to 1572 | head rise 11 px = 0.11 m; frame 6 px; 2 curved boards | shallow curved header, vertical jambs | on floor | dark grey-green painted timber | rg_vb_archR, rg_vb_doorR | ruler crops |
| D-28 | D-24 | right doorway left leaf | 1 | x 1400 to 1500 (seam candidate), y 789 to 995 | candidate 100 px = 1.02 m wide; leaf panel height 206 px to bottom board | vertical, closed; hinge at left jamb (bright jamb gap x 1399 to 1403) | hinge at left jamb; bottom on board D-36 | dark oak vertical boards; full-height board joins at x 1432, 1459; small latches/knobs at top; 3 lit slots; horizontal latch bar at (1452 to 1468, 940 to 943) | rg_vb_doorR, vb_rightdoor_bright, vb_rd_leftleaf_hi | 5.5x to 10x ruler crops; meeting stile position `open blocker` between 1500 and 1520 |
| D-29 | D-24 | right doorway right leaf / outer panel | 1 | from seam x 1500 or 1520 to x 1555, y 789 to 995 | 35 to 55 px wide depending on seam read (`open blocker`); full-height dark groove at x 1519 to 1521 | vertical, closed; meets sidelight at x 1555 | hinged at right; bottom on board D-36 | dark oak plain panel; board join at x 1520 (full height); 1 lit slot; letter-shaped bright metal latch plate on plinth at x 1526 to 1538 | vb_rd_centre_hi, vb_rd_right_hi, rg_vb_doorR | 5.5x to 10x crops; leaf split between x 1500 hardware cluster and x 1520 groove is a picture ambiguity blocker |
| D-30 | D-24 | right doorway meeting-stile seam and top hardware cluster | 1 | top hardware at x 1499 to 1509, y 783 to 788 (two-bracket/bolt cluster); small bright knobs at (1472, 789) and (1526, 790) | brackets 10 px; knobs 4 px | at top edge of leaves | fixed at leaf top/meeting stile | dark iron latch/bolt brackets catching bright light | vb_rd_top_hw, rg_vb_doorR | 10x crop |
| D-31 | D-28 | right leaf lit slot 7 (rounded-top tall slot, upper) | 1 | x 1458 to 1471, y 824 to 851 | 13 px x 27 px = 0.13 m x 0.28 m | vertical rounded-top | opening through leaf | bright cream daylight | vb_rd_leftleaf_hi, vb_rightdoor_bright | 10x / 6x crops |
| D-32 | D-28 | right leaf lit slot 8 (vertical slot with small square panel, mid) | 1 | bright slot x 1487 to 1492, y 882 to 890; dim square outline x 1475 to 1488, y 878 to 888 | slot 5 px x 8 px; square 13 px x 10 px | vertical slot at corner of small square panel | opening through leaf | bright white light; panel recess outline | vb_rd_centre_hi, vb_rightdoor_bright | 10x crop |
| D-33 | D-28 or D-29 | lit slot 9 (thin vertical slot, mid-lower) | 1 | x 1499 to 1502, y 917 to 931 | 3 px x 14 px | thin vertical | through leaf (at seam position) | bright white light | vb_rightdoor_bright, vb_rd_centre_hi | 10x crop |
| D-34 | D-29 | lit pinhole slot 10 | 1 | at (1525, 920) | 3 px dia | round | through outer panel | single bright pinpoint | vb_rd_centre_hi, vb_rightdoor_bright | 10x crop |
| D-35 | D-24 | narrow glazed sidelight strip (right side of doorway) | 1 strip, 6 lit panes, 5 horizontal glazing bars | strip x 1555 to 1566, y 790 to 995; panes: p1 y 792-801, p2 y 809-831, p3 y 836-893, p4 y 899-924, p5 y 930-971, p6 y 976-993; bars at y 802-808, 832-835, 894-898, 925-929, 972-975 | strip 11 px = 0.11 m wide x 205 px = 2.09 m tall; bars 3 to 6 px | vertical fixed strip at right jamb | seated in door frame between leaf panel and right jamb | dark frame bars; all 6 panes show bright exterior brick/light (lit) | vb_rd_right_hi, vb_rightdoor_bright, rg_vb_doorR | 8x/5.5x ruler crops; pane y ranges read individually |
| D-36 | D-24 | right doorway horizontal bottom board (valance rail) | 1 | x 1400 to 1566, y 995 to 1003 | 166 px = 1.70 m x 8 px | horizontal | across leaves and sidelight bottom | lighter worn oak board | rg_vb_doorR, vb_rd_right_hi, vb_rightdoor_bright | 5.5x ruler crop |
| D-37 | D-28 | right doorway left plinth with dark metal plate | 1 | plinth y 1003 to 1020, x 1400 to 1500; plate x 1425 to 1438, y 1005 to 1018 | plate 13 px x 13 px | horizontal panel | below bottom board | dark wood plinth; dark metal latch plate | vb_rd_leftleaf_hi, rg_vb_doorR | 5.5x crop |
| D-38 | D-29 | right doorway right plinth with bright metal latch plate | 1 | plinth y 1003 to 1020, x 1500 to 1555; bright plate x 1526 to 1538, y 1004 to 1017 | plate 12 px x 13 px | horizontal | below bottom board | bright silver/brass latch plate with dark slot | vb_rd_right_hi, vb_rightdoor_bright | 8x crop |
| D-39 | D-24 | right doorway bottom dark rail and threshold light strip | 1 rail + 1 strip | rail y 1019 to 1032, x 1398 to 1566; light strip y 1033 to 1038, x 1398 to 1566 | rail 168 px x 13 px; light strip 168 px x 5 px | horizontal | across doorway bottom | dark wood rail; bright exterior daylight under gap | rg_vb_doorR, vb_rightdoor_bright | 5.5x crop |
| D-40 | D-24 | right doorway light leak along left jamb and seam | 1 | left jamb gap x 1399 to 1403, y 790 to 995 (bright, break at y 915 to 925); seam gap at x 1500 to 1502 broken at y 915 to 925 | 4 px wide | vertical | between leaf edge and jamb | bright exterior daylight | vb_rd_leftleaf_hi, vb_rightdoor_bright | 8x crop |
| D-41 | D-24 | right doorway top leaf hardware dots | 3 | at (1472, 789), (1510, 787), (1526, 790) plus bracket at (1502, 785) | 3 to 5 px | - | on leaf top edge | metal knobs/latches | vb_rd_top_hw, rg_vb_doorR | 10x crop |

#### 1.13 Floor and aisle (`FLR`)

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FLR-01 | FLR | floor plane | 1 | full hall footprint, visible from y 940 (stage front) to bottom 1530 in hero | 2720 px wide; hall 28.0 m long per plan | horizontal z 0 | on hidden joists | worn warm mid-brown timber boards, dusty joints, scuffed finish | ac_floor_all, gh_floor_all, ev_pool_floor, vb_floor, swl_floor, swr_floor | whole-picture floor bands |
| FLR-02 | FLR-01 | floor planks | along-hall boards; count across width `open blocker` | boards run along y in hero (converge toward stage), run left-right in swl/swr, toward doors in vb | plank width 63 to 70 px at y 1460 foreground = 0.17 to 0.19 m (derived with hero camera model horizon y 845, focal 2371 px); plan 0.2 to 0.25 m | along y (hall length) | butt-jointed end to end, staggered; paired dark nail heads at butt joints visible | warm brown wood with long grain, darker worn edges, lighter worn centres; knots and cracks | gh_patch_left, ev_pool_floor, vb_patch_floor, ac_patch_right | visual count and projection; seam-profile script too noisy (grain) for exact automatic count |
| FLR-03 | FLR-01 | butt joints and nail heads | pairs at each butt joint; counts `open blocker` | visible joints e.g. gh (780, 1290), ac (1380, 1445), swr (1800, 1440); pairs of dark nail dots 4 to 5 px apart at board ends | nail head 3 px dia | crosswise seams | on joists below | dark iron nail heads, darker end grain lines | gh_patch_left, ev_pool_floor, swr_patch_floor | visual zoom; exact total not countable across all pictures |
| FLR-04 | FLR-01 | worn centre-aisle path / scuff pattern | 1 | along centre aisle from stage steps to foreground, hero x 1160 to 1560 widening to 1000 to 1750 at bottom; darker track than outer floor | - | along y | surface wear only | darker patina, boot scuffs, dust in board joints; lighter scuff band across stage front | ac_floor_all, gh_floor_all, ev_pool_floor | visual reading of floor bands |
| FLR-05 | FLR-01 | free-standing items inside centre aisle | 0 | aisle clear in all six pictures: hero x 1180 to 1640 at y 1000 to 1500 (world final x -1.285 to +1.285); vb centre floor clear between table (screen left) and cape rack/workbench (screen right) | - | - | - | - | ac_floor_all, gh_floor_all, ev_pool_floor, vb_floor, swl_floor, swr_floor | full-floor sweep of all six pictures returned zero items in the centre aisle |
| FLR-06 | FLR | dark folding frame with leather straps/harness and red-brown case on floor right of aisle | 2 pieces (frame+straps, small case) | hero px ac/gh/ev: frame and straps at x 1615 to 1760, y 1140 to 1195; small red-brown case immediately behind at x 1700 to 1755, y 1108 to 1150; visible in ac, gh, ev; same clutter at swr left-bottom floor x 1300 to 1450, y 1300 to 1400 | object 145 px wide x 55 px deep (derived across floor, scale `open blocker`); `open blocker` exact world position; placed right of aisle between crate_right_1 and vanishing cabinet | lies flat on floor, slightly collapsed; long axis along image x | rests on floor z 0 | blackened wooden/metal folding X-frame (like a folding campaign stretcher/stand) with a heap of dark leather straps and a small red-brown leather case beside it; NOT present in plan or layout.json | ac_floor_obj, ev_floor_obj, ac_patch_right, swr_patch_floor, swr_floor | 4x crops in ac/ev; missing from plan list |
| FLR-07 | FLR | small round dark-red case at diamond box stand foot | 1 | gh px x 1598 to 1626, y 1080 to 1104 | 28 px dia | flat on floor | on floor at stand front-left foot | dark red-brown round case with rim, possibly hatbox/case lid | gh_floor_stagefront | zoom crop; see also DB-13 |

#### 1.14 Stage-flank walls, recesses and brick pilasters (`W`) — centre/stage zone

| id | parent | item | count | position | size | orientation | support/contact | material/parts | source crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W-01 | W | left stage-flank dark arch-topped recess/opening (left wall near y -11.2) | 1 | hero gh px visible dark arch x 981 to 1026, top y 833 to 931 (partly behind rolled poles); swl px x 1891 to 2002, top y 893, visible down to stage/deck y 1033 | swl visible width 111 px; arch top rounded, apex at (1947, 893); depth not readable; plan S21 assumes 1.5 wide x 2.9 tall brick recess | vertical, arch top | cut in brick wall face between engaged piers | dark interior (near-black), rounded/segmental arch head; no visible brick ring inside | swl_stageflank_recess, gh_leftflank_wide, swl_stage_right, swl_wall_mid | 4.5x brightened crop; swl scale at wall not anchorable (`open blocker` metres) |
| W-02 | W | right stage-flank dark blue-grey vertical-plank panel/recess with flat timber lintel | 1 | hero gh px panel x 1717 to 1769, y 803 to 997 (bottom hidden by cabinet/ladder); bay between brick piers x 1663 to 1769; flat lintel beam above at y 757 to 780 | panel 52 px wide = 0.50 m (derived at 96 px/m stage-flank depth); visible height 194 px = 2.02 m; bay width 106 px = 1.10 m | vertical, flat-topped rectangle (NO arch) | set in brick wall bay; behind cabinet and A-frame ladder on floor | dark blue-grey vertical timber boards, slightly reflective paint; flat grey timber lintel beam above; brick piers both sides | gh_rightflank_wide, gh_rightstageflank, gh_stage_wide | 3.5x brightened crop; differs from plan S21 symmetric arched brick recess |
| W-03 | W | brick pier/pilaster flanking right flank bay, left side (next to stage right edge) | 1 | gh px x 1634 to 1669, y 700 to 1000 | 35 px wide; full height visible | vertical, engaged, project from wall | bonded to brick wall | red-brown brick, worn edges | gh_rightflank_wide, gh_stage_wide | 3.5x crop |
| W-04 | W | brick pier/pilaster flanking right flank bay, right side | 1 | gh px x 1769 to 1797, y 700 to 1000 | 28 px wide | vertical engaged | bonded to wall | brick | gh_rightflank_wide | 3.5x crop |
| W-05 | W | brick pilaster left of recess W-01 (left wall stage flank) | 1 | swl px crop x 100 to 180 of swl_stageflank_recess = orig x 1882 to 1900; full height behind stage props | 18 px wide visible | vertical engaged | bonded to wall | brick, slightly proud with shadow at edge | swl_stageflank_recess, swl_leftmid_lantern | 4.5x and 3x crops |
| W-06 | W | brick pilaster on left wall above shelf left_a (behind lantern WLN-01) | 1 | swl px around orig x 760 to 790, y 700 to 900 | 30 px wide visible | vertical engaged, with cap under eaves | bonded to wall | brick, slightly proud; lantern hung on its left side | swl_leftmid_lantern | 3x crop |
| W-07 | W | brick pilaster on right wall behind workbench (swr) | 1 | swr px around orig x 1025 to 1050, y 640 to 1100 | 25 px wide visible | vertical engaged full height | bonded to wall | brick, shadow line at right edge | swr_wall_bright, swr_center_wall | 1.6x brightened crop |
| W-08 | W | blind brick arch on right wall behind workbench (plan S21) | 0 visible | searched brightened swr wall x 850 to 1800, y 620 to 1100 and gh right wall x 1950 to 2720 | - | - | - | NOT FOUND in pictures; plan S21 claim unsupported | swr_wall_bright, gh_rightwall_bright | brightened wall crops |
| W-09 | W | entrance gable brick pilasters | 0 | vb gable wall x 500 to 2200 | - | - | - | plain brick, none on gable | vb_doors_wide, vb_gable_upper | whole-gable crop |

---

### 2. Lighting table per state

Sampled colours are sRGB values averaged over the named box in the named picture. Colour temperature in kelvin is not measured (camera white balance unknown) and is left to the plan's named values; where the plan names a K value it is repeated in brackets.

#### 2.1 gh — golden hour (MISSING from plan section 6)

Sun enters through the right-hand roof slope windows on screen right (world -x side), visible in `gh_upper_right`: bright arched windows at px x 1750 to 2100, y 200 to 520. The shaft runs diagonally from upper right to lower left across the upper stage and lands on the curtain right-of-centre and the stage top left-of-centre.

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| GH-S1 sun | directional low sun through right-slope roof windows | windows px 1750 to 2100, y 200 to 520; shaft visible from (1650, 650) through stage top to (1280, 860) | travels down-left and toward camera-left (world +x), shallow elevation; long diagonal shafts | strong warm golden; window top 5% sample RGB (251, 246, 238) blown white; floor patch RGB (226, 189, 144); shaft haze visibly bright in dust | floor pools on left half: P1 (972-1241, 1086-1167), P2 (1092-1275, 1044-1073), P3 (758-1133, 1246-1321), P4 (612-1079, 1316-1435), smaller P5 (1164-1283, 988-1029) on left steps and floor; P6 stage-top strip (1086-1440, 942-961). Patches show 3 to 5 long parallel bright slats separated by thin bar shadows (window glazing bars); broad soft shadows of truss members cross the slats. Curtain lit warm around x 1250 to 1520, y 720 to 940 (lit RGB 119, 84, 67 vs dark fold 104, 61, 55). Armchair top/right and sideboard brass catch warm rims; long shadows fall left-down. Left floor shadow RGB (138, 112, 90). |
| GH-S2 sky fill | cool sky through windows | windows as above | diffuse | weak, outside blown white | soft lift in roof/truss tops; no interior ambient wash |
| GH-S3 bounce | floor and stage bounce | under sun patches | upward | low, warm | warm under-lit planes near patches |
| GH-P all practicals | off; ev-only fixture meshes absent | - | - | 0 | no hanging lanterns, no bracket lantern, no tripods, no worklamp drawn; table lantern TLN-01 and candlesticks CND-A/C/B present unlit; no flames; glass dark clear |

#### 2.2 ac — afternoon (plan A1 to A4)

Sun enters through the left-hand roof slope windows on screen left (world +x side), visible in `ac_upper_left` at px x 650 to 1050, y 180 to 500. Shafts cross down-right across the stage; pools fall on right half floor.

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| AC-A1 sun | directional sun through left-slope roof windows | windows px 650 to 1050, y 180 to 500; stage shafts from upper left toward curtain centre-right | down-right (world -x), steeper than gh | strong neutral white; window top 5% RGB (240, 239, 237); floor patch RGB (240, 218, 186) | floor pool groups on right half: (1634-2079, 1318-1433); (1586-1967, 1244-1319); slatted column near stage-right (1464-1525, 1042-1069), (1502-1581, 1104-1157), (1586-1755, 1112-1163); stage-top pool (1372-1431, 952-961); small foot-step patches (1478-1499, 956-959). Patches show 4 to 6 parallel bright slats separated by thin bar shadows; broad truss shadows cross. Curtain lit warm around x 1340 to 1500, y 700 to 900; sideboard front-left and armchair seat catch sun. Dust sparkles visible in beams across x 1100 to 1500, y 700 to 950. Floor shadow RGB (139, 112, 91). |
| AC-A2 sky fill | sky through roof windows | same | diffuse | weak cool pale blue-white | window panes read white; soft lift in roof timbers/far corners |
| AC-A3 bounce | warm timber bounce | under pools | upward/inward | low | warm fill on right-wall/bench faces |
| AC-A4 all practicals | off | - | - | 0 | table lantern TLN-01 and candlesticks CND-A/C/B present unlit; ev-only fixtures (tripods, hanging lanterns, bracket lantern, worklamp) ABSENT from picture (plan A4 says "stage spots dark", implying fixtures present: contradiction) |

#### 2.3 ev — evening (plan E1 to E16)

Visible lit fixtures in the accepted picture: 3 hanging pagoda lanterns (HLL, HLC, HLR), 1 bracket hurricane lantern on left post (PL), 1 desk lamp on right bench (WL), 3 candles (CND-A/C/B), 1 table oil lantern (TLN-01); total 9 lit sources. Visible warm beams in dust from the two tripod spotlights. Door lanterns, floor lantern, right-post bracket lantern, stage-side post lanterns, aisle_b and entrance lanterns are NOT visible in ev (not drawn).

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| EV-E1 low sun | weak low sun through right roof-slope windows | windows on screen right px 1700 to 2150, y 180 to 520 | grazing down-left | weak; window top 5% sample RGB (126, 111, 102) dim warm-grey (plan says deep blue ~10000 K; picture sample is warm-grey, no blue) | no crisp floor sun patch detected in ev (floor warm threshold scan found no sun patch group); faint warm haze on upper right timbers; dusk sky outside glass dim |
| EV-E2 dusk sky | dim sky fill | windows | diffuse | very low | faint cool-grey wash on roof/gable edges |
| EV-E3L left spotlight | spot on tripod, emissive lens SPL-07 | lens centre (1136, 787); head bbox 1098-1168, 762-820 | down-right toward armchair and curtain centre-left; dust cone spreads from lens to (1200-1400, 760-950) | strong warm; lens core RGB (251, 241, 208), top 5% (253, 251, 234) [plan ~3000 K], mock power 585 W | bright warm pool on curtain behind armchair (x 1200-1400, y 740-945); armchair back/seat rim-lit; warm spill on stage deck front from x 1143 to 1495, y 944 to 961; crisp armchair shadow on curtain; visible hazy cone in dust |
| EV-E3R right spotlight | spot on tripod, emissive lens SPR-04 | lens centre (1585, 786); head bbox 1558-1630, 762-820 | down-left toward sideboard and curtain centre-right; dust cone spreads to (1360-1580, 760-950) | strong warm [3000 K per plan], mock 585 W | bright pool on curtain behind sideboard (x 1360-1590, y 740-945); sideboard brass and front drawers brightly lit from front-left; warm spill on stage deck x 1300-1560, y 944-961; crisp sideboard leg shadows on curtain; visible hazy cone |
| EV-E4L hanging lantern HLL | point/wide emissive glass + bulb | body (1157, 689) | downward | warm; glass RGB (amber glow) [2700 K per plan]; chain anchor (1158, 580) | warm light on curtain top-left and left drape top around x 1100-1250, y 690-800; reflected glow on stage-left floor edge |
| EV-E4C hanging lantern HLC | point/wide emissive glass + bulb | body (1360, 646) | downward | warm; bright core (1356-1365, 634-647) | lights brick band above curtain heading and curtain top centre x 1250-1450, y 660-760; contributes to centre aisle floor pool |
| EV-E4R hanging lantern HLR | point/wide emissive glass + bulb | body (2011, 645); chain anchor hook (2000, 423) | downward | warm; core (2008-2017, 652-667) | glow on rafter/brick near post and right-mid floor; pool partly outside frame right |
| EV-E4 centre aisle floor pool (from HLC/HLL/HLR) | pool | upper lobe x 1171-1532, y 1032-1082; main lobe x 1136-1543, y 1111-1186 | centred on aisle in front of stage | warm; pool RGB (183, 132, 87) vs dark floor (72, 55, 43) | soft-edged ellipse with two overlapping lobes; dark floor beyond y 1250 |
| EV-E6 candles CND-A/C/B | 3 tiny flames | flames a (2205-2222, 1062-1093), c (2280-2297, 1040-1078), b (2510-2530, 1040-1080) | point | tiny, warm 1900 K per plan; hottest flame sample top 5% RGB (254, 250, 211) | bright specular sparkles on crystal ball (highlights), tablecloth warm pool x 2180-2700, y 1200-1360, gilded ball stand edges, card edges; small soft shadows |
| EV-E6-L table lantern TLN-01 | oil lantern flame + glowing glass | flame (2620-2629, 1242-1263); glass centre RGB (226, 190, 134), hottest (254, 247, 215) | point local | warm 2400 K per plan | warm glow on right tablecloth edge, lantern base and nearby cards x 2550-2700, y 1150-1350; glass amber-orange |
| EV-E7 workbench lamp WL | desk lamp bulb/shade interior | shade interior (1962-2005, 930-939) | down onto bench boxes under shade | small-medium warm 2800 K per plan; brightest warm cluster area 50 at half-res | local warm pool on box tops below shade around (1960-2050, 940-1010) and bench clutter; shade dome bright brass highlight; no general bench wash |
| EV-E8 left post bracket lantern PL | hurricane lantern flame + glass | flame (592-605, 708-727); body (574-624, 628-751) | point/wide | warm 2700 K per plan; bright warm-white core with orange glass | warm pool on left post face, cape rack area and brick behind, around x 520-680, y 640-900; bright orange reflection on post grain |
| EV-E10 fixture glow | emissive surfaces | lenses, lantern glass, flames, candle wicks | - | as above | bright points and small halos at each of the 9 sources |
| EV-E11 bounce and mist | bounce from pools; dust haze in spot cones and sun shaft | in cones and pools | - | low warm | warm bounce on nearby props; dark gaps between pools; dark roof corners |
| EV E9/E12/E13/E14/E15/E16 (door lanterns, floor lantern, right-post lantern, entrance lantern, stage-side post lanterns) | not in picture | - | - | - | absent from ev picture; plan/layout list them as inferred/owner additions |
| EV-E5 fourth/aisle_b lantern | not in picture | - | - | - | absent from ev (plan marks inferred) |

#### 2.4 vb — village-back (entrance end) lighting state

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| VB-S1 sun | warm low sun from upper-left roof slope (screen left) | bright window group screen upper-left; warm haze across gable top-left; window top 5% RGB (233, 225, 215) | down-right across entrance floor | strong warm; floor patch RGB (232, 196, 149) | floor pools screen-right of doors: (1478-1777, 1114-1211), (1568-1955, 1298-1417), (1634-2077, 1428-1519); pools show 3 to 4 parallel bright slats separated by bar shadows; warm wash on left and centre gable brick around arches; bright haze top-left |
| VB-S2 sky fill | sky through windows | windows | diffuse | moderate | neutral fill on brick |
| VB-S3 door backlight | exterior daylight through door gaps | under doors y 1033-1038 both doorways; leaf seam and jamb slits; 10 small lit slots; 6-pane sidelight | into room | bright white-cream | bright threshold strips on floor at door bases (x 1174-1342 and 1398-1566); bright panes at slots D-11 to D-16, D-31 to D-34, D-35 |
| VB-P practicals | all off | table lantern TLN-01 and candles visible unlit on table at bottom-left (2 candles visible from this angle, unlit); no door lanterns, no hanging lanterns, no tripods, no worklamp drawn | - | 0 | - |

#### 2.5 swl — side wall left lighting state (daylight)

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| SWL-S1 sun | daylight sun through roof windows (off-frame upper) | window top 5% RGB (202, 200, 200) | pools on floor from stage front toward foreground | bright neutral-warm; floor patch RGB (185, 148, 108) | floor pools: (646-1241, 1394-1485), (1384-1875, 1178-1297), (372-895, 1484-1529), (1844-2143, 1148-1187) with slat bars; stage-top sunlit strip (2142-2393, 1032-1053); shadows cast toward lower-left from trunks, cape rack, table |
| SWL-P practicals | off or absent | arch lantern on prop table unlit; wall lantern WLN-01 on brick unlit; no tripods, no hanging lanterns, no table lights in frame | - | 0 | no flame, no glow |

#### 2.6 swr — side wall right lighting state (daylight)

| source | kind | picture position | aim | power / colour | pools, shafts, shadows (px) |
| --- | --- | --- | --- | --- | --- |
| SWR-S1 sun | daylight sun through roof windows | - | pools on right-side floor foreground | bright neutral-warm; floor patch RGB (232, 190, 141) | floor pools: (1750-2247, 1382-1521), (1722-2067, 1330-1385), sunlit patch around crate/backdrops (1664-1781, 1150-1297); slat shadows visible across crate and rolls |
| SWR-P practicals | off or absent | floor lantern FL-01 by post unlit clear glass; no worklamp on bench; no bracket lanterns on posts; no tripods; no hanging lanterns | - | 0 | no flame, no glow |

#### 2.7 Fixture presence matrix (what each picture actually draws)

| fixture | gh | ac | ev | vb | swl | swr |
| --- | --- | --- | --- | --- | --- | --- |
| 3 hanging pagoda lanterns (HLL, HLC, HLR) | absent | absent | lit (3) | absent | absent | absent |
| 2 tripod spotlights (SPL, SPR) | absent | absent | lit (2) | absent | absent | absent |
| left-post bracket hurricane lantern (PL) | absent | absent | lit | absent | absent | absent |
| workbench desk lamp (WL) | absent | absent | lit | absent | absent | absent |
| table candlesticks a, b, c | unlit | unlit | lit (3 flames) | unlit (2 visible) | out of frame | out of frame |
| table oil lantern (TLN-01) | unlit | unlit | lit | unlit | out of frame | out of frame |
| floor lantern FL-01 (swr, by right post) | not visible | not visible | not visible (occluded by table) | not visible | out of frame | unlit |
| wall lantern WLN-01 on brick above shelf_left_a | absent | absent | absent | absent | unlit | out of frame |
| arch lantern on prop table | unlit | unlit | unlit | out of frame | unlit | out of frame |
| door lanterns, right-post bracket lantern, stage-side post bracket lanterns, aisle_b lantern, entrance lantern | absent | absent | absent | absent | absent | absent |
| round case / floor litter | see FLR | see FLR | see FLR | - | - | - |

---

### 3. Missing from plan / layout.json (stage, centre, floor, entrance, lighting)

1. **Golden-hour lighting state (gh)**: plan section 6 has only Afternoon and Evening. gh has its own sun direction (through right-slope windows, screen right), a strong visible diagonal shaft across the stage, curtain and armchair/sideboard warm rim light, left-floor pools in four groups with slatted bar shadows, and lit left steps/stage top (GH-S1). No row exists in the plan or `layout.json`.
2. **Curtain rail end standards (CUR-03, CUR-04)**: vertical iron bars at x 1086-1093 and 1627-1634 full height from rail to stage floor, to which the tie-back cords anchor (CUR-14, CUR-19). Plan has one rail row; no standards and no cord anchor points.
3. **Second (lower) curtain rail rod (CUR-02)**: thin rod at y 695-699 carrying the back curtain; plan has one rail at z 3.42.
4. **Pale scalloped lace trim along back curtain heading (CUR-06)**: 7 px tall (0.08 m), pale grey/cream scalloped lace, not velvet; not represented by the plan's "gathered heading strip 0.16 tall" nor by "swagged valance with fringe".
5. **Centre pull cord/hank (CUR-10)** at x 1354-1356 hanging from the heading, visible in gh/ac/ev.
6. **Drape hanging rings** on upper rod (9 visible per drape, CUR-11, CUR-17) and **drape top gather folds** (CUR-13, CUR-21).
7. **Side drape cords/knots/tassel heads/skirts and tails** as separate child pieces (CUR-14/15/16, CUR-19/20), with measured anchor pixels.
8. **Armchair tuft buttons (CHR-05)**: 17 visible buttons at listed pixels; plan has no row or count. **Carved crest (CHR-03)**, **seat rail carving (CHR-09)**, **four individual legs (CHR-10 to CHR-13)**, **two arms (CHR-06, CHR-07)** not expanded as child rows.
9. **Sideboard / levitation box parts**: only one combined plan row. Missing child rows for 4 legs (SB-04), table top/apron (SB-02, SB-03), chest body/top (SB-05, SB-06), 2 front drawers (SB-07, SB-08), end drawer with drop-ring pull (SB-09, SB-13), 2 bail pulls (SB-11, SB-12), inlay borders (SB-14), corner mounts/brass strips (SB-15).
10. **Stage-top chest (crate_stage_left) parts**: front face with stencil, top/lid with pale strip and curved handle, 3 pale metal corner straps, pale edge trim (STG-08a to STG-08d).
11. **Stage deck boards and nosing strip, skirt top rail, individual skirt boards**; plan S16 row has no board count or skirt rail rows.
12. **Spotlight parts**: 3 legs, pole, 2 collars, U-yoke, drum, bezel, lens, top knob/lever, side clamp screw for each of SPL and SPR (SPL-02 to SPL-09, SPR-02 to SPR-05). Plan has one row per spotlight with no child parts and no lens emission samples.
13. **Hanging lantern parts**: chain, hook, ring, cap finial, pagoda roof, 4 panes + corner ribs/brackets, base, drop finial, flame/bulb emission (HLL-01 to 06, HLC-01 to 06, HLR-01 to 05). Plan has 5 single-row lanterns; only 3 are drawn and their anchors differ from plan (left at beam (1158, 580); centre above frame; right on a rafter ceiling hook at (2000, 423)).
14. **Bracket hurricane lantern parts (PL-02 to PL-10)**: backplate and 2 screws, arm with scroll brace, hook, wire bail, vented chimney cap, glass globe, 2 side guard tubes, crossed X guard wires, fuel tank with filler knob, flame emission. Plan calls it "iron/glass lantern"; the picture shows a brass hurricane storm lantern.
15. **Workbench desk lamp parts (WL-02 to WL-08)**: dome shade, neck, knob, upper arm, elbow hinge, lower arm, hidden base (blocker), bulb emission; plan has one row.
16. **Table light parts**: candlestick bases/stems/cups/candles/wicks/flames individually for a, c, b; oil lantern base, knob, globe, 2 air tubes, chimney cap, bail, X guard wires, flame (TLN-01/TLN-02). Plan rows exist for the three candlesticks and lantern, but with no parts or flame emission values.
17. **Floor lantern (FL-01, swr) and wall lantern on brick (WLN-01, swl)**: FL is a plan row but has no parts; WLN-01 is recorded in the plan as a view conflict and deliberately not built as a second fixture, so it exists in the picture and not in the layout.
18. **Door leaves and parts**: left doorway 2 leaves, right doorway 2 leaves + fixed 6-pane glazed sidelight strip; bottom horizontal oak board per doorway (D-17, D-36); plinth panels and 4 metal lock/latch plates (D-18, D-19, D-37, D-38); bottom dark rails (D-20, D-39); threshold daylight strips (D-21, D-39); 10 lit slots (D-11 to D-16, D-31 to D-33, D-34) with per-slot px boxes; seam and jamb daylight leaks (D-09, D-22, D-40); top hardware clusters/knobs (D-23, D-30, D-41); two-course brick segmental arches over each doorway with voussoir counts (D-04, D-05, D-25, D-26); curvature of the timber head frame (D-06, D-27). The plan S20 describes "semicircular head radius 1.1; iron vertical strap and 3 horizontal bands" — none of this appears in the picture.
19. **Floor clutter object (FLR-06)**: dark folding frame with leather straps/harness and small red-brown case lying right of the aisle between crate_right_1 and the cabinet, visible in gh, ac, ev (and matching clutter in swr left floor). No row in plan or layout.json.
20. **Small round dark-red case/lid at diamond box stand foot (DB-13/FLR-07)**: visible in gh floor crop; no row.
21. **Diamond box parts**: brass corner mounts, edge banding, keyhole plate, stand top frame, 4 legs, X stretcher, red strap with brass buckle; plan has one combined row.
22. **Stage-flank features**: left arch-topped dark recess/panel (W-01), right flat-topped blue-grey vertical-plank panel with flat timber lintel between two brick piers (W-02), brick piers flanking it (W-03, W-04), brick pilaster left of W-01 (W-05).
23. **Golden-hour absence of ev fixtures** is not recorded as a picture fact: the plan/layout builds tripods, hanging lanterns, bracket lanterns and worklamp in every state; the pictures draw them only in ev (for the worklamp also absent from swr; tripods absent from swl/swr/vb).
24. **Plan has "human_scale_figure" only as mock-up aid** (not a picture item); no other item found inside the centre aisle in any picture (confirmed 0).

### 4. Plan contradictions (plan file `local/concepts/warehouse/scene-plan.md`, `layout.json`)

1. **Valance**: S18 (line 290) says "gathered heading strip 0.16 tall under the rail; no swagged pelmet". Census row (line 340) says "swagged valance with fringe"; section 5 (line 508) says "swagged valance". Pictures show a 7 px (0.08 m) pale scalloped lace trim band, no swag, no fringe.
2. **Back curtain pleats**: census (line 340) says "back curtain 30 pleats"; S18 gives no count. Pictures show 12 visible gather tucks on the exposed span (px listed), fold ridge pitch 12 to 13 px (24 visible ridges on the exposed 312 px; total behind drapes `open blocker`), which implies 40 ridges across the full cloth if pitch is uniform; 30 is not supported by the visible headings.
3. **Side drape plane**: S19 (line 291) puts side drapes at y -10.1 (3.6 m in front of the curtain at y -13.68) and width 0.6 m at tie and floor. Pictures show them hanging on the same rail plane as the back curtain (in front of it by ring thickness only), top gathered width 113 to 116 px = 1.24 to 1.27 m (vs 0.6 m), tied at z 1.48 to 1.52 m (vs tie-back z 1.72), tassel down to z 1.05 m (vs tassel z 1.52).
4. **Curtain rail height and count**: S18 gives rail z 3.42 single rail. Picture has two rods: upper rod z 3.53 m (camera y +12.5 scale) to 3.68 m (curtain-height scale) and lower rod z 3.24 m to 3.37 m; cloth top at z 3.17 to 3.30 m; no vertical standards in plan.
5. **Curtain width vs stage**: S18 final curtain 5.577 m (base 7.15) against stage 5.772 m (ratio 0.966). Picture cloth/rail span 542 px against stage 616 px (0.88), and after depth correction the curtain set is wider than the stage by 0.3 to 0.55 m in total (scale bracket).
6. **Armchair**: row line 355 says "carved dark wood frame" and height 1.35 m. Picture frame is gilded/cream carved wood; measured height 117 px = 1.16 to 1.18 m (derived at 99 to 101 px/m); width 96 px = 0.95 m matches plan. Tuft buttons 17 visible are not in the plan.
7. **Levitation box / sideboard**: row line 356 says "six-leg console table with lower shelf", "brass vertical straps and corner plates", size 1.82 x 0.66 x 1.22. Picture shows a FOUR-leg table (SB-04), NO lower shelf, NO stretcher; two front drawers with brass bail pulls and inlay borders, one visible end drawer with drop-ring pull; brass edge moulding and corner mounts; overall bounding 154 px = 1.54 m wide x 101 px = 1.01 m high (chair width 96 px = 0.95 m anchor; swl ratio 1.52 and height 1.03 m agree); plan width and height are larger. The visible end face in hero view means the chest is yawed (plan yaw 0).
8. **crate_stage_left**: row line 381 gives 0.65 x 0.45 x 0.50 at (3.35, -10.0, 0.55) base. Picture chest front is 0.47 to 0.51 m wide x 0.52 m tall, sits 1.4 m behind the stage front lip at the stage's left corner (hero px y 953 base vs lip y 963), world x centre about +2.87 m.
9. **Stage steps**: S17 gives base flights 1.0 m wide at base x 1.45 to 2.45 (final 0.78 m wide at 1.131 to 1.911 per final-frame reference). Picture flights are 0.92 to 0.94 m wide (101 px at 107.3 px/m) spanning world x 1.35 to 2.30 m, centres +/-1.82 m, gap between flights 2.74 m. Final-frame plan steps are 0.14 to 0.16 m too narrow and 0.30 m too close to centre; gap is 0.48 m too small.
10. **Stage spotlights**: row line 357 and pose schedule put tripods at (+/-2.5, -10.05, 0.55) with feet y -10.47 to -9.63 (0.03 m from front edge), footprint 0.75 m, heads z 1.97. Picture: feet stand 0.12 to 0.20 m in from the front lip height (px 941-947 against lip 963; depth 1.5 to 2.2 m behind front edge using 7.07 px/m plane projection), foot spread 0.56 m, lens height 1.62 m above deck (hub z 2.17), and only in ev.
11. **Loading doors**: S20 and final-frame reference give 2.2 wide x 3.4 m to arch top, semicircular head radius 1.1 (final 0.858), arch springs z 2.3, 0.6 m pier (S20) vs final gap 0.468 m, iron vertical strap and 3 horizontal bands. Picture: opening width 168 px = 1.72 m (matches final width), height floor to timber head apex 256 px = 2.62 m, brick arch apex 302 px = 3.08 m (plan 3.4 too tall by 0.3 m); arch is a shallow SEGMENTAL brick arch, rise 0.10 m at timber frame and 0.36 m at outer brick ring, springing z 2.73 m (not z 2.3, not semicircular); two brick courses with 17 visible voussoirs each; NO iron straps and NO horizontal bands on the leaves; leaves are plain dark vertical boards with a horizontal bottom board, plinth panels and lock plates; 4 leaves total (2 per doorway); right doorway has a fixed narrow 6-pane glazed sidelight strip (0.11 m wide) that the plan does not mention; 10 small lit slots and daylight gaps are not recorded.
12. **Pier**: S20 text says 0.6 m brick pier between doors; measured 45 px = 0.46 m; final-frame reference (door centres +/-1.092, width 1.716) implies 0.468 m, so S20 text contradicts the plan's own final frame and the picture.
13. **Wall recesses**: S21 says both stage-flank recesses and a right-wall blind arch are 1.5 wide x 2.9 tall arched brick recesses. Picture: left flank is arch-topped dark opening (W-01); right flank is a flat-topped blue-grey vertical-plank panel/recess 52 px wide (0.50 m derived) with a flat timber lintel, between two brick piers (W-02 to W-04); no blind arch is visible on the right wall in swr or gh.
14. **Floor planks**: S01 says 0.2 to 0.22/0.25 m wide; measured foreground plank pitch 63 to 70 px = 0.17 to 0.19 m (projection method).
15. **Aisle width**: section 3 and section 8 use final clear aisle x [-1.4, +1.4]; `layout.json` `clear_aisle.x` is [-1.4, 1.4] while section 7/showing/cycle-5 text and the plan header quote final [-1.285, 1.285] (base +/-1.647 x 0.78). Internal inconsistency.
16. **Lighting fixture presence per state**: plan A4 ac says "stage spots dark" and builds tripods/lanterns/worklamp in all states; pictures draw tripods, hanging lanterns, bracket lantern and worklamp only in ev (and worklamp absent from swr, bracket absent from gh/ac/swl/swr/vb). Plan E2 says ev windows read deep blue ~10000 K; sampled dusk window top 5% is RGB (126, 111, 102), a dim warm-grey.
17. **Hanging lantern mapping**: plan E4/rows put stage apron at (0.3, -8.4, 3.95) and aisle_a at (1.1, -2.8, 4.15) (plan values marked with tilde). Picture: left-of-centre lantern at px (1157, 689) hangs from a beam at (1158, 580) and looks smaller/farther; centre lantern at px (1360, 646) hangs from a chain rising out of the top of the frame above y 520; right-mid at px (2011, 645) hangs from an iron ceiling hook on a diagonal rafter at (2000, 423). Anchor heights and x positions are not reconciled with the plan coordinates, and the plan's extra lanterns (aisle_b, entrance) are not drawn.
18. **Door lanterns**: lighting-plan.md says wall lanterns flanking the loading doors are "visible in the back view"; view-back shows plain brick either side of both doorways with zero lanterns. Plan E9 correctly marks them inferred, contradicting lighting-plan.md.
19. **Stage-flank curtain width**: header says curtain 5.57 m and stage 5.77 m; picture curtain is wider than stage (see item 5).
20. **Diamond box size**: plan 0.5 x 0.4 x 1.5; hero box front 45 px x 63 px = 0.45 m x 0.63 m; swr view box front appears wider than tall (148 px x 133 px) — view conflict recorded as blocker rather than a plan number.
21. **Wall lantern WLN-01**: section view-conflict row decides to keep only pier_lantern; the swl picture shows a distinct unlit dark lantern on a wall hook on the brick above shelf_left_a (WLN-01), which the plan records as "the same fixture in a different position" — the picture shows a different lantern type and a wall mount, not a post bracket.

### 5. Unmeasurable blockers

1. **Curtain pleat total**: gather/ridge count behind the side drapes cannot be read; only the 12 gathers and 24 ridges on the exposed span are measured.
2. **Lace trim scallop count/pitch**: profile threshold crossings unreliable (19 crossings across 311 px); exact scallop count open.
3. **Curtain plane scale**: curtain height reads 2.60 m at camera y +12.5 and 2.75 m at plan height anchor; tie-back z reads 1.47 to 1.52 m depending on scale; curtain horizontal width carries the same 5 to 10 % method spread.
4. **Stage left/right corner px**: left corner occluded by ladder/props in hero; stage front measured 1052 to 1668 with left edge partly hidden.
5. **Stage deck board count and direction**: seam contrast too low at hero and swl scale.
6. **Armchair hidden tuft buttons**: rows 4 to 6 partly occluded by left arm; 17 visible counted, hidden count open.
7. **Armchair rear-leg geometry, sideboard hidden +x end face**: not visible in any accepted picture (sideboard opposite end: matching drawer unknown).
8. **Sideboard yaw**: non-zero (end face visible in hero) but exact yaw angle cannot be separated from width in a single view; swl view gives a cross-check only.
9. **Spotlight footprint and aim points**: exact world feet position, tripod foot y spread and cone aim point cannot be closed from ev alone (camera uncalibrated for concept); px boxes and relative depths recorded.
10. **Spotlight power and exact colour temperature**: not measurable from sRGB with unknown camera white balance; only pixels and plan values.
11. **Centre hanging lantern anchor**: chain leaves the frame above y 520; exact beam/hook point not visible.
12. **Hanging lantern absolute sizes**: depth of each lantern is inferred from relative size; px boxes recorded.
13. **Desk lamp base/clamp**: hidden behind bench clutter and box in ev.
14. **Workbench desk lamp type**: only in ev; no base visible.
15. **Foreground table scale (candlesticks, table lantern)**: table diameter unknown, so px sizes cannot be converted to metres; px boxes and flame cores recorded.
16. **Door right leaf meeting seam**: candidate lines at x 1500 (top hardware cluster, slot #9) and x 1519-1521 (full-height groove); leaf widths read 100 px + 55 px (if seam 1500) or 120 px + 35 px (if seam 1520). Open blocker; left doorway is unambiguous (two leaves 84 px and 76 px).
17. **Brick arch voussoir exact count at haunches**: inner and outer courses blend into wall brick at both springing ends; 17 visible per course counted in the clear arc on each arch.
18. **Right doorway lit slot #9 ownership**: sits at x 1499-1502 on the seam line; leaf assignment open.
19. **Floor plank exact total count across hall and all butt joints/nail pairs**: seam-profile scan rejected as noisy; plank pitch measured visually at foreground.
20. **Floor object FLR-06 world position and size**: lies on floor at unknown depth between crate and cabinet; px box recorded, metres open; identity (folding frame / stretcher with harness straps) is a visual reading only.
21. **Side-view (swl, swr) px/m scale**: side cameras have no measured vertical anchor in this region; side-view items (W-01 recess, FL-01 lantern, WLN-01 lantern) are recorded in px only.
22. **Diamond box proportion view conflict**: hero box front is 45 x 63 px (taller than wide); swr box front is 148 x 133 px (wider than tall). Which view governs is an owner/plan decision; both measured boxes recorded.
23. **Floor pool shape edges in ev**: soft falloff; bounding lobes recorded from crop reading (1171-1532, 1032-1082 and 1136-1543, 1111-1186); exact iso-lux contour not readable from the picture.
24. **Evening sun (EV-E1) exact shaft direction**: no crisp floor patch or shaft edge detectable in ev; only dim warm-grey windows and faint upper haze are visible, so its direction and power are not measurable beyond "very weak".

## Exact child inventory: roof, framing and joint hardware

### 1. Member inventory (child-row table)

Rows are piece families; every repeated piece is expanded by index in Section 2 or Section 3.
"Seen" means read directly at the named crop; "derived" means computed from the stated
picture pixels and scale.

| id | parent | item | count | position / line (plan frame unless stated) | size / section | material | face / hardware | source view + crop range | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S07 | roof frame | tie beam | 6 (1 per truss line, y = -14, -8.4, -2.8, +2.8, +8.4, +14) | post to post, base x -4.8..+4.8 (final -3.744..+3.744), centre z 5.1, spans 4.95..5.25 | height 0.30 m, depth 0.26 m (plan); picture: gh T1 band 221..290 px = 69 px; T2 438..479 = 41 px; T3 545..577 = 32 px; T4 612..640 = 28 px; thickness/tie-height ratios track the four truss depths (10.65, 16.25, 21.85, 27.45 m) within 4 px | dark aged timber, faint grain, no iron band along span | +y face and -y face carry king strap (1), tie-end straps (2), post brackets (2), clamp straps (2) per truss per face (Section 3) | gh `g_T1L.png` (420-900, 120-420), `g_T1K.png` (1180-1540, 80-360), `g_T1R.png` (1800-2300, 120-420), `gh-T2alone-bright.png` (950-1780, 280-490); vb `vb-gable-bright.png` (1120-1600, 180-480); ev `ev-trusses.png` (900-1800, 60-520) | direct read; four tie horizontal bands measured per line; depth check by band-height ratio |
| S09 | roof frame | king post | 6 (1 per truss line, x = 0) | z 5.1 (tie top face) to ridge/rafter apex (plan 10.05) | front face width gh T1 1338..1380 = 42 px = 0.183 m at 230 px/m vertical tie scale; T2 1345..1372 = 27 px = 0.193 m at 140 px/m; plan 0.20 x 0.22 | dark timber, vertical grain, lighter lit face | +y and -y faces each carry one vertical iron strap (Section 3, RT*-KS) | gh `gh-T1strat-z.png` (1200-1520, 60-260), `gh-T2strat-z.png` (1100-1380, 300-470), `gh-T2alone-bright.png`; vb `vb-ridge-bright.png` (1160-1560, 0-240); swl `swl-king-z.png` (1480-1920, 0-460), `swl-king2-z.png` (2000-2180, 140-660) | direct read; width in px divided by truss vertical scale derived from tie band height / 0.30 m |
| S10 | struts | 0.12 x 0.16 | dark timber | 2 per truss, 12 total; apex on king post sides z 5.41, rising outward to principal rafter underside at final x +/-1.95, z 7.41 | mortised to king post and principal rafter; no strap at root | V opening upward; built in shell_trusses |
| S08 | roof frame | principal rafters | 12 (2 per truss line, one per slope) | centreline from low eaves base +/-7.0 (final +/-5.46), z 2.72 (wall plate top in picture) through post heads (final x +/-3.744, z 5.2) to ridge (0, 10.2); gh T1 left segment visible from post head (575, 205) rising to top edge at (760, 95); outer segment foot at wall plate in swl `swl-eaves-L.png` | vertical depth 0.375 m (plan); gh T1 screen edge at post head spans 42..46 px = 0.18..0.20 m perpendicular width at 230 px/m | dark timber, plain | laid in post-head seat, diagonal corner strap on tie face at foot; no strap on outer segment | gh `g_T1Lwide.png` (0-760, 0-560), `gh-postL-full.png` (250-820, 180-780); swl `swl-posthead-z.png` (440-740, 130-400), `swl-eaves-L.png` (0-760, 450-760); swr `swr-topL-clean.png` (0-760, 0-560); vb `vb-ridge-bright.png` | direct tracing of rafter line from post head toward ridge and toward eaves on grid crops; line slope check per truss |
| S05 | roof frame | inboard posts | 12 (2 per truss line, x = +/-3.744 final, base +/-4.8) | floor z 0 to post head z 5.2; in gh near-left post front face x 538..573, right post 2128..2190; T2 left post at 815..845; swl left-row posts at picture x 540, 1210, 1610, 1880, 2040, 2150 | front face width gh left 35..54 px (T1 scale 230 px/m -> 0.23..0.24 m); plan final 0.281 (x) x 0.36 (y) | dark aged oak, lighter tooled front face, dark side face | two longitudinal knee braces per post (Section 2); bracket plate, clamp strap, wedge per face (Section 3); post continues above tie/rafter joint to frame top (see S05-up missing row) | gh `gh-posttopL-z.png` (470-640, 0-300), `gh-posttopR-z.png` (2040-2220, 0-300), `gh-postL-full.png`; swl `swl-posthead-z.png` (440-740, 130-400), `swl-leftbrace-wide.png` (250-700, 240-700); swr `swr-p1-braces.png` (2050-2500, 380-780); vb `vb-postL-full.png` (250-800, 140-790), `vb-postR-full.png` (1950-2500, 140-790) | direct read; post-face edges on grid crops; width divided by tie-derived scale |
| S05-ext | roof frame | post upper extension above tie/rafter joint (NOT IN PLAN) | 2 near posts seen in gh (x 538..573 and 2128..2190), 1 in vb (x 500..548), both in swl/swr/ev; all 12 implied | vertical continuation of the same post face from post head z 5.2 to picture top edge; gh frame top at T1 depth = z 6.21 by scale 230 px/m and horizon 860 px; vb extension visible to frame top | same section as post | same oak | in front of roof window glass (occludes glazing bars) | gh `gh-posttopL-z.png`, `gh-posttopR-z.png`; vb `vb-posttopL-z.png` (470-640, 0-300); ac `ac-T1Ljoint.png` (420-900, 100-400); ev `ev-T1Ljoint.png` | direct read; top of visible member meets picture edge y=0; no termination visible |
| S06-L | roof frame | longitudinal knee braces at posts (along post row, to S22 underside) | 24 (2 per post: one toward +y, one toward -y; 12 posts) | spring from each post face at z 3.35..3.60 (gh near-left: left brace leaves post at (505, 545), right brace at (565, 545); tie top at 221, 230 px/m -> 1.41 m below tie top -> z 3.59); rise at 33..45 deg to underside of S22 girder: left/+y brace to (415, 300), right/-y brace to (700, 370) on gh; vb near-left braces (505, 480)->(400, 155) and (560, 480)->(760, 330) | width 35..45 px on gh near post (230 px/m -> 0.15..0.19 m); plan-like section 0.16 x 0.20 | dark timber, plain | none | gh `gh-braces-L.png` (250-760, 300-660), `gh-postL-full.png`, `gh-outerrafter-L.png` (0-560, 180-760); swl `swl-leftbrace-wide.png` (250-700, 240-700), `swl-p1-braces.png` (280-760, 360-780); swr `swr-p1-braces.png` (2050-2500, 380-780); vb `vb-braces-L.png` (300-820, 300-700), `vb-postL-full.png` | direct read on 4 pictures; two braces per post counted at every visible post; attachment heights converted with tie-derived scale |
| S06-T | roof frame | transverse inward brace post-to-tie and outward brace post-to-rafter (plan S06) | 0 seen | plan: inward post z 4.15 to tie z 5.05 at base x 3.15; outward post z 3.60 to rafter base x 5.50 z 4.28 | - | - | - | all six pictures: gh `gh-braces-L.png`, `gh-postL-full.png`, `g_T1Lwide.png`; swl `swl-leftbrace-wide.png`, `swl-post1-full.png` (280-860, 150-780); swr `swr-p1-braces.png`; vb `vb-braces-L.png` | negative finding: at the near post faces the only braces are the two longitudinal braces to S22; no brace leaves the post toward the tie beam or toward the outer rafter in any of the six pictures |
| S22 | roof frame | blocked longitudinal post-line girder (window-sill girder) | 2 continuous members (one per post row, full length y -14..+14); 5 bay segments per side | along each post row behind the posts, at bracket height: passes behind posts (swl `swl-posthead-z.png` at orig x 440..513 and 600..740 behind post 513..573; gh behind post at 575..660 hidden by T1 tie, visible 660..920 below tie). Plan S22 z 4.82 (4.69..4.95) at final x +/-3.744: consistent with picture line through VP (1330, 660) passing bracket top z 4.79 | two chords: top sill chord (window sill) 12..18 px deep + lower chord 40..48 px deep, total depth 55..62 px = 0.33..0.40 m at 150..180 px/m; 7 rectangular pockets per 5.6 m bay (pitch 0.70..0.80 m), 8 spacer blocks; plan 0.26 x 0.26 solid | dark timber chords and spacer blocks; pockets dark recesses; round bolt/peg heads on lower chord face | iron fitting at each post crossing (visible plate+bolt at swl x 585..640 and swr x 2228..2261; exact count blocker); 2 longitudinal braces per post land on underside | swl `swl-girder-L.png` (0-520, 0-300), `swl-bay1200-girder.png` (590-1230, 240-540), `swl-pocketrow-a.png` (585-905, 250-400), `swl-pocketrow-b.png` (900-1220, 320-470), `swl-posthead-z.png`; swr `swr-girder-L.png` (1720-2200, 230-540), `swr-bay-girder.png` (1660-2220, 300-580), `swr-topR-clean.png` (1900-2720, 0-700); gh `gh-blockbeam-L.png` (560-1360, 270-560), `gh-postRunder.png` (560-920, 260-480); vb `vb-gable-bright.png` | direct count of pockets and blocks in nearest full bay (swl bay 590..1205 px); depth in px / local scale; position by contact with post bracket and window sill |
| S22-blk | roof frame | S22 spacer blocks | 8 per bay per side (6 interior + 2 at truss lines) = 40 per side, 80 total | between chords, pitch 0.70..0.80 m; swl bay openings A..G at picture x 600-640, 680-745, 768-835, 860-935, 960-1025, 1045-1105, 1125-1180 with blocks between at 640-680, 745-768, 835-860, 935-960, 1025-1045, 1105-1125 plus end blocks at posts | block face 22..28 px wide x 22..30 px high = 0.14..0.18 m | dark timber, one face grained | one round bolt/peg head on lower chord near blocks (gh/swl pockets; count blocker) | swl `swl-pocketrow-a.png`, `swl-pocketrow-b.png`, `swl-bay1200-girder.png`; swr `swr-girder-L.png`; gh `gh-postRunder.png` | direct count in swl nearest bay; pattern repeated in swr near bay |
| S04 | roof frame | wall plates | 2 (one per side wall, full length y -14..+14) | on brick wall top, final x +/-5.46; gh left plate band orig y 548..600 at x 0..450; swl band y 540..590 at x 0..200; swr band y 540..570 at x 2500..2720 | height 45..55 px (swl near corner 50 px = 0.26 m at 192 px/m); plan 0.26 x 0.26 base | dark timber, plain continuous, no pockets, no straps | none; plate top carries rafter feet and brick ends at plate underside (no rebate above) | gh `gh-outerrafter-L.png` (0-560, 180-760), `gh-eaves-L.png` (0-720, 470-760); swl `swl-walltop-L.png` (0-240, 540-760), `swl-pilaster-z.png` (150-360, 540-760); swr `swr-walltop-R.png` (2280-2720, 540-760) | direct read; beam edges on grid crops; no block or strap visible along any exposed length |
| S23 | roof frame | eaves double-chord girder with 11 blocks/bay and girder straps (plan) | 0 seen at the eaves | plan upper chord final x +/-5.008, z 3.28; lower chord final x +/-5.46, z 2.59 | - | - | - | swl `swl-eaves-L.png`, `swl-eaves-M.png` (760-1400, 380-700); swr `swr-walltop-R.png`, `swr-girder-L.png`; gh `gh-outerrafter-L.png` | negative finding: above the wall plate on the brick wall the pictures show the plain plate S04 and roof structure only; no second chord, no block row, no strap plates at eaves height |
| S12 | roof frame | purlins | not countable exactly; picture shows one thick aisle purlin plus dense longitudinal ceiling strips | gh aisle: thick longitudinal timber from orig (0, 300-360) to (400, 500-505); slope 0.44; plan 4 purlins per slope: two main at final x +/-4.136 (z 4.51) and +/-2.567 (z 6.60) and two thinner ceiling strips at +/-4.812 (z 3.60) and +/-1.786 (z 7.64) | thick aisle purlin 45..55 px deep = 0.22..0.26 m; ceiling strips 12..18 px wide | dark timber | none | gh `gh-outerrafter-L.png` (0-560, 180-760); swl `swl-rafters-bay.png` (1150-1800, 0-360), `swl-deck-z.png` (1340-1680, 0-200); swr `swr-deck-z.png` (780-1160, 60-280), `swr-rafters-bay.png` (600-1400, 0-330); ev `ev-trusses.png` | direct read of aisle purlin line; ceiling grid counted as member family but full count blocked (Section 5) |
| S13 | roof frame | common rafters | not countable exactly; picture shows close grid, well above 4 per bay per slope | plan 4 per bay per slope at bay fractions 0.1875, 0.3393, 0.6607, 0.8125; picture: cross pieces in near bay gh 880..1160 px along one strip at 8 pieces; pixel pitch 35..40 px near bay | 12..18 px thick = 0.07..0.10 m at near-bay scale | dark timber | none | gh `gh-bay12-L.png` (860-1360, 0-380), `gh-bay12-R.png` (1360-1860, 0-380), `gh-deck-z.png` (1080-1350, 300-470); swl `swl-rafters-bay.png`, `swl-deck-z.png`; swr `swr-rafters-bay.png`, `swr-deck-z.png` | direct count of 8 cross pieces in crop segment; full-bay count blocked |
| S14 | roof frame | roof deck boards and eaves closure | deck continuous both slopes; eaves closure 0 not separately seen | deck underside: narrow planks with dark joints over the rafter/purlin grid; plan deck 0.18 thick, eaves closure 0.30 x 0.14 at base x +/-7.0 z 2.86..3.00 | plan 0.18; picture boards run as strips in the grid | dark soot-stained wood | none | gh `gh-deck-z.png`, `gh-bay12-L.png`; swl `swl-deck-z.png`; swr `swr-deck-z.png` | deck grid read; separate eaves closure member not distinguished from wall plate top (blocker) |
| S15 | roof frame | roof windows (arched, single arch per window) | 30 (15 per slope; 3 per bay per slope x 5 bays) | each slope, one row in the aisle slope above the S22 girder, sills on S22 top chord; 3 windows per bay between adjacent truss lines; left slope windows in swl at picture x ranges 63-194 (cut by frame), 259-504, 610-787, 832-988, 1026-1161, 1229-1343, 1372-1468, 1495-1576, 1624-1685, 1707-1758, 1783-1836, 1872-1908, 1929-1964, 1984-2004, 2049-2061; bay limits set by left-row posts at swl x 555, 1195, 1610, 1880, 2040, 2150 | measured 1.34 m wide x 1.93 m high along slope (swl window 832..988 px glass+frame, 226 px tall at 117 px/m local scale, bay 5.6 m over 640 px between posts 555 and 1195); plan 1.2 x 2.2; each window: round arched head, timber frame, 2 vertical iron bars (3 columns) + 2 horizontal iron bars (3 rows) = 9 panes per window; bar width 5..8 px = 0.04..0.07 m; frame 12..16 px = 0.10..0.14 m | timber frame, dark iron bars, pale clear glass with pale reveal (brick/plaster visible at jamb) | none; glass is clear | swl `swl-win-1.png` (150-950, 0-300), `swl-win-2.png` (850-1650, 60-460), `swl-win-3.png` (1500-2300, 180-580), `swl-win-4.png` (2100-2720, 280-680), `swl-winA-z.png` (820-1030, 50-330), `swl-winB-z.png` (1020-1210, 110-380), `swl-winC-z.png` (160-520, 0-220); swr `swr-topL-clean.png`, `swr-winA-z.png` (225-520, 0-200), `swr-winB-z.png` (2060-2220, 0-200); gh `gh-win-L1.png` (250-750, 0-270), `gh-win-L2.png` (600-1000, 0-340); vb `vb-winA-z.png` (555-650, 0-200), `vb-winB-z.png` (655-740, 60-230); ev `ev-trusses.png` | bright-pixel connected components per pane (threshold L>190, area>80) grouped into 3-column window clusters; count by bay between measured post pixels; window size by projective fit of along-wall scale; pane grid and bar count read at 4x-6x crops |
| S11 | roof frame | ridge beam | 0 visible (1 inferred) | along y, x 0, z 10.2; above picture top edge in all six pictures: gh top edge at T1 depth = z 6.21; vb top edge at its near truss depth cuts the king post above the strut roots | plan 0.18 x 0.18 | dark timber (inferred) | none visible | gh `gh-ridge-top.png` (1180-1540, 0-170); vb `vb-ridge-bright.png` (1160-1560, 0-240) | negative finding; king posts run out of the frame top; no ridge sightline in any accepted picture |
| S25 | roof frame | engaged brick pilasters | 2 read directly (one each side view); 12 planned (6 per side at truss lines) | swl pilaster at orig x 218..270, top at wall plate underside y 600..605, full height down past y 760; swr pilaster at orig x 2385..2420, top at y 590, full height down | width swl 52 px = 0.27..0.34 m at local scale; swr 35 px; projects from wall face with shadow edge 10..15 px = 0.06..0.10 m; plan final 0.273 x 0.117 | aged red-brown brick, same bond as wall, flat top under plate | none | swl `swl-pilaster-z.png` (150-360, 540-760); swr `swr-walltop-R.png` (2280-2720, 540-760) | direct read on two pictures; other truss-line pilasters hidden by benches, shelves, trunks and props (blocker) |
| S02 | roof frame | side wall top and brick rebate | walls both sides; rebate 0 seen | plan: brick top z 2.91, rebate 0.13 x 0.26 at z 2.46..2.72, plate top z 2.72 below brick top; picture: brick top = plate underside on both sides; no brick above plate | wall 0.5 thick plan | brick, lime mortar | plate sits directly on brick top | swl `swl-walltop-L.png`, `swl-pilaster-z.png`; swr `swr-walltop-R.png`; gh `gh-outerrafter-L.png`, `gh-eaves-L.png` | direct read: brick courses terminate at plate underside at every exposed wall-top segment |
| S03 | roof frame | gable walls and gable trusses | 2 gables; gable truss at y = -14 (T4) and y = +14 (T6) | plain brick triangles at y = +/-14; gh brick visible behind T4 tie between y 545..640 and around struts/king post; vb brick visible behind entrance truss; no gable window | plan 0.5 thick, apex z 10.2 | brick | T4/T6 carry same tie, king strap, corner straps, brackets as other trusses; T4 king strap runs down to curtain rail (Section 3) | gh `gh-T3T4mid-bright.png` (1150-1580, 480-720), `gh-T4king-z.png` (1320-1400, 570-700); vb `vb-far-bright.png` (900-1820, 300-720), `vb-gable-bright.png` (1120-1600, 180-480) | direct read of brick fields behind trusses; apex above crop limit (blocker) |

---

### 2. Member counts per truss / bay / side

#### 2.1 Truss lines (6)
Line naming in this report and where each is seen: T1 = y +2.8; T2 = y -2.8; T3 = y -8.4; T4 = y -14 (stage gable); T5 = y +8.4; T6 = y +14 (entrance gable).
- gh / ac / ev: T1 (near), T2, T3, T4 visible; T5, T6 behind camera.
- vb: T2 (near), T1, T5, T6 visible; T3, T4 behind camera. (In vb picture the near posts are at x 505..560 and 2160..2215; far truss lines recede to centre.)
- swl: left-row posts visible at picture x 540 (T6), 1210 (T5), 1610 (T1), 1880 (T2), 2040 (T3), 2150 (T4); 6 posts, 5 bays.
- swr: right-row post near at picture x 2195 (T6); remaining posts recede left; 5 bays.

#### 2.2 Per truss line, exact member count
| member | per truss | all 6 trusses | picture evidence |
| --- | --- | --- | --- |
| inboard posts | 2 (L, R) | 12 | T1-T4 gh; T2,T1,T5,T6 vb; 6 posts swl |
| post base blocks | 2 (plan) | 12 planned, 0 confirmed | hidden by furniture/post props on all posts in all six pictures |
| tie beam | 1 | 6 | T1-T4 gh; 4 lines vb |
| king post | 1 | 6 | T1-T4 gh; vb; swl king posts at x 1720, 2085, 2273, +2 further |
| struts (king post to principal rafters) | 2 | 12 | 2 per truss on T1-T4 in gh, on vb trusses, in swl swr ev |
| principal rafters | 2 | 12 | T1-T4 gh; vb; swl/swr |
| longitudinal knee braces (to S22) | 4 (2 per post: +y and -y) | 24 | gh near posts (both sides), swl/swr near posts, vb near posts |
| transverse braces (plan S06) | 0 seen | 0 | absent on all exposed post faces |
| post upper extension | 2 visible per view | 12 implied | gh near L/R posts to top edge; vb near post; ac/ev same |

#### 2.3 Per bay per slope (5 bays per slope, 2 slopes)
| member | per bay per slope | all bays, both slopes | evidence |
| --- | --- | --- | --- |
| roof windows (single-arch, 3x3 panes) | 3 | 30 | swl component clustering: 3 per bay across 5 bays; swr same pattern |
| S22 pockets (openings) | 7 | 70 | counted on swl nearest full bay 590..1205 px |
| S22 spacer blocks | 8 (including 2 at truss lines) | 80 | counted on same bay |
| common rafters / ceiling cross pieces | 8+ visible in partial segment; exact per bay blocked | > 40 | gh-Bay12-L 8 pieces in 280 px segment; swl/swr dense grid |
| purlins / longitudinal ceiling strips | 1 thick aisle purlin + close strips; exact count blocked | blocked | gh-outerrafter-L, swr-deck-z |
| truss lines | trusses bound the bays: 6 lines, 5 bays | - | all views |

#### 2.4 Per side
| item | left (+x) | right (-x) | evidence |
| --- | --- | --- | --- |
| wall plate S04 | 1 continuous | 1 continuous | swl, swr, gh |
| S22 blocked girder | 1 continuous (5 bay segments) | 1 continuous (5 bay segments) | swl, swr, gh, vb |
| roof windows | 15 | 15 | swl direct count; swr same pattern |
| pilasters S25 | 6 planned; 1 read directly (swl x 218..270) | 6 planned; 1 read directly (swr x 2385..2420) | swl, swr |
| gable truss | y=-14 T4 (stage) | y=+14 T6 (entrance) | gh, vb |

---

### 3. Joint hardware inventory (each fitting, face, size, bolt pattern)

Unit conversions: T1 vertical scale 230 px/m and horizontal 204..207 px/m (tie height 69 px = 0.30 m; tie half-span 777 px = 3.744 m final); T2 140 px/m vertical, 139 px/m horizontal; T3 107..112 px/m; T4 89..93 px/m. Strap sizes below give picture px and the metre value at the named truss scale.

Faces: gh/ac/ev/swl/swr show the +y face of each visible truss; vb shows the -y face of its four visible trusses (T2, T1, T5, T6). The same fittings appear on both faces: the -y crops (`vb-Lstrap-z.png`, `vb-Rstrap-z.png`, `vb-gable-bright.png`, `vb-ridge-bright.png`, `vb-postL-full.png`, `vb-postR-full.png`) show the diagonal strap, 4-bolt bracket, clamp strap and king strap on the opposite faces.

#### 3.1 Fitting families (per truss, per face)

| id | parent | fitting | count per truss | count all (6 trusses x 2 faces) | face(s) | length x width x thickness | bolt count and layout | position | material | source + crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RT*-KS | truss joint | king-post vertical strap | 1 | 12 | +y and -y face of king post, centred | length 0.75..0.82 m on T1-T3 (T1 y 122..295 px, 172 px / 230 = 0.75 m; T2 y 371..487 px, 116 px / 140 = 0.83 m; T3 y 494..580 px, 86 px / 110 = 0.78 m); width 13..18 px = 0.08..0.09 m; proud 0.02..0.03 m; T4 1.00 m (y 578..672 px / 90) reaching curtain rail | 3 round-headed bolts in one vertical row on the part above the tie beam: T2 ac at orig y 378, 395, 415 (0.43, 0.31, 0.16 m above tie top); T1 shows 2 clear heads at (1360,136) and (1360,162) and 1 faint at (1360,188); T3 one bright head at (1360, 557) on tie face, others unresolved | strap top end bevelled/pointed 0.43..0.48 m above tie top; lower end rounded knob 0.02..0.07 m below tie bottom (T4 to curtain rail) | blackened iron, round dome bolt heads | gh `gh-T1strap-hi.png` (1335-1385, 105-305), `gh-T2strap-hi.png`, `gh-T3strap-hi.png`, `gh-T4strap-hi.png`, `gh-ridge-top.png`; ac `ac-T2kstrap-z.png` (1320-1400, 350-500); ev `ev-trusses.png`; swl `swl-king2-z.png`; swr `swr-winB-z.png`; vb `vb-ridge-bright.png` | 8x contrast-lifted crops; strap edges read on grid; bolt rows read on ac T2 and gh T1 |
| RT*-TE-L / RT*-TE-R | truss joint | diagonal tie-end (corner) strap | 2 (one near each post) | 24 | +y and -y face of tie beam, inboard of post | length 0.48..0.55 m (gh T1L px (592,190)..(646,286) = 110 px / 230 = 0.48 m; T1R px (2108,197)..(2082,283) = 90 px / 230 = 0.39 m..0.48 m; swl near post 100 px at 192 px/m = 0.52 m); width 16..20 px = 0.08..0.09 m; proud 0.02..0.03 m; angle 60..64 deg from horizontal | 5 round-headed bolts in one diagonal row; gh T1L bolts at (597,203), (607,216), (615,239), (626,254), (635,273); gh T1R bolts at (2116,207), (2111,220), (2105,238), (2096,257), (2087,273); vb left 5 bolts at (588,185), (595,199), (604,218), (609,238), (617,254); swr near post 5 bolt positions at (2163,219), (2158,231), (2152,242), (2145,259), (2137,277) | top end at tie top edge 0.08..0.13 m above tie top (gh T1L top (592,190) vs tie top 221 = 31 px = 0.13 m); bottom end at tie bottom edge near post face | blackened iron strap, round dome bolt heads | gh `gh-T1Lstrap-z.png` (570-690, 165-320), `gh-T1Rstrap2-z.png` (2000-2160, 150-330), `g_T1L.png`, `g_T1R.png`; swl `swl-p1strap-z.png` (555-645, 155-280), `swl-p2strap-z.png` (1610-1680, 500-600); swr `swr-p1strap-z.png` (2100-2180, 200-320); vb `vb-Lstrap-z.png` (545-635, 160-290), `vb-Rstrap-z.png` (2090-2185, 160-310); ac/ev `ac-T1Ljoint.png`, `ev-T1Ljoint.png` | 8x crops with 10 px grid; each bolt head counted individually; spacing 0.07..0.11 m centre to centre |
| RT*-PB-L / RT*-PB-R | truss joint | post bracket plate (vertical plate below tie) | 2 | 24 | +y and -y face of post below tie beam | width 0.20..0.22 m (swl near post plate orig 553..600 px = 47 px at 213 px/m = 0.22 m; gh T1L 30 px = 0.13..0.20 m); height 0.30..0.34 m (swl 285..350 = 65 px at 213 = 0.30 m; gh 290..345); proud 0.02..0.03 m | 4 round-headed bolts in 2x2 grid: swl (565,303), (590,302), (565,331), (590,331); gh T1L (560,312), (574,322), (562,334), (573,342); swr (2194,318), (2210,317), (2194,341), (2210,340) | top edge just below tie bottom; plate lies on post face; plan 0.20 x 0.34 | blackened iron plate with 4 dome bolts | swl `swl-posthead-z.png` (440-740, 130-400), `swl-leftbrace-wide.png` (250-700, 240-700), `swl-post2-z.png` (1560-1760, 340-640); swr `swr-topR-clean.png`; gh `g_T1L.png`; vb `vb-postL-full.png`, `vb-postR-full.png`; ac/ev `ac-T1Ljoint.png`, `ev-T1Ljoint.png` | 4x-8x crops; 4 bolt heads counted on each of 5 posts in 3 views |
| RT*-CL-L / RT*-CL-R | truss joint | horizontal corner clamp strap (plan wrap_strap) | 2 | 24 | post outer corner face at tie mid-height, wrapping from tie end face onto post side | length 0.40..0.46 m along post side; width 0.08..0.09 m (swl orig 500..545 x 238..268 px); proud 0.02 m | 1 round-headed bolt near outer end: swl (517,265); gh T1L (512,254); vb near-left (515,245) | at tie mid-height; forms horizontal L with short return onto tie end face | blackened iron strap, 1 bolt | swl `swl-posthead-z.png`, `swl-leftbrace-wide.png`; gh `g_T1L.png`, `gh-posttopL-z.png`; vb `vb-posttopL-z.png` (470-640, 0-300) | direct read on grid crops |
| RT*-WK-L / RT*-WK-R | truss joint | under-tie wedge / seat cleat | 2 | 24 | post face under tie end | length 0.16..0.22 m, height 0.08..0.12 m (swl dark piece at orig 545..600, 255..285 px) | 0 bolts seen | fills the arris under the tie beam end at the post head | blackened iron cleat | swl `swl-posthead-z.png`, `swl-leftbrace-wide.png`; gh `g_T1L.png`; ac/ev `ac-T1Ljoint.png`, `ev-T1Ljoint.png` | direct read; dark triangular/rectangular piece between tie bottom and bracket plate top |
| RT*-S22F-L / RT*-S22F-R | girder joint | clamp plate on S22 at post crossing | 2 (one per post) | 24 | +y/-y face of S22 girder where it passes the post | plate 0.16..0.22 m x 0.12..0.18 m (swr 2228..2261 x 200..233 px = 33 x 33 px; swl 585..640 x 250..300 px = 55 x 50 px); proud 0.03 m | 1..2 bolt heads visible (swr 1 at 2246,215; swl 1 at 620,280) | at the girder/post intersection, below post bracket | blackened iron plate, bolt heads | swl `swl-bay1200-girder.png` (590-1230, 240-540), `swl-pocketrow-a.png`; swr `swr-topR-clean.png`, `swr-bay-girder.png`; gh `gh-blockbeam-L.png` | direct read; exact plate outline and bolt count blocked (Section 5) |
| S22-PEG | girder joint | round bolt/peg head on S22 lower chord face | per block row; count visible in near bay: 4 in swl crop 585..1220 | not resolved | +y face of lower chord | head diameter 6..9 px = 0.04..0.05 m | single round heads (not rows) | at block positions along lower chord: swl (660,332), (787,337), (1040,410), (1150,400) approx; gh (763,300) line | dark iron or wood peg, dome head | swl `swl-pocketrow-a.png`, `swl-pocketrow-b.png`; gh `gh-postRunder.png` | direct read; exact count per bay blocked |
| S23-GS | girder joint | 20 girder straps at spacer block upper ends (plan) | 0 seen | 0 | - | - | - | - | - | swl/swr girder crops (above); gh `gh-blockbeam-L.png` | negative finding: no iron strap at each block upper end in the girder; pocket blocks are bare timber |
| RT*-PS | girder joint | plate strap over S22 0.10 x 0.38 with 2 bolts (plan) | not separable from RT*-S22F | - | - | - | - | - | - | swl/swr/gh girder crops | merged with RT*-S22F; plan split unsupported |

#### 3.2 Per-truss expansion (every piece addressable)
Truss lines: T1 y +2.8, T2 y -2.8, T3 y -8.4, T4 y -14, T5 y +8.4, T6 y +14. Left = +x (final +3.744), right = -x (final -3.744). Faces F+ (+y, hero family) and F- (-y, view-back).

| piece id pattern | instances | face | location |
| --- | --- | --- | --- |
| RT1..RT6-KS | 12: RT1-KS-F+ ... RT6-KS-F- | F+, F- | king post centre, tie crossing |
| RT1..RT6-TE-L / TE-R | 24: RTn-TE-L-F+, RTn-TE-L-F-, RTn-TE-R-F+, RTn-TE-R-F- | F+, F- | tie face near each post, diagonal |
| RT1..RT6-PB-L / PB-R | 24 | F+, F- | post face below tie |
| RT1..RT6-CL-L / CL-R | 24 | F+, F- | post outer corner at tie mid-height |
| RT1..RT6-WK-L / WK-R | 24 | F+, F- | under tie end at post |
| RT1..RT6-S22F-L / R | 24 | F+, F- | S22 girder at each post |
| S22-PEG | 4 counted in one near bay (swl 585..1220 px); full pattern 8 blocks/bay | F+ seen; F- hidden | S22 lower chord face |

Visible fitting total per face per truss: 1 KS + 2 TE + 2 PB + 2 CL + 2 WK = 9 strap/plate units; plus 2 S22F at girder and peg heads. Per face for 6 trusses: 54 units. Both faces: 108 units. Plan row `truss_joint_straps` gives 62 units on +y faces only (king_strap 6, tie_end_strap 12, post_bracket 12, plate_strap 12, girder_strap 20) and omits wrap_strap/clamps (24), wedges (24), and the whole -y face set.

#### 3.3 Plan `truss_joint_straps` child rows vs pictures (per family)
| plan child | plan count | plan size / bolts | picture count both faces | picture size / bolts | verdict |
| --- | --- | --- | --- | --- | --- |
| king_strap | 6 (+y) | 0.10 x 1.55, z 4.65..6.20, 3 bolts | 12 | 0.08..0.09 x 0.75..0.83 m (T4 1.00 m), 3 bolts | count x2; length is 0.5..0.75 m too long in plan and start/end z wrong |
| tie_end_strap | 12 (+y) | 0.09 x 0.55, 67 deg, 6 bolts | 24 | 0.08..0.09 x 0.39..0.55, 60..64 deg, 5 bolts | count x2; bolt count 5 not 6; length 0.39..0.55 |
| post_bracket | 12 (+y) | 0.20 x 0.34 L plate, 4 bolts 2x2 | 24 | 0.20..0.22 x 0.30..0.34, 4 bolts 2x2 (2x2 confirmed) | count x2; bolt pattern matches |
| wrap_strap (in prose only) | not counted | 0.09 x 0.46 + 0.09 x 0.40 | 24 | 0.08..0.09 x 0.40..0.46, 1 bolt | missing from child count; 1-bolt horizontal clamp confirmed |
| plate_strap | 12 (+y) | 0.10 x 0.38, 2 bolts | 24 (merged S22F) | 0.16..0.22 x 0.12..0.18, 1..2 bolts | size/plate not confirmed; blocker |
| girder_strap | 20 | 0.10 x 0.18 at each S23 block top | 0 | none seen | unsupported by pictures |
| under-tie wedge/cleat (not in plan) | 0 | - | 24 | 0.16..0.22 x 0.08..0.12, 0 bolts | missing from plan |

#### 3.4 Truss-attached hanging items (non-structural, recorded for completeness)
- ev shows hanging lanterns on chains from tie beams: chains read at T1 tie underside near orig (809, 325) descending; T2 tie near orig (2006, 470)? and one at left edge orig (1347, 500)? (crops `ev-midL-bright.png` 0-1400 x 120-560, `ev-midR-bright.png` 1320-2720 x 120-560, `ev-trusses.png`). Anchors are hooks under tie beams; no change to timber or straps. gh/ac show none. The lantern inventory belongs to the items reader.

---

### 4. Roof window inventory (each piece)

| id pattern | count | location per slope | frame | panes | glazing bars | source + crop | exact method |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RW-L-B1..B5-1..3 | 15 on left slope | bays between truss lines T6-T5, T5-T1, T1-T2, T2-T3, T3-T4; 3 per bay, evenly spaced, sills on S22 top chord, arches into roof slope, above low brick wall | arched timber frame: round-arched head, two jambs, sill rail; frame 12..16 px = 0.10..0.14 m; outer width 1.34 m, height 1.93 m along slope (measured on swl window at 832..988 px) | 9 panes: 3 columns x 3 rows; top row follows arch curve | 2 vertical iron bars (dark 5..8 px = 0.04..0.07 m) + 2 horizontal iron bars (same), spanning the frame | swl full window band tiles `swl-win-1.png`..`swl-win-4.png`, zooms `swl-winA-z.png`, `swl-winB-z.png`, `swl-winC-z.png`, `swl-girder-L.png`; counts from connected bright glass components | pane components grouped in 3 columns per window; window left/right frame edges; bay post edges at 555, 1195, 1610, 1880, 2040, 2150 px; 3 windows in each full bay |
| RW-R-B1..B5-1..3 | 15 on right slope | bays between truss lines, same row on right slope | same: round-arched timber frame, 2 vertical + 2 horizontal iron bars, 3x3 panes | 9 panes | 2 vertical + 2 horizontal bars | swr `swr-topL-clean.png` (0-760, 0-560), `swr-topR-clean.png` (1900-2720, 0-700), `swr-winA-z.png` (225-520, 0-200), `swr-winB-z.png` (2060-2220, 0-200), `swr-bay-girder.png`; gh `gh-win-L1.png`, `gh-win-L2.png`, `gh-bay12-R.png`; vb `vb-winA-z.png`, `vb-winB-z.png` | same design read at high zoom on near windows; 3 per bay verified in two swr bays; total 15 per slope by bay symmetry and matching bay count |
| RW total | 30 | both slopes | - | 270 panes | 60 vertical + 60 horizontal bars | - | - |

Note: each window is one round-arched light with a 3x3 pane grid. There is no shared frame spanning two arches and no central timber mullion between two lights. Adjacent windows sit on the same sill line, separated by the frame post and a strip of roof deck.

---

### 5. Missing from the plan (seen in pictures, no plan row or wrong model)

| id | missing item | count | where | source | note |
| --- | --- | --- | --- | --- | --- |
| M-R1 | Longitudinal knee braces along post row to S22 underside (2 per post: +y and -y) | 24 | post x +/-3.744 final, spring z 3.35..3.60, land on S22 underside | gh `gh-braces-L.png`, `gh-postL-full.png`; swl `swl-leftbrace-wide.png`; swr `swr-p1-braces.png`; vb `vb-braces-L.png` | plan S06 lists transverse braces only |
| M-R2 | Post upper extensions above tie/rafter joint to frame top | 2 visible per picture, 12 implied | near posts, in front of roof window glass | gh `gh-posttopL-z.png`, `gh-posttopR-z.png`; vb `vb-posttopL-z.png`; ac/ev `ac-T1Ljoint.png` | plan S05 stops posts at z 5.2; picture post face reaches z 6.21 (gh frame top) with no end |
| M-R3 | S22 blocked girder: row of 7 rectangular pockets and 8 spacer blocks per bay; two-chord build | 70 pockets, 80 blocks | along both post rows at bracket/window-sill level | swl `swl-bay1200-girder.png`, `swl-pocketrow-a.png`, `swl-pocketrow-b.png`; swr `swr-girder-L.png`; gh `gh-blockbeam-L.png` | plan S22 is a plain 0.26 x 0.26 member |
| M-R4 | Roof window count 15 per slope (3 per bay), single-arch 3x3-pane design | 30 windows | both slopes, all 5 bays | swl window band tiles; swr; gh | plan states 5 twin-light windows per slope |
| M-R5 | Horizontal corner clamp straps with 1 bolt | 24 | post outer corner at tie mid-height | swl `swl-posthead-z.png`; gh `g_T1L.png`; vb `vb-posttopL-z.png` | plan prose mentions wrap_strap but no child row/count |
| M-R6 | Under-tie wedge/seat cleats | 24 | post face under tie end | swl `swl-posthead-z.png`; gh `g_T1L.png` | not rowed |
| M-R7 | Hardware on the -y faces of all trusses | full second set (54 units/face) | visible in vb on T1, T2, T5, T6 | vb `vb-Lstrap-z.png`, `vb-Rstrap-z.png`, `vb-ridge-bright.png`, `vb-postL-full.png` | plan records +y faces only |
| M-R8 | Thick aisle purlin seen in gh left aisle | 1 per aisle slope | gh orig (0,300)-(400,505) | gh `gh-outerrafter-L.png` | plan S12 lists 2 purlins per slope; the aisle purlin line is visible, other strips unresolved |
| M-R9 | Dense roof underside grid (close longitudinal strips and cross pieces) | count blocked | whole underside both slopes | gh `gh-bay12-L.png`, `gh-deck-z.png`; swr `swr-deck-z.png`; swl `swl-deck-z.png`; ev `ev-trusses.png` | plan S12-S14 gives 2 purlins and 4 common rafters per bay per slope; pictures show many more cells |
| M-R10 | Iron plate/bolt fitting on S22 girder at each post crossing | 24 implied | girder face at posts | swl `swl-bay1200-girder.png`; swr `swr-topR-clean.png` | plate_strap row exists in prose; outline/bolt count not exact |
| M-R11 | Round peg/bolt heads on S22 lower chord face | 4 counted in one bay segment | along lower chord near blocks | swl `swl-pocketrow-a.png`, `swl-pocketrow-b.png`; gh `gh-postRunder.png` | not rowed |
| M-R12 | Gable truss (T4/T6) king strap extends below tie to curtain rail | 1 per gable truss x 2 faces | gh T4 strap y 578..672 px (tie bottom 640, curtain rail 671..679) | gh `gh-T4king-z.png`, `gh-T4strap-hi.png`, `gh-T3T4mid-bright.png` | plan king_strap length/ends differ for all trusses |

---

### 6. Contradictions (plan vs picture)

| id | plan row | plan says | pictures show | source crop | severity |
| --- | --- | --- | --- | --- | --- |
| C-R1 | S10 struts | short V pair from tie beam x +/-1.5 base (final +/-1.17), z 5.05 to king post z 5.85 (0.65 above tie top); "tie beam to king post" | struts root on the king post sides at z 5.35..5.47 (0.10..0.22 m above tie top) and rise OUTWARD to the principal rafters near final x +/-1.9..2.0, z ~7.3; V opens upward from the king post foot; no strut foot on the tie beam | gh `gh-T1strat-z.png` (1200-1520, 60-260), `gh-T2strat-z.png` (1100-1380, 300-470), `gh-T2alone-bright.png`; ev `ev-trusses.png`; vb `vb-ridge-bright.png` | major (geometry reversed) |
| C-R2 | S06 post braces | one transverse inward brace post-to-tie (final run 1.287, rise 0.90, 35 deg) and one outward brace post-to-rafter (final-frame ref: run 1.014, rise 0.36, 19.5 deg; base row: run 0.546, rise 0.68, 51.2 deg) | pictures show 2 LONGITUDINAL braces per post along the post row to the S22 girder underside; no transverse brace to tie or rafter; plan base row and final-frame ref also disagree with each other on the outward brace angle (51.2 deg vs 19.5 deg) | gh `gh-braces-L.png`; swl `swl-leftbrace-wide.png`; swr `swr-p1-braces.png`; vb `vb-braces-L.png` | major |
| C-R3 | S22 post-line plate | plain 0.26 x 0.26 solid member at x +/-4.8 base, z 4.82, "post braces do not reach S22" | blocked two-chord girder with 7 pockets/8 blocks per bay; depth 0.33..0.40 m; it carries the two longitudinal braces per post and the window sills | swl `swl-bay1200-girder.png`, `swl-pocketrow-a.png`; swr `swr-girder-L.png`; gh `gh-blockbeam-L.png` | major |
| C-R4 | S23 eaves girder | double-chord girder at wall with 11 spacer blocks per bay at 0.509 m, 5x11 per side, girder_strap x20, visible in gh/swl/swr | no second chord, no blocks and no straps at eaves; wall top carries only the plain S04 plate; the only blocked member is S22 at post-line height; blocks per bay are 8 (7 pockets) not 11 | swl `swl-eaves-L.png`, `swl-eaves-M.png`; swr `swr-walltop-R.png`; gh `gh-outerrafter-L.png` | major |
| C-R5 | S02/S04 brick top and rebate | brick top z 2.91, continuous 0.13 x 0.26 rebate at z 2.46..2.72, plate centre z 2.59, top 2.72 sitting 0.19 below brick top | brick courses end at the underside of the wall plate on both walls; plate sits on brick top; no brick upstand above plate; roof springs directly from plate top | swl `swl-walltop-L.png`, `swl-pilaster-z.png`; swr `swr-walltop-R.png`; gh `gh-outerrafter-L.png` | major |
| C-R6 | S15 roof windows | 5 twin-light windows per slope; 1.2 m wide x 2.2 m along slope; tall round-arched twin lights, one central vertical mullion, about four horizontal glazing bars; "rectangular stand-in, arch profile deferred" | 15 windows per slope (3 per bay x 5 bays); each is a single round-arched light with timber arch frame, 3x3 panes (2 vertical iron bars, 2 horizontal iron bars); measured 1.34 m x 1.93 m; 30 windows total | swl window tiles and component count; swr `swr-winB-z.png`; gh `gh-win-L1.png` | major |
| C-R7 | truss_joint_straps faces | all straps on +y faces | identical straps, brackets, clamps and king straps on -y faces in vb | vb `vb-Lstrap-z.png`, `vb-Rstrap-z.png`, `vb-ridge-bright.png`, `vb-postL-full.png` | major |
| C-R8 | truss_joint_straps child counts | king_strap x6, tie_end_strap x12, post_bracket x12, plate_strap x12, girder_strap x20; total 62 | per face per truss: 1 king strap, 2 tie-end straps, 2 post brackets, 2 clamp straps, 2 wedge cleats, 2 S22 plates; both faces = 108 strap/plate units; girder_strap 0 | Section 3 crops | major |
| C-R9 | king_strap | 0.10 x 1.55 m, z 4.65..6.20, 3 bolts | 0.08..0.09 m wide, 0.75..0.83 m long (T1-T3; T4 1.00 m), from tie bottom knob to 0.43..0.48 m above tie top; 3 bolts above tie; T4 extends to curtain rail | gh `gh-T1strap-hi.png`, `gh-T2strap-hi.png`, `gh-T4strap-hi.png`; ac `ac-T2kstrap-z.png` | major |
| C-R10 | tie_end_strap | 0.09 x 0.55, 67 deg, 6 bolts, from (px-0.46, z 4.92) to (px-0.24, z 5.38) | 0.08..0.09 x 0.39..0.55 m, 60..64 deg, 5 bolts in one row, spans tie bottom to 0.08..0.13 m above tie top | gh `gh-T1Lstrap-z.png`, `gh-T1Rstrap2-z.png`; vb `vb-Lstrap-z.png`; swr `swr-p1strap-z.png` | major |
| C-R11 | S05 posts | 0.36 base square (final 0.281 x 0.36), stop at z 5.2 with sloping seat; base blocks 0.5 x 0.5 x 0.16 | post front face 35..54 px at T1 = 0.23..0.24 m; post continues above tie to frame top (z 6.21 at T1 depth); base blocks not visible in any picture | gh `gh-posttopL-z.png`, `gh-postL-full.png`; vb `vb-posttopL-z.png` | major |
| C-R12 | S12/S13 common rafters, purlins | 2 purlins per slope; 4 common rafters per bay per slope; vertical depth 0.20 | underside is a close cell grid: 8 cross pieces visible in a 280 px segment of the near bay (pitch 35..40 px), plus many longitudinal strips; one thick aisle purlin 0.22..0.26 m deep; exact counts blocked | gh `gh-bay12-L.png`, `gh-deck-z.png`, `gh-outerrafter-L.png`; swr `swr-deck-z.png`; swl `swl-rafters-bay.png` | major |
| C-R13 | S07/S08/S09 sections | tie 0.26 x 0.3; king post 0.2 x 0.22; principal rafter 0.22 x 0.26, vertical depth 0.375 | tie height 0.30 m confirmed by ratio across four truss depths; king post face 0.18..0.19 m; principal rafter perpendicular width 0.18..0.20 m at T1 | gh `gh-T1strat-z.png`, `g_T1Lwide.png`; vb `vb-ridge-bright.png` | minor |
| C-R14 | S11 ridge beam | 0.18 x 0.18 at z 10.0, "on principal rafters/king post apex" | ridge not visible in any of the six pictures; frame top cuts king post at z 6.21 (gh T1 depth); ridge evidence absent | gh `gh-ridge-top.png`; vb `vb-ridge-bright.png` | open evidence gap |
| C-R15 | S25 pilasters | 6 per side at truss lines, 0.35 x 0.15 base (final 0.273 x 0.117), top 2.72/cap 2.68 | 1 pilaster read per side: swl x 218..270 (0.27..0.34 m wide, top at plate underside), swr x 2385..2420 (0.27 m); full height to plate underside confirmed; no projecting cap band distinguished; remaining pilasters obscured | swl `swl-pilaster-z.png`; swr `swr-walltop-R.png` | minor/blocker |
| C-R16 | S14 eaves closure | separate timber eaves closure 0.30 x 0.14 at base x +/-7.0, z 2.86..3.00 over deck edge | no separate closure member visible; deck underside meets wall plate top directly | gh `gh-outerrafter-L.png`; swl `swl-eaves-L.png`; swr `swr-walltop-R.png` | minor |
| C-R17 | S15 status / Q1 | "arch profile deferred to shell refinement"; rectangular flat stand-in | arches are the visible window shape in all six pictures; pane grid 3x3 and two horizontal bars (not four) | swl/swr/gh/vb window crops | major detail |

---

### 7. Unmeasurable blockers (value cannot be fixed exactly from the accepted pictures)

| id | item | what is missing | why | what is needed to measure |
| --- | --- | --- | --- | --- |
| B-R1 | Common rafter and ceiling strip count per bay per slope | exact count and world spacing | roof underside is 34..60 px per bay element at 2720 px; grid members merge with blur and shadow | higher-resolution render or a crop of the near bay underside; or measure the builder's `shell_trusses` rafter spacing and check against pixel pitch 35..40 px near bay |
| B-R2 | Purlin count and slope positions | exact count beyond the one thick aisle purlin | longitudinal strips blur into the deck grid | same as B-R1; or side elevation with sun raking along the slope |
| B-R3 | S22 pocket/block count in the 4 far bays; exact block count per bay | exact counts per bay; only the nearest full bay (swl 590..1205 px) is countable (7 pockets, 8 blocks) | far bays are 20..70 px wide and occluded by posts, props and rafters | re-read from a higher-resolution concept or from a straight-on wall elevation |
| B-R4 | S22 clamp plate (plate_strap) outline and bolt count; peg head count per bay | exact piece size and count | plates are 20..50 px and shaded; peg heads merge with grain | close-up render of one girder bay at 4x the concept resolution |
| B-R5 | Post base blocks (S05 plan 0.5 x 0.5 x 0.16) | existence and size | every post base is hidden behind benches, trunks, crates, ladder or props in all six pictures | picture of the post feet or owner decision to keep plan value as inferred |
| B-R6 | Ridge beam S11 | existence, section, exact z | above frame top in all six pictures | crop with wider vertical FOV or plan value retained as inferred only |
| B-R7 | Gable apex height and gable truss top | exact apex z and gable top outline | gable brick is visible only between truss members in gh and vb; apex outside readable crops and partly occluded | full-gable elevation crop of vb centre |
| B-R8 | Wall-top pilasters beyond the one read per side | count 6 per side, positions at truss lines | wall face below plate is covered by shelves, benches, trunks, frames, ladder on both sides | elevation render or owner decision to keep plan count as inferred from the two read pilasters at truss lines |
| B-R9 | Post section exact width in x and y | exact 0.28 x 0.36 vs measured 0.23..0.24 m face | one face visible; depth not measurable in any view | orthographic crop or owner decision |
| B-R10 | Window exact world size | measured 1.34 m x 1.93 m carries +/-0.08 m from pixel fit | oblique side view; bay width used as 5.6 m anchor; frame edges 2 px blur | straight-on elevation of a window or owner confirmation |
| B-R11 | Number of truss lines seen in swl/swr beyond near group | far posts 60..100 px apart near the vanishing point | overlap with stage curtain, brick gable and props | higher-resolution side elevation |
| B-R12 | Hanging lantern chains and anchors on tie beams (ev only) | exact hook positions, chain lengths | belongs to items region; only anchor lines glimpsed under tie beams | items-reader crop set for evening truss-hung lanterns |
| B-R13 | Face assignment of hardware for the two trusses behind the hero camera (T5, T6) | +y faces of T5, T6 not directly shown in hero family; -y faces shown in vb | camera position | consistent pattern assumed from the four trusses shown on both faces; confirm with a render from behind camera |

---

### 8. Source crop log (all in `crops-roof/`)

| crop file | picture | box (x0, y0, x1, y1) | scale | use |
| --- | --- | --- | --- | --- |
| `g_T1L.png` | gh | 420,120,900,420 | 3.0 | T1 left joint hardware, braces, pockets |
| `gh-T1Lstrap-z.png` | gh | 570,165,690,320 | 8.0 | 5 bolts on T1 left diagonal strap |
| `gh-T1Rstrap2-z.png` | gh | 2000,150,2160,330 | 8.0 | 5 bolts on T1 right diagonal strap |
| `gh-T1strap-hi.png` | gh | 1335,105,1385,305 | 8.0 | T1 king strap ends and bolts |
| `gh-T1strat-z.png` | gh | 1200,60,1520,260 | 4.5 | T1 strut roots on king post |
| `gh-T2strat-z.png` | gh | 1100,300,1380,470 | 5.0 | T2 strut roots on king post |
| `gh-T2alone-bright.png` | gh | 950,280,1780,490 | 2.2 | T2 truss full |
| `gh-T2strap-hi.png`, `gh-T3strap-hi.png`, `gh-T4strap-hi.png` | gh | 1335,355..690 | 8.0 | king straps T2-T4 |
| `ac-T2kstrap-z.png` | ac | 1320,350,1400,500 | 8.0 | T2 king strap 3 bolts |
| `gh-braces-L.png` | gh | 250,300,760,660 | 2.4 | near post two longitudinal braces |
| `gh-posttopL-z.png`, `gh-posttopR-z.png` | gh | 470,0,640,300 / 2040,0,2220,300 | 4.0 | post extension to frame top |
| `gh-blockbeam-L.png`, `gh-blockbeam-R.png` | gh | 560,270,1360,560 / 1360,270,2160,560 | 1.9 | S22 blocked girder pockets |
| `gh-bay12-L.png`, `gh-bay12-R.png` | gh | 860,0,1360,380 / 1360,0,1860,380 | 2.8 | ceiling grid, near bay |
| `gh-deck-z.png` | gh | 1080,300,1350,470 | 4.5 | ceiling grid close |
| `gh-win-L1.png`, `gh-win-L2.png` | gh | 250,0,750,270 / 600,0,1000,340 | 2.4 / 3.0 | left slope windows |
| `gh-outerrafter-L.png` | gh | 0,180,560,760 | 2.2 | aisle purlin, wall plate, brick top |
| `swl-posthead-z.png` | swl | 440,130,740,400 | 4.0 | post head strap 5 bolts, bracket 4, clamp 1, girder behind |
| `swl-leftbrace-wide.png` | swl | 250,240,700,700 | 2.4 | two longitudinal braces, hardware |
| `swl-p1strap-z.png`, `swl-p2strap-z.png` | swl | 555,155,645,280 / 1610,500,1680,600 | 8.0 | diagonal straps |
| `swl-bay1200-girder.png` | swl | 590,240,1230,540 | 2.8 | 7 pockets/8 blocks nearest full bay |
| `swl-pocketrow-a.png`, `swl-pocketrow-b.png` | swl | 585,250,905,400 / 900,320,1220,470 | 4.5 | pocket/block/peg heads |
| `swl-win-1..4.png`, `swl-winA/B/C-z.png` | swl | window band tiles | 2.0..5.0 | window count and 3x3 panes |
| `swl-king-z.png`, `swl-king2-z.png` | swl | 1480,0,1920,460 / 2000,140,2180,660 | 3.2 / 4.0 | king posts with straps |
| `swl-pilaster-z.png`, `swl-walltop-L.png` | swl | 150,540,360,760 / 0,540,240,760 | 4.0 / 3.5 | pilaster and wall plate |
| `swl-eaves-L.png`, `swl-eaves-M.png` | swl | 0,450,760,760 / 760,380,1400,700 | 2.2 | wall top, plate, aisle roof |
| `swl-deck-z.png`, `swl-rafters-bay.png` | swl | 1340,0,1680,200 / 1150,0,1800,360 | 4.2 / 2.6 | ceiling grid |
| `swr-topL-clean.png`, `swr-topR-clean.png` | swr | 0,0,760,560 / 1900,0,2720,700 | 1.9 / 1.8 | near post, girder, windows |
| `swr-p1strap-z.png`, `swr-p1-braces.png` | swr | 2100,200,2180,320 / 2050,380,2500,780 | 8.0 / 2.5 | strap bolts, braces |
| `swr-girder-L.png`, `swr-bay-girder.png` | swr | 1720,230,2200,540 / 1660,300,2220,580 | 2.8 | girder pockets |
| `swr-winA-z.png`, `swr-winB-z.png` | swr | 225,0,520,200 / 2060,0,2220,200 | 4.0 / 5.0 | window arches and bars |
| `swr-pilaster-z.png`, `swr-walltop-R.png` | swr | 2300,360,2560,620 / 2280,540,2720,760 | 4.0 / 3.0 | pilaster, plate, brick top |
| `swr-deck-z.png`, `swr-rafters-bay.png` | swr | 780,60,1160,280 / 600,0,1400,330 | 3.8 / 2.2 | ceiling grid |
| `g_T1Lwide.png`, `g_T1upper.png`, `gh-aisleL-top.png`, `gh-postRunder.png`, `gh-T2T3mid-bright.png`, `gh-T3T4mid-bright.png`, `gh-far-bright.png`, `gh-center-bright.png`, `gh-T2full-bright.png`, `gh-ridge-top.png` | gh | see tool runs in log above | 1.7..3.4 | trusses T1-T4, struts, king posts, girder, gable |
| `vb-top-L-grid.png`, `vb-top-R-grid.png`, `vb-far-bright.png`, `vb-center-bright.png`, `vb-gable-bright.png`, `vb-ridge-bright.png`, `vb-postL-full.png`, `vb-postR-full.png`, `vb-braces-L.png`, `vb-Lstrap-z.png`, `vb-Rstrap-z.png`, `vb-winA-z.png`, `vb-winB-z.png` | vb | see boxes in tool runs | 1.0..6.0 | -y faces of hardware, trusses, windows, gable brick |
| `ac-T1Ljoint.png`, `ev-T1Ljoint.png`, `ev-trusses.png`, `ev-midL-bright.png`, `ev-midR-bright.png` | ac, ev | 420,100,900,400; 900,60,1800,520; full roof bands | 1.1..2.4 | geometry match to gh; lantern chain anchors |

---

### 9. Short summary of counts and top gaps

Counts: 6 truss lines (5 bays x 5.6 m); per truss 2 posts, 1 tie, 1 king post, 2 struts (king post to principal rafters, V opening upward), 2 principal rafters, 4 longitudinal knee braces (2 per post, to S22); 12 posts, 24 braces, 12 struts. Per slope: 15 roof windows (3 per bay x 5 bays), each a single round-arched 3x3-pane light with timber frame, 2 vertical and 2 horizontal iron bars; 30 windows total. S22 along each post row is a blocked two-chord girder with 7 pockets and 8 spacer blocks per bay (70 pockets, 80 blocks total), carrying the window sills. Wall plates are plain on brick top. Hardware per truss per face: 1 king strap (3 bolts, 0.08..0.09 x 0.75..0.83 m), 2 diagonal tie-end straps (5 bolts in a row, 0.08..0.09 x 0.39..0.55 m), 2 post bracket plates (4 bolts 2x2, 0.20..0.22 x 0.30..0.34 m), 2 horizontal clamp straps (1 bolt), 2 under-tie cleats, 2 S22 clamp plates; both faces carry the set (108 strap/plate units total).

Top gaps: (1) strut geometry reversed vs plan S10; (2) post braces are longitudinal to S22, not transverse to tie/rafter; (3) the blocked girder belongs to S22 at post-line height, not S23 at the eaves (S23 invisible at eaves); (4) window count 15 per slope not 5, single-arch 3x3 panes not twin-light; (5) post extensions above the tie to frame top missing; (6) hardware on -y faces missing and counts/bolt numbers wrong; (7) roof underside grid far denser than 2 purlins + 4 rafters; (8) brick-top rebate contradicted; (9) ridge, base blocks, far-bay pocket counts, ceiling member counts and pilaster count per side are blocked.
