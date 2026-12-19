# Scene spec — Warehouse of illusions (Tandoor Baker demo)

Status: approved by the owner on 2026-12-16 for scaled dimensions, inventory,
view-only use and budget. No paid model run starts before the lit mock-up is
signed.

## Purpose and target
- Showcase scene for the tandoor demo fixture and the website homepage.
- Real-time browser scene drawn with null3D, lit by tandoor-baked physical
  light maps (D-467). Two lighting states: afternoon and evening.
- Camera: free-fly throughout the hall, eye height to roof truss level. No
  walking collision; the camera goes where the visitor points it inside
  the hall shell. Every wall, roof and floor area must look finished.
- Performance target: 30 fps or more in a browser on desktop and mobile.

## Room dimensions (proposed, true size)
| Surface | Size |
| --- | --- |
| Hall footprint | 10.92 m wide x 28 m long (owner cycle-4 width compression, x_scale 0.78 of the 14 m base; see scene-plan.md) |
| Low brick side-wall top / eaves | 2.91 m (wall plate top 2.72 m, let into brick face rebate); side walls final x +/-5.46 |
| Post heads | 5.2 m (sloping seat cut to principal rafter underside); inboard posts final x +/-3.744, spacing 7.488 m |
| Ridge | 10.2 m |
| Roof pitch | 53.2 degrees each side after cycle-4 width compression (slope length 9.11 m; base 46.2 deg over 14 m) |
| Timber trusses | 6 king-post trusses, 5 bays of 5.6 m; two large inboard posts per truss line at x = +/-4.8 m (about 2.2 m clear side aisles), each 0.36 m square with branched braces to the tie beam; purlins, common rafters, plank roof deck |
| High arched roof windows | 1 per bay per slope = 5 per side, tall round-arched lights with iron glazing bars, set into the roof slope, 1.2 m wide x 2.2 m tall (mock-up stand-ins are rectangular) |
| Gable windows | none; both gables are plain brick as the accepted concept pictures draw them |
| Side walls | brick, with brick arched recesses at floor level behind clusters |
| Stage | raised timber platform 7.4 m wide x 4.25 m deep x 0.55 m high, two flanking 1.0 m stair flights at the front (plain skirt and 2.9 m gap between them) |
| Entrance wall | 2 round-arched timber loading doors, each 2.2 m wide x 3.4 m tall, iron straps |
| Floor | worn timber planks, full footprint |
| Central aisle | clear zone 4 m wide from entrance to stage steps |

Coordinates: origin at floor centre of the aisle, +z up, hall long axis on
y with the stage at -y and entrance doors at +y.

## Light states
Afternoon: sun high, neutral white, enters through the left roof slope
windows (looking from the entrance), crisp patches on the right half of the
floor; interior fixtures off; cool sky through the glass.
Evening: low dim orange sun from the right roof slope windows (weak shafts),
plus the practical fixtures in lighting-plan.md: 2 stage spotlights on
tripod stands, 4 truss-hung lanterns (stage apron, 2 aisle, workbench side),
candles on the fortune-teller table, workbench task lamp, pier lantern at
the cape rack, 2 wall lanterns at the loading doors. Spots and small-radius
points only; no general fill.

## Use and wear
Dusty, lived-in rehearsal hall and prop store. Props sit in clusters along
both walls and at the stage, leaving the central aisle and stage front
clear. Worn plank floor with path wear; dust on top surfaces; smoke-dark
timber; soot and wear at lantern and candle fixtures.

## Inventory

Tiers: Hero = own detailed run, baked to a game mesh. Standard = own run
with cheaper settings. Repeat = one run placed several times. Blender =
built in Blender (shell, simple shapes, glass, cloth, chains, cards).
Background = card, relief or no model.

| # | Item | Count | Tier | Size (m) | Route | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Hall shell: floor, brick walls, roof deck, trusses, roof windows, stage, doors | 1 | Shell | table above | Blender, tiling material sets | Not Tripo3D |
| 2 | Stage curtains: back, gathered side drapes with gold tie-back cords and tassels, swagged valance with pale fringe | 3 | Shell | back 7.15 w x 4.7 h; side legs at front corners x = +/-3.25, y = -10.1 | Blender cloth panels | Deep red velvet, dusty; tied at z ~2.15 |
| 3 | Victorian tufted armchair | 1 | Hero | 0.9 x 0.85 x 1.35 | Own run | Red velvet, carved dark wood, on stage |
| 4 | Levitation box on low trestle | 1 | Hero | 1.8 x 0.6 x 0.75 | Own run | Wooden trunk, brass fittings, on stage |
| 5 | Vanishing cabinet | 1 | Hero | 0.95 x 0.55 x 2.05 | Own run | Glass panels built in Blender, red interior, right wall |
| 6 | Brass theatre spotlight on tripod stand | 2 | Standard + repeat | 1.7 tall | One run, placed twice | Lit in evening; emissive lens |
| 7 | Truss-hung lantern | 4 | Standard + repeat | 0.35 x 0.35 x 0.55 | One run, 4 copies | Lit in evening; chain in Blender |
| 8 | Fortune-teller table with draped cloth | 1 | Standard | 0.95 across x 0.78 tall | One run | Right foreground |
| 9 | Crystal ball on brass stand | 1 | Standard | 0.28 x 0.28 x 0.35 | Own run + Blender glass | Glass sphere separate |
| 10 | Candlestick with candle | 2-3 | Repeat | 0.35 tall | One run, placed copies | Flame in Blender; lit in evening |
| 11 | Brass oil lantern for table / pier | 2 | Standard + repeat | 0.3 x 0.3 x 0.4 | One run, 2 copies | Lit in evening |
| 12 | Workbench (left and right) | 2 | Standard + repeat | 2.2 x 0.8 x 0.9 | One run, placed twice | Props and clutter on top separate |
| 13 | Cape and top-hat rack on stand | 1 | Hero | 0.9 x 0.9 x 1.9 | Own run | 2 top hats, 2-3 long black capes |
| 14 | Rolled painted backdrops bundle | 1 | Hero | 0.9 x 0.7 x 2.7 | Own run | 5 canvas rolls, painted bands |
| 15 | Painted / leather trunks and suitcases | 4 designs, 11 copies | Standard + repeat | 0.85 x 0.55 x 0.48, 0.78 x 0.5 x 0.42, 0.7 x 0.44 x 0.36, 0.62 x 0.4 x 0.2 | 4 runs, copies | Left foreground stack of 3 plus suitcase; dark trunk under resting cage at left entrance; right entrance stack of 2 plus suitcase; stage-right trunk and suitcase |
| 16 | Wooden crate | 1 design, 4 copies | Standard + repeat | 0.65 x 0.5 x 0.5 | One run, copies | Right centre, left wall, back |
| 17 | Birdcage | 1 design, 5 copies (4 hanging, 1 resting) | Standard + repeat | 0.4 diameter x 0.6 tall | One run, copies | Four hang near the walls; one rests on the dark trunk at the left entrance |
| 18 | Leaning wooden ladder | 2 | Blender | 2.4 tall | Blender planks | Left behind workbench, right wall |
| 19 | Glass-fronted cabinet shelves, small props inside | 1 set | Background | within cabinet | Simple Blender shapes or painted card | Seen through glass |
| 20 | Chains and padlocks on wall hooks / bench | several | Blender | 0.3-1.0 | Blender links + instancing | Repeats in clusters |
| 21 | Tarot / playing cards on table | 8-12 | Blender | 0.06 x 0.09 | One card atlas, planes | Scattered on fortune table |
| 22 | Leaning frames and blank panels | 4-5 | Standard + repeat or Blender | 0.6-1.4 tall | One panel run or Blender | Left and right wall clusters |
| 23 | Wall hooks, iron rings / hoops | 2 hoops + 2 chain rails | Blender | 0.5 hoops; 1.3-1.4 rails | Torus rings, hooks | Right wall above workbench and near entrance; chain rails on left behind cape rack and right entrance |
| 24 | Stage steps, floor dust marks, roof dust beams | as drawn | Shell / Blender | | Blender | |
| 25 | Light-shaft haze | 2 states | Engine effect | room volume | null3D light-shaft / particle effect | Thin haze in window beams only |
| 34 | Floor chain coils | 2 | Blender | 0.42 x 0.3 x 0.08 | Torus links | Entrance-left and entrance-right clusters |
| 35 | Wall hook rails with hanging tools | 3 | Blender | 0.5 x 0.05 x 0.8 | Iron rails, hooks and rings | Left wall by workbench (y 2.05), left entrance wall (y 9.45), right entrance wall (y 8.9) |
| 36 | Ceiling pulley block with ropes | 1 | Background | 0.2 x 0.2 x 2.0 | Blender stand-in | Hanging from the y = 2.8 tie beam above the right backdrops post |
| 37 | Post rope coils and crate extras | 4 | Blender | | Torus coils and crates | Rope coils on left and right posts at y = -2.8; crates at left bench entrance end and stage-left corner |
| 26 | Diamond-window magic box on tall stand | 1 | Background | 0.5 x 0.4 x 1.5 | Blender stand-in | Stage-right corner, front-right of the stage |
| 27 | Side table with chest and papers beside magic box | 1 | Background | 0.6 x 1.2 x 0.8 | Blender stand-in | Against the right wall at the stage corner |
| 28 | Left second prop table with arch-top lantern and chair | 1 set | Background | table 0.6 x 1.4 x 0.85; lantern 0.4 x 0.3 x 0.55; chair 0.5 x 0.5 x 0.95 | Blender stand-ins | Left wall bay between posts -8.4 and -2.8, behind the workbench toward the stage |
| 29 | Wall shelving units | 3 | Background | 0.45 x 1.3-1.5 x 2.1-2.2 | Blender stand-ins | Left entrance corner, behind left workbench, right wall entrance side of backdrops post |
| 30 | Rope coils | 4 | Blender | 0.34-0.36 across | Torus coils | On crate in front of backdrops, on low crate by left second table, floor at left workbench foot, floor at cabinet foot |
| 31 | Stools and small chairs | 3 | Background | 0.42 x 0.42 x 0.5; chair 0.5 x 0.5 x 0.95 | Blender stand-ins | One chair at left second table; stools by cabinet and right workbench |
| 32 | Entrance chest table and square box on stand | 1 set | Background | 0.5 x 0.95 x 0.85 | Blender stand-in | Right entrance wall |
| 33 | Floor lantern by right post | 1 | Standard + repeat | 0.3 x 0.3 x 0.42 | Reuses oil lantern model | At the base of the right backdrops post |

Not included because no accepted concept shows them: the stage guillotine,
sawing box, doves and any loose floor clutter beyond the listed cards.

| 38 | Rolled poles and canvas rolls by left prop table | 3 | Background | 0.15-0.2 dia x 2.2-2.4 tall | Blender stand-ins | Leaning 25 deg to left wall, base (5.92, -7.1) |
| 39 | Standing stave tub near left prop table | 1 | Background | 0.5 dia x 0.45 | Blender stand-in | Upright on floor at (5.15, -7.35) |
| 40 | Second wooden chair near left ladder/frames | 1 | Background | 0.5 x 0.5 x 0.95 | Blender stand-in | At (5.75, -7.9) |
| 41 | Metal jug on left workbench top | 1 | Blender | 0.18 dia x 0.26 | Iron jug | At (5.65, 0.05, 0.92) |
| 42 | Second A-frame step-ladder with box near right workbench | 1 | Blender | 0.55 x 0.7 x 1.6 | Blender stand-in | At (-5.3, -1.9), as drawn in right-wall view |

## Budget proposal (confirm)
- Unique baked prop triangles: about 120k-180k total; hero items 8k-15k each
  after bake; repeat dressing items 2k-5k; shell 20k-35k.
- Textures: hero props 1024 px maps, dressing 512 px, shell tiling 1024-2048.
- One 2048 light-map atlas per state; two states swapped in place.
- Draw calls target under 120; repeated items as instanced batches.
- Every prop GLB ships with LODs for the far half of the hall.

## Owner decisions (2026-12-16)
1. Room 10.92 x 28 m after owner cycle-4 width compression (0.78 of the 14 m base); low brick walls top 2.91 m, post heads 5.2 m, ridge 10.2 m, roof pitch 53.2 degrees each side (synced to scene-plan.md cycle 4).
2. Inventory accepted as listed.
3. View-only scene with free-flying camera; no clickable props.
4. Budget proposal accepted.
