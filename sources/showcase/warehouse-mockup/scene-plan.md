# Scene plan: Warehouse of Illusions

Version: cycle 3 (owner feedback 2026-12-17: hall reads too wide, evening too dark, post/beam props under-counted). Base values below are cycle-2 frame values; see the width amendment that follows.

### Owner width amendment 2 (cycle 4, 2026-12-17)

After the cycle-3 build the owner judged the hall still wider than needed.
`hall.x_scale` is now 0.78 (was 0.85): multiply every base x in this plan by
0.78, and every final-frame reference x by 0.78/0.85 = 0.9176. Final key
values: hall 10.92 m wide, side walls x +/-5.46, inboard posts x +/-3.744
(post spacing 7.488 m), clear wall-to-post-face aisle 5.46 - (3.744 - 0.133)
= 1.85 m, stage 5.77 m wide (x +/-2.886), curtain 5.57 m, roof rise 7.29
over run 5.46 (pitch 53.2 deg, slope 9.11 m); y, z and heights unchanged.
Also added `backdrops_room_bundle`: three painted canvas/map rolls leaning on
the room side of the right y2.8 post, base x -4.05 base, tilt -11 deg, top
surfaces reaching post room face x -4.62; the wall-side bundle remains.

### Owner width amendment (cycle 3, 2026-12-17)

The owner judged the mock-up warehouse wider than the concepts, with too
much space between its two sides. The whole scene is compressed in x by one
factor S = 0.85: every x coordinate, x offset and x dimension in this
plan, `layout.json` and `build_mockup.py` takes its base value times 0.85;
y, z, heights and y-spans are unchanged. Contacts and clearances stay exact
because the same factor applies to the shell and every item. Resulting key
dimensions: hall width 11.9 m (side walls x +/-5.95, thickness 0.425),
inboard posts x +/-4.08 (post spacing 8.16 m, clear wall-to-post-face aisle 2.02 m),
stage width 6.29 m (x +/-3.145), curtain 6.08 m wide, roof rise 7.29 m over
run 5.95 m (pitch 50.8 deg, slope 9.41 m), roof windows occupy base
x 4.48..6.00 scaled to 3.81..5.10. `layout.json` holds `hall.x_scale =
0.85`; the builder applies it to every mesh vertex, light and camera. Flat
mock-up stand-in rounds (crystal ball, table, barrels) compress to ellipses
in x; final models are built round to the compressed dimensions.

Review log additions: cycle 3 owner feedback — width (amendment above),
evening light output raised and one hanging lantern added near the entrance,
right-post bracket lantern added, and a post/beam dressing pass added below
(post ropes, chains, rings on several posts).
Concept set (accepted): `a-golden-hour.png` (gh, hero dressed room),
`afternoon-clear.png` (ac, afternoon light), `evening-practicals-a2.png`
(ev, evening light), `view-back.png` (vb, entrance end),
`side-wall-left-v2.png` (swl, left wall), `side-wall-right.png` (swr, right
wall).
Frame: origin at floor centre of the aisle, +x = left of the hero picture,
+y = entrance end, -y = stage end, +z = up, metres.
Review log:

#### Final-frame structure reference (cycle 3, S = 0.85; use these numbers to build)

All section 2-4 table x coordinates are base values; the final built frame is
base x multiplied by 0.85, y and z unchanged. Final values for members:
hall 11.9 x 28.0 m; side walls x +/-5.95 (thickness 0.425), brick top z 2.91;
post rows x +/-4.08 (post 0.306 wide in x, 0.36 in y), base blocks 0.425 wide
in x; post heads z 5.2; roof plane z = 10.20 - 1.2252|x_f|, pitch 50.8 deg,
slope length 9.41 m, rafter underside z_u = 10.012 - 1.2252|x_f| (2.722 at
x_f 5.95, 5.012 at 4.08); S04 wall plate x 5.84..6.06 (top 2.72); S22 post-line
plates x +/-4.08 (0.221 wide), z 4.82; S23 upper chord x +/-5.457 (0.221
wide), z 3.28, lower chord x +/-5.95, strut run 0.493, rise 0.43, 41.1 deg;
S06 inward run 1.4025 rise 0.97 = 34.7 deg, outward run 1.105 rise 0.36 =
18.0 deg; S12 purlins final x +/-3.360 and +/-2.301, centre z 5.914 and 7.212
(unchanged z; plane minus 0.171; true slope coordinates s = (5.95-x_f)/cos50.8 = 4.10 and 5.77, fractions 0.4353 and 0.6133 of 9.41 m); S13 common
rafters keep y bay-centre offsets +/-0.90 and +/-1.75 (fractions 0.1875,
0.3393, 0.6607, 0.8125 of the 5.6 m y bay; y is not compressed), vertical
depth 0.20; S15 roof windows final x 3.81..5.10, z 3.96..5.54; S16 stage final x +/-3.145, y -13.85..-9.6, z 0.55; S17 steps
final x +/-1.2325..+/-2.0825; S18 curtain final x +/-3.026, z 0.55..3.30,
rail z 3.42; S19 drapes final x +/-2.7625, z 0.55..3.35; S20 doors final
centres +/-1.19, leaf width 1.87, arch radius 0.935; S21 recess widths 1.275
x 2.9; S25 pilasters at truss lines, 0.297 wide x 0.1275 deep x 2.46. Roof
ridge cap timber 0.5 x L x 0.14 at z 10.29 (z 10.22..10.36) overlaps the deck apex
0.20 each side and bears on the rafters/ridge beam. Leans in
the final frame: ladder 10 deg base (effective x-tilt in compressed frame
atan(0.85 tan10)=8.5 deg), backdrops 11 deg base (9.4 deg), rolled poles
25 deg base (21.5 deg), frames 8.5 deg base (7.2 deg). Clear aisle final
x [-1.4, 1.4]; side aisles final 3.57..5.78.

| Round | Date | Reviewer | Verdict | Open findings |
| --- | --- | --- | --- | --- |
| 0 | 2026-12-16 | builder draft | review r1 | r1: 2 blockers, 6 majors, 22 minors |
| 1 | 2026-12-16 | builder revision | review r2 | r2: no blockers, 2 majors (leaning numbers, two lantern anchors), 15 minors |
| 2 | 2026-12-16 | builder revision | review r3 | r3: no blockers, 1 major (lantern work anchor inside post), 9 minors |
| 3 | 2026-12-16 | builder revision | review r4 | r4: PASS, signed off; no blocker or major; 3 sub-visible notes only |
| 4 | 2026-12-16 | independent reviewer | SIGNED | plan approved; mock-up registry and builder rebuilt from this plan |
| 5 | 2026-12-16 | owner | reopened | missing longitudinal beams along the post rows; ladder width across wall so rail enters wall; plan must record complete structure in both directions and every body-part contact; cycle 2 round 1 awaiting review |
| 6 | 2026-12-16 | builder revision | review c2r1 | c2r1: 1 blocker (low side walls / roof pitch / tie-beam span / rafter feet), 4 majors (eaves braced girder, tabletop items outside rim, backdrop roll radius contact, shelf flushness), 14 minors |
| 7 | 2026-12-16 | builder revision | awaiting c2r2 | all c2r1 findings addressed |
| 8 | 2026-12-16 | independent reviewer | SIGNED cycle 2 | plan signed in c2r5; mock-up fidelity rounds passed in round 4 |
| 9 | 2026-12-17 | owner | reopened cycle 3 | mock-up still reads too wide; evening a bit too dark; missing props around pillars and beams; width amendment and dressing pass added |

## 1. Frame, cameras and dimensions

- Envelope (final built frame): hall 11.9 m wide (base 14.0), 28.0 m long,
  ridge 10.2 m, post heads 5.2 m, five bays of 5.6 m, six truss lines at
  y = -14.0, -8.4, -2.8, +2.8, +8.4, +14.0. Low brick side walls final
  x +/-5.95, top/eaves girder z ~2.91 m; roof passes through post heads at
  (x +/-4.08, z 5.2) and descends to low eaves at (x +/-5.95, z 2.91):
  pitch atan(7.29/5.95) = 50.8 deg, slope length 9.41 m. The concept pictures
  measured at base scale gave 46.2 deg over 14 m, 10.11 m slope; the owner
  cycle-3 width amendment compresses x by 0.85, giving the final figures.
  Nave between post lines 8.16 m; clear wall-to-post-face aisle 5.95 -
  3.927 = 2.02 m. `seen` gh/swl/swr/ev; dimensions `inferred`.
- Inboard structural posts (final frame): two per truss line at x = +/-4.08 m
  (0.306 m wide in x, 0.36 in y; base 0.36 square at +/-4.8), floor to tie
  beam, base blocks 0.425 wide x 0.5 x 0.16 m.
- Stage (final frame): 6.29 m wide (x -3.145 to +3.145; base 7.4 x +/-3.7),
  4.25 m deep (front y = -9.6, back y = -13.85), 0.55 m high.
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
cameras, base coordinates before the S = 0.85 width amendment): hero
(0, 13.45, 1.65) target (0, -9.0, 2.5) 28 mm; back (0, -8.9, 1.7) target
(0, 13.5, 2.5) 24 mm; side_right (5.0, 1.5, 1.6) target (-6.8, 2.5, 2.4)
20 mm; side_left (-4.0, 8.0, 1.6) target (5.5, -0.5, 2.4) 22 mm. The hero field at 28 mm over the 0.85-compressed hall gives the main cross
beam ~59% of frame and the stage curtain ~17.4% as in the hero concepts, and
still includes the left trunk stack bottom-left and the fortune table
bottom-right (landmark table below); the camera is pitched up 2.2 deg so the
horizon sits at 55% as the concept curtain height implies. The side cameras look obliquely along each wall: side_left from the right
side near the entrance shows the left wall with the stage at the right
edge; side_right from the left aisle near the workbench shows the right
wall from the cabinet through the bench and backdrops to the entrance
cluster, matching the swl/swr views. The earlier 18/22/19 mm
lenses were wider than the concept recovery and made the hall read wider
than the concepts.

Projection check for the hero camera, regenerated by tools/project_landmarks.py
after the cycle-4 0.78 width compression (final frame; lens 28 mm, eye
1.65 m, target (0,-9,2.5), camera y 13.45; report at
`local/warehouse/inventory/projection-report.md`, tolerance 45 px):

| landmark | projected px | concept px | residual px | frame fraction |
| --- | --- | --- | --- | --- |
| near tie left post | 294.0 | 255 | +39.0 | 22.97% |
| near tie right post | 986.0 | 1015 | -29.0 | 77.03% |
| stage curtain left | 538.1 | 528 | +10.1 | 42.04% |
| stage curtain right | 741.9 | 751 | -9.1 | 57.96% |
| trunk stack inner edge | 212.3 | 215 | -2.7 | 16.59% |
| fortune table inner edge | 972.3 | 965 | +7.3 | 75.96% |

The tie-beam span is now 54.1% of frame against the concept's 59.4%;
the owner-requested extra narrowing moves the posts inward by ~35-40 px
and is recorded as an accepted width trade-off (within the declared 45 px
tolerance); the stage curtain is 15.9% against 17.4-17.6% and the
foreground clusters match within 8 px. Any further camera or scale change
must regenerate this table with the tool.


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
| Roof window shape | pictures show tall twin round arches; flat mock-up uses rectangular | pictures | target arched twin lights; flat pass keeps rectangular stand-ins until shell refinement |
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
struts brace tie beam to king post; the braced eaves girder (S23) runs along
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
| S03 | gable walls | 0.5 thick | same brick | y = +/-14, rectangular z 0 to 2.91 plus triangular 2.91 to 10.2; side-wall top at 2.91 continues under the gable corners | on side wall tops and tie/roof; plain brick, no windows | triangular pitch 46.2 deg |
| S04 | wall plates / lower eaves chords | 0.26 x 0.26 | dark timber | along both low brick walls at centre x = +/-7.00 (spans 6.87..7.13: outer half let into the 0.13 deep x 0.26 high brick rebate at z 2.46..2.72, inner face projects 0.13 into the room), centre z 2.59 (spans 2.46..2.72, top 2.72), full length y -14 to +14 | seated on the brick rebate floor z 2.46 and bolted to the wall face; principal rafter feet bear on plate top z 2.72 with birdsmouth seat cut over the inner 0.13 (x 6.87..7.0); S23 king struts and Y braces spring from plate top z 2.72; lower chord of S23 | horizontal; plate top 2.72 sits 0.19 below nominal wall top 2.91 and flush with rafter underside at wall face (2.722) |
| S05 | inboard posts | 0.36 x 0.36 | dark aged oak; base blocks 0.5 x 0.5 x 0.16 | floor z 0 to 5.2 nominal; post head cut with a sloping seat matching principal rafter underside: seat z 5.20 at inner face x = 4.62 down to 4.83 at outer face x = 4.98 (mirrored), rafter laid in the seat and bolted; x = +/-4.8 at 6 truss lines (12 total) | base block on floor; carries tie beam and post-line plate S22 at head; braces branch to tie beam inward and to outer rafter outward | vertical, post head seat cut 46.2 deg |
| S06 | post braces | 0.16 x 0.2 | dark timber | inward: post z 4.15 to tie beam at x = +/-3.15, z 5.12; outward: post z 3.30 at x = +/-4.80 to outer principal rafter underside at x = +/-6.10, z 3.66 (roof plane 3.85 minus rafter half-depth 0.188); end face x 6.10 clear of S23 upper chord face 6.29 by 0.19 | tenoned into post and under tie beam / rafter | inward run 1.4025 (base 1.65) rise 0.97 = 34.7 deg; outward run 1.105 (base 1.30) rise 0.36 = 18.0 deg (final frame); concept branches taller curved Y ~1.5 m rise, mock-up straight stand-in |
| S07 | tie beams | 0.26 x 0.3 | dark timber | post to post only x -4.8 to +4.8 at each truss, z 5.1 (no extension past posts to walls) | bears on inboard posts; king post and struts brace to it; notched/bolted to S22 under it | horizontal |
| S08 | principal rafters | 0.22 x 0.26 | dark timber | centreline low-eaves (base +/-7, 2.91; final +/-5.95) to ridge (0, 10.2) each slope each truss, passing through post heads (base +/-4.8, final +/-4.08, z 5.2); vertical depth 0.375, final-frame underside z_u(x_f) = 10.012 - 1.2252|x_f| (2.722 at x_f 5.95, 5.012 at x_f 4.08, 3.40 at x_f 5.396) | feet plumb-cut at wall inner face x = +/-7.0 with a birdsmouth seat bearing on S04 plate top z 2.72 over the inner 0.13 of the plate (x 6.87..7.0), max notch depth 0.137 (36% of rafter depth); laid in post-head seat cuts (z 5.20 at x 4.62 to 4.83 at x 4.98); meet at ridge; carry purlins; S23 upper chord housed 0.085 into underside at truss lines | final frame 50.8 deg, slope length 9.41 m |
| S09 | king posts | 0.2 x 0.22 | dark timber | x 0, z 5.1 to 10.05 at each truss | hangs from ridge/rafter apex; carries tie beam mid-span | vertical |
| S10 | struts | 0.16 x 0.18 | dark timber | tie beam x = +/-3.0, z 5.1 to king post z 8.1 | mortised to tie beam and king post | V pair |
| S11 | ridge beam | 0.18 x 0.18 | dark timber | along y at z 10.0 | on principal rafters/king post apex | horizontal |
| S12 | purlins | 0.14 x 0.14 | dark timber | base s 4.4/6.2 along base slope; final frame s = 4.4/6.2 along 9.41 m slope, centre z = 2.91 + 0.7747 s - 0.171 gives s4.4 z 5.894 (spans 5.824..5.964), s6.2 z 7.288 (7.218..7.358); base-frame centre z 5.914/7.212; s = 0.9 purlin removed (S23 upper chord is the lowest outer longitudinal member); clear of window band 1.45-3.65 | top flush under common rafters (plane - 0.101) and housed 0.087 into principal rafters (plane - 0.188; 23% of rafter depth); bears on both common and principal rafters; no member crosses window glazing | parallel to ridge |
| S13 | common rafters | 0.11 x 0.14 | dark timber | 4 per bay per slope between trusses at bay-centre offsets +/-0.90 and +/-1.75 (y = bay centre + those offsets; fractions 0.188, 0.339, 0.661, 0.813 of the 5.6 m bay), low eaves to ridge; vertical depth 0.20, underside plane - 0.101 (3.41 at x 6.42); clear of roof window openings (bay centre +/-0.6) by >=0.245 and of truss lines by >=0.995 | on purlins and ridge | 46.2 deg; flank windows, no rafter crosses glazing |
| S14 | roof deck | 0.18 thick | dark planks, soot | over both slopes, low eaves (z 2.91) to ridge (10.2); continuous timber eaves closure 0.30 x 0.14 at x = +/-7.0, z 2.86..3.00 seals the deck edge onto the brick wall top | on rafters; eaves closure bears on wall top S02 and covers deck edge, no open slit | 46.2 deg |
| S15 | roof windows | 1.2 wide x 2.2 along slope | timber frame, iron glazing bars, clear glass; s measured from low eaves, slope length 10.11 | 5 per slope, bay centres y = -11.2, -5.6, 0, +5.6, +11.2, s 1.45 to 3.65 (z 3.96 to 5.54, x 6.00 to 4.48, straddling post head 4.8/5.2) | set in roof deck above low wall/girder; purlins clear above and below | tall round-arched twin lights; flat pass rectangular stand-in |
| S16 | stage | base 7.4 x 4.25 x 0.55 (final 6.29 wide, x +/-3.145) | worn timber boards, skirt panel | y -13.85 to -9.6, base x +/-3.7 | on floor; back at curtain wall | top z 0.55 |
| S17 | stage steps | two flights each 1.0 wide, 2 treads, 3 risers 0.1833, footprint depth 0.6 | same timber, worn nosings | left flight x +1.45 to +2.45, right flight x -2.45 to -1.45, y -9.6 to -9.0 | against stage front; plain skirt and gap between flights (2.9 m gap); no centre stair, no cheek blocks | measured against armchair 0.95 width at same depth; risers 0.1833, treads 0.3 |
| S18 | back curtain and valance | back 7.15 x 2.75 (base x; 6.08 wide in final frame); pelmet 0.56 tall with scalloped swags and pale fringe | deep crimson velvet, dusty folds | back y -13.68, base x -3.56 to +3.56 (final +/-3.026), z 0.55 to 3.30; valance centred z 3.12, top z 3.40 | hangs from iron/timber stage curtain rail at z 3.42, fixed to gable wall; valance across stage opening; curtain top below eaves girder as in all pictures | 30 vertical pleats; swagged lower edge |
| S19 | side drapes | two gathered legs 0.6 wide at tie-back and at floor, height 2.8 (base x; 2.38 wide final) | same crimson velvet, gold cord and tassel | base x = +/-3.25 (final +/-2.76), y = -10.1, z 0.55 to 3.35 (floor spread base x 2.95..3.55) | gathered to front corner of stage opening, tied back at z ~2.12 with gold cord/tassel; lower cloth reaches stage floor | gathered profile, not flat slab |
| S20 | loading doors | 2.2 wide x 3.4 to arch top | dark oak leaves, semicircular head radius 1.1; iron vertical strap and 3 horizontal bands | entrance wall y = +14, centres x = +/-1.4, 0.6 m brick pier between | fixed/closed outward-opening in arched brick openings (no inward swing) | arch springs z 2.3 |
| S21 | wall recesses | 1.5 wide x 2.9 tall | dark brick recess at stage flanks y = -11.2 both walls; shallow blind same-brick arch right wall behind workbench y ~0.2; all other bays plain | on side walls | cut in brick face; recess depth 0.14 (>= the 0.13 rebate); S04 rebate is cut in solid brick only where present, and where a recess crosses the plate line (stage flanks y -11.2, right wall y 0.2) S04 bridges in front of the recess opening as a continuous member, rebate resumes each side | arch radius 0.75 springing z 2.15 |
| S22 | longitudinal post-line plates (aisle girts) | 0.26 x 0.26 | dark aged oak | along each post row at x = +/-4.8, z 4.82 (spans 4.69..4.95, top flush on tie beam underside 4.95), full length y -14 to +14 | half-lapped/notched under each transverse tie beam and bolted through post heads; one continuous member each side | horizontal along y under tie-beam level; visible in gh post crops, swl top, swr top, vb top; post braces do not reach S22 |
| S23 | eaves longitudinal braced girder | two chords 0.26 x 0.26, vertical centre spacing 0.69 m (final centre-to-centre 0.90 m); base x values below scale by 0.85 in final frame (upper chord final x +/-5.457, lower +/-5.95; strut run 0.493, rise 0.43, 41.1 deg); king strut 0.22 x 0.22; Y braces 0.14 x 0.16; iron strap plates | dark timber, bolted iron straps | per side wall, full length y -14 to +14: upper chord centre x = +/-6.42 (spans 6.29..6.55), centre z 3.28 (spans 3.15..3.41; top 3.41 flush under common rafter underside 3.412, housed 0.085 into principal rafter underside 3.325 at truss lines); lower chord = S04 wall plate centre x = +/-7.00, centre z 2.59 (top 2.72); clear vertical gap 0.43 between lower top and upper underside; at each bay centre (y -11.2, -5.6, 0, +5.6, +11.2) an inclined king strut 0.22 x 0.22 from lower chord top (x +/-7.00, z 2.72) to upper chord underside (x +/-6.42, z 3.15): 0.58 inboard, 0.43 rise, length 0.72, 36.6 deg, iron straps at both ends; two Y braces 0.14 x 0.16 from the same lower joint (x +/-7.00, z 2.72) to upper chord underside (x +/-6.42, z 3.15) at y bay centre +/-0.70 | strut and braces tenoned to lower chord top and upper chord underside with bolted strap plates; upper chord flush under common rafters and housed into principal rafters; lower chord seated on brick rebate | horizontal chords along y; 5 braced panels per side; clear of wall shelves (top 2.2), hoops (top 2.425), hook rails (top 2.4), frames (top 1.24), roof windows (x 4.48..6.00) and birdcages (tops 2.818-2.878); visible swr top/mid, swl top, gh left/right wall |
| S25 | engaged brick pilasters | 0.35 wide x 0.15 deep x 2.46 tall | same brick, slightly proud | inner face of both side walls at each truss line (where not hidden by posts/rails); interrupted behind wall fixtures: skipped at chains_left y 2.5..3.9, chains_left_b y 7.9..9.3, chains_right_b y 8.15..9.45 and the wall_shelf_left_a corner y 0.05..0.175, with rail pegs extended to 0.16 proud over pilaster zones, or pilaster depth reduced to 0.07 there | bonded to brick wall face; top stops at z 2.46 under the S04 lower chord | vertical shallow piers; optional background relief; omitted from flat mock-up (shell refinement) |

Confidence: structure members and positions `seen`; joints, section sizes and
angles `inferred`. Leaning items recorded in section 4 are targets: the flat
mock-up must tilt them to contact or record them upright.

## 3. Openings, fixed surfaces and reserved zones

- Roof windows per S15; no gable windows (plain brick gables `seen` gh, vb).
- Loading doors fixed/closed outward-opening; door swing zone kept clear in
  front y 13.4-14.0 and noted as no inward swing; if later opened inward,
  reserve x -3.6..+3.6, y 11.8..14.0.
- Clear central aisle final x [-1.4, +1.4] (base +/-1.647), y [-9, +12.5]; stage front and both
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
| inboard posts (12, 6 truss lines each row) | gh post crops, swl, swr, ev | rope coils on 4 posts (left -2.8, left -8.4, right -2.8, right -8.4); iron ladle beside rope on left -2.8; one chain ending in large oval ring on right entrance y8.4; bracket oil lantern on left y2.8 (ev); right y2.8 bracket lantern owner addition; swl also shows unlit wall lantern on brick above shelf_left_a (view conflict, ev governs) | post_rope, post_rope_left, post_rope_left_stage, post_rope_right_b, post_ladle_left, post_chain_ring_right, pier_lantern, pier_lantern_right (inferred owner addition) | blender/standard | other post faces plain |
| tie beams / trusses (6 lines) | gh beam crop, swl/swr top, vb top, ev | 3 seen hanging lanterns (stage apron, left of centre, right mid) + 2 inferred/owner lanterns (aisle_b, entrance); 2 hung rope loops (bays inferred from beam-crop hooks); iron joint straps/bolts at post heads, tie/king and girder joints | hanging_lantern_stage/aisle_a/aisle_b/work/entrance, beam_rope_left/right (bays inferred), truss_joint_straps | standard/blender; joint hardware shell texture | remaining beam spans plain timber |
| principal rafters / post-line plate / eaves girder | gh left/right post crops, swl, swr, ev | 3 hanging birdcages (left entrance y6.9 on curved hook under eaves/girder, left mid y-2.8 on rafter, right near post under S22 post-line plate x-4.08 final); iron straps at girder joints | birdcage_hanging_left_entrance, birdcage_hanging_left_mid, birdcage_hanging_right; S23 straps | standard/blender | remaining rafters plain |
| right post-line plate (under tie) | swr middle, gh right post | rope pulley block and ropes | pulley_right | background | rest of plate plain |
| left wall / left aisle floor | gh left, swl | workbench with top clutter and lower shelf, 2 wall shelves with boxes/cases, trunk stack and stack on trunk_g, resting cage, leaning frames, 2 crates, 2 chain rails, 2 hook rails, 2 rope coils, prop table with arch lantern and 2 boxes, 2 chairs, ladder, rolled poles bundle, tub, small chest, sun patches | workbench_left, bench_jug_left, workbench_kettles, bench_tools, workbench_left_top_clutter, workbench_left_lower_contents, wall_shelf_left_a/b, wall_shelf_left_a_contents, wall_shelf_left_b_contents, trunk_a/b/c, suitcase_a, trunk_g, hatbox_left_entrance, birdcage_resting, frames_left, frames_left_b, crate_left_1/2/3, chains_left/_b, hooks_wall_left/_b, hook_rail_chains_left_a_pieces, hook_rail_chains_left_b_pieces, rope_floor_left, rope_coil_left, prop_table, prop_table_boxes, arch_lantern, chair_left, chair_left_2, ladder_left, rolled_poles_left, tub_left, crate_stage_left | standard/background/blender; contents cluster rows later card/texture | wall strips between rails plain brick |
| right wall / right aisle floor | gh right, swr | workbench with clutter, desk lamp, cabinet with curios, side table with chest/papers, stools, diamond box on stand, trunk stacks e and h, suitcases, leaning frames, backdrop 5-roll bundle, crate with rope coil, shelf with boxes, 2 wall hoops, 1 hanging cage (right post) and 1 resting cage on trunk_i, 2 ladders, 2 chain rails, hook rail, floor lantern, rope coil, chain piles, entrance chest table | workbench_right, workbench_lamp, workbench_kettles, bench_tools, vanishing_cabinet, vanishing_cabinet_curios, cabinet_clock, side_table, side_table_book, stool_right_a/b, diamond_box, trunk_e/f, trunk_h/i, suitcase_b/c, frames_right_b, frames_right, backdrops_bundle, crate_right_1, rope_coil_right, wall_shelf_right_a, hoop_right, hoop_entrance, birdcage_hanging_right, birdcage_resting_right, ladder_right_b, ladder_right, chains_right_b, chains_floor_right, hooks_wall_right, floor_lantern, rope_floor_right, entrance_chest_table, workbench_right_top_clutter, workbench_right_lower_contents, wall_shelf_right_a_contents, hook_rail_chains_right_b_pieces | standard/hero/background/blender/card-texture | wall strips plain brick |
| stage platform, steps and back | gh centre, ac, ev, swl/swr | armchair, trestle chest, 2 tripod spotlights, back curtain 30 pleats, swagged valance with fringe, curtain rail, 2 gathered side drapes with tie-backs and tassels, 2 flanking stair flights | armchair, levitation_box, stage_spotlight_left/right, S16-S19 shell | hero/standard/shell | stage floor calm, steps clear |
| floor foreground right table | gh, vb, ev | draped round table, crystal ball on stand, 3 candlesticks, oil lantern, 9 cards, bead strand and small key/ornament | fortune_table, crystal_ball, candlestick_a/b/c, table_lantern, tarot_cards, table_beads_key | standard/hero/blender | floor around table clear |
| entrance gable wall and doors | vb, gh far right | 2 arched loading doors with iron straps, 2 door lanterns, hooks/chains rails, entrance chest table and its contents | S20 shell, door_lantern_left/right, hooks_wall_left_b/right, entrance_chest_table, entrance_chest_contents | shell/standard | plain brick gable above doors |
| roof slopes and windows | gh top, swl/swr top, vb top | 5 twin-light roof windows per slope with iron bars; ridge, purlins, common rafters, deck | S11-S15 shell | shell (rectangular flat stand-ins; arched target Q1) | gables plain brick |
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
| levitation_box | brass-trimmed chest on trestle | 1 | hero | gh, ac, ev | (-0.9, -11.3, 0.55), facing +y | rests on trestle on stage | dark wood chest, red-brown lid, brass straps/corners, two trestle feet | 1.8 x 0.65 x 0.75 | seen |
| stage_spotlight_left/right | brass spotlight on tripod | 2 | standard | ev stage corners (inferred positions) | (+2.5, -10.05, 0.55) aim (1.1,-13.0,1.45); (-2.5, -10.05, 0.55) aim (-1.1,-13.0,1.45) | tripod feet on stage floor; feet y -10.47..-9.63, 0.03 clear of stage front edge y=-9.6; foot-edge clearance to stair upper block corner (2.45,-9.6) 0.03 (0.45 centre to corner); feet outer x +/-2.92 clear of drape floor spread starting x +/-2.95 by 0.03 | brass barrel, 3 iron legs, yoke, warm lens | 0.75 x 0.75 x 1.7 | inferred ev |
| cape_rack | coat/cape and top-hat stand | 1 | hero | gh left mid, swl left | (6.0, 3.4, 0) yaw 70, in front of y=2.8 post | freestanding on 4-foot cross base | carved wood pole, crossbar, finial; two top hats; three garments: two long black capes and a dark robe with red-purple lining | 0.95 x 0.95 x 1.9 | seen |
| workbench_left | left workbench | 1 | standard | gh left, swl middle | (5.95, 1.0, 0), long axis y | on floor, 4 legs and lower shelf | dark wood top/legs; top: boxes, bottles, jars, cups, iron jug/tin, chain coil; lower shelf: cases/bottles/cartons; chains with padlocks draped from room-side edge to floor; chain pile and rope at foot | 0.85 x 2.2 x 0.92 | seen |
| workbench_right | right workbench | 1 | standard | gh right, swr middle | (-6.0, 0.2, 0), long axis y | on floor | same build; brass/teal props, bottles, chain drapes, floor pile | 0.85 x 2.2 x 0.92 | seen |
| vanishing_cabinet | tall glass-fronted cabinet | 1 | hero | gh right, swr left | (-6.35, -5.6, 0) yaw -90 facing room | on floor against right wall bay | dark carved wood, crown, glass front, red velvet-lined interior, shelves with brass/metal curios | 1.0 x 0.55 x 2.05 | seen; interior inferred |
| backdrops_bundle | rolled painted canvas backdrops | 5 rolls | hero | gh right mid, swr middle | base centre (-5.59, 2.5, 0), y span 2.08-2.93; leans +x toward post face x=-4.98 | bases on floor; roll base axes x -5.67..-5.59; lean 11 deg, roll radius 0.09-0.115; outer (room-most) roll (base x -5.59, lean 11 deg) surface reaches post face x=-4.98 at z 2.4-2.7 (+/-0.02), below brace zone; inner rolls rest on adjacent rolls and floor, their outer surfaces stop 0.02-0.12 short of post face; base edges clear post base block by >0.4; bundle y span 2.08-2.93 | 5 canvas rolls with scenic painted patterns per roll: sky blue, rose, cream, blue-green, beige; brass/wood ends, heights 2.45-2.72 | 0.85 x 0.6 x 2.7 | seen |
| fortune_table | round draped table | 1 | standard | gh right foreground, vb | (-2.15, 9.5, 0) right of aisle (final x -1.83) | on floor | round top 0.95 dia, tan fringed cloth to floor, wood pedestal | 0.95 x 0.95 x 0.78 | seen |
| crystal_ball | crystal ball on brass stand | 1 | standard | gh table, vb | (-2.3, 9.45, 0.78) | on table | clear glass sphere 0.27 dia on ornate brass ring/stand | 0.28 x 0.28 x 0.36 | seen |
| candlestick_a/b/c | brass candlestick with candle | 3 | repeat | gh table, ev | (-2.50, 9.40), (-1.82, 9.42), (-1.9, 9.18), z 0.78; base edges r<=0.425 inside top r 0.475 | on table | brass base/stem/cup, white wax candle, lit flame in evening only | 0.12 x 0.12 x 0.38 | seen |
| table_lantern | brass oil lantern | 1 | standard | gh table right, ev lit | (-1.88, 9.72, 0.78); base centre r 0.35 plus radius 0.12 = 0.47 <= 0.475 | on table | brass base, glass globe, guard wires, cap, bail handle; glass dark day, lit evening | 0.3 x 0.3 x 0.4 | seen |
| tarot_cards | tarot/playing cards | 9 | blender | gh table | scattered on table around (-2.15, 9.45, 0.78); scatter box 0.75 x 0.50, corners at radius <=0.45 within table top radius 0.475 | on table | paper cards 0.058 x 0.088, printed backs/faces, flat | scatter 0.75 x 0.50 footprint | seen |
| trunk_a/b/c | leather trunks, 3-high left foreground stack | 3 | standard | gh lower left, swl left | a (2.85,9.0,0), b on a z .48, c on b z .90 | stacked on floor | brown leather and dark brown/black-green leather trunks with brass corners/straps/handles, small locks | .85x.55x.48; .78x.5x.42; .7x.44x.36 | seen |
| suitcase_a | small leather suitcase in front of stack | 1 | standard | gh lower left | (2.2, 8.55, 0) yaw 30 | on floor | brown leather, brass corners, handle | 0.62 x 0.4 x 0.2 | seen |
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
| wall_shelf_left_a | shelf unit behind left workbench | 1 | background | swl middle, gh | (6.985, 0.8, 0) back face flush on wall x=7.0, occupying x 6.55..7.0 | wall-fixed/floor-standing | dark wood 3-4 levels holding trunks, cases and boxes | 0.45 x 1.5 x 2.2 | seen |
| wall_shelf_left_b | shelf unit left entrance corner | 1 | background | swl left, gh far left | (6.985, 6.8, 0) back face flush on wall x=7.0, occupying x 6.55..7.0 | against wall | 3-4 levels with trunks, cases, boxes | 0.45 x 1.4 x 2.1 | seen |
| wall_shelf_right_a | shelf unit right behind backdrops post | 1 | background | swr right third | (-6.985, 3.7, 0) yaw 180, back face flush on wall x=-7.0, occupying x -7.0..-6.55 | against right wall | 3-4 levels with cases, boxes | 0.45 x 1.3 x 2.2 | seen |
| ladder_left | wooden ladder | 1 | blender | swl middle | base centre (6.537, -4.55, 0), yaw 90 deg so width lies along wall (rails at y -4.55 +/-0.21), lean 10 deg in xz plane toward +x wall | rail feet underside -> floor; both upper rail end faces -> left wall x=7.0 at z~2.41, y -4.76 and -4.34 (flush, no penetration; top clears S04 plate bottom z 2.46 by 0.04) | two rails, 7 rungs, wood; rail thickness 0.07, width 0.5 | 0.5 x 0.14 x 2.45 | seen |
| ladder_right | wooden A-frame step-ladder | 1 | blender | gh far right | (-6.35, 10.3, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5-6 steps, wood; small box on step | 0.55 x 0.7 x 1.8 | seen |
| ladder_right_b | wooden A-frame step-ladder near right workbench | 1 | blender | swr middle | (-5.3, -1.9, 0) | freestanding on floor; box resting on a step | two hinged A-frame sides, 5 steps, wood; small box on step | 0.55 x 0.7 x 1.6 | seen |
| frames_left | leaning blank panels left entrance | 3 | background | gh far left, swl left | base (6.84, 4.65, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall x=7.0 z~1.14 | dark wood frames/canvas blanks, heights 0.8-1.15 | 0.75 x 0.18 x 1.15 | seen |
| frames_left_b | leaning panels behind left prop table | 3 | background | swl middle/right | base (6.84, -6.15, 0) yaw 90, leans +x to left wall | lean 8.5 deg toward wall; top contact at wall z~1.04 | tall blank panels/frames | 0.75 x 0.18 x 1.05 | seen |
| frames_right_b | leaning boards right mid-wall | 3 | background | swr left-middle | base (-6.84, -2.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.09 | boards/panels | 0.75 x 0.18 x 1.1 | seen |
| frames_right | leaning panels right entrance | 3 | background | swr right, gh far right | base (-6.825, 11.2, 0) yaw -90, leans -x to right wall | lean 8.5 deg toward wall; top contact at wall z~1.24, top reaches x -7.010 within +/-0.02 tolerance | dark panel and boards | 0.8 x 0.18 x 1.25 | seen |
| chains_left | wall chain/padlock rail left | 1 | blender | gh left, swl left | (6.92, 3.2, 1.7) yaw 90, rail y 2.5-3.9 | fixed on left wall behind cape rack | iron rail, 6 chains, padlocks | 1.4 x 0.06 x 0.9 | seen |
| chains_left_b | wall chain rail left entrance | 1 | blender | gh far left, vb | (6.92, 8.6, 1.75) yaw 90 | fixed on left wall above trunk stack | 6 chains and padlocks | 1.4 x 0.06 x 0.9 | seen |
| chains_right_b | wall chain/padlock rail right entrance | 1 | blender | swr right third, gh far right | (-6.92, 8.8, 1.7) yaw 90 | fixed on right wall above trunk stack | 6 chains and padlocks | 1.3 x 0.06 x 0.85 | seen |
| hooks_wall_left | wall hook rail with rings | 1 | blender | swl left, gh left | (6.88, 2.05, 1.9) yaw 90 | fixed on left wall near workbench | iron rail with 4 hooks and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_left_b | wall hook rail left entrance | 1 | blender | gh far left | (6.88, 9.45, 1.95) yaw 90 | fixed on left wall | hooks and rings | 0.5 x 0.05 x 0.8 | seen |
| hooks_wall_right | wall hook rail right entrance | 1 | blender | swr right third | (-6.88, 8.9, 2.0) yaw -90 | fixed on right wall | hooks and rings projecting into room | 0.5 x 0.05 x 0.8 | seen |
| hoop_right | large iron hoop above right workbench | 1 | blender | swr middle, gh right | (-6.9, 0.5, 2.15) | flat on right wall; ring top 2.425, 0.035 clear below S04 chord bottom 2.46 | iron ring 0.5 dia | 0.55 dia | seen |
| hoop_entrance | large iron hoop right entrance | 1 | blender | gh far right | (-6.9, 10.3, 2.15) | flat on right wall; ring top 2.425, 0.035 clear below S04 chord bottom 2.46 | iron ring 0.5 dia | 0.55 dia | seen |
| birdcage_hanging_left_entrance | hanging birdcage, left entrance | 1 | standard | gh far left, swl left | anchor (6.30, 6.9, 3.15) on S23 upper chord underside, drop 0.35 -> dome top 2.80, bottom 2.18 | chain top -> S23 upper chord underside; cage hangs in front of shelf_left_b (x max 6.51 clears shelf face 6.55 by 0.04), above shelf top 2.1 by 0.08; curved hook stand-in | brass rings, dome, 8 bars, bottom ring, hook, chain | 0.42 dia x 0.62 | seen |
| birdcage_hanging_left_mid | hanging birdcage, left mid | 1 | standard | gh left, swl middle, ev | anchor (6.62, -2.8, 3.118) on outer principal rafter underside at y -2.8, drop 0.30 -> top 2.818, bottom 2.198 | chain top -> principal rafter underside at truss line; chain x 6.62 clear S23 chord face 6.55 by 0.07; cage clears bench/prop table and wall | same cage on chain | 0.42 dia x 0.62 | seen |
| birdcage_hanging_right | hanging birdcage, right post-line plate | 1 | standard | gh right post crop, swr middle, ev | anchor (-4.8, 2.38, 4.69) on S22 post-line plate underside at y2.8 post (final x -4.08), drop 1.35 -> top 3.34, bottom 2.72 | rope/chain top -> S22 underside; cage y max 2.59 clears post face y 2.62 by 0.03; bottom 2.72 clears post face y by 0.03 and roll tops by 0.03 in plan (tallest roll top 2.72 lies outside cage x range); clear of pulley ropes (y 3.08..3.22) | same cage on chain/rope | 0.42 dia x 0.62 | seen |
| birdcage_resting | resting birdcage on dark trunk left | 1 | standard | gh far left, swl left | (5.85, 5.6, 0.50) on trunk_g top z 0.50 | base ring -> trunk_g top z 0.50; cage extends z 0.50..1.12 | same cage, no chain | 0.4 x 0.6 | seen |
| birdcage_resting_right | resting birdcage on right entrance trunk | 1 | standard | swr right third, vb | (-6.1, 9.4, 0.88) on trunk_i top z 0.88 | base ring -> trunk_i top z 0.88; extends to z 1.50; below hook rail y 8.65..9.15, clear of wall | same cage, no chain | 0.4 x 0.6 | seen |
| diamond_box | diamond-window magic box on tall stand | 1 | background | gh right stage, swr left, swl right, vb, ev | (-4.5, -9.3, 0), front faces +y | on floor beside stage front-right | dark wood box on 4-legged stand, brass-framed diamond on front, red strap | 0.5 x 0.4 x 1.5 | seen |
| side_table | side table with chest and papers | 1 | background | swr left edge, gh | (-6.55, -9.0, 0) against right wall at stage corner | on floor | dark wood table, red-brown chest with brass band, paper sheets | 0.6 x 1.2 x 0.8 | seen |
| prop_table | left second prop table | 1 | standard | gh left stage, swl middle, ev | (5.5, -5.8, 0) long axis y | on floor | dark wood table, lower stretcher, small boxes toward y -5.35 and -6.25 clear of lantern base footprint (0.4 x 0.3 m at -5.8) | 0.6 x 1.4 x 0.85 | seen |
| arch_lantern | arch-top cage/lantern prop | 1 | background | swl middle/right, ev | (5.5, -5.8, 0.85) on table centre, clear of boxes at -5.35 and -6.25 | rests on prop_table | black arch-top box, gold front panel, round ornament | 0.4 x 0.3 x 0.55 | seen |
| chair_left | wooden chair at prop table | 1 | background | swl middle | (4.7, -6.4, 0) yaw -35 facing table | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen |
| stool_right_a | small stool by cabinet | 1 | background | swr left | (-6.15, -4.4, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| stool_right_b | small stool by right workbench | 1 | background | swr left-middle | (-5.2, -0.75, 0) | on floor | round wood seat, 3 legs | 0.42 x 0.42 x 0.5 | seen |
| floor_lantern | oil lantern on floor by right post | 1 | standard | swr right third | (-6.05, 2.95, 0) | on floor beside y=2.8 post | brass/glass oil lantern, unlit day, lit evening with a 70 W warm point at z 0.25 inside the glass (E12) | 0.3 x 0.3 x 0.42 | seen |
| entrance_chest_table | open chest table (merged with square box stand) | 1 set | background | gh far right | (-6.55, 12.25, 0) against right entrance wall | on floor | wood table, open leather chest, square wood box with brass plate on the same table (merge decision Q5); visible in back view | 0.5 x 0.95 x 0.85 | seen |
| post_rope | rope coil on right post y=-2.8 | 1 | blender | swr left | (-4.59, -2.8, 1.55) | looped on hook on right post room face x=-4.62, centre 3 cm proud | 2 rope rings, iron hook and tail | 0.3 x 0.3 | seen |
| post_rope_left | rope coil and hook on left post y=-2.8 | 1 | blender | swl middle | (4.59, -2.8, 1.55) | looped on hook on left post room face x=4.62, centre 3 cm proud | rope coil, iron hook | 0.3 x 0.3 | seen |
| post_rope_left_stage | rope coil on left stage-side post y=-8.4 | 1 | blender | swl stage-left post, ev | (4.59, -8.4, 1.55) | looped on hook on left post room face x=4.62 | rope coil, iron hook | 0.3 x 0.3 x 0.5 | seen |
| post_rope_right_b | rope coil on right stage-side post y=-8.4 | 1 | blender | swr left third, in front of cabinet | (-4.59, -8.4, 1.55) | looped on hook on right post room face | rope coil, iron hook | 0.3 x 0.3 x 0.5 | seen |
| post_chain_ring_right | chain ending in large oval ring on right entrance post y=8.4 | 1 | blender | swr right third | (-4.59, 8.4, 2.55) | iron hook plate at z 2.55 on right post room face; 5 chain links down to ring centre z ~1.95 | iron hook, chain links, oval ring/weight 0.17 dia | 0.2 x 0.2 x 0.85 | seen |
| pulley_right | ceiling pulley block and ropes | 1 | background | gh right post, swr middle | anchor (-4.8, 3.15, 4.69) on S22 post-line plate underside at y=2.8 post; 0.20 clear of brace face y 2.88 and 0.17 clear of post face y 2.98 | single rope from S22 underside 4.69 down 0.94 to block top 3.75; block 0.32 tall (z 3.43..3.75); wheel centre 3.59; double rope drops to hook z 2.61; clear of post (y gap 0.10), roll bundle (y gap 0.15), braces (truss plane y 2.72..2.88), S23 chords and birdcage_hanging_right | wood block, wheel, iron band, rope drops and hook | 0.2 x 0.2 x 2.08 | seen |
| pier_lantern | iron lantern on left post y=2.8 | 1 | standard | swl left, ev | (4.47, 2.8, 2.55) on bracket | bracket rear plate fixed to left post aisle face x=4.62; bracket arm length 0.15 ends at hook x=4.47 directly above lantern centre (no overhang); lantern body spans x 4.33..4.61 (0.01 gap to post) | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | seen ev |
| pier_lantern_right | iron lantern on right post y=2.8 (mirror pair for evening light) | 1 | standard | owner cycle-3 evening addition (E13; not in accepted pictures) | (-4.47, 2.8, 2.55) yaw 180 on bracket | bracket plate on right post aisle face x=-4.62; arm 0.15 to hook x=-4.47; body spans -4.61..-4.33 | iron/glass lantern, lit evening | 0.28 x 0.28 x 0.42 | inferred ev |
| workbench_lamp | shaded brass work lamp | 1 | standard | ev right bench | (-6.05, 0.04, 0.92) on bench top in clear gap between clutter boxes | rests on workbench_right | brass arm/shade, bulb, lit evening | 0.25 x 0.25 x 0.35 | inferred ev |
| hanging_lantern_stage | lantern over stage apron | 1 | standard | ev centre upper | anchor (0.3, -8.4, 4.95) beam underside, drop 1.0 -> lantern z ~3.95 | hung from y=-8.4 tie beam | brass cap, glass, flame, base, chain; lit evening | 0.35 x 0.35 | seen ev |
| hanging_lantern_aisle_a | lantern left of stage centre | 1 | standard | ev left upper | anchor (1.1, -2.8, 4.95) on y=-2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung directly from y=-2.8 tie beam, no bracket | same lantern; lit evening | 0.35 x 0.35 | fixture presence seen ev; anchor inferred |
| hanging_lantern_aisle_b | lantern over audience-side aisle | 1 | standard | lighting-plan.md owner decision (not seen in ev) | anchor (-0.9, 2.8, 4.95) on y=2.8 tie beam underside, drop 0.8 -> lantern z ~4.15 | hung from y=2.8 tie beam | same lantern; lit evening | 0.35 x 0.35 | inferred plan |
| hanging_lantern_work | lantern toward right mid | 1 | standard | ev upper right | anchor (-2.8, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span |x|<3.15, drop 1.2 -> lantern z ~3.75 | hung from y=2.8 tie beam at x=-2.8, clear of posts and braces | same lantern; lit evening | 0.35 x 0.35 | fixture presence seen ev; anchor inferred |
| hanging_lantern_entrance | lantern over entrance-centre aisle | 1 | standard | owner evening feedback (added practical) | anchor (0.5, 8.4, 4.95) on y=8.4 tie beam underside, drop 1.5 -> lantern z ~3.45 | hung from y=8.4 tie beam, brace-free span | same lantern; lit evening | 0.35 x 0.35 | inferred plan cycle 3 |
| door_lantern_left/right | wall lanterns by loading doors | 2 | standard | lighting-plan.md owner decision (not in pictures) | (+/-3.3, 13.86, 2.5) | wall bracket at door jambs | iron/glass lantern, lit evening | 0.26 x 0.26 x 0.4 | inferred plan |
| rope_coil_right | rope coil on crate_right_1 | 1 | blender | swr middle | target (-4.15, 2.05, 0.5), on crate top | rests on crate_right_1 | rope coil and tail | 0.36 dia | seen |
| rope_coil_left | rope coil on crate_left_2 | 1 | blender | swl middle | (5.9, -4.7, 0.5) | rests on crate_left_2 | rope coil | 0.36 dia | seen |
| rope_floor_left | rope coil at left bench foot | 1 | blender | gh left, swl middle | (5.05, 0.15, 0) | on floor | rope coil | 0.34 dia | seen |
| rope_floor_right | rope coil at cabinet foot | 1 | blender | swr left | (-5.45, -5.15, 0) | on floor | rope coil | 0.34 dia | seen |
| chains_floor_left | floor chain coil left entrance | 1 | blender | gh far left, swl left | (4.9, 6.3, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| chains_floor_right | floor chain coil right entrance | 1 | blender | swr right | (-5.5, 8.1, 0) | on floor | chain-link coil | 0.42 x 0.3 | seen |
| rolled_poles_left | rolled poles/canvases by left prop table | 3 | background | gh left stage, swl middle | base (5.90, -7.1, 0), tops toward left wall +x | bases on floor, lean 25 deg to left wall; longest 2.4 m pole top centre x~6.91 with radius 0.085 touches wall x=7.0 at z~2.18; 2.3 and 2.2 m poles rest on the bundle 5-10 cm from wall | rolled canvas/wood poles, 2.2-2.4 tall | 0.15-0.2 dia x 2.2-2.4 | seen; to add |
| tub_left | standing stave tub near left prop table | 1 | background | swl middle | (5.15, -7.35, 0) | freestanding on floor, upright | wooden stave tub, iron hoops, open top | 0.5 dia x 0.45 | seen; to add |
| chair_left_2 | second wooden chair near ladder/frames | 1 | background | swl right third | (5.75, -7.9, 0) yaw 25 | on floor | dark wood seat, back, 4 legs | 0.5 x 0.5 x 0.95 | seen; to add |
| bench_jug_left | metal jug/tin on left bench top | 1 | blender | gh left bench | (5.65, 0.05, 0.92) on workbench_left top, clear of boxes | rests on workbench_left | iron/brass jug or tin canister | 0.18 dia x 0.24 | seen; to add |
| post_ladle_left | iron ladle/dipper on hook beside rope coil | 1 | blender | gh left mid post crop, swl middle | (4.59, -2.8, 1.98) on left post room face | iron hook plate on post face above rope; handle hangs down, bowl at z~1.8 | blackened iron | 0.12 x 0.12 x 0.30 | seen |
| beam_rope_left | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (2.6, 2.8, 4.95) on y=2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| beam_rope_right | rope loop hung on tie beam | 1 | blender | hook seen under beams (gh beam crop, ev top, vb top); bay inferred | anchor (-2.6, -2.8, 4.95) on y=-2.8 tie beam underside inside brace-free span | iron hook under tie beam; rope loop and tail hang 0.72 m | rope loop, iron hook | 0.24 x 0.16 x 0.72 | bay inferred |
| wall_shelf_left_a_contents | boxes, trunks and cases on wall shelf left_a | 6 | background | gh left, swl middle (post crop) | on 4 shelf levels of wall_shelf_left_a, y 0.1..1.5, z 0.2..2.1 | rest on shelf boards | stacked lidded boxes, small trunks, cases; mixed wood/leather, 0.2-0.45 m | 0.2-0.45 each | seen; later card/texture |
| wall_shelf_left_b_contents | boxes and trunks on wall shelf left_b | 7 | background | gh far left, swl left | on 4 shelf levels, y 6.1..7.5, z 0.2..2.1 | rest on shelf boards | stacked boxes/trunks/cases, wood and leather tones | 0.2-0.4 each | seen; later card/texture |
| wall_shelf_right_a_contents | boxes and cases on wall shelf right_a | 6 | background | swr right third, gh right | on shelf levels, y 3.05..4.35, z 0.2..2.1 | rest on shelf boards | boxes/cases, dark wood and teal tones | 0.2-0.4 each | seen; later card/texture |
| workbench_left_top_clutter | boxes, bottles, jars, cups on left bench top | 10 | standard | gh left bench, swl middle | on bench top z 0.92, y -0.75..0.75 | rest on workbench_left top | 3 boxes/cases, 4 bottles/jars, 2 cups, 1 chain coil; wood/glass/brass | 0.05-0.45 each | seen; mock-up cluster |
| workbench_left_lower_contents | cases, bottles, cartons on left lower shelf | 5 | background | swl middle | lower shelf z 0.305, y -0.75..0.6 | rest on lower shelf | boxes, bottles, cartons | 0.15-0.42 each | seen; card/texture |
| workbench_right_top_clutter | props, boxes, bottles, jars on right bench top | 10 | standard | swr middle, gh right | bench top z 0.92, y -0.75..0.75 | rest on workbench_right top | 2 boxes, teal/brass props, 4 bottles/jars, iron jug, chain coil; workbench_lamp at clear bay | 0.05-0.45 each | seen; mock-up cluster |
| workbench_right_lower_contents | cases, boxes, teal cartons on right lower shelf | 5 | background | swr middle | lower shelf z 0.305 | rest on lower shelf | boxes, cartons | 0.15-0.42 | seen; card/texture |
| vanishing_cabinet_curios | brass and glass curios on cabinet shelves | 8 | background | gh right, swr left | inside cabinet glass shelves z 0.62, 1.1, 1.58 | rest on internal shelves | small brass/glass vessels and trinkets behind glass | 0.08-0.25 each | seen; card/texture |
| prop_table_boxes | small boxes on prop table | 2 | background | swl middle/right | prop_table top z 0.85 at y -5.35 and -6.25 | rest on table clear of arch lantern | small wood boxes | 0.2 x 0.15 x 0.12 each | seen |
| entrance_chest_contents | papers, ledger and small items in open entrance chest | 3 | background | gh far right, vb | inside open chest on entrance_chest_table, y 12.0..12.5 | rest in open chest | folded papers/ledger, small brass item | 0.15-0.3 | seen; texture |
| hook_rail_chains_left_a_pieces | hanging chains, rings and weights on left mid hook rail | 6 | blender | gh left, swl middle | hanging from hooks_wall_left rail z 1.5..2.3 | hang on rail hooks | iron chains with ring/weight ends | 0.3-0.6 each | seen; mock-up rails include chains |
| hook_rail_chains_left_b_pieces | hanging chains and rings on left entrance hook rail | 6 | blender | gh far left, vb | hanging from hooks_wall_left_b z 1.55..2.35 | hang on rail hooks | iron chains, rings | 0.3-0.6 each | seen |
| hook_rail_chains_right_b_pieces | hanging chains, rings and padlocks on right entrance hook rail | 6 | blender | swr right third, gh far right | hanging from hooks_wall_right z 1.6..2.4 | hang on rail hooks | iron chains, rings, padlocks | 0.3-0.6 each | seen |
| truss_joint_straps | iron joint straps, plates and bolts at truss joints | 18 | shell | gh beam crop, swl/swr top | at post heads (tie/joint), tie/king joints, S23 girder joints | bolted on timber joints | blackened iron straps, bolts; baked shell detail | 0.15-0.35 each | seen; baked texture/detail |
| workbench_kettles | metal kettle/teapot on each workbench | 2 | standard | gh centre-left bench crop, view-back right bench | left bench top (5.8, 0.65, 0.92) base; right bench top (-5.85, 0.55, 0.92), in clutter clear of lamp | rests on workbench tops; right kettle left of lamp gap | iron/sheet-metal kettle with spout, lid knob and handle | 0.22 dia x 0.24 | seen; audit cycle 4 |
| bench_tools | hand tools laid on workbench/prop table | 2 sets (5 tools) | blender | gh centre table crop, swr middle, swl middle | small chisels/files/screwdrivers on left bench top and right bench top near clutter | rest flat on bench tops | wood/iron handles and blades | 0.12-0.22 each | seen; audit cycle 4 |
| table_beads_key | bead strand and small key/brass ornament on fortune table cloth | 2 | blender | gh right foreground table crop, ac, ev | on table cloth around (-2.0, 9.3, 0.78) and (-2.35, 9.25, 0.78) base near cards, within top radius 0.475 | rest on fortune table cloth | tiny beads on string; small brass key/ornament | 0.08-0.12 | seen; audit cycle 4 |
| cabinet_clock | small mantel/clock and books on cabinet shelves among curios | 1 | background | swr left cabinet crop | inside vanishing_cabinet on middle shelf z ~1.12 | rests on cabinet shelf behind glass | small brass/wood clock case | 0.16 x 0.1 x 0.2 | seen; audit cycle 4; later card/texture |
| side_table_book | leather ledger/book on side table beside papers | 1 | background | swr left side-table crop | on side_table top (-6.5, -8.6, 0.8) base beside chest | rests on side table | leather-bound book/ledger | 0.24 x 0.18 x 0.05 | seen; audit cycle 4 |
| hatbox_left_entrance | round/oval leather hatbox by left entrance cluster | 1 | background | swl left entrance floor crop | floor near trunk_g / shelf left_b, base ~(5.5, 6.2, 0) | rests on floor | leather hatbox with lid and strap | 0.36 x 0.36 x 0.28 | seen; audit cycle 4 |
| human_scale_figure | 1.8 m grey scale figure | 1 | mockup | none (mock-up aid only) | (2.1, -4.2, 0) | on floor | grey block figure; shown in the neutral grey light pass only, hidden in colour renders | 1.8 tall | by design |

### Pose, contact and clearance schedule

All coordinates in metres in the plan frame. Each contact is written as
`object.part -> target.part`; contact heights are computed from base, height
and lean angle.

| object | base / mount | pose (yaw / pitch / roll) | contacts and clearances |
| --- | --- | --- | --- |
| floor items (tables, floor trunks/crates, tub, stools, chairs, cabinet, prop table, side table) | underside on floor z=0 or named support | upright; yaw as listed | base underside -> floor z=0; nearest gaps to post base, wall or neighbour recorded in clusters; all inside side aisles, none in reserved aisle final x [-1.4,1.4] (base +/-1.647) |
| stage items (armchair, levitation box, spotlights) | underside -> stage top z=0.55 | upright, facing +y / aim points | armchair legs -> stage z=0.55; box trestle feet -> stage z=0.55; spotlight tripod feet -> stage z=0.55 at (+/-2.5,-10.05), feet y -10.47..-9.63 (0.03 clear of stage front edge y -9.6; 0.03 foot-edge clear of the stair upper block corner, 0.45 centre to corner), heads at z~2.0 aiming across stage at (+/-1.1,-13.0,1.45) so cone axes meet the curtain; footprint outer x +/-2.92 clears drape floor spread x +/-2.95..3.55 by 0.03 |
| fortune table set (crystal ball, 3 candlesticks, oil lantern, tarot cards) | base -> table top z=0.78 | upright / cards flat | bases -> fortune_table top z=0.78 at table centre (-2.15, 9.5) base (final x -1.83); full footprint inside top radius 0.475: crystal r 0.158; candle a r 0.365+0.055=0.42; candle b r 0.35+0.055=0.405; candle c r 0.406+0.055=0.461; lantern r 0.35+0.12=0.47; cards scatter footprint 0.75 x 0.50, corner radius 0.45 < top 0.475 |
| trunk_b | underside -> trunk_a top | yaw -8, upright | trunk_b base underside -> trunk_a top z=0.48, centred (2.85, 9.0) base |
| trunk_c | underside -> trunk_b top | yaw 14, upright | trunk_c base underside -> trunk_b top z=0.90 |
| trunk_f | underside -> trunk_e top | yaw -8, upright | base -> trunk_e top z=0.48 |
| trunk_i | underside -> trunk_h top | yaw 7, upright | base -> trunk_h top z=0.48 |
| birdcage_resting | base ring -> trunk_g top | upright, no chain | base ring underside z=0.50 -> trunk_g top z=0.50 at (5.85, 5.6); cage body local z 0..0.62, extents z 0.50..1.12 |
| birdcage_resting_right | base ring -> trunk_i top | upright, no chain | base ring underside z=0.88 -> trunk_i top z=0.88 at (-6.1, 9.4); cage body z 0.88..1.50; no chain |
| rope_coil_right / rope_coil_left | underside -> crate tops | flat | rope_coil_right -> crate_right_1 top z=0.50 at (-4.15, 2.05); rope_coil_left -> crate_left_2 top z=0.50 at (5.9, -4.7) |
| arch_lantern | base -> prop_table top | upright | base underside -> prop_table top z=0.85 at (5.5, -5.8), clear of boxes at y -5.35 and -6.25 |
| workbench_lamp | base -> workbench_right top | upright, arm toward +y | base underside -> right bench top z=0.92 at (-6.05, 0.04), in free gap local y -0.33..0.005 (base diameter 0.18); shade over bench, clear of boxes |
| bench_jug_left | base -> workbench_left top | upright | base underside -> left bench top z=0.92 at (5.65, 0.05), clear of boxes/chain coil |
| ladder_left | rail feet -> floor; both top rail ends -> left wall | yaw 90, lean 10 deg toward +x | feet -> floor z=0 at (6.537, -4.55); top ends -> wall x=7.0 z~2.41 at y -4.76/-4.34; width along wall; outermost face reaches x=7.0 flush; top 0.04 below S04 plate bottom 2.46 |
| backdrops_bundle | roll bases -> floor; outer (room-most) roll -> right post face; inner rolls -> adjacent rolls and floor | lean 11 deg toward +x, base centre (-5.59, 2.5), roll radii 0.09-0.115 | bases -> floor; base axes x -5.67..-5.59; outer (room-most) roll surface reaches post face x=-4.98 at z 2.4-2.7 (+/-0.02) across y 2.62-2.93; inner rolls rest on each other and floor with outer surfaces 0.02-0.12 short of the post face; bundle y span 2.08-2.93; base edges clear post base block by >0.4 |
| frames_left | bottom edges -> floor; top back edges -> left wall | yaw 90, lean 8.5 deg toward +x, wall-side base edge datum (6.84, 4.65), stack extends room-side | base -> floor; wall-most panel top edge -> wall x=7.0 z~1.14 across y 4.65 +/-0.375; tolerance +/-0.02 |
| frames_left_b | same | yaw 90, lean 8.5 deg toward +x, base (6.84, -6.15) | top edge -> wall z~1.04 across y -6.15 +/-0.375; tolerance +/-0.02 |
| frames_right_b | bottom edges -> floor; top edges -> right wall | yaw -90, lean 8.5 deg toward -x, base (-6.84, -2.2) | top edge -> wall x=-7.0 z~1.09 across y -2.2 +/-0.375; tolerance +/-0.02 |
| frames_right | same | yaw -90, lean 8.5 deg toward -x, base (-6.825, 11.2) | top edge -> wall x=-7.0 z~1.24 across y 11.2 +/-0.4; top reaches x -7.010, within +/-0.02 tolerance |
| rolled_poles_left | bases -> floor; longest pole -> left wall | lean 25 deg toward +x, base (5.90, -7.1) | pole bases -> floor; 2.4 m pole top centre (6.914, z 2.18) + radius 0.085 = 6.999 -> wall x=7.0 at z~2.18; 2.3/2.2 m poles rest on bundle, 4-9 cm off wall |
| ladder_right / ladder_right_b | four feet -> floor | A-frame open, upright, yaw 0 | feet -> floor; box underside -> step top; no wall contact; clear of stool/frames/post base |
| wall shelves left_a/left_b/right_a | base -> floor; back panel -> brick wall | back panel face at x=+/-7.0 (positions 6.985/-6.985), unit occupies 6.55..7.0 / -7.0..-6.55 | back panel -> wall x=+/-7.0 flush; base -> floor z=0; contents rest on shelf boards; left_a front x 6.55 clears bench back 6.375 by 0.175 |
| wall rails chains/hooks and hoops | mounting plates/pegs -> brick wall face | flat on wall plane | rails stand 0.06-0.10 proud of wall on iron pegs/brackets whose rear plates -> wall x=+/-7.0; rail tops <=2.4 clear below S04 chord bottom 2.46; hoops on wall pegs 0.075 proud, ring plane in wall plane, centre z 2.15, top 2.425 (0.035 clear below S04 chord bottom 2.46); chains/rings hang vertical from rail hooks; no part buried in brick |
| hanging birdcages (3) | chain top -> carrying member | vertical hang | left entrance (6.30,6.9,3.15) -> S23 upper chord underside drop 0.35; left mid (6.62,-2.8,3.118) -> principal rafter underside drop 0.30; right (-4.8,2.38,4.69) -> S22 post-line plate underside drop 1.35; dome top at anchor-drop, bottom 0.62 below top; right cage clears post face y by 0.03 and roll tops by 0.03 in plan (tallest roll top 2.72 lies outside cage x range; vertical overlap avoided by plan clearance) |
| hanging lanterns (5) | chain top -> tie beam underside z=4.95 | vertical hang | (0.3,-8.4) drop 1.0; (1.1,-2.8) drop 0.8; (-0.9,2.8) drop 0.8; (-2.8,2.8) drop 1.2; (0.5,8.4) drop 1.5; lantern cap ring -> chain bottom z=4.95-drop; clear of posts/braces, aisle_b drop zone declared |
| pulley_right | rope top -> S22 post-line plate underside z=4.69 | hangs vertical at y 3.15, 0.20 clear of brace face y 2.88 and 0.17 clear of post face y 2.98 | rope top -> S22 underside (-4.8,3.15,4.69); single rope to block top 3.75; block z 3.43..3.75; double ropes at x -4.94/-4.66 to hook z 2.61; ropes y 3.08..3.22 clear of post (y<=2.98) by 0.10 and roll bundle (y<=2.93) by 0.15; clear of braces (truss plane y 2.72..2.88), S23 chords (x<=-6.29) and birdcage_hanging_right (x<=-6.49) |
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
- Reserved calm: central aisle final x [-1.4,1.4] (base +/-1.647) empty; front stage steps clear;
  plain brick stretches between wall rails/shelves.

Confidence: cluster membership and counts `seen`; small exact positions
`inferred` from scale anchors.

## 6. Lighting and shadow plan

### Afternoon state (ac)

| id | source | kind | place / aim | cone / relative power | colour temp | shadows | pools and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | afternoon sun | directional sun | from +x (hero-left) through the 5 left roof-slope windows toward -x and slightly +y, downward ~36 deg, direction (-0.82,+0.15,-0.51) | parallel beam, strong (relative 1.0) | neutral white ~5600-6000K, slight warm | yes, crisp window-bar shadows and truss shadows on floor | bright window-shaped patches on right half floor (x ~ -3.1 to -1.6), sweeping +y across the hall; right-wall window-shaped patches come from sky fill A2, not direct sun; matched ac |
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
| E3 | stage spotlights left/right | spot on tripods | tripods (+/-2.5,-10.05,0.55), lamp heads at (+/-2.23,-10.18,1.97), aim points (+/-1.1,-13.0,1.45) so the cone axes meet the curtain inside x +/-1.2; ~800 W each in mock-up | narrow cone ~32 deg, strong warm (relative 1.0), casts sharp shadows | warm ~3000K | yes, crisp prop shadows on curtain/stage | two visible cones on red curtain, armchair and levitation box, warm rim on brass bodies; ev |
| E4 | truss-hung lanterns (5: 3 seen, 1 aisle_b inferred plan, 1 entrance owner addition E14) | point/wide spot | stage apron (0.3,-8.4,~3.95), left of stage centre (1.1,-2.8,~4.15), right mid (-2.8,2.8,~3.75), entrance-centre (0.5,8.4,~3.45), aisle_b (-0.9,2.8,~4.15) | ~wide downward cone/point, 460-960 W each in mock-up, shadows yes soft | warm ~2700K | soft | round pools on floor/stage apron, bench side and entrance aisle; three chain-hung lanterns seen in ev plus E5/E14 additions |
| E5 | fourth truss lantern (lighting plan) | point/wide spot | (-0.9, 2.8, ~4.15) | medium warm (relative 0.35), 960 W in mock-up | warm ~2700K | soft | inferred from lighting-plan.md; not visible lit in ev |
| E6 | table candles x3 + table lantern | points (flames) | on fortune table at z ~1.2 (candles), lantern glass z ~0.95 | tiny points (relative 0.04 each candles, 0.12 lantern); 35 W candles, 330 W lantern in mock-up | ~1850K candles, ~2400K lantern | small soft/tight shadows | bright specular sparkle on crystal ball, glass cards, tablecloth and brass; ev |
| E7 | workbench lamp | point/desk lamp | above right workbench: warm point at (-6.05, 0.24, 1.02) just below the shade rim (shade bottom 1.08), in the clear bay between bench clutter boxes, ~55 W in mock-up | small-medium (relative 0.25) | warm white ~2800K | yes | local pool on bench clutter, boxes and bottles, cabinet side; bench clutter clear under the shade; ev |
| E8 | pier lantern | point | left post y=2.8 (4.47,2.8,2.55) | wide point (relative 0.3), 430 W in mock-up | warm ~2700K | soft | warm pool on cape rack, hats, wall behind; ev |
| E9 | door lanterns left/right | point/wall lantern | (+/-3.3,13.86,2.5) | medium (relative 0.2 each), 270 W in mock-up | warm ~2700K | soft | pools on loading doors and entrance wall; inferred from lighting-plan.md, not in pictures |
| E10 | fixtures glow | emissive surfaces | flames, bulbs, lantern glass, spot lenses | emissive strength as source | as above | no | visible bright points and glows at each fixture; ev |
| E11 | bounce and mist | diffuse bounce from pools | reflecting off floor/curtain/props | low relative | warm | soft | warm bounce on nearby surfaces only; dust haze only in sunset shafts and spotlight cones; dark gaps between every pool; ev |
| E12 | floor lantern by right post | point | (-6.05, 2.95, 0.25) inside the floor lantern glass | small warm (relative ~0.08), 130 W in mock-up | warm ~2400K | soft | small warm pool on floor and wall base by the y=2.8 right post; lantern glass glows; swr |
| E13 | right-post bracket lantern (owner addition, not in accepted pictures) | point | (-4.47, 2.8, 2.55) on right post y=2.8, mirror of E8 | wide point, 430 W in mock-up | warm ~2700K | soft | warm pool on right workbench side, backdrops and aisle; fixture mesh pier_lantern_right inside frame |
| E14 | entrance tie-beam lantern (owner addition) | point | (0.5, 8.4, 4.95 - 1.5 - 0.33 = 3.12) hung from y=8.4 tie beam, drop 1.5 | medium, 640 W in mock-up | warm ~2700K | soft | centre/entrance floor pool; lantern z ~3.45 inside hero frame top |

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
0. Envelope: the pictures show low brick side walls top/eaves ~2.91 m, post heads 5.2 m, tie beams post-to-post. Base envelope was 14 m wide at 46.2 deg, 10.11 m slope; after the owner cycle-3 width feedback (S=0.85) the plan and spec.md are synced to the final built frame: 11.9 m wide, walls +/-5.95, posts +/-4.08, roof pitch 50.8 deg, slope 9.41 m; confirm.
1. Roof windows: build tall round-arched twin lights in the shell refinement,
   or keep rectangular flat stand-ins for the first mock-up pass? (Target
   arched.)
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
   stays outside reserved aisle final x [-1.4,1.4] and clear of post base. (Current: yes.)
7. Representation tiers for distant/small props (roof-frame straps, shelf
   contents, small jars, wall hardware) are decided after the census: keep
   their rows and choose mesh, instanced copy, card or baked texture at the
   materials stage; confirm the planned background/card treatment.

Other decisions: diamond box faces +y (hero view), roof windows rectangular
stand-in for flat pass, gables plain brick, entrance door fixed/closed.

## 9. Provenance

| Plan id / group | Picture(s) and region | Mock-up registry id | Model id |
| --- | --- | --- | --- |
| S01-S03 floor and brick walls | all views | shell_floor, shell_walls | shell |
| S04 wall plates | gh left/right wall top, swl, swr | shell_trusses | shell |
| S05-S06 posts+braces | gh left/right, swl, swr | shell_trusses | shell |
| S07-S14 trusses/purlins/rafters | gh top, swl top, swr top, vb | shell_trusses | shell |
| S22-S23 post-line plates and eaves braced girder | gh top, swl top/mid, swr top/mid, vb | shell_trusses | shell |
| S25 pilasters | swl top, swr top | shell_walls (optional relief, omitted from flat mock-up) | shell |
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
| cycle-3 hanging and resting cages | gh left/right post crops, swl, swr, ev | birdcage_hanging_left_entrance/left_mid/right, birdcage_resting, birdcage_resting_right | standard |
| cycle-3 cluster inventories (card/texture later) | swl/swr/gh shelf, bench, cabinet crops | wall_shelf_left_a/b/right_a_contents, workbench_left/right_top_clutter, workbench_left/right_lower_contents, vanishing_cabinet_curios, prop_table_boxes, entrance_chest_contents, hook_rail_chains_*_pieces, truss_joint_straps | background/card-texture/shell |
| scale figure | none (mock-up aid) | human_scale_figure | none |
