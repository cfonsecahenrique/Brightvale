# Illustration prompts for the player website

Each image has a **file name**. Save the result under that exact name (`.jpg`, `.png` or `.webp`) in:

```
Assets/ui/library/web/
```

then run `python website/build.py`. The builder picks the file up automatically: it either
**replaces** an existing image (marked *replaces*) or **fills a new slot** that stays hidden until
its art exists (marked *new slot*). No code changes needed.

Every prompt is self-contained, so they can all be generated in parallel. Append the world's
style line to each prompt in that section. None of them contains text or lettering.

---

## Old Armis

**Style line (append to every prompt):** *luminous watercolour and ink illustration, Bronze Age Hellenic and Phoenician golden age, white stone and terracotta, azure sea, touches of gold leaf, warm morning light, airy travel-sketch feel, no text, no lettering*

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `oa_elves` | 1:1 | People card, *new slot* | Portrait of an ancient Elf of a conquered elder people, ageless face, Iron Age Celtic dress with bronze torc and faint blue woad patterns, standing before moss-covered standing stones far older than any city, twilight sky, calm and quietly sorrowful |
| `oa_anhiseret_people` | 1:1 | People card, *replaces* | Portrait of a dignified An'Hisereti priest of a subjugated ancient-Egyptian-like empire, kohl-lined eyes, broad gold collar, linen robes, a great river and obelisks behind at dusk, a face that seems older than its years |
| `oa_zergas` | 4:3 | Zergas-by-Azure card, *replaces* | A rough, colourful frontier harbour town at the tip of a great landmass facing the open ocean: a heavy dwarven cut-stone jetty and rock-cut lower quarter, with bright Armisian brick and paint slapped on top of it, ships of four different nations at the quay, crowded market, half-mended walls |
| `oa_lyx` | 4:3 | Lyx card, *replaces* | A harbour city on a green, rain-washed northern headland: Armisian white-stone harbour works and a temple of the goddess of love built beside steep-roofed timber halls of a Germanic hill people, fishing boats, soft northern light |
| `oa_weave` | 4:3 | The Weave figure, *replaces* | An Armisian planar warship crossing a dead calm ocean: robed weavers on deck with glowing hands, summoned wind filling the sails, the sea parting in a smooth glassy channel ahead of the bow, motes of light in the air |
| `oa_god_anaru` | 4:5 | The Three, *new slot* | Painted marble statue of Anaru, sky-king of the gods, bearded, crowned with a circlet of lightning, holding a sceptre and an oath-stone, storm clouds parting behind him, temple columns |
| `oa_god_thalassos` | 4:5 | The Three, *new slot* | Painted marble statue of Thalassos, god of sea, storms and voyaging, wild wet hair and beard, a ship's steering oar in one hand, waves breaking around the plinth, gulls, spray |
| `oa_god_eanna` | 4:5 | The Three, *new slot* | Painted marble statue of Eanna, goddess of death and soul-judgment, veiled, serene, holding a balance scale and a lamp, cypress trees, a dim underworld glow at her feet, solemn but not frightening |
| `oa_reef` | 4:5 | The Reef-Born hook, *replaces* | A hidden pirate anchorage among the jagged islets of a coral reef archipelago, makeshift ships built from captured Armisian hulls, rope bridges, deserters and exiles around cooking fires, sunset |

## The Shattered Crown

**Style line (append to every prompt):** *muted watercolour and gouache, early-medieval northern Europe with Visigothic and Germanic flavour, misty highlands and deep forests, candlelight and dusk tones, storybook realism, no text, no lettering*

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

**Style line (append to every prompt):** *dark painterly concept art, desaturated palette, crimson-veiled sky, violet-black shadow pooling in low ground, warm ember-gold light from the Beacon, grim but beautiful, no text, no lettering*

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
