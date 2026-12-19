# Scene plan review — cycle 2, round 5 (independent adversarial)

Target: `concepts/warehouse/scene-plan.md` (cycle-2 round-5 revision), checked
against the six accepted pictures, the concept crops, and the mock-up
(`layout.json`, `build_mockup.py`).

Verdict: **PASS — signed off (cycle 2).** No BLOCKER, no MAJOR, no MINOR
open.

---

## Verification of c2r4 findings (numbers recomputed)

- **M1 (c2r4) — purlin bearing height.** S12 offset changed to -0.171:
  - s = 4.4: centre z = 2.91 + 0.7215*4.4 - 0.171 = 5.9136 -> stated 5.914,
    spans 5.844..5.984 (correct).
  - s = 6.2: centre z = 2.91 + 0.7215*6.2 - 0.171 = 7.2123 -> stated 7.212,
    spans 7.142..7.282 (correct).
  - Top = centre + 0.07 = roof plane (2.91 + 0.7215 s) - 0.101 = common
    rafter underside -> flush, rafters bear (S12, S13, section 2 load path
    all agree).
  - Principal rafter underside = plane - 0.188 -> housing = 0.188 - 0.101 =
    0.087 (23% of the 0.375 depth) -> matches S12 S08.
  - Builder: `z = E + (R - E) * s / SL - 0.171` for s in (4.4, 6.2).
  - No other member affected: purlin x 3.953 (s 4.4) and 2.707 (s 6.2) stay
    clear of the window band x 4.48..6.00 (>= 0.53), struts (x 2.19 at
    z 5.91, 0.89 at z 7.21) and king post; windows still clear above/below
    (purlin s 4.4/6.2 vs window s 1.45..3.65). Fixed.
- **Minor 1 — S13 underside at x 6.42:** now 3.41; roof plane 10.20 -
  1.0414*6.42 = 3.514, minus 0.101 = 3.413, consistent with S23 3.412.
  Fixed.
- **Minor 2 — S23 birdcage top range:** now 2.818-2.878, matching the four
  cage rows (left_a 2.878; others 2.818). Fixed.

## Remaining sweep

- Search for stale values: no leftover "3.43", "- 0.22" purlin offset,
  "2.76", `hall.eaves`, ">0.3" stair clearance or "0.049 clear" wording in
  plan, `layout.json` or `build_mockup.py`.
- Structure in both directions and at every level is complete and seated:
  floor/walls on brick rebate, posts with rafter seat cuts, tie beams
  post-to-post, post-line plates under ties, principal rafters through post
  heads, king post/struts, ridge, purlins flush under common rafters and
  housed into principal rafters, common rafters flanking the roof windows,
  eaves braced girder (lower chord = wall plate) with king strut and Y
  braces per bay, roof deck over rafters.
- Openings, lean/hang poses and contacts all resolve with positive clearance
  or intended contact: ladder_left, rolled poles, frames, backdrops, wall
  shelves, hoops, rails, all four hanging birdcages (plan and builder),
  hanging lanterns, pulley_right, pier lantern, post ropes, spotlights,
  stage items, fortune-table items, floor clutter.
- Provenance, questions Q0-Q6, spec sync and mock-up registry
  (`layout.json`, `build_mockup.py`) match the plan.

Signed for cycle 2. Only sub-visible finish items remain for the material
and render stage (surface grain, dust, minor wear), which are outside the
plan's geometric scope.
