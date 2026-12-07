# Illustration prompts for the player website

Each image has a **file name**. Save the result under that exact name (`.jpg`, `.png` or `.webp`) in:

```
Assets/ui/library/web/
```

then run `python website/build.py`. The builder picks the file up automatically: it either
**replaces** an existing image (marked *replaces*) or **fills a new slot** that stays hidden until
its art exists (marked *new slot*). No code changes needed.

Every prompt is self-contained, so they can all be generated in parallel. Each world has its own
artstyle block below—append that world's style block (and matching Location or Peoples addendum)
to every prompt in its section. None of them contains text or lettering.

## Style — Old Armis (& current Shattered Crown): *Frieren* Matte Gouache (append to Old Armis & Shattered Crown prompts)

> Lineless opaque matte gouache anime background painting (Japanese prestige TV anime background art, Madhouse / Studio Easter aesthetic, *Frieren: Beyond Journey's End* moodshots). Full-bleed edge-to-edge widescreen frame—no ink outlines, no pen linework, no watercolour paper texture, no comic hatching, no storybook line art, no 3D/CGI look, no white margins or borders. Forms are sculpted purely from clean painted planes of natural light and cool blue-grey/slate shadows, with crisp grounded architectural perspective, broad painterly foliage dabs, soft volumetric valley mist, and subtle anime sunlight bloom/halation along the horizon. Crisp natural daylight (or authentic overcast, snowfall, or low sunset where called for): bright pale cerulean sky fading to luminous pale aqua-cream at the horizon; deep cool pine greens in foreground shadows, sunlit olive-sage in the midground, and cool misty teal-blue atmospheric perspective across distant ridges. Quiet, grounded, lived-in historical realism. Strictly no text, no Japanese characters, no vertical title cards, no letters, no words, no numbers, no signage, no watermark, no signature, no logo.

### Location illustrations (addendum for places & landscapes)

Applies to: `card_sc`, `oa_zergas`, `oa_lyx`, `oa_reef`, `oa_venagillium`, `oa_hoplonesos`, `oa_asimo`, `oa_aelunos`, `oa_zir_coast`, `oa_adamantis`, `oa_cult_aldari`, `oa_cult_elves`, `oa_cult_anhiseret`, `oa_cult_athregal`, `oa_cult_steppes`, `oa_cult_ziramat`, `sc_thornfield`, `sc_krieghorn`, `sc_woods`, `sc_mountains`, `sc_pass`, `sc_alder`, `sc_lyx`, `sc_castle`.

> Grounded natural hillside or elevated cliffside vantage point (never an artificial toy-like isometric diorama): anchor the lower or side foreground with dark shadowed natural foliage, grass, stone walls, or boulders opening out onto massive, realistic human geography. Settlements must look genuinely lived-in and properly scaled—dozens to hundreds of tightly packed vernacular roofs following real terrain contours, stone walls hugging ridges and river cliffs, arched stone bridges, dirt cart roads, hedged patchwork farmland, orchards, grazing pastures, timber fences, outlying farmsteads, and distant forests or mountains receding into cool atmospheric haze.

### Peoples, scenes & ancestry illustrations (addendum for non-locations)

Applies to all Old Armis & Shattered Crown character and group entries (`oa_rhetor`, `oa_elves`, `oa_anhiseret_people`, `oa_aldari`, `oa_dwarf`, `oa_dragonkin`, `sc_roderic`).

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

### Style — Brightvale: Loose Dark Oil & Dungeon Synth (append to every Brightvale prompt)

> Loose, moody dark-fantasy oil painting in the spirit of classic Dungeon Synth cover art and Souls-like mood sketches. Broad impasto brushstrokes, rough painterly texture, soft lost edges, heavy fog and deep shadow that obscure fine details—never hyper-detailed, never crisp photorealistic CGI, never anime or ink outlines. Full-bleed edge-to-edge frame, no borders. Muted dark palette of charcoal black, cold slate grey, bruised twilight violet, ash mist, and dark moss, with rare warm ember-gold firelight or pale eerie luminescence as the sole focal glow. Minimal, atmospheric, vast and haunting. No text, no letters, no signatures, no watermarks.

#### Brightvale Locations addendum

> Vast monumental scale with tiny silhouetted figures to show immensity; heavy mist and darkness swallow distant shapes into simple evocative silhouettes.

#### Brightvale Peoples, Ancestries & Guilds addendum

> Never close-up hero portraits or detailed faces looking at the camera. Small, anonymous cloaked or armored figures seen from mid-distance or behind, simplified into painterly silhouettes sculpted by dim firelight or mist inside a vast dark setting, centred in the middle third.

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `bv_aeldenbarrow` | 4:5 | Aeldenbarrows card, *replaces* | An ancient, living elven grove-town hidden deep inside a dark, mist-filled old forest: ornate slender pale-stone towers, graceful carved arches, and lanterns glowing warmly among colossal ancient trees, veiled in hushed twilight mist and faint pale drifting forest lights—alive, mysterious, and hauntingly beautiful rather than ruined |
| `bv_medsen` | 4:5 | Medsen card, *replaces* | A towering gothic mountain city climbing steeply up a dark crag into stormy twilight clouds: pale jagged cathedral spires at the summit crowned by a single blinding pillar of golden fire scattering embers into the dark sky, tiers of dark stone halls below, and huddled lantern-lit rooftops fading into cold valley fog at the base |
| `bv_hvergi` | 4:5 | Hvergi card, *replaces* | Deep inside a colossal subterranean dwarven mountain cavern: impossibly tall carved stone pillars rising into pitch-black darkness, narrow arched stone bridges spanning a bottomless misty chasm with tiny lantern-bearing figures crossing, lit by glowing clusters of pale luminous crystals along the cavern walls and faint orange forge light far below |
| `bv_emberguard` | 16:10 | The Emberguard guild card, *replaces* | A tight line of dark-armored soldiers in battered iron plate and tattered dark crimson cloaks holding a crumbling stone wall and bridge at the edge of a towering black cliff fortress, shields and spears braced against a rising wall of ink-black fog, lit only by a single roaring iron brazier and faint silver-gold glow on their gauntlets |
| `bv_slayers` | 16:10 | The Slayers guild card, *replaces* | Inside a dark rocky mountain gorge under bruised storm clouds: a colossal, monstrous pale-skinned giant with broken iron chains dangling from its wrist and a massive stone hammer looming right of center in swirling mist, while four small dark-clad hunters close in around it—an archer drawing a bow in the left foreground, a swordsman charging with a curved blade from the lower right, and two tiny figures darting through the fog at its feet |
| `bv_explorers` | 16:10 | The Explorers' Guild card, *replaces* | Seen from behind on a rocky, windswept highland ridge: four or five small heavily-packed cloaked scouts with staffs and tiny glowing lanterns walking single-file along a winding dirt path across a vast bleak dark-moss moorland toward a towering, jagged ruined stone spire rising out of cold valley mist on a distant crag beneath brooding twilight storm clouds |
| `bv_academy` | 16:10 | The Aetherweaver Academy guild card, *replaces* | Inside a towering, shadowy vaulted gothic stone study chamber: a massive circular stained-glass rose window glowing softly in cold cobalt-blue and violet light high on the far wall above narrow pointed arches overlooking misty dark peaks, shadowed wooden shelves of books and glass vessels flanking the room, and a lone robed scholar centred at a heavy wooden worktable beside softly glowing pale-blue alchemical flasks and a single flickering candle |
| `bv_aurore` | 4:5 | Aurore & the Aetherweaver Academy card, *replaces* | Framed by dark gnarled trees and rocky crags in the lower foreground, looking up at a grand, weathered grey-and-cobalt-stone domed gothic academy with slender spires, tall arched facades, and tarnished-gold domes built into a sheer misty mountain peak; a few tall arched doorways and windows glow faintly with warm amber light, while faint ghostly pale-blue and violet aurora ribbons drift across the dark stormy twilight sky behind the peaks |
| `bv_anc_humankind` | 16:9 | Humankind ancestry card, *replaces* | Inside a cavernous, shadowy gothic hall with towering stone pillars and faded dark crimson banners: two or three cloaked nobles gathered at a long wooden table lit by a single cluster of candles, poring over old scrolls beneath tall dim grey windows |
| `bv_anc_elves` | 16:9 | Elves ancestry card, *replaces* | Inside a quiet, mist-shrouded ancient forest sanctuary of carved pale stone arches and mossy standing stones: two tall cloaked elves standing silently in soft shafts of pale twilight mist, faint pale-gold lights drifting around them, solemn and otherworldly |
| `bv_anc_dwarvenkind` | 16:9 | Dwarvenkind ancestry card, *replaces* | Inside a vast, pitch-dark subterranean stone forge hall carved with faint reliefs of ancient ships: two broad bearded dwarven smiths beside an anvil tempering a pale glowing crystal-steel blade that throws cold ice-gold light across the smoky darkness |
| `bv_anc_halflings` | 16:9 | Halflings ancestry card, *replaces* | On a misty twilight hillside of dark autumn wheat and low turf-roofed burrow cottages beneath a bruised violet sky: a small group of cloaked halfling villagers and children gathered quietly around a warm glowing hearth-fire while tiny pale-gold lights drift softly over the shadowed fields |
| `bv_anc_orcenfolk` | 16:9 | Orcenfolk ancestry card, *replaces* | On a bleak, fog-swept highland moor under brooding dark storm clouds with a ruined watchtower far behind: two tall weathered orc warriors in dark lamellar armor and wind-blown cloaks standing calmly beside two dark mountain horses, a curved sword resting at the hip |
| `bv_anc_infernis` | 16:9 | Infernis ancestry card, *replaces* | Inside a vast, incense-hazed gothic stone cloister drowned in deep shadow: two tall horned figures standing side by side by flickering candlelight—one red-skinned in austere dark robes, one pale grey-blue-skinned with dark curling horns in a heavy weathered coat |
| `bv_w2` | 4:3 | "Who You Are" row, *replaces* | Five small cloaked travelers (human, elf, dwarf, orc, and horned figure) seen from behind descending a steep wet stone staircase cut into a sheer black cliff below a towering dark fortress gate, carrying two tiny glowing amber lanterns down into a bottomless sea of swirling violet-black mist and drowned ruins |
| `bv_w3` | 4:3 | "The Tone" row, *replaces* | In a narrow, wet dark-stone alley at night surrounded by looming shadows and mist: a small huddle of weary cloaked travelers and townsfolk sharing warm bowls and quiet laughter around a glowing iron brazier, while far above the dark rooftops a distant pillar of golden fire glows against a stormy night sky |
| `bv_w1` | 4:3 | "The World" row, *replaces* | Seen from a dark rocky cliff edge under stormy clouds: a high mountain plateau holding a pale gothic citadel crowned by a tall pillar of golden fire with tiny farms clinging around it, while far below the sheer precipice an endless sea of ink-black mist swallows drowned ruins |
| `bv_chron2` | 3:4 | "The Chronicle" chapter arch, *replaces* | A dark, smoke-aged painted gothic mural in muted crimson, ash grey, black, and tarnished gold divided by a single rising pillar of golden fire: a robed figure ascending into the flame, shadowed soldiers fighting in burning streets, a crowned king stepping into a pyre, and seven hooded figures seated below |

---

**Tips**

- Cards crop to the centre; keep the subject in the middle third.
- Pages show these at most around 1000 px wide; anything from 1200 px up is plenty.
- To try a different crop or a different image for any other slot, every key the builder uses is listed in `IMAGES` near the top of `website/build.py`.

## Added for the Known World, Peoples & Front Door

New and replacement illustrations queued for generation. Use the style block above plus the Location addendum (for places & `card_sc`) or the Peoples addendum (for `oa_aldari`).

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `oa_venagillium` | 4:3 | Venagillium card, *new slot* | An ancient Elven city of the elder people—millennia older than any human empire—built along a wooded mountain lake and steep forested cliffs: graceful pale weathered-stone towers, slender curving arches, mossy turf-mounded founding-barrows, ancient carved standing stones, and steep-pitched elven halls woven among colossal old-growth oaks and pines, with only subtle, smaller imperial stone quays and colonnades grafted onto its harbor edge; deep sunken smithing pits and a great dark-stone Forgehall built over the oldest barrows send a permanent pale haze of warm glowing forge-smoke drifting across the ancient elven rooftops |
| `oa_hoplonesos` | 4:3 | Hoplonesos card, *new slot* | A substantial, rugged, sheer-cliffed limestone island stretching wide across a calm deep-blue sea (a real island with rolling cypress-and-olive hills, rocky headlands, and high interior ridges—not a tiny sea-stack islet): cliffs ring the coast except for one sheltered cove with a small stone quay (room for two galleys) and a long rock-cut stair climbing the cliffside past a few austere stone keeper-dwellings; crowning the island's high grassy central ridge stands a long, serene roofless ancient white-marble colonnade where gleaming bronze spears, bows, and shields hang quietly between weathered columns in golden late-afternoon light |
| `card_sc` | 4:5 | World-chooser button (The Shattered Crown), *replaces* | Elevated hillside vantage at blue-hour northern twilight looking across a misty wooded frontier valley toward a high snow-dusted mountain ridge: perched on a jagged rocky crag in the middle distance stand the broken silhouettes of an ancient king's ruined stone keep; below, nestled at the edge of ancient dark pines and rolling pasture, a small timber-and-thatch frontier village glows with warm amber hearth and lantern windows; in the shadowed grass foreground beside a mossy standing stone rests a half-buried broken gold circlet catching the last faint dusk light. Wide calm slate-indigo twilight sky fading to pale gold-amber at the horizon above the distant snowy peaks, leaving open sky in the upper third |
| `oa_asimo` | 4:3 | Asimo card, *replaces* | A raw, half-built Armisian frontier colony and iron-mining boomtown on a rugged rocky ocean coast: fresh timber palisades going up around half-finished white-stone foundations and terracotta roofs, a newly dredged harbour with wooden jetties, supply galleys, stacked crates and scarred pilings, a stone watchtower looking south down the arid coast toward hazy crimson waters, and dusty cart tracks winding inland up stony hills to dark iron-mine adits and smoking smelter sheds |
| `oa_aelunos` | 4:3 | Aelunos card, *replaces* | A quiet, ancient Armisian coastal city on a sheltered southeastern bay at calm blue-hour moonrise: pale moonlit limestone terraces, narrow stair-streets and colonnaded houses descending to a glassy tidal harbour with moored wooden fishing boats, and rising on the headland above the tide the open-courtyard white marble Temple of Aelun (the Dreaming Court) with pale silver-blue oil lamps glowing softly in its arches; a large pale moon hangs over the still sea casting a long silver reflection across the water, hushed and faintly otherworldly |
| `oa_zir_coast` | 4:3 | The Crimson Coast card, *replaces* | An arid crimson desert coast of towering iron-red sandstone cliffs and sculpted mesas plunging straight into a vivid turquoise-blue sea (Hormuz coast geology): tiered terraced colonnades, pillared doorways and weathered carved dragon reliefs hewn directly into the red rock cliff-faces above a rocky cove, narrow stepped stairs descending to red-stone quays, sparse coastal palms, two small bronze-prowed Armisian scouting galleys approaching cautiously across the bright water, and jagged red mountains receding into warm desert haze |
| `oa_aldari` | 1:1 | Peoples of the Age (The Aldari), *replaces* | A quiet candid mid-distance scene of three ordinary Aldari hill-folk (an elder clan-mother in a deep green woven wool cloak with a bronze clasp, a bearded clansman in a weathered linen tunic and fur-trimmed mantle, and a young woman with braided hair) standing on a mossy hillside path beside an ancient oak grove and steep-roofed timber longhouses in the misty green highlands of a northern peninsula, hedged pastures and rain-washed mountains receding into cool pale mist, understated and quietly proud |
| `oa_adamantis` | 4:3 | Beyond Any Crown (Adamantis), *replaces* | Elevated coastal cliff vantage looking inland over an untamed, primeval western island-continent: sheer dark basalt cliffs and lush emerald-jade rainforest rising from a turquoise-slate surf into misty volcanic ridges; half-swallowed by creeping vines and colossal ancient trees stand weathered, nameless cyclopean stone monoliths and sunken terraced ruins far older than any empire, while faint translucent ribbons of pale luminescent aether-mist curl softly out of a deep mossy canyon; down on a narrow crescent cove at the bottom edge of the frame sit tiny, precarious timber stockades, white canvas supply tents, and two small Armisian scouting galleys anchored offshore—emphasizing how tiny the new colonists are against a vast, watchful, unmapped land |
| `oa_rhetor` | 1:1 | Peoples of the Age (Armisians), *replaces* | A quiet candid mid-distance scene on the sunlit travertine steps of a colonnaded Mediterranean forum above a terraced white-stone imperial city: three ordinary Armisian citizens (a draped older senator or magistrate in cream-and-saffron linen speaking calmly, a young scribe holding wax tablets, and a merchant woman in a terracotta mantle carrying a woven basket) going about their morning beneath cypress trees, red-tiled roofs, and sunlit coastal hills fading into bright cerulean sky |
| `oa_dwarf` | 1:1 | Peoples of the Age (Dwarves of Athregal), *replaces* | A quiet candid mid-distance scene on a cold, mist-swept stone quay beneath towering glacier-cut fjords and carved granite cliff-halls: three stocky, broad-shouldered bearded dwarven shipwrights and mariners in heavy slate-wool tunics, sea-weathered leather aprons, and braided beards checking oak hull-planks and coiled hemp mooring ropes beside a sturdy broad-beamed wooden seagoing vessel, snow-dusted mountains and cold teal sea-mist receding behind them |
| `oa_dragonkin` | 1:1 | Peoples of the Age (Ziramati Dragonkin), *replaces* | A quiet candid mid-distance scene on the broad stone terrace of an Achaemenid-inspired Persian palace portico overlooking arid crimson-sandstone mesas and a distant turquoise sea: two tall, poised reptilian dragonkin figures (scaled in warm bronze-ochre and deep carnelian-crimson) dressed in classic Achaemenid Persian attire—long, finely pleated wide-sleeved court robes (*kandys*) in saffron-gold, ivory, deep lapis-indigo, and crimson trimmed with geometric rosette borders, woven patterned sashes, hammered gold armlets, and pleated Persian fabric headdresses—pausing calmly in conversation beside a shallow stone garden water-channel and slender cypresses; directly behind them rise tall fluted Achaemenid stone columns crowned with carved double-headed dragon-and-bull capitals, monumental symmetrical stone staircases with bas-relief processions, and polychrome glazed-brick friezes in turquoise, ochre, and lapis |

## Old Armis Culture Pages — Optional Dedicated Hero Banners (*new slots*)

Each culture subpage (`oa-*.html`) works immediately using its primary location/culture art as its hero banner (`oa-armis.html` uses `oa_hero`). Drop any of these optional `16:9` widescreen scenes into `Assets/ui/library/web/` to give that culture page its own dedicated panoramic header (append the Old Armis *Frieren* Matte Gouache style block + Location addendum).

| File | Aspect | Used for | Prompt |
|---|---|---|---|
| `oa_cult_aldari` | 16:9 | Aldari culture banner, *new slot* | Wide autumn northern highland panorama of a rain-washed peninsula in late October: a sacred hillside ring of colossal ancient oaks blazing in burnt amber, russet gold, and copper leaves overlooking a clustered steep-roofed timber-hall village, stone-walled grazing pastures dusted with golden heather and russet bracken, winding mud-and-gravel ridge roads, pale mist drifting off steel-blue highland lakes, and distant blue-slate mountains beneath a cool crisp autumn sky |
| `oa_cult_elves` | 16:9 | Elder Country (Elves & Halflings) banner, *new slot* | Wide twilight-dusk panorama of a colossal primeval woodland valley where sunlit mossy standing stones and slender pale-stone elven spires rise quietly out of an ocean of ancient oaks and pines, faint pale twilight mist weaving through the canopy, and along the sunny lower river-meadows a small cluster of warm turf-roofed halfling farmsteads and hedged orchards resting in quiet harmony |
| `oa_cult_anhiseret` | 16:9 | An'Hiseret culture banner, *new slot* | Wide late-afternoon panorama of a monumental desert river valley: a broad slow jade-blue river winding through narrow green date-palm floodplains flanked by golden-sandstone cliff-temples, sun-bleached obelisks, flat-roofed mudbrick towns, felucca sails catching the amber breeze, and vast pale-ochre dunes receding into heat-shimmered horizon haze |
| `oa_cult_athregal` | 16:9 | Athregal culture banner, *new slot* | Wide crisp northern panorama of a dramatic glaciated mountain coast: massive stepped granite harbour halls and rune-carved seawalls built directly into sheer dark cliffs above a deep indigo fjord, sturdy wooden seagoing ships moored along stone breakwaters, waterfalls tumbling down mossy crags, and snow-crowned peaks catching pale silver-gold morning light |
| `oa_cult_steppes` | 16:9 | The Eastern Steppes culture banner, *new slot* | Wide sweeping golden-hour panorama of an endless wind-rippled sea of amber and sage steppe grass beneath an enormous pale cerulean sky with towering soft white clouds: a distant arc of round felt yurts and horse-corral fences nestled beside a shallow silver steppe river, herds of sturdy shaggy horses grazing across rolling hills, and lone distant outriders silhouetted along a ridge |
| `oa_cult_ziramat` | 16:9 | Ziramat culture banner, *new slot* | Wide arid-horizon panorama of a grand Achaemenid-inspired desert empire built against towering iron-red sandstone cliffs and sculpted mesas above a distant turquoise gulf: crowning a colossal carved stone terrace platform stands a Persepolis-like hypostyle palace citadel of tall fluted stone columns with carved double-headed dragon-and-bull capitals, grand symmetrical double-ramp staircases adorned with bas-relief carvings, polychrome turquoise-and-ochre glazed-brick gateway arches, and walled cypress-and-palm *pairidaeza* oasis gardens fed by stone water channels; monumental rock-cut royal facades are hewn into the crimson cliffside behind, while flat-roofed ochre and terracotta mudbrick town quarters, domed cisterns, and winding caravan roads stretch down across the sun-baked plain beneath a vast luminous pale desert sky |

---

## Future Roadmap — Brightvale Noble House Crests

Planned heraldic crests/blazons to develop later for `brightvale.html` (source blazons live in `website/content/brightvale_data.py`):

- **Old Houses (6)**:
  - **Aerincorvus** — Crow on silver ivy
  - **Aurelian** — Golden eagle above a half-submerged sun
  - **Iyengar** — Crossed blade and quill over an open fist
  - **Kaewdyn** — Silver lion holding a pale dragon's scale
  - **Lugner** — Lidded eye over a burning candle
  - **Von Zoltraak** — Flame in an open hand
- **Recent Houses (5)**:
  - **Ashwood** — Great oak with extending roots
  - **Drevorn** — Closed fist gripping scales
  - **Kaze** — *(blazon to be designed — Orcenfolk horse-messenger relay)*
  - **Ravenna** — Crow in flight over a forked road
  - **Thalum** — Pickaxe and mason's level crossed
- **Dwarven Clans of Hvergi (3)** *(optional companion clan seals)*:
  - **Stiórmund** · **Hjalrim** · **Sigr**

Any file you drop into `Assets/ui/library/web/` is picked up under its own name, so a file named after any key in `IMAGES` (in `website/build.py`) replaces that image.
