# Lit mock-up — Warehouse of illusions

Low-fidelity, flat-albedo Blender mock-up for the Stage 1 review. Not a final
picture and not reference art.

Files:
- `layout.json` — the placement registry: hall dimensions, every item's
  position, yaw, size, tier and support; camera positions; spotlight aim and
  beam target. Light powers and positions live in the builder and in the
  plan lighting table.
- `build_mockup.py` — builds the shell, stand-ins and fixtures from the
  registry and renders the judged cameras for afternoon and evening.
- `renders/` — afternoon and evening views: `hero`, `back`, `side_right`,
  `side_left`, `top_plan`, `cutaway` (roof hidden) and `grey_hero` (neutral
  clay pass: all albedos mid grey, designed lights off under an even neutral
  world, with the scale figure visible, for form and placement).

Width: `hall.x_scale = 0.78` in `layout.json` compresses the whole hall and its contents in x at build time, making the hall 10.92 m wide as the owner asked; y, z and contacts are unchanged.

Cameras (reference viewpoints for the free-fly scene; the final experience
lets the visitor move freely):
- hero (24 mm, eye 2.10 m, level): stands at the entrance, looks down the aisle to the stage;
  shows the trunk stack bottom-left and the fortune table bottom-right.
- back (24 mm): stands in front of the stage, looks to the loading doors.
- side_right (16 mm): stands in the left aisle near the stage-side prop
  table, looks diagonally across the right wall from the cabinet through the
  workbench and backdrops to the entrance cluster.
- side_left (22 mm, base y 10.8): stands near the entrance on the right, looks obliquely
  along the left wall with the entrance shelf at the left edge and the
  stage at the right edge.
- top_plan: orthographic plan rotated so the hall length lies across the
  frame; roof and trusses hidden.
- cutaway: elevated three-quarter with the roof hidden.

Lights (planned fixtures; placed in the builder at their plan positions, with the plan lighting table as the record):
- Afternoon: sun from the left roof-slope windows, high and neutral white;
  cool sky through the roof and gable openings; the evening-only practical
  fixtures are hidden and the table and arch lanterns stay unlit.
- Evening: low orange sun from the right roof-slope windows; two stage
  spotlights; five truss-hung lanterns (stage, two aisle, work, entrance
  drop 1.5 m); fortune-table candles and lantern; workbench lamp (warm
  point below the shade rim); four pier lanterns; floor lantern by the
  right post; two loading-door wall lanterns; ten cool sky-fill points
  inside the roof-window band. Spots and small-radius points only.

The grey human figure (1.8 m) is a mock-up scale aid only and is not part of
the final scene; it appears in the grey clay pass only and is hidden in
the colour renders.

Regenerate:

    blender --background --factory-startup --python build_mockup.py -- --state afternoon,evening
