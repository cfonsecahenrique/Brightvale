# Illustration prompts for the player website

Each image has a **file name**. Save the result under that exact name (`.jpg`, `.png` or `.webp`) in:

```
Assets/ui/library/web/
```

then run `python website/build.py`. The builder picks the file up automatically: it either
**replaces** an existing image (marked *replaces*) or **fills a new slot** that stays hidden until
its art exists (marked *new slot*). No code changes needed.

Every prompt is self-contained, so they can all be generated in parallel. Append the
style block below to every prompt. None of them contains text or lettering.

## Style (append to every prompt)

> Lineless opaque matte gouache anime background painting (Japanese prestige TV anime background art, Madhouse / Studio Easter aesthetic, *Frieren: Beyond Journey's End* moodshots). Full-bleed edge-to-edge widescreen frame—no ink outlines, no pen linework, no watercolour paper texture, no comic hatching, no storybook line art, no 3D/CGI look, no white margins or borders. Forms are sculpted purely from clean painted planes of natural light and cool blue-grey/slate shadows, with crisp grounded architectural perspective, broad painterly foliage dabs, soft volumetric valley mist, and subtle anime sunlight bloom/halation along the horizon. Crisp natural daylight (or authentic overcast, snowfall, or low sunset where called for): bright pale cerulean sky fading to luminous pale aqua-cream at the horizon; deep cool pine greens in foreground shadows, sunlit olive-sage in the midground, and cool misty teal-blue atmospheric perspective across distant ridges. Quiet, grounded, lived-in historical realism. Strictly no text, no Japanese characters, no vertical title cards, no letters, no words, no numbers, no signage, no watermark, no signature, no logo.

### Location illustrations (addendum for places & landscapes)

Applies to: `oa_zergas`, `oa_lyx`, `oa_reef`, `sc_thornfield`, `sc_krieghorn`, `sc_woods`, `sc_mountains`, `sc_pass`, `sc_alder`, `sc_lyx`, `sc_castle`, `bv_w1`.

> Grounded natural hillside or elevated cliffside vantage point (never an artificial toy-like isometric diorama): anchor the lower or side foreground with dark shadowed natural foliage, grass, stone walls, or boulders opening out onto massive, realistic human geography. Settlements must look genuinely lived-in and properly scaled—dozens to hundreds of tightly packed vernacular roofs following real terrain contours, stone walls hugging ridges and river cliffs, arched stone bridges, dirt cart roads, hedged patchwork farmland, orchards, grazing pastures, timber fences, outlying farmsteads, and distant forests or mountains receding into cool atmospheric haze.

### Peoples, scenes & ancestry illustrations (addendum for non-locations)

Applies to all character, ancestry, and group entries (`oa_elves`, `oa_anhiseret_people`, `sc_roderic`, `bv_w2`, `bv_w3`, `bv_anc_*`, `bv_chron2`).

> Avoid close-up RPG hero portraits, dramatic posing, ornate protagonist gear, or hyper-detailed faces staring at the camera. Instead compose as a quiet, candid environmental wide or medium-wide shot showing understated, anonymous, representative everyday folk (a solitary figure or small group of 2–4 ordinary people seen from three-quarter distance, side profile, or mid-distance going about daily life), rendered with simple, restrained anime cel/matte shading seamlessly scaled inside their richly painted homeland, architecture, and landscape so their culture and environment define the people. Keep the focal figures centred in the middle third so cards crop cleanly.

---

## Old Armis

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `oa_elves` | 1:1 | People card, *new slot* | Portrait of an ancient Elf of a conquered elder people, ageless face, Iron Age Celtic dress with bronze torc and faint blue woad patterns, standing before moss-covered standing stones far older than any city, twilight sky, calm and quietly sorrowful |
| `oa_anhiseret_people` | 1:1 | People card, *replaces* | Portrait of a dignified An'Hisereti priest of a subjugated ancient-Egyptian-like empire, kohl-lined eyes, broad gold collar, linen robes, a great river and obelisks behind at dusk, a face that seems older than its years |
| `oa_zergas` | 4:3 | Zergas-by-Azure card, *replaces* | A rough, colourful frontier harbour town at the tip of a great landmass facing the open ocean: a heavy dwarven cut-stone jetty and rock-cut lower quarter, with bright Armisian brick and paint slapped on top of it, ships of four different nations at the quay, crowded market, half-mended walls |
| `oa_lyx` | 4:3 | Lyx card, *replaces* | A harbour city on a green, rain-washed northern headland: Armisian white-stone harbour works and a temple of the goddess of love built beside steep-roofed timber halls of a Germanic hill people, fishing boats, soft northern light |
| `oa_weave` | 4:3 | The Weave figure, *replaces* | An Armisian planar warship crossing a dead calm ocean: robed weavers on deck with glowing hands, summoned wind filling the sails, the sea parting in a smooth glassy channel ahead of the bow, motes of light in the air |
| `oa_god_anaru` | 4:5 | The Three, *new slot* | Polychrome marble and bronze statue of the Sky-Witness inside a roofless circular white-limestone sky-court: tall hieratic Bronze Age sovereign in deep lapis-blue and ivory-gold drapery, smooth mirror-polished bronze face-mask reflecting the open sky, open circular bronze celestial ring halo behind the head, holding a bronze surveyor's plumb-rod and a carved circular oath-disc, clear open cerulean sky and drifting high clouds directly overhead |
| `oa_god_thalassos` | 4:5 | The Three, *new slot* | Dark sea-green serpentine and verdigris bronze statue of the Deep Bargainer inside a hushed submerged undersea cathedral: arched translucent walls holding back deep turquoise ocean water with dappled underwater light, lean poised hooded figure crowned with a delicate bronze nautical astrolabe ring, heavy barnacle-flecked robes, holding a weighted brass sounding-lead on a coiled chain and a bronze vow-bowl, surrounded by salt-crusted anchors, shipwreck bells, and stacked clay vow-jars |
| `oa_god_eanna` | 4:5 | The Three, *new slot* | Painted marble statue of Eanna, goddess of death and soul-judgment, veiled, serene, holding a balance scale and a lamp, cypress trees, a dim underworld glow at her feet, solemn but not frightening |
| `oa_reef` | 4:5 | The Reef-Born hook, *replaces* | A hidden pirate anchorage among the jagged islets of a coral reef archipelago, makeshift ships built from captured Armisian hulls, rope bridges, deserters and exiles around cooking fires, sunset |

## The Shattered Crown

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `sc_thornfield` | 1:1 | Thornfield card, *replaces* | A small frontier farming village at dusk: timber and thatch houses around a village square, a general store with a lit window, a wooden notice board, smoke from chimneys, fields and dark forest beyond, distant snowy mountains |
| `sc_krieghorn` | 1:1 | Krieghorn card, *replaces* | A northern river port at the mouth of a cold river under great mountains: wooden quays, longships and river barges, warehouses, watchtower looking toward the mountain passes |
| `sc_woods` | 1:1 | Whispering Woods card, *replaces* | An ancient forest road through enormous old trees, low mist between the trunks, roots across the path, a single traveller's lantern far ahead, eerie but beautiful |
| `sc_mountains` | 1:1 | Mountains of Roderic card, *replaces* | A vast snowy mountain range walling off the north, and high on a ridge the broken ruins of an old king's fortress, storm clouds, a narrow pass below |
| `sc_pass` | 1:1 | Wulfsgard card, *replaces* | A fortress-town deep in cold highlands at the foot of a great mountain, stone walls and longhouses, banners in the wind, warriors on the walls watching the passes |
| `sc_alder` | 1:1 | Alder card, *replaces* | A sacred grove-town in the high hills: a ring of ancient oaks around a mossy clearing, small timber houses among the trees, women elders in green cloaks, morning mist and shafts of light |
| `sc_lyx` | 1:1 | Lyx card, *replaces* | A harbour city on a green headland where old imperial white-stone harbour works stand beside newer steep-roofed Germanic timber halls, a royal banner flying, soft northern light |
| `sc_roderic` | 4:3 | Legend of the Crown, *new slot* | Painted like an old tapestry: a young war-leader kneeling in a sacred grove while three clan-mothers raise a simple gold circlet above his head, warriors of many clans watching, a defeated horde fleeing into mountain passes in the background |
| `sc_castle` | 16:9 | History band background, *replaces* | Wide panorama of a green peninsula seen from the hills: four distant kingdoms with their castles and towns, rivers running to the sea, an old imperial city on the coast, a storm passing over |

## Brightvale

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `bv_w1` | 4:3 | "The World" row, *replaces* | A high mountain plateau seen from its edge: a white city with a towering pillar of holy fire at its heart, farmland and villages around it, and far below the cliffs a sea of clinging liquid darkness swallowing ruined lowlands |
| `bv_w2` | 4:3 | "Who You Are" row, *replaces* | A party of five mismatched adventurers (human, elf, dwarf, orc, horned infernis) descending a steep stone stair from a fortress gate into misty, darkened wasteland, packs and lanterns, determined |
| `bv_w3` | 4:3 | "The Tone" row, *replaces* | Weary townsfolk and venturers sharing food and laughter around a fire in a narrow street, a distant pillar of golden light above the rooftops, dark sky, warmth against the cold |
| `bv_anc_humankind` | 16:9 | Ancestry card, *new slot* | Portrait of a human noble scholar in faded imperial finery, house signet ring, candlelit study full of family records, ambitious, proud |
| `bv_anc_elves` | 16:9 | Ancestry card, *new slot* | Portrait of a long-lived elf in a half-hidden forest sanctuary veiled by glamour, standing stones behind, precise and melancholy, mourning a lost otherworld |
| `bv_anc_dwarvenkind` | 16:9 | Ancestry card, *new slot* | Portrait of a dwarf rune-keeper in a mountain forge, holding a crystal-shard blade that glows faintly, carved runes of ships and the sea on the walls, longing for a home across the water |
| `bv_anc_halflings` | 16:9 | Ancestry card, *new slot* | Portrait of a halfling farmer-storyteller in golden fields at dusk, telling a tale to children, faint fae lights in the wheat |
| `bv_anc_orcenfolk` | 16:9 | Ancestry card, *replaces the current orc art* | Portrait of an orcen horse-steward and blade-artist, lacquered armour, sitting beside horses on a windswept plateau, serene, a katana-like sword across the knees |
| `bv_anc_infernis` | 16:9 | Ancestry card, *new slot* | Portrait of two infernis siblings, one red-skinned with neat horns and formal dress, one grey-blue-skinned with dark curling horns, standing together in a candlelit temple |
| `bv_chron2` | 3:4 | "The Chronicle" chapter arch, *replaces* | A faded painted tapestry of four centuries: a man ascending into a pillar of fire, a civil war in burning streets, a king walking into a great pyre, a council of seven seated beneath the light |

---

**Tips**

- Cards crop to the centre; keep the subject in the middle third.
- Pages show these at most around 1000 px wide; anything from 1200 px up is plenty.
- To try a different crop or a different image for any other slot, every key the builder uses is listed in `IMAGES` near the top of `website/build.py`.

## Added for the Known World galleries

Two Old Armis places that have no art yet. Use the style block and the location addendum above.

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `oa_venagillium` | 4:3 | Venagillium card, *new slot* | An Elven city that adopted imperial ways: Armisian colonnades and temples built among great forest trees beside a lake, a permanent haze of forge-smoke over the rooftops, a huge foundry-temple glowing at its heart |
| `oa_hoplonesos` | 4:3 | Hoplonesos card, *new slot* | A small sheer-cliffed island in a calm blue sea, a single rock-cut stair from a tiny stone quay, and on its crown a long roofless marble colonnade where ancient weapons and shields hang between the columns, golden light |

Any file you drop into `Assets/ui/library/web/` is picked up under its own name, so a file named after any key in `IMAGES` (in `website/build.py`) replaces that image.
