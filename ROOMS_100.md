# LUCID — 100 Trippy Room Seeds

Seed catalog for `DELIGHTS`. Each seed becomes one delight room.

**Contract** (matches the engine): a delight is
`{ name, label, vibe, build(g){ /* add props to group g, centred in room */ return (dt,t,bass,dose)=>{ /* animate */ } } }`.

**Vibe palette index:** `0 LUMEN` (cool cyan) · `1 BLOOM` (magenta) · `2 PLASMA` (amber/fire) · `3 FRACTL` (green) · `4 LATTIX` (ice-blue) · `5 NEBULA` (violet).

**Toolbox:** `glow(color,opacity,additive)` (additive basic mat), `trippyObjMat()` (fresnel band shader), `curVibe.hue`, `GLSL_COMMON` (has `hsv2rgb`), full THREE. Room ≈ 9 units wide, eye ≈ 1.6 m, open-topped (sky shows above). Each `update` gets `(dt, t, bass, dose)` — `bass` 0..~1 from the mic, `dose` the trip intensity.

Format: `## N · NAME` — _VIBE_ — visual mechanic; motion; **bass** reaction.

---

## A · Tunnels, Portals & Vortices
1. **WORMHOLE** — _NEBULA_ — nested torus rings down a throat; rings recede and respawn far, hue shifts with depth; **bass** dilates the throat.
2. **KALEIDO-GATE** — _BLOOM_ — six mirrored slices of a spinning sigil form a doorway; slices counter-rotate; **bass** blooms the mandala outward.
3. **SPIRAL DESCENT** — _PLASMA_ — log-spiral staircase of glowing planks coiling into fog; treads ignite in sequence; **bass** sweeps the lit band.
4. **EVENT HORIZON** — _LUMEN_ — streaked-point accretion disk orbiting a dark sphere, faster+bluer inward; **bass** flares the disk.
5. **INK VORTEX** — _NEBULA_ — a whirlpool plane (shader swirl) sucking toward a central drain; **bass** speeds the spin.
6. **PORTAL STACK** — _LATTIX_ — concentric glowing arch-frames receding to a vanishing point, parallax sway; **bass** brightens each ring in turn.
7. **THROAT OF LIGHT** — _LUMEN_ — a tube of vertical light bars you stand inside, scrolling upward; **bass** strobes a pulse up the tube.
8. **DNA SHAFT** — _FRACTL_ — double-helix of glow orbs spiralling out of view, rungs flashing; **bass** widens the helix.
9. **SLIPSTREAM** — _PLASMA_ — warp speed-lines (segments) streaking past on a slight curve; **bass** = warp-jump stretch.
10. **THE DRAIN** — _PLASMA_ — funnel of hex tiles spiralling inward and down, tiles rippling; **bass** = funnel gulp.

## B · Fractals & Sacred Geometry
11. **SIERPINSKI WELL** — _FRACTL_ — recursive tetra-pyramid that subdivides as you approach, slow rotate; **bass** = subdivision shimmer.
12. **MANDELBROT BLOOM** — _BLOOM_ — shader plane zooming endlessly into a fractal edge; **bass** = zoom lurch.
13. **METATRON CAGE** — _LATTIX_ — nested wireframe platonic shells around you, counter-rotating; **bass** scales the shells.
14. **FLOWER OF LIFE** — _LUMEN_ — overlapping glowing circles on floor and ceiling, rings pulsing outward; **bass** = full bloom.
15. **KOCH SPIRES** — _FRACTL_ — fractal-snowflake columns sprouting branchlets, grow/retract; **bass** = branch burst.
16. **MENGER VOID** — _LATTIX_ — you orbit inside a giant Menger-sponge cube, holes glowing; **bass** = cube breathe.
17. **PENROSE FLOOR** — _NEBULA_ — aperiodic tiling underfoot, tiles lifting/falling in waves; **bass** = tile quake.
18. **RECURSION HALL** — _LUMEN_ — a frame holding a smaller copy of the room, infinitely, drifting; **bass** = zoom pulse.
19. **KNOT SHRINE** — _FRACTL_ — a huge breathing torus-knot sprouting smaller knots; **bass** = knot bloom.
20. **GOLDEN SPIRAL** — _PLASMA_ — phyllotaxis sunflower dot-spiral on a disk, dots rising, rotating; **bass** = seed pop.

## C · Liquid, Goo & Organic Flow
21. **MERCURY POOL** — _LATTIX_ — chrome reflective wave-plane with heavy slow swells; **bass** = mercury splash.
22. **LAVA LAMP** — _PLASMA_ — metaball blobs rising/merging/splitting (shader), slow morph; **bass** = blob surge.
23. **BREATHING WALLS** — _BLOOM_ — the room walls inflate and deflate like lungs; **bass** = deep breath.
24. **HONEY DRIP** — _PLASMA_ — glowing stalactites stretch down, drips fall and snap back; **bass** = drip release.
25. **JELLY DOME** — _NEBULA_ — a translucent wobbling dome overhead that jiggles; **bass** = jelly wobble.
26. **OIL ON WATER** — _BLOOM_ — thin-film iridescence shader shifting rainbow sheens; **bass** = sheen ripple.
27. **PLASMA SEA** — _PLASMA_ — undulating fiery shader ocean with spark foam crests; **bass** = wave swell.
28. **SOAP MEMBRANE** — _LUMEN_ — giant trembling bubble walls with swirling interference; **bass** = membrane shiver.
29. **SLIME COLUMNS** — _FRACTL_ — gooey pillars sagging and reforming; **bass** = sag pulse.
30. **TIDE OF GLASS** — _LATTIX_ — translucent panes sloshing like liquid; **bass** = pane crash.

## D · Particle Fields & Swarms
31. **FIREFLY VORTEX** — _LUMEN_ — thousands of glow points swirling into a slow tornado; **bass** = swarm contraction.
32. **ASH RISE** — _PLASMA_ — embers drifting upward like a bonfire; **bass** = ember flare.
33. **SNOW STATIC** — _LATTIX_ — TV-static snow of flickering points filling the void; **bass** = static surge.
34. **MURMURATION** — _NEBULA_ — boid-flocking points sweeping in unison; **bass** = direction snap.
35. **DUST GALAXY** — _NEBULA_ — slow rotating point spiral-galaxy with a bright core; **bass** = core nova.
36. **POLLEN DRIFT** — _BLOOM_ — fat soft glow motes floating with parallax; **bass** = pollen puff.
37. **RAIN OF LIGHT** — _LUMEN_ — neon streaks falling, splash rings on the floor; **bass** = downpour.
38. **BUBBLE COLUMN** — _NEBULA_ — spheres rising like a fizzing drink, popping at top; **bass** = fizz burst.
39. **SPARK FOUNTAIN** — _PLASMA_ — particle fountain arcing up and raining down; **bass** = jet height.
40. **SEED CLOUD** — _FRACTL_ — drifting points sprout tiny wireframe shapes then dissolve; **bass** = bloom wave.

## E · Entities, Beings & Watchers
41. **THE WATCHERS** — _NEBULA_ — rings of floating eyes slowly blinking and tracking you; **bass** = pupils dilate.
42. **MACHINE ELF** — _BLOOM_ — a chittering wireframe humanoid juggling morphing shapes; **bass** = shape swap.
43. **JELLY SEER** — _LUMEN_ — a translucent floating jellyfish-being pulsing with tendrils; **bass** = bell contraction.
44. **MASK CHOIR** — _PLASMA_ — a ring of low-poly tribal masks humming and mouthing; **bass** = jaw drop.
45. **THE GEOMETER** — _FRACTL_ — a faceless figure of rotating platonics assembling/disassembling; **bass** = reassemble.
46. **SERPENT COIL** — _FRACTL_ — a long segmented glowing snake winding the room; **bass** = coil tighten.
47. **LOTUS GUARDIAN** — _BLOOM_ — a giant breathing lotus opening to a glowing core; **bass** = petal open.
48. **MIRROR TWIN** — _LATTIX_ — a shimmering copy of you across the room, mimicking on delay; **bass** = glitch double.
49. **THE ANGLER** — _NEBULA_ — a dark mass with one luring bobbing light, unsettling drift; **bass** = lure flash.
50. **THE CHORUS** — _LUMEN_ — floating mouths that "sing" by pulsing concentric rings; **bass** = sing pulse.

## F · Optical, Moiré & Impossible
51. **MOIRÉ STORM** — _LATTIX_ — two overlaid line-grids sliding into rippling interference; **bass** = pattern jolt.
52. **OP-ART FLOOR** — _LUMEN_ — checkerboard warping into a bulging illusion; **bass** = bulge.
53. **AMES ROOM** — _FRACTL_ — looks normal but objects grow/shrink crossing it; **bass** = scale flip.
54. **PENROSE STAIRS** — _LATTIX_ — impossible never-ending staircase loop, steps lighting in a cycle; **bass** = step surge.
55. **STROBE LATTICE** — _BLOOM_ — a 3D dot-grid strobing phases to fake motion; **bass** = phase jump.
56. **AFTERIMAGE** — _BLOOM_ — a bright shape leaving colored trails burned into the air; **bass** = flash imprint.
57. **DEPTH INVERSION** — _NEBULA_ — wall dimples that flip concave/convex as you move; **bass** = flip.
58. **SCANLINE WORLD** — _LATTIX_ — the room redrawn by a sweeping scanline of light; **bass** = scan speed.
59. **INFINITE MIRRORS** — _LUMEN_ — facing mirrors making an endless corridor of you-lights; **bass** = depth pulse.
60. **HOLLOW MASK** — _PLASMA_ — concave faces that read as convex and rotate wrongly; **bass** = wobble.

## G · Cosmic & Astral
61. **NEBULA BIRTH** — _NEBULA_ — a cloud shader with a star igniting at center; **bass** = stellar flare.
62. **RINGED GIANT** — _PLASMA_ — a huge banded gas planet with tilted glowing rings, slow spin; **bass** = ring shimmer.
63. **AURORA HALL** — _FRACTL_ — curtains of green/violet light rippling like the northern lights; **bass** = curtain sway.
64. **PULSAR** — _LUMEN_ — a spinning beacon sweeping twin beams across the room; **bass** = beam flash.
65. **COMET FALL** — _NEBULA_ — comets streaking with glowing tails on loops; **bass** = comet burst.
66. **BLACK SUN** — _PLASMA_ — a dark disk with a roaring shader-flame corona; **bass** = corona surge.
67. **CONSTELLATION** — _LATTIX_ — stars connecting with lines into shifting figures; **bass** = new figure.
68. **SOLAR WIND** — _BLOOM_ — particle streams bending around an invisible magnetosphere; **bass** = gust.
69. **MOON POOL** — _LATTIX_ — a still disk mirroring a fake starfield, ripples crossing; **bass** = ripple.
70. **GALACTIC CORE** — _NEBULA_ — a dense swirling star-cluster with a blazing center you orbit; **bass** = core throb.

## H · Impossible Architecture
71. **ESCHER LOFT** — _LATTIX_ — gravity-defying staircases on every wall and ceiling, lit edges; **bass** = edge pulse.
72. **CATHEDRAL OF LIGHT** — _LUMEN_ — towering glowing arches and god-ray shafts of dust; **bass** = ray bloom.
73. **CLOCKWORK** — _PLASMA_ — interlocking glowing gears turning the room's walls; **bass** = tick lurch.
74. **THE LIBRARY** — _FRACTL_ — endless shelves of glowing books receding hexagonally (Borges); **bass** = shelf shimmer.
75. **FOLDING ROOM** — _NEBULA_ — walls that fold/unfold origami-style revealing new space; **bass** = fold snap.
76. **PILLAR FOREST** — _BLOOM_ — a grid of breathing columns you weave between, heights waving; **bass** = column jump.
77. **ZERO-G ATTIC** — _LATTIX_ — boxes floating and tumbling in null gravity; **bass** = drift kick.
78. **THE SCAFFOLD** — _LATTIX_ — endless neon construction lattice in all axes; **bass** = strut flash.
79. **TEMPLE STEPS** — _PLASMA_ — a vast ziggurat receding upward into haze, edges glowing; **bass** = light climbs the steps.
80. **GLASS HIVE** — _NEBULA_ — hexagonal glass cells tessellating the walls, lights crawling; **bass** = cell flare.

## I · Crystalline, Lattice & Light
81. **CRYSTAL CAVERN** — _LATTIX_ — glowing quartz prisms jutting from floor and ceiling; **bass** = crystal ring.
82. **PRISM SPLIT** — _LUMEN_ — a white beam hitting a prism, fanning into a rotating rainbow; **bass** = spectrum spread.
83. **LASER GRID** — _LATTIX_ — a moving cage of laser lines you must read; **bass** = grid pulse.
84. **STAINED GLASS** — _BLOOM_ — a rotating dome of colored panes casting tinted light; **bass** = pane glow.
85. **ICE FRACTURE** — _LATTIX_ — cracks of light spreading across a frozen shader surface; **bass** = shatter.
86. **GEM LATTICE** — _FRACTL_ — a 3D lattice of faceted gems refracting hue, slow rotate; **bass** = facet flash.
87. **NEON SUTRA** — _BLOOM_ — calligraphic light-ribbons writing and erasing in the air; **bass** = stroke.
88. **PLASMA BALL** — _PLASMA_ — a giant Tesla globe with filaments reaching the walls; **bass** = arc jump.
89. **LIGHT WELL** — _LUMEN_ — a shaft of volumetric light from above with motes swimming up; **bass** = shaft pulse.
90. **HOLO-CUBE** — _LATTIX_ — a wireframe cube whose faces show shifting holographic patterns; **bass** = face flip.

## J · Living Gardens & Bioluminescence
91. **BIOLUME GARDEN** — _FRACTL_ — glowing mushrooms and ferns that brighten as you pass; **bass** = spore puff.
92. **CORAL REEF** — _NEBULA_ — swaying fluorescent coral fans and drifting plankton points; **bass** = polyp flash.
93. **VINE TEMPLE** — _BLOOM_ — glowing vines crawling and flowering up the walls in real time; **bass** = bloom burst.
94. **EYE BLOSSOMS** — _PLASMA_ — flowers opening into iris patterns that track you; **bass** = petal dilate.
95. **MYCELIUM NET** — _LATTIX_ — a pulsing web of glowing threads spreading across surfaces; **bass** = signal pulse.
96. **BUTTERFLY STORM** — _BLOOM_ — clouds of glowing wing-pairs fluttering in spirals; **bass** = wingbeat swell.
97. **TREE OF LIGHT** — _LUMEN_ — a fractal tree growing and shedding light-leaves that drift down; **bass** = growth spurt.
98. **ANEMONE FIELD** — _NEBULA_ — soft tendril clusters waving like underwater anemones; **bass** = retract.
99. **SPORE TOWERS** — _FRACTL_ — tall puffball stalks that burst glowing spores; **bass** = puff.
100. **THE HEARTBEAT** — _PLASMA_ — a giant translucent organic heart suspended; the whole room pulses warm in sync — the finale room; **bass** = beat.
