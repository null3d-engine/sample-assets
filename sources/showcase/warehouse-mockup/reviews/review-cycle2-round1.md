# Mock-up fidelity review — cycle 2, round 1 (independent adversarial)

Inputs inspected: all 14 fresh renders in `mockup/renders/` (1280x720,
Dec 17 05:30-05:31, cameras hero 26 mm, back 26 mm, sides 24 mm), the six
accepted concept pictures (and previews), the signed cycle-2 round-5 scene
plan, `layout.json` and `build_mockup.py`. Pixel coordinates below are in the
1280x720 renders. Geometry was checked by projecting the plan coordinates
through the render camera definitions.

Verdict: **not passed — 5 MAJOR, 6 MINOR.** No BLOCKER. Structure, posing and
most contacts now render correctly (details under "Verified faithful"). The
gaps are: a sky slit along both eaves, afternoon sun patches on the wrong
side of the floor, the workbench lamp trapped inside its shade (no pool), the
stage spots spilling onto the gable beside the curtain, and framing that
drops the concept's foreground and end clusters.

---

## MAJOR

### M1. Open sky slit along both wall tops (roof deck does not close on the wall) — shell hole
- **Files / region:** `afternoon_side_left.png` and `afternoon_side_right.png`
  full width at y = 341 px (continuous 1-3 px pure white/blue-white line,
  RGB ~ (243,247,252)); `afternoon_hero.png` white dashes along both wall
  tops at y 295-339 px (e.g. x 273-281, 999-1006, 1121-1180, 195-201);
  `evening_side_left/right.png` thin blue sky line at the same height.
- **Contradiction:** the wall box ends at x ±7.0, z 2.91, while the roof deck
  quad (`p_on(off=0.06)`) starts at x ±7.043, z 2.952. Between the wall top
  and the deck edge there is a ~4-5 cm wedge open to the sky along the whole
  hall on both sides. Renders show sky through it; plan S14 requires the roof
  deck closed from the low eaves up, on rafters, with the brick top meeting
  the eaves girder (no gap).
- **Fix:** close the eaves: extend the deck edge onto the wall top (start the
  deck quad at x ±7.0, z ≈2.91, or add a continuous eaves closure/fascia
  strip both sides, e.g. box x 6.92..7.10, z 2.86..2.99, full length y
  -14..+14, timber) so no sky is visible from inside; re-render and check the
  white line at y≈341 px is gone in both afternoon side views and the dashes
  in hero are gone.

### M2. Afternoon sun patches land on the wrong half of the floor (direction contradicts plan A1 and concept `afternoon-clear.png`)
- **Files / region:** `afternoon_hero.png` floor at x 320-650 px, y 520-600 px
  (four patches centred left of the aisle / at the figure's feet);
  `afternoon_grey_hero.png` same positions; `afternoon_side_right.png` right
  wall patches are soft sky-fill blobs, not sun.
- **Contradiction:** plan A1: sun from +x (hero-left) through the 5 left roof
  slope windows "toward -x and slightly +y", bright patches on the **right
  half floor (x ~ -2.5 to -0.2, y ~ -7 to +8)**. Concept `afternoon-clear.png`
  has its bright floor patches at screen x 709-959 px (right half, world -x).
  The builder uses direction (-0.62, -0.18, -0.76): elevation 50.7 deg and
  tilted toward **-y**. Rays through windows x 4.48..6.00, z 3.96..5.54 drop
  4.7 m with horizontal travel only ~3.8 m, landing at world x +0.5..+2.5
  (screen left of centre, pixels 320-650), and shift -y. That is the steep
  pattern of the golden-hour picture, not afternoon-clear.
- **Fix:** lower the sun elevation and reverse the y tilt, e.g. direction
  (-0.80, +0.15, -0.58) (elev ~36 deg, toward -x/+y): travel for a 4.7 m drop
  is then ~6.5 m, so window patches land at world x ~ -0.4..-3.2 (right half,
  sweeping +y across y -7..+8). Tune the ratio (about -0.82, +0.15, -0.51)
  if cores must sit at x -2.5..-0.2. Note a direct sun patch cannot also reach
  the right wall (x=-7) from these windows at that elevation (needs travel
  11.5 m, drop >8 m); the existing soft window-shaped bright patches on the
  right wall come from the sky fill and are acceptable, or reword A1 so the
  right-wall patches are not attributed to direct sun.

### M3. Evening workbench lamp gives no pool — light is inside the opaque shade (plan E7 unmet)
- **Files / region:** `evening_hero.png` right bench behind the near right
  post (x ~1000-1060 px, y 380-440 px: black); `evening_side_right.png`
  bench at x 680-890 px, y 400-520 px (raw pixels (10,7,2), (11,1,0) — no
  pool on bench clutter, bottles or cabinet side).
- **Contradiction:** plan E7: workbench lamp gives a ~70 deg local pool
  (relative 0.25) on the bench clutter, bottles and cabinet side; concept
  `evening-practicals-a2.png` shows the warm pool on the right bench. In
  `build_mockup.py` `build_lights()` places `lamp_workbench` spot at
  (-6.05, 0.24, 1.13), which is exactly the centre of the opaque brass shade
  cylinder built at local (0, 0.2, 0.21) world (-6.05, 0.24, 1.13) (radius
  0.11 x 0.10 high). The light is fully enclosed by the shade and escapes
  nowhere. `evening_side_right.png` mean luma is 7.0/255 and the bench area
  ~10/255; the lamp is not readable as a practical.
- **Fix:** put the spot just below the shade opening, outside the mesh, e.g.
  location (-6.05, 0.24, 1.04) (shade bottom rim is z 1.08), target
  (-5.95, 0.06, 0.92), cone 70-80 deg, power ~300-400 W; or cut the shade
  mesh so the bulb is visible. Re-render `evening_side_right.png` and
  `evening_hero.png` and confirm a warm pool on the bench top/boxes/cabinet
  side (bench pixels > 30-40).

### M4. Evening stage spots are aimed through the stage to the gable flanks; curtain/box highlights clip
- **Files / region:** `evening_hero.png`: two pale bright wall panels beside
  the curtain at x 445-465 px and 785-805 px, y 360-430 px, RGB
  (180,130,98) / (198,154,124); pure white (255,255,255) highlights at
  (630,314) and around the chest/curtain; `evening_back.png` unaffected.
- **Contradiction:** plan E3: two warm 3000 K cones (32-36 deg, rel 1.0) on
  the **red curtain, armchair and levitation box**, sharp prop shadows.
  Concept `evening-practicals-a2.png` keeps the gable wall beside the curtain
  dark: pixels at (440,360)/(790,360) are (36,22,12)/(21,18,15), about
  5-8x darker than the render's flank panels. In the builder the spots at
  (±2.23, -10.18, 1.97) aim at (±0.5, -11.0, 1.6): the axis crosses the
  items only 1.2 m ahead and continues to the curtain plane (y=-13.68) at
  x = ∓5.15, z 0.39 — outside the curtain (x ±3.56), hitting the back gable
  at x ≈ ±4.6..5.6 (traced pixels (450,390) -> (5.64,-14.0,1.86);
  (795,390) -> (-4.60,-14.0,1.86)). 5500 W with 34 deg cone then blows out
  the chest/curtain to pure white and lights the gable flanks; the spare
  stage-apron lantern (420 W point at (0.3,-8.4,3.62)) adds to the flank
  wash.
- **Fix:** aim deeper so the cone axis stays on the curtain/stage, e.g. left
  spot (+2.23,-10.18,1.97) -> (0.9,-13.0,1.5), right spot -> (-0.9,-13.0,1.5)
  (axis meets the curtain at x ±0.9), reduce cone to ~28-30 deg and power to
  ~1500-2500 W so curtain pools are warm amber (~200 peak) not clipped and
  the gable strips stay dark (<60); lower the stage-apron lantern to ~200 W
  if the flanks remain washed. Keep crisp prop shadows (armchair, box).

### M5. Framing: hero (26 mm) drops both concept foreground clusters; side views (24 mm) drop the end clusters
- **Files / region:** `afternoon_hero.png`, `evening_hero.png`,
  `afternoon_grey_hero.png` bottom-left and bottom-right corners (empty
  floor); `afternoon_side_left.png` / `evening_side_left.png` right side
  (stage, prop table, rolled poles, tub, frames_left_b, chair_left_2 absent);
  `afternoon_side_right.png` / `evening_side_right.png` right side (entrance
  cluster absent).
- **Contradiction:**
  - Hero camera (0, 13.45, 1.65) 26 mm has half field 34.7 deg. The fortune
    table (-2.75, 10.3) is at 41.1 deg right; the left trunk stack (3.55,
    10.0) is at 45.8 deg left. Both are fully outside the frame; the concept
    pictures gh/ac/ev show the trunk stack bottom-left and the fortune table
    (cut by the frame edge) bottom-right, and evening E6 candles/lantern are
    only visible there — in the renders E6 appears only tiny in
    `evening_back.png`. The hall structure scale matches the concepts well
    (curtain 21% vs 19.5% width; near posts at the same pixel positions), so
    the layout table/trunk positions (signed plan) are outside the narrower
    26 mm field; the render cannot show the concept foreground.
  - Side cameras at 24 mm are nearly front-on wall elevations from x = -3.0 /
    +3.0 (9.9 m from the wall): visible wall span is only y ~ -5.1..+9.9
    (left) and y ~ -8.9..+6.1 (right). `side_left` misses the stage (y
    -9.6..), prop table (-5.8), rolled poles (-7.1), tub (-7.35),
    frames_left_b (-6.15), chair_left_2 (-7.9); `side_right` misses the
    entrance cluster (y > 6: trunk_h/i, frames_right, ladder_right,
    chains_right_b, hooks_wall_right, hoop_entrance, entrance_chest_table,
    birdcage_right_b). The concepts swl/swr are oblique 3/4 views along the
    wall with the stage at one edge and the entrance cluster at the other;
    half of each side render is empty foreground floor.
- **Fix:** (a) widen hero to 18-20 mm (half field 42-45 deg: 20 mm reaches the
  table inner edge at 35.8 deg and the table; 18 mm includes the trunk stack
  edge at 44.5 deg as in the concepts) or, if keeping 26 mm, move the fortune
  table and trunk stack inward by a plan amendment (table would intrude the
  reserved aisle) — widening is the clean option. (b) Reposition side cameras
  to concept-like oblique positions near the stage front on the opposite
  side looking along the wall toward the entrance, e.g. left camera
  (-3.5, -6.0, 1.6) target (6.5, 3.2, 2.5) 24 mm; right camera
  (3.5, -6.5, 1.6) target (-6.5, 2.5, 2.5) 24 mm; verify the wall bays
  recede, near end cluster and far end (stage / entrance) are in frame, and
  the foreground floor is no longer empty.
- **Note:** `afternoon_back.png` / `evening_back.png` (26 mm) match the
  `view-back.png` framing well (doors 200 px vs ~190 px wide; both entrance
  clusters in frame).

---

## MINOR

1. **`afternoon_top_plan.png` / `evening_top_plan.png` cropped and obscured.**
   Ortho scale 30 on a 16:9 frame shows only ~16.4 m of the 28 m hall
   (y ≈ -8.4..+8.4): stage, doors, fortune table and entrance clusters are
   cut off; `shell_trusses` is not hidden, so purlin/truss shadows cover the
   floor. Fix: rotate the plan camera 90 deg (length along the 1280 px side)
   with ortho_scale 28-30, hide `shell_trusses` as well as `shell_roof`,
   re-render.
2. **Overall exposure/midtone calibration vs concepts.** Mean luma: concepts
   gh 60.1, ac 59.9, ev 33.4; renders afternoon_hero 38.7, evening_hero 18.2,
   evening_back 23.4, evening_side_left 9.8, evening_side_right 7.0. In
   afternoon the shadow floor is neutral grey (66,60,57) instead of warm
   brown wood (blue world fill outweighs warm bounce), and in evening the
   side views are near black at normal viewing (need ~2.6x boost to read the
   shelves, cape rack, cages). Raise warm bounce/fill and lift exposure or
   practical power (side views especially; see M3/M4) while keeping the dark
   gaps.
3. **Grey scale figure blocks judged views.** In `afternoon_back.png` /
   `evening_back.png` the 1.8 m figure at (2.1,-4.2) is huge at x 990-1120
   px, y 370-720 and hides part of the entrance-left cluster; in
   `afternoon_hero.png` / `evening_hero.png` it stands in front of the
   stage-left stair and spot (x ~500-540 px). The plan records it as an
   exception/aid, but consider moving it (e.g. x -0.8..-1.2 aisle edge) or
   omitting it from the judged colour renders.
4. **Floor lantern emits no light.** `floor_lantern` (-6.05, 2.95) is
   emissive only (`bulb_on`); `build_lights()` has no point for it, so it
   glows (207,177,143) with no pool on the floor/wall (plan lighting list
   also omits it; item row says lit evening). Add a small point (~60-100 W,
   warm) or record emissive-only as intended.
5. **Backdrops stand-in bends all rolls to one top line.** `backdrops_bundle`
   sets every top to local y -0.52 (world top x -5.07) regardless of base
   offset, so the outer roll surface reaches x -4.96 (within ±0.02 of post
   face -4.98, 2 cm into the face) and the inner rolls also touch the post
   although the plan says they stop 0.02-0.12 short; the five rolls read as
   flat leaning boards in `afternoon_hero.png` / `afternoon_side_right.png`
   (accepted low-fi stand-in, but fix the top-x term to base_x + lean so
   only the outer roll meets the post).
6. **Docs/stand-ins:** `mockup/README.md` still lists cameras 18/22/19 mm
   and an older light list — update to 26/26/24 mm and current lights. No
   volumetric shafts/dust haze rendered (A-mist, E11) — acceptable flat
   stand-in, record as such. S21 blind arch behind the right workbench is
   not readable against the flat wall colour (accepted flat-albedo limit).
   Roof windows remain rectangular stand-ins (plan Q1 accepted).

---

## Verified faithful in this build

- **Shell/structure in renders:** low brick side walls 2.91, 46.2 deg roof
  through post heads 5.2, ridge 10.2; six truss lines, inboard posts on base
  blocks; tie beams post-to-post only; post-line plates S22 visible along
  both post rows under the ties; eaves girder S23 with both chords, blue
  iron straps, one inclined king strut + inverted-V Y braces per bay at bay
  centres (visible `afternoon_side_left/right.png` at wall top); wall plate
  at wall face; purlins along slopes; common rafters flanking the roof
  windows — projected window quads show no member crossing glazing in
  `afternoon_side_left/right.png` (the beam seen across a window in the
  side zoom is the S22 post-line plate 7.8 m from camera in front of the
  10 m wall, parallax only); windows clean 3x3 bar grids, 5 per slope.
- **Poses/contacts visible:** `ladder_left` on `afternoon_hero.png` leans to
  the left wall with both rail tops under the S04 plate; `rolled_poles_left`
  and frames lean to the wall by the prop table; `backdrops_bundle` leans on
  the right post at y 2.8 with `crate_right_1` + rope coil on the room side;
  wall shelves sit flush on the walls; hoops hang below the plate above the
  bench; `pulley_right` hangs on the post-line plate with ropes and hook,
  clear of the post and the yellow hanging `birdcage_right_a`; hanging cages
  on rafter chains clear of the girder; `pier_lantern` on the left post
  (dark by day, glowing in evening); `post_rope` coils on the posts; wall
  hook/chain rails below the plate; spotlight tripods on stage, legs inside
  the stage clear of stairs and drape spread; armchair, trestle chest,
  curtain pleats, scalloped pelmet, side drapes with tie-backs; fortune
  table items present in `evening_back.png`.
- **Lighting structure:** evening has no constant ambient; 4 truss lanterns
  (3 seen + 1 inferred) visible and glowing in `evening_hero.png` and
  `evening_back.png`; 2 door lanterns glow and pool on the gable/doors in
  `evening_back.png`; pier lantern glows on the left post; table candles +
  lantern glow in `evening_back.png`; sunset strip patches at left floor in
  `evening_hero.png` (direction (0.74,0.12,-0.48), plan E1); dark roof and
  blue dusk panes; afternoon sky fill comes only through the window
  apertures (no flat ambient).
- **Density/clusters:** with the exception of the cropped foreground (M5)
  and end clusters in the side views, all signed clusters render in their
  planned places: left bench/shelf/cape rack/hooks/chains/ladder/poles/
  frames/prop table/crates/tub; right cabinet, diamond box, trunks, stools,
  benches, backdrops, crate, shelf, floor clutter, lanterns; stage;
  entrance clusters and doors in back views.
