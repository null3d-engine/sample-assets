# Mock-up fidelity review — cycle 2, round 4 (independent adversarial)

Inputs inspected: all 14 refreshed renders in `mockup/renders/` (1280x720,
Dec 17 05:59-06:00), the updated plan, `layout.json`, `build_mockup.py`,
both READMEs and the six accepted concepts. Positions were re-checked by
projecting layout coordinates through the camera definitions and by pixel
sampling of the renders.

Verdict: **PASS — signed off (cycle 2 mock-up).** No BLOCKER, no MAJOR, no
MINOR open faults. Only the accepted flat-albedo/stand-in limits remain.

---

## Round-3 minor verified fixed

- **`side_left` camera** now (-4.0, 8.0, 1.6) target (5.5, -0.5, 2.4) 22 mm
  in `layout.json`, the plan camera note and both READMEs. Projected into the
  render:
  - `wall_shelf_left_b` centre x 77 px (near edge 148) — fully in frame;
    `afternoon_side_left.png` shows the shelf unit with coloured boxes at
    x 0-150 px as in `side-wall-left-v2.png` left edge; `crate_left_1` x 139,
    `trunk_g` 218 with `birdcage_resting`, `frames_left`, `cape_rack` 398,
    `bench_left` 548, `ladder_left` 753, `prop_table` 831, `rolled_poles` 849
    all in frame.
  - Stage end: `spot_stage_left` 1064 px, `armchair` 1153 px, chest 1278 px,
    curtain at the right edge — stage visible as in the concept `swl`.
  - Wall rails visible in the left-third (`hooks_wall_left` / `chains_left`,
    y 1.8-3.9) render at x 330-420 px by the cape rack, matching the concept.
  - Note: the entrance-corner rails `chains_left_b` (y 7.9-9.3) and
    `hooks_wall_left_b` (y 9.45) still project left of the frame (x -48..-248
    and -272 px). This matches the concept `swl`, which also starts at the
    entrance shelf and does not show the corner beyond it; both rails remain
    visible in the back views (`afternoon_back.png`, `evening_back.png`).
    Not a fault; recorded as a fact of the framing.
- **Both READMEs** updated to side_left 22 mm with the new target; plan
  camera note matches `layout.json` (hero 23, back 24, side_right 22,
  side_left 22 mm).

## No regressions in the rebuilt set

- Pixel checks: hero afternoon floor patches x 673-991 and 1060-1096 px
  (right half); `afternoon_side_right.png` and `afternoon_side_left.png`
  wall bands clean — the 112 near-white pixels in side_left are the bright
  roof-window pane at x 934-958, y 300-318, not the eaves; evening hero gable
  flanks (29,6,0)/(14,1,0), curtain pool warm, not clipped; mean luma
  afternoon 53.9-60.7, evening hero 31.7 / back 30.5 / side_left 20.6 /
  side_right 26.5 (concepts 60/60/33).
- Side-right field unchanged: cabinet, bench with workbench-lamp pool,
  backdrops on post, shelf, floor lantern, birdcage, hooks/chains, trunks,
  frames, ladder and entrance chest in frame (projected 50-1258 px).
- Hero, back, grey hero, top plans (rotated, full hall, trusses hidden) and
  cutaways check the same as the signed round-3 build: low brick walls, 46.2
  deck roof, posts, post-to-post ties, post-line plates, eaves girder with
  strut/Y braces, wall plate, purlins, common rafters flanking clean roof
  windows, trimmed eaves closure, all lean/hang contacts, hoops below plate,
  cages, pulley, lanterns, table items inside the table radius, stage items
  and curtains, clear aisle, entrance clusters and doors.
- Lighting both states: afternoon sun from +x low with right-half patches,
  sky-fill only through apertures; evening no constant ambient, 4 hanging
  lanterns, pier, floor and door lanterns, table candles/lantern, workbench
  lamp pool, stage spot pools with dark gable flanks, dusk-blue sky panes.

## Accepted stand-in limits (unchanged, recorded)

Flat salmon walls without brick courses or readable blind arch; red-orange
trunk blocks and pale tablecloth; backdrop rolls as flat coloured boards;
rectangular roof windows; no volumetric shafts or dust haze; straight/short
brace stand-in; 1.8 m grey scale figure only in the grey light pass.
