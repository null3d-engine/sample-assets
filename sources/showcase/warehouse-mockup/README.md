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
- `reviews/` — the independent adversarial reviews that compared the mock-up
  with the accepted concepts across six rounds: round 1 failed it on two
  blockers and eleven major placement faults; round 2 found two wall-panel
  orientation faults; round 3 passed; round 4 found the inboard posts were
  still missing and four follow-up faults; round 5 found one pulley and cage
  collision; round 6 passed with no blocker or major left open.

Cameras:
- hero (18 mm): stands at the entrance, looks down the aisle to the stage.
- back (22 mm): stands in front of the stage, looks to the loading doors.
- side_right (19 mm) and side_left (19 mm): look across at the two side walls.
- top_plan: orthographic plan, roof hidden.
- cutaway: elevated three-quarter with the roof hidden.

Lights (planned fixtures, placed in the registry):
- Afternoon: sun from the left roof-slope windows, high and neutral white;
  cool sky through the roof and gable openings; all fixtures unlit.
- Evening: low orange sun from the right roof-slope windows; two stage
  spotlights; four truss-hung lanterns; fortune-table candles and lantern;
  workbench lamp; pier lantern; two loading-door wall lanterns. Spots and
  small-radius points only.

The grey human figure (1.8 m) is a mock-up scale aid only and is not part of
the final scene.

Regenerate the renders from this folder:

    blender --background --factory-startup --python build_mockup.py -- --state afternoon,evening
