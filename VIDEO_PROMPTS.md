# LUCID — 100 Room Video Prompts (walls + floor)

The 100 room seeds, rewritten as **video-generation prompts**. Each room's walls
and floor play its own seamless trippy loop; the engine shows one room's video at
a time (whole world, crossfading as you walk — same feel as the current per-vibe
recolor) so only 1–2 videos ever decode at once.

---

## Generation spec (read first — saves wasted gens)
- **Seamless loop.** The clip must loop with no visible cut. Either train a
  seamless loop or render a ping-pong (forward+reverse) so the engine can `loop`
  it cleanly. 8–16 s is plenty.
- **Dark / high-contrast / neon.** Black or near-black background, bright glowing
  forms. The engine blends these over fog + adds glow props, so mid-grey muddy
  footage reads as washout. Think "neon on black."
- **No text, logos, people, faces-with-eyes-that-read-as-UI, watermarks.**
- **Abstract, surface-friendly.** It maps onto flat walls and the floor, so favor
  full-frame patterns/fields over a single centered object with empty corners.
- **Resolution:** 1024×1024 (square works for both walls and floor). 768² is fine
  for mobile/VR perf. Walls can also be 1024×576 if you gen separately.
- **fps / length:** 16–24 fps, 8–16 s. Keep files small (H.264 mp4 + a webm/vp9
  fallback). Target < 8 MB/clip so 100 clips stay manageable and stream fast.
- **Motion:** slow, hypnotic, continuous. Avoid hard scene cuts.
- **Color = vibe.** Bias each clip's palette to its vibe so it matches the props
  and HUD: LUMEN=cyan, BLOOM=magenta/pink, PLASMA=amber/fire, FRACTL=green,
  LATTIX=ice-blue/white, NEBULA=violet.
- **Walls vs floor:** default = the SAME clip on both. Optional: a separate
  top-down clip for the floor (handy for tunnels/pools). The manifest supports both.

**Shared style suffix `[S]`** (append to every prompt below):
`, seamless loop, fills the frame, dark black background, neon glow, high contrast, abstract, smooth hypnotic motion, no text, no people, no logo, no watermark`

---

## Engine manifest (`media/manifest.json`)
The engine maps room index → clip. Missing entries fall back to the current
procedural shader, so you can ship clips incrementally.
```json
{
  "1":  { "wall": "001_wormhole.mp4", "floor": "001_wormhole_floor.mp4", "vibe": 5 },
  "2":  { "wall": "002_kaleido.mp4", "vibe": 1 },
  "100":{ "wall": "100_heartbeat.mp4", "vibe": 2 }
}
```
`wall` required; `floor` optional (defaults to `wall`); `vibe` keeps HUD/props/fog
in sync. Files live in `lucid/media/`. See `media/manifest.example.json`.

---

## The 100 prompts  ( `N. NAME — VIBE — prompt [S]` )

### A · Tunnels, Portals & Vortices
1. WORMHOLE — NEBULA — flying down an endless tunnel of violet torus rings rushing past the camera, depth fog, hue drifting deeper in `[S]`
2. KALEIDO-GATE — BLOOM — a magenta kaleidoscope mandala of mirrored slices slowly rotating and blooming outward `[S]`
3. SPIRAL DESCENT — PLASMA — a glowing amber logarithmic spiral staircase coiling downward into fog, treads igniting in sequence `[S]`
4. EVENT HORIZON — LUMEN — a swirling cyan accretion disk of streaked light orbiting a black void, faster toward the center `[S]`
5. INK VORTEX — NEBULA — a violet whirlpool of liquid light spiraling into a central drain `[S]`
6. PORTAL STACK — LATTIX — concentric glowing ice-blue arch frames receding to a vanishing point with parallax `[S]`
7. THROAT OF LIGHT — LUMEN — looking up a tube of vertical cyan light bars scrolling upward, pulsing strobe `[S]`
8. DNA SHAFT — FRACTL — a green double-helix of glowing orbs spiraling upward out of frame, rungs flashing `[S]`
9. SLIPSTREAM — PLASMA — warp-speed amber light streaks rushing past on a gentle curve, hyperspace `[S]`
10. THE DRAIN — PLASMA — a funnel of glowing hexagon tiles spiraling inward and down, rippling `[S]`

### B · Fractals & Sacred Geometry
11. SIERPINSKI WELL — FRACTL — an infinite green recursive tetrahedron fractal subdividing as it rotates `[S]`
12. MANDELBROT BLOOM — BLOOM — endless zoom into a magenta Mandelbrot fractal edge, blooming filaments `[S]`
13. METATRON CAGE — LATTIX — nested rotating wireframe platonic solids glowing ice-blue, sacred geometry `[S]`
14. FLOWER OF LIFE — LUMEN — overlapping glowing cyan circles forming the flower-of-life pattern, pulsing outward `[S]`
15. KOCH SPIRES — FRACTL — green fractal snowflake spires growing branchlets, crystalline recursion `[S]`
16. MENGER VOID — LATTIX — drifting through an infinite ice-blue Menger sponge cube, glowing holes `[S]`
17. PENROSE FLOOR — NEBULA — a violet aperiodic Penrose tiling rippling in waves, tiles rising and falling `[S]`
18. RECURSION HALL — LUMEN — a glowing cyan frame containing an infinitely smaller copy of itself, droste effect `[S]`
19. KNOT SHRINE — FRACTL — a breathing green glowing torus knot sprouting smaller knots, slow rotate `[S]`
20. GOLDEN SPIRAL — PLASMA — an amber phyllotaxis sunflower spiral of glowing seeds rotating and rising `[S]`

### C · Liquid, Goo & Organic Flow
21. MERCURY POOL — LATTIX — a chrome liquid-metal surface with slow heavy reflective swells, ice-blue sheen `[S]`
22. LAVA LAMP — PLASMA — amber metaball blobs rising, merging and splitting slowly, lava lamp `[S]`
23. BREATHING WALLS — BLOOM — soft magenta organic surface inflating and deflating like breathing lungs `[S]`
24. HONEY DRIP — PLASMA — glowing amber stalactites stretching down, drips falling and snapping back `[S]`
25. JELLY DOME — NEBULA — a translucent violet jelly membrane wobbling and rippling overhead `[S]`
26. OIL ON WATER — BLOOM — iridescent thin-film oil-on-water rainbow sheens shifting and swirling `[S]`
27. PLASMA SEA — PLASMA — an undulating fiery amber ocean of liquid light with spark foam crests `[S]`
28. SOAP MEMBRANE — LUMEN — a giant trembling soap bubble surface with swirling cyan interference colors `[S]`
29. SLIME COLUMNS — FRACTL — gooey green glowing pillars sagging and reforming, slime physics `[S]`
30. TIDE OF GLASS — LATTIX — translucent ice-blue glass sheets sloshing like liquid, refraction `[S]`

### D · Particle Fields & Swarms
31. FIREFLY VORTEX — LUMEN — thousands of cyan glowing fireflies swirling into a slow tornado `[S]`
32. ASH RISE — PLASMA — glowing amber embers and sparks drifting upward from a bonfire, bokeh `[S]`
33. SNOW STATIC — LATTIX — flickering ice-blue particle static filling the void, TV snow `[S]`
34. MURMURATION — NEBULA — a violet murmuration of flocking particles sweeping in unison `[S]`
35. DUST GALAXY — NEBULA — a slowly rotating violet spiral galaxy of glowing dust with a bright core `[S]`
36. POLLEN DRIFT — BLOOM — fat soft magenta glowing motes floating lazily with depth parallax `[S]`
37. RAIN OF LIGHT — LUMEN — vertical cyan neon rain streaks falling, splash rings of light `[S]`
38. BUBBLE COLUMN — NEBULA — violet glowing bubbles rising like a fizzing drink and popping `[S]`
39. SPARK FOUNTAIN — PLASMA — an amber particle fountain arcing up and raining down, fireworks `[S]`
40. SEED CLOUD — FRACTL — drifting green points sprouting tiny glowing wireframe shapes then dissolving `[S]`

### E · Entities, Beings & Watchers
41. THE WATCHERS — NEBULA — rings of floating violet glowing eyes slowly blinking and shifting `[S]`
42. MACHINE ELF — BLOOM — a chittering magenta wireframe humanoid juggling morphing glowing shapes `[S]`
43. JELLY SEER — LUMEN — a translucent cyan jellyfish being pulsing with trailing tendrils `[S]`
44. MASK CHOIR — PLASMA — a circle of glowing amber low-poly tribal masks humming and mouthing `[S]`
45. THE GEOMETER — FRACTL — a faceless green figure of platonic solids assembling and disassembling `[S]`
46. SERPENT COIL — FRACTL — a long segmented green glowing serpent winding and coiling `[S]`
47. LOTUS GUARDIAN — BLOOM — a giant magenta lotus slowly breathing open to reveal a glowing core `[S]`
48. MIRROR TWIN — LATTIX — a shimmering ice-blue silhouette mirroring movements with glitch delay `[S]`
49. THE ANGLER — NEBULA — a dark violet mass with a single luring bobbing light in the deep `[S]`
50. THE CHORUS — LUMEN — floating cyan mouths singing concentric rings of light outward `[S]`

### F · Optical, Moiré & Impossible
51. MOIRÉ STORM — LATTIX — two overlaid ice-blue line grids sliding into rippling moiré interference `[S]`
52. OP-ART FLOOR — LUMEN — a cyan op-art checkerboard warping into a bulging optical illusion `[S]`
53. AMES ROOM — FRACTL — a green grid room where objects impossibly grow and shrink crossing it `[S]`
54. PENROSE STAIRS — LATTIX — an impossible never-ending ice-blue staircase loop, steps lighting cyclically `[S]`
55. STROBE LATTICE — BLOOM — a magenta 3D dot grid strobing phases to create illusory motion `[S]`
56. AFTERIMAGE — BLOOM — a bright magenta shape leaving long colored after-trails burned into black `[S]`
57. DEPTH INVERSION — NEBULA — violet dimpled surface flipping between concave and convex, ambiguous `[S]`
58. SCANLINE WORLD — LATTIX — a sweeping ice-blue scanline redrawing a wireframe world, CRT `[S]`
59. INFINITE MIRRORS — LUMEN — an endless mirrored corridor of cyan lights receding both ways `[S]`
60. HOLLOW MASK — PLASMA — concave amber faces that read as convex and rotate the wrong way `[S]`

### G · Cosmic & Astral
61. NEBULA BIRTH — NEBULA — a violet cosmic gas cloud with a star igniting and flaring at the center `[S]`
62. RINGED GIANT — PLASMA — a huge banded amber gas planet with tilted glowing rings slowly turning `[S]`
63. AURORA HALL — FRACTL — curtains of green and violet aurora light rippling across the sky `[S]`
64. PULSAR — LUMEN — a spinning cyan beacon sweeping twin beams of light around, lighthouse in space `[S]`
65. COMET FALL — NEBULA — violet comets streaking across with long glowing tails, looping `[S]`
66. BLACK SUN — PLASMA — a black disk eclipsed by a roaring amber corona of solar flame `[S]`
67. CONSTELLATION — LATTIX — ice-blue stars connecting with drawn lines into shifting constellations `[S]`
68. SOLAR WIND — BLOOM — magenta particle streams bending around an invisible magnetic field `[S]`
69. MOON POOL — LATTIX — a still ice-blue reflective disk mirroring a starfield, ripples crossing `[S]`
70. GALACTIC CORE — NEBULA — a dense swirling violet star cluster with a blazing core, galactic center `[S]`

### H · Impossible Architecture
71. ESCHER LOFT — LATTIX — ice-blue Escher staircases on every wall and ceiling defying gravity `[S]`
72. CATHEDRAL OF LIGHT — LUMEN — towering glowing cyan arches with god-ray shafts of light and dust `[S]`
73. CLOCKWORK — PLASMA — interlocking glowing amber gears turning, steampunk clockwork mechanism `[S]`
74. THE LIBRARY — FRACTL — endless green glowing bookshelves receding in hexagonal infinity, Borges `[S]`
75. FOLDING ROOM — NEBULA — violet walls folding and unfolding origami-style revealing new space `[S]`
76. PILLAR FOREST — BLOOM — a forest of breathing magenta glowing columns swaying, heights waving `[S]`
77. ZERO-G ATTIC — LATTIX — ice-blue glowing boxes floating and tumbling in zero gravity `[S]`
78. THE SCAFFOLD — LATTIX — an endless neon construction lattice of struts extending in all directions `[S]`
79. TEMPLE STEPS — PLASMA — a vast amber ziggurat receding upward into haze, edges glowing, light climbing `[S]`
80. GLASS HIVE — NEBULA — tessellating violet hexagonal glass cells with lights crawling between them `[S]`

### I · Crystalline, Lattice & Light
81. CRYSTAL CAVERN — LATTIX — glowing ice-blue quartz crystal clusters jutting from every surface `[S]`
82. PRISM SPLIT — LUMEN — a white beam hitting a prism and fanning into a rotating cyan-tinged rainbow `[S]`
83. LASER GRID — LATTIX — a moving cage of ice-blue laser lines sweeping through space `[S]`
84. STAINED GLASS — BLOOM — a rotating dome of magenta stained glass casting shifting tinted light `[S]`
85. ICE FRACTURE — LATTIX — cracks of ice-blue light spreading and shattering across a frozen surface `[S]`
86. GEM LATTICE — FRACTL — a 3D lattice of faceted green gems refracting and flashing, slow rotate `[S]`
87. NEON SUTRA — BLOOM — magenta calligraphic light ribbons writing and erasing themselves in the air `[S]`
88. PLASMA BALL — PLASMA — a giant Tesla plasma globe with amber electric filaments reaching outward `[S]`
89. LIGHT WELL — LUMEN — a shaft of volumetric cyan light from above with motes swimming up it `[S]`
90. HOLO-CUBE — LATTIX — a wireframe ice-blue cube whose faces display shifting holographic patterns `[S]`

### J · Living Gardens & Bioluminescence
91. BIOLUME GARDEN — FRACTL — glowing green bioluminescent mushrooms and ferns brightening in waves `[S]`
92. CORAL REEF — NEBULA — swaying fluorescent violet coral fans with drifting plankton lights `[S]`
93. VINE TEMPLE — BLOOM — magenta glowing vines crawling and flowering up surfaces in real time `[S]`
94. EYE BLOSSOMS — PLASMA — amber flowers opening into glowing iris patterns that dilate `[S]`
95. MYCELIUM NET — LATTIX — a pulsing web of ice-blue glowing mycelium threads spreading and signaling `[S]`
96. BUTTERFLY STORM — BLOOM — clouds of magenta glowing butterfly wings fluttering in spirals `[S]`
97. TREE OF LIGHT — LUMEN — a fractal cyan tree growing and shedding glowing light-leaves drifting down `[S]`
98. ANEMONE FIELD — NEBULA — soft violet anemone tendrils waving as if underwater, retracting `[S]`
99. SPORE TOWERS — FRACTL — tall green puffball stalks bursting clouds of glowing spores `[S]`
100. THE HEARTBEAT — PLASMA — a giant translucent organic heart suspended in black, pulsing warm amber-red, the whole space throbbing in rhythm `[S]`

---

## Engine integration (plan — wire once a test clip exists)
1. `media/manifest.json` maps room index → clip(s) + vibe.
2. On room change, the active wall/floor material crossfades to the new room's
   `THREE.VideoTexture` (only the current clip plays; others `pause()`), keeping
   the existing distance-fog and a light vibe tint so props/HUD stay cohesive.
3. Missing clip → fall back to the current procedural shader (no regression).
> Note: the headless preview runs the tab hidden, which suspends `<video>` and
> `requestAnimationFrame`, so the video path must be verified in a real browser
> tab. Drop one test clip in `media/` and I'll wire + verify the loader.
