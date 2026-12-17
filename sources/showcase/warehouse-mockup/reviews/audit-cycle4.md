# Warehouse scene plan re-audit (cycle 4, completeness gate)

Tools and artifacts:
- `inventory_grid.py`: 6 accepted pictures x 12 overlapping cells = 72 crops in this folder (`grid.json`, `inventory-template.md`).
- `planner-inventory.json`: 1,231 object entries across 72 cells, built from the plan (scene-plan.md) and layout.
- `reviewer-inventory.json`: 1,180 object entries across 72 cells, built independently from the grid crops only (the reviewer did not read the plan, layout or builder).
- `compare_inventory.py`: raw diff `inventory-diff.md`, 1,460 findings.
- `project_landmarks.py`: hero camera projection `projection-report.md`.

## Raw diff and reconciliation

Most raw findings are vocabulary or crop-overlap differences, not omissions:
singular/plural and synonyms (window/roof window, chain/chains, frame/frames, shelf boxes/boxes, hanging birdcage/birdcage, pier lamp/lantern, tent/trestle chest, etc.) and objects appearing in two overlapping cells (73 cells boundary effects). After matching names by synonym and comparing complete object sets across the six pictures, the following real props were absent as plan item rows:

1. **Kettle/teapot on the workbenches** - seen on the left workbench in golden-hour/afternoon/evening and on the right workbench in view-back (15 cell sightings). Added `workbench_kettles` (2, standard).
2. **Hand tools on bench/table tops** - small chisels/files/screwdrivers, 2-3 per view on the centre table and workbenches (9 sightings). Added `bench_tools` (2 sets, 5 tools).
3. **Beads and a small key/ornament on the fortune table** - visible on the cloth beside the cards in gh/ac/ev (3-6 sightings). Added `table_beads_key` (2, blender).
4. **Small clock and books in the cabinet** - swr cabinet shelf (clock 1; dishes/glasses/books on glass shelves are also covered by `vanishing_cabinet_curios`). Added `cabinet_clock`.
5. **Leather book/ledger on the side table** - swr side table beside the chest/papers. Added `side_table_book`.
6. **Leather hatbox at the left entrance floor** - swl left entrance cluster near trunk_g/shelf_left_b (4 sightings). Added `hatbox_left_entrance`.

Also noted as already covered by existing rows (not missing): hats, coats and dressed garment on the cape rack (prose in `cape_rack`; reviewer listed coat/coat rack/dress/hat separately); dishes and glasses behind the cabinet glass (`vanishing_cabinet_curios`); the black "chalkboard" leaning at the right entrance is the dark panel in `frames_right`; "carrier cage" on the prop table is the arch-top lantern (`arch_lantern`); "weight" is the oval ring on `post_chain_ring_right` or floor chain piles; "stand" is the diamond-box/crystal/side table support.

Count differences between planner and reviewer (e.g. rafters, braces, hook-rail chains) are approximate cell-edge counts where objects cross crop boundaries; the reconciled per-picture object sets agree after aliases.

## Camera projection check (cycle-4 0.78 width)

`project_landmarks.py` with hero camera lens 28 mm, pos (0,13.45,1.65), target (0,-9,2.5), x_scale 0.78, tolerance 45 px:

| landmark | projected px | concept px | residual |
| --- | --- | --- | --- |
| near tie left post | 294.0 | 255 | +39.0 |
| near tie right post | 986.0 | 1015 | -29.0 |
| stage curtain left | 538.1 | 528 | +10.1 |
| stage curtain right | 741.9 | 751 | -9.1 |
| trunk stack inner edge | 212.3 | 215 | -2.7 |
| fortune table inner edge | 972.3 | 965 | +7.3 |

The tie-beam span is 54.1% vs the concept 59.4%: the extra owner-requested
narrowing moves the posts inward ~30-40 px; foreground clusters and curtain
match within ~10 px. Recorded as an accepted width trade-off in the plan;
the old (0.85-width) projection table was stale and is replaced.

## Plan and mock-up status

The six prop rows are added to scene-plan.md (items, placement census and
provenance notes). The mock-up stand-ins for these six new rows and a
rebuilt render set are the next implementation step; the current renders
still lack the kettle, tools, beads/key, cabinet clock, side-table book and
hatbox.
