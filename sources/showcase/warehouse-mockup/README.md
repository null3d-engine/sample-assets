# Lit mock-up — Warehouse of illusions

Low-fidelity, flat-albedo Blender mock-up for the Stage 1 review. Not a final
picture and not reference art.

Files:
- `layout.json` — the placement registry: hall dimensions, every item's
  position, yaw, size, tier and support; camera positions; light anchors.
- `build_mockup.py` — builds the shell, stand-ins and fixtures from the
  registry and renders the judged cameras for afternoon and evening.
- `renders/` — afternoon and evening views: `hero`, `back`, `side_right`,
  `side_left`, `top_plan`, `cutaway` (roof hidden) and `grey_hero` (all
  albedos neutral for the light check).
- `spec.md`, `brief.md`, `lighting-plan.md`, `accepted.md`, `reuse.md` — the
  scene spec, concept brief, light plan, accepted concept record and the
  list of existing sample assets reused by the scene.
- `scene-plan.md` — the signed scene plan that decomposes the six accepted
  pictures: frame and cameras, picture sections, view conflicts, structural
  skeleton and member connections with angles, openings and reserved zones,
  every item with support, gravity, parts, materials and display detail,
  clusters and density, per-state lighting and shadow evidence, materials and
  use, ambiguities and provenance.
- `plan-reviews/` — the independent adversarial reviews of the scene plan in
  three cycles. Cycle 1 (`scene-plan-review-r1` to `r4`): round 1 failed it on
  two blockers and six major faults, rounds 2 and 3 reduced the findings, and
  round 4 signed it off. Cycle 2 (`scene-plan-review-c2r1` to `c2r5`) reworked
  the whole-to-parts structure and body-part contacts: round 1 found the low
  brick walls, 46.2 degree roof, post-to-post tie beams and missing
  longitudinal members; round 2 found hanging anchors and girder clashes;
  round 3 found common rafters crossing the roof windows; round 4 found the
  purlin bearing height; round 5 passed with no blocker, major or minor open.
  Cycle 3 (`scene-plan-review-c3r1` to `c3r5`) applied the owner's width,
  evening light and pillar/beam prop feedback under the updated census
  rules: whole scene compressed in x to an 11.9 m hall, curtain and drapes
  lowered to the eaves line, hero camera 28 mm, evening practicals raised
  with entrance and right-post lanterns, post ropes/ladle/chain and three
  hanging plus two resting cages corrected, every shelf/bench/cabinet
  cluster inventoried as rows; round 5 signed it off with no finding open.
- `reviews/` — the independent adversarial reviews that compared the mock-up
  with the accepted concepts across six rounds: round 1 failed it on two
  blockers and eleven major placement faults; round 2 found two wall-panel
  orientation faults; round 3 passed; round 4 found the inboard posts were
  still missing and four follow-up faults; round 5 found one pulley and cage
  collision; round 6 passed with no blocker or major left open. The mock-up
  registry and builder were then rebuilt from the signed scene plan and
  refreshed in cycle 2 to the low brick walls (top 2.91 m), 46.2 degree roof,
  post-to-post tie beams, post-line plates, eaves braced girder, wall plate
  rebate, hoops, hanging birdcages, pulley and spotlight positions. The
  cycle-2 mock-up fidelity reviews (`review-cycle2-round1` to `round4`)
  checked the rebuilt renders: round 1 found the eaves sky slit, afternoon
  sun on the wrong floor half, the workbench lamp buried in its shade, stage
  spots spilling on the gable and cropped foreground clusters; round 2 found
  the right-wall entrance cluster out of the side-right frame; round 3 found
  the entrance shelf out of the side-left frame; round 4 passed with no
  blocker, major or minor fault open.

Width: `hall.x_scale = 0.78` in `layout.json` compresses the whole hall and its contents in x at build time, making the hall 10.92 m wide as the owner asked; y, z and contacts are unchanged.

Cameras:
- hero (28 mm): stands at the entrance, looks down the aisle to the stage;
  shows the trunk stack bottom-left and the fortune table bottom-right as
  the concepts do.
- back (24 mm): stands in front of the stage, looks to the loading doors.
- side_right (20 mm): stands in the left aisle near the workbench, looks
  across at the right wall from the cabinet through the bench and backdrops
  to the entrance cluster.
- side_left (22 mm): stands near the entrance on the right, looks obliquely
  along the left wall with the entrance shelf at the left edge and the
  stage at the right edge.
- top_plan: orthographic plan rotated so the hall length lies across the
  frame; roof and trusses hidden.
- cutaway: elevated three-quarter with the roof hidden.

Lights (planned fixtures, placed in the registry):
- Afternoon: sun from the left roof-slope windows, high and neutral white;
  cool sky through the roof and gable openings; all fixtures unlit.
- Evening: low orange sun from the right roof-slope windows; two stage
  spotlights; four truss-hung lanterns; fortune-table candles and lantern;
  workbench lamp (warm point below the shade rim); pier lanterns left and
  right; floor lantern by the right post; five truss-hung lanterns (entrance drop 1.5 m); two
  loading-door wall lanterns. Spots and small-radius points only.

The grey human figure (1.8 m) is a mock-up scale aid only and is not part of
the final scene; it appears in the grey light pass only and is hidden in
the colour renders.

Regenerate the renders from this folder:

    blender --background --factory-startup --python build_mockup.py -- --state afternoon,evening
