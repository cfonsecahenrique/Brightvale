"""Old Armis page content (player-facing).

Everything here is what a person living in 4850 AF could know. Nothing after the
campaign present, no GM notes, no word of how the age ends. Edit freely; build.py reads it.
Strings may contain simple inline HTML (<em>, <strong>).
"""

NAME = "Old Armis"
TITLE = "An Age of Azure and Gold"
KICKER = "The 4850th year since the Founding"
ROMAN = "MMMMDCCCL"
TAGLINE = "The Armisian Empire at its zenith: sea-lanes, aetherweavers, and an untamed island in the western ocean."

PREMISE = [
    "It is the <strong>4850th year since the Founding</strong>, and the world has never been brighter.",
    "From the white harbours of the <strong>Central Sea</strong>, the banners of <strong>Armis</strong> fly over the greatest civilisation the world has ever known: a culture of merchants, philosophers, explorers and shipwrights, golden and restless and sure of itself. Every year, fleets sail out past the horizon and return laden with the marvels of distant shores: strange beasts, stranger artefacts, and riches enough to make poets of accountants. The twin capital of <strong>Armis&ndash;Caen</strong> glitters. The wandering island-city of <strong>Pattis</strong>, half above the waves and half beneath them, drifts the western waters under a sky it commands.",
    "Two and a half centuries ago, the Empire's arcanists achieved the <strong>Aetherweave Awakening</strong>: mastery over the deep, strong currents of planar magic. With command of the <strong>Water and Air</strong>, Armisian ships made a highway of the impassable ocean; with that same power, the Empire broke the ancient deathless realm of <strong>An'Hiseret</strong>, whose god-princes had ruled the southern coasts for centuries. The Awakening did not merely enrich the Empire. It made it certain that the world was <em>theirs to take</em>.",
    "And so they are taking it. Beyond the great landmass of the <strong>Titan's Sword</strong> lies the open <strong>Azurian Ocean</strong>, and across it the edges of the map are filling fast: the warlike Dwarven clans of <strong>Athregal</strong> to the north, the crimson, cliff-carved dragon-empire of <strong>Ziramat</strong> to the south. Three proud powers, and between them, ringed by all their landings, <strong>Adamantis</strong>: a vast, unexplored island that bleeds raw Aether. Everyone wants what the Isle holds. No one yet understands what it is.",
]

WHO = [
    "You are <strong>venturers</strong>, sent west by the Empire's hunger into waters no chart describes and onto a shore that does not want you. You will map the unmappable, treat with peoples your masters mean to conquer, and reach for a power your masters do not comprehend.",
    "The Empire's agenda is plain enough: <em>learn everything, claim everything, divide every rival who might stand in the way.</em> Whether you serve that agenda, subvert it, or merely survive it is yours to decide.",
]

ATLAS_CAPTION = "The Known World, as the Empire's chart-makers have drawn it"

# The Known World, by faction. Each faction has one or more groups; each group is a
# gallery of (image key, name, kind, text). A group name of None means "no sub-heading".
# Image keys map to files in website/build.py (IMAGES); a key without art shows an ornament.
FACTIONS = [
    {
        "id": "empire", "name": "The Armisian Empire", "kicker": "The heartland and its cities",
        "intro": "Armisians are merchants, philosophers, shipwrights and admirals: golden, restless and sure of themselves. Every city keeps one god in one temple, oracles are consulted before anything that matters, and no crew sails without pouring wine into the harbour for Thalassos. Power runs through the twin capital, the fleets and the great trading houses, yet the Empire is a confederation more than a monolith, and its proud city-states pay in prestige as often as in obedience. Since the Awakening, every Armisian child has been raised to believe the horizon is a promise.",
        "groups": [(None, None, [
            ("oa_armis_caen", "Armis&ndash;Caen", "The twin capital",
             "Once two rival cities, now one sprawling lagoon capital: a scatter of islands, spits and reclaimed banks strung across a sheltered bay and ringed by impossibly tall white walls. Armis was the conqueror and Caen the prize; the old boundary between them is a seam of ambition rather than a wall. Two of the first four cities of the Messenian League, it is the Empire's sword and its shipyard, and every road, sea-lane and returning expedition answers here. Anaru is enthroned in old Armis, Eanna in old Caen."),
            ("oa_pattis", "Pattis", "The moving city",
             "The westernmost city of the Empire, and the only one that moves. Ceaseless command of Water and Air carries the whole island-city across the Central Sea; half of it rises in tiers above the surface and half is built beneath the waves, held dry and breathable by the Weave. Most of the great western voyages are launched, crewed and financed from its harbours. A free city: it pays the Empire trade and prestige, but not obedience. Thalassos is its god."),
            ("oa_ezaro", "Ezaro", "City of the Weave",
             "One of the first four cities of the League, at the mouth of the River Kytherion where the highlands meet the sea. Its pale walls and terraces climb straight out of dark rock on both headlands, and a tall beacon on the far bank marks the channel. Where Armis&ndash;Caen's tradition is war and ships and Himilkos's is the written word, Ezaro's is Aetherweaving. Its patron is Terra."),
            ("oa_himilkos", "Himilkos", "City of archives",
             "The fourth city of the League, built vertically into a misted gorge where the Eas and the Setharion meet, its districts joined by high bridges and covered walks. Sacred to Setharis, it is the world's great house of archives, scholarship and the spoken truth, and its oracle is the most reliable in the Empire."),
            ("oa_triverium", "Triverium", "Where three roads meet",
             "Grown rich at the junction of the coastal road, the inland grain route and the old trade path north to the Aldari peninsula. Its temple to Kerdous, the Three Roads House, is deliberately plain outside and kept its wealth within. A city of factors rather than nobles: its old families are trading houses first and everything else second."),
            ("oa_lissipos", "Lissipos", "Kythera's city",
             "A close-knit port on the southeastern coast, its pale houses and colonnades climbing in tiers above a narrow harbour. Its one temple belongs to Kythera, goddess of childbirth, mothers and vengeance. Lissipos is famous for its midwives, for the rolls of every child born under the temple's care, and for the strength of its households and the length of its grudges."),
            ("oa_aelunos", "Aelunos", "The moon's city",
             "Quieter and older-feeling than the bright heartland ports, Aelunos is where people go when the ordinary hours have stopped explaining what is happening to them. Its temple to Aelun is busiest at night and keeps the Dreaming Court, where the troubled and the visited may stay under priestly watch. Madness, here, is treated as a visitation to be interpreted rather than an illness to be cured."),
            ("oa_thespis", "Thespis", "The youngest patron city",
             "The newest god's city, and proud of it. Its sacred centre is a great amphitheatre tiered into a hillside above the sea; the temple proper is a modest workshop backstage, and beneath it the Mask-Vaults hold centuries of ceremonial masks. Here the performance is the rite."),
            ("oa_zergas", "Zergas-by-Azure", "The last port west",
             "A rough, colourful, half-mended town near the northern tip of the Titan's Sword, facing the open ocean. The Dwarves of Athregal built its stone jetty and rock-cut lower quarter first; the Empire won the harbour in the war that began first contact and painted over their stonework, badly. Everything bound past the Sword stops here. Its market carries four languages and news from places no chart shows."),
            ("oa_asimo", "Asimo", "The newer frontier",
             "The Empire's youngest serious foothold on the Titan's Sword, founded within the last generation lower down its western coast, far closer to waters the dragon-folk of Ziramat call their own. Still half-built: timber palisades rising round stone foundations, a harbour dredged faster than it was planned, and the best iron ore within the Empire's reach in the mines behind it."),
        ])],
    },
    {
        "id": "aldari", "name": "The Aldari Kingdoms", "kicker": "Four crowns under one empire",
        "intro": "The Aldari are hill and forest clans who became kingdoms without ever quite ceasing to be clans. They keep the faith of Elda, the land herself, in grove sanctuaries rather than temples; sacred authority passes through the clan-mothers, and a chief who squanders the land may be deposed for it. Kings are acknowledged in the grove, never crowned by priests. They bury their dead in the earth and refuse the Empire's pyres, they count by tens, and every feast still remembers Roderic, the one king who ever ruled them all. Armisians call them barbarians. For five centuries they have been the Empire's subjects on land that was theirs first.",
        "groups": [
            ("Aldar", "The west and the water",
             "The most maritime of the four: a broken western coast of peninsulas, isthmuses and islands, thin-soiled wherever the sea has had its way, with a few rich inland valleys. Every village on its shore can build a boat, and its merchant families run the coasting trade, which is why Armisians who have only met sailors think <em>Aldari</em> means <em>merchant</em>.", [
                ("oa_aldergaard", "Aldergaard", "Aldar's chief city",
                 "The kingdom's main city, walled stone above a sheltered harbour on the western sea. Aldar's power sits on the water, and Aldergaard is where its ships, its trade and its court come together."),
                ("sc_krieghorn", "Krieghorn", "The northern port",
                 "Aldar's port at the mouth of the River Solas, close under the Mountains of Roderic. It does a healthy trade with whatever comes down out of the passes, and keeps a wary eye on it."),
                ("oa_harvel", "Harvel", "A market village",
                 "A village of green fields and stone towers in Aldar's quiet north, with a mayor, a notice board and a share of the crown's stipend."),
                ("sc_thornfield", "Thornfield", "The landward march",
                 "Aldar's landward march on its northern edge, paid for by stipend twice a year and otherwise left to look after itself."),
                ("oa_aldari_town", "Rivellon", "The valley country",
                 "Aldar's river valleys feed the kingdom, Greendail above all. Here the towns are timber and stone along slow water, and the Solas trade carries their grain down to the sea."),
                ("oa_aldari_village", "Greendail", "Hill and farm",
                 "Scattered farmsteads in rolling green hills: the Aldar most Aldari actually live in, a long way from any court."),
                ("oa_old_forest", "The Old Forest", "The deep woods",
                 "The old forests of the north, where the Aldari keep their grove sanctuaries: clearings marked with standing stones or woven branches remade each year, tended by the clan-mothers. The Aldari share these woods with the Elves on terms no Armisian has ever written down properly."),
                ("oa_aldar_ruins", "Ruins in the Mountains", "An older Aldar",
                 "Broken towers on the snowy flanks of the northern ranges, left from the centuries of the Thirteen Kingdoms, when every valley had a king and every king a keep."),
            ]),
            ("Aurelia", "The imperial imitation",
             "The southern kingdom, which looked hardest at the Empire and copied what it saw: coinage, written deed-law, stone harbour works, a household guard drilled in ranks. Its court speaks Armisian at dinner and Aldari at the hunt. It was Aurelia, losing a war against Erbe, that invited the Empire in.", [
                ("oa_lyx", "Lyx", "Aurelia's seat",
                 "The harbour city on the southeastern headland, home first to the Lyxites, taken by Erbe, lost by Erbe to its own breakaway garrison, and named a regional capital by the Empire long before the legions arrived. The most Armisian city that has never quite been Armisian. Its goddess is Elenn&emacr;."),
                ("sc_lyx", "The Aurelian Court", "Armisian at dinner, Aldari at the hunt",
                 "Aurelia is quietly the richest of the four kingdoms, and its client court at Lyx keeps up a polish its neighbours call weakness dressed as sophistication. Aurelia calls it the only realistic reading of the map."),
                ("oa_hoplonesos", "Hoplonesos", "The Isle of Laid-Down Arms",
                 "A small sheer-sided island off the southwestern cape, claimed by no city and taxed by no empire. The legends say that when the gods withdrew, the first demigods came here, hung their weapons in a roofless colonnade, and swore never to take them up again. The weapons are still there. So are their keepers."),
            ]),
            ("Wallia", "The highlands and the passes",
             "A high, cold plateau shut in on every side by mountains, the same walls that kept armies out of the highlands whatever they did to the lowland kingdoms. Wallia holds the mountain line against the tribes beyond the passes, which gives it the peninsula's hardest soldiers and its emptiest treasury. Its clans never much wanted a king. It was the last to yield to the Empire, after years of fighting in its passes.", [
                ("sc_pass", "Wulfsgard", "The northern fortress",
                 "As much fortress as town, deep in the north at the foot of Mount Aonach, facing the tribes beyond the passes. Imperial garrisons now share its walls with Wallian clansmen who remember who held them first."),
                ("oa_north_wallia", "Schilt", "Stone and snow",
                 "A walled hill-city on the snowbound northern edge of the plateau, its towers and bridges built to be held in winter."),
                ("oa_south_wallia", "Cascade Gate", "Wallia's southern gate",
                 "A walled city on the greener southern reaches of the plateau, where the high pastures give way to forest and the road climbs up from the lowland kingdoms. The snowfields stand on the horizon."),
                ("oa_wallian_village", "A Wallian Village", "Highland life",
                 "A cluster of steep-roofed houses on a wooded hill. Wallian villages look after themselves; the clans answer to their own before they answer to anyone else."),
                ("oa_wallian_plateau", "The Wallian Plateau", "The roof of the peninsula",
                 "Open, wind-scoured grassland ringed by snowy ranges: the high cold heart of Wallia, where travel is slow and every pass matters."),
                ("oa_wallgant", "Mount Wallgant", "A peak of the walls",
                 "One of the great snow peaks that wall the plateau in. The Wallians measure their country by its mountains."),
            ]),
            ("Erbe", "The long argument",
             "The eastern kingdom, between Aurelia and the Elven lands, which never forgave Aurelia for taking Lyx and spent two generations insisting the headland was Aldari ground held on a lapsed grant. The Empire settled the question by taking Erbe as well.", [
                ("oa_orierba", "Orierba", "A conquered capital",
                 "Aldari-built, Aldari-named, and a king's seat until the Empire came up the peninsula through Lyx. Now garrisoned and taxed by Armisian governors who treat its older halls as provincial curiosities. It is a sullen, watched city: old Aldari shrines stand half-converted to Armisian cults, and informants are paid well to listen in its taverns. Its imperial patron is Aetheon, god of war."),
                ("oa_telmutos", "The Telmutos Vale", "An Erbian valley",
                 "A wooded valley of Erbe, golden in autumn, in the eastern country that runs toward the Elven lands."),
                ("oa_orierba_river", "The Orierban River Country", "Bridges and walls",
                 "Stone towns of Erbe along the river gorges below the capital, their bridges and gatehouses built by Aldari masons and now kept by imperial tollmen."),
            ]),
        ],
    },
    {
        "id": "anhiseret", "name": "An'Hiseret", "kicker": "The subjugated south",
        "intro": "Older and stranger than Armis, An'Hiseret is a civilisation of the river, the sun and above all the dead. Its faith teaches that death is not an ending but a throne one can hold: god-princes of the Amun line ruled for centuries and its high priests outlived whole dynasties, sustained by a necromantic weave unlike anything the Empire practises. Everything grows along the Seretis, which is a goddess as well as a river. Conquered after the Awakening, the An'Hisereti bow to imperial governors and keep their own rites of the dead.",
        "groups": [(None, None, [
            ("oa_seretis", "The Seretis", "The river of life",
             "The great river that is An'Hiseret's lifeblood: without it, nothing. It runs from somewhere far inland, beyond the empire the Armisians conquered, and there is talk of other, unknown civilisations at its source."),
            ("oa_atir", "Atir", "City of the Death God",
             "The great temple-city of Amun-Atir, the Death God. Its mortuary-temples and judgement-halls are the theological heart of An'Hiseret, where the weighing of souls was codified and the doctrine first taught that death is a throne one can hold."),
            ("oa_xol", "Xol", "Seat of the deathless princes",
             "The temple-city of the prince Xol-amun and the deathless line of Amun. Armisian troops stormed its high sanctum during the conquest; the priesthood still tends it, under the Empire's watch."),
            ("oa_saidz", "Saidz", "A town of the river",
             "A town of the Seretis delta, flat-roofed and white under the sun, older than its conquerors and in no hurry to become anything else."),
            ("oa_atnas", "Atnas", "A town of the river",
             "An An'Hisereti town on the river's banks, where imperial customs-men collect the Empire's due and the old priests collect their own."),
            ("oa_anhiseret_land", "The Land of Pylons", "Temples and obelisks",
             "Pylon-gates and obelisks along the water at dusk: the An'Hiseret every Armisian soldier who served in the south remembers."),
        ])],
    },
    {
        "id": "ziramat", "name": "Ziramat", "kicker": "The crimson coast",
        "intro": "Ziramat is a living theocracy. Its dragon-folk do not merely worship their goddess: Azhda&scaron;ar, the Unwaning Flame, an ancient red dragon, lives among them and rules them, and they reckon themselves her brood. Their faith tells that Tiamat the World-Mother made the world and set five dragons to rule it. Descent, authority and priesthood pass through the female line, the cliff-cities are governed by dragon-blooded matriarchs, and they weave Aether in ways no Armisian scholar can explain. Contact has barely begun: most of what the Empire knows is what its sailors saw from the harbours.",
        "groups": [(None, None, [
            ("oa_zir_coast", "The Crimson Coast", "Where the voyages landed",
             "Red rock, red sand and red-stained terraces running down to a blue sea: the first sight of Ziramat for every Armisian crew that has made the crossing."),
            ("oa_asharhadae", "Asharhadae", "Seat of the Dragon-Queen",
             "A temple-city said to extend out of a tall peak deep in the Red Mountains, where the Dragon-Queen dwells and her Dragonspeakers carry her will across the empire. No Armisian has been there. The road, the traders say, runs through lowland jungle and up vertiginous passes for days."),
            ("oa_elikrys", "Elikrys", "A city of Ziramat",
             "A walled Ziramati city of glazed gates and long causeways over the water, known to the Empire by name and by what could be seen from its harbour."),
            ("oa_hiraks", "Hiraks", "A city of Ziramat",
             "Terraced streets cut into red sandstone cliffs, climbing from the shore to temples near the summit."),
            ("oa_arakses", "Arakses", "A city of Ziramat",
             "A city of stepped towers and falling water, its terraces green with hanging gardens above the desert."),
            ("oa_yaviks", "Yaviks", "A city of Ziramat",
             "A cliff-city of carved stairs and stone dragons, its houses and shrines cut straight into the red rock."),
        ])],
    },
    {
        "id": "elves", "name": "The Elven and Halfling Lands", "kicker": "The elder country",
        "intro": "The Elves are the elder people. They live two or three thousand years and remember first-hand ages humans know only as myth. Their faith is not a family of gods but communion with the Fae, the powers of the Otherworld that touch ours at groves, standing stones and barrows, kept by druids in oral rites bound to place and season. Conquered by the Empire, some Elven cities took its hand and others endure in the old ways. In the high green valleys of the north live the Halflings: a small, quiet folk of farmers and singers who dig their homes into the hillsides, keep songs older than any empire, and have survived by being overlooked.",
        "groups": [(None, None, [
            ("oa_eldion", "Eldion", "The oldest barrow-town",
             "Ancient before the Empire was founded, ringed by the turf-mounded tombs of the elder dead and watched by standing stones that still mark the turning of the year. Where others assimilated, Eldion endured: its people keep the old tongue, the druidic faith, the blue woad marks and the living bond with the Fae, and the Faewilds are said to touch the world here more easily than almost anywhere. It pays its taxes and keeps the imperial peace, and otherwise turns its back on the younger world."),
            ("oa_venagillium", "Venagillium", "The Empire's forge",
             "An Elven city that took the Empire's hand: its colonnades follow Armisian models and its nobles speak court Armisian. The Senate made Kothar, god of fine craft, its patron for the city's famous Elven craftsmanship, and built his temple as a working foundry over the oldest smithing pits; the city's Elves, who had never heard of him, pay it its dues and little else. Much of the fleet's ironwork is made here, under a permanent haze of smoke. To Eldion's druids, Venagillium is a cautionary tale; to Venagillium, Eldion is a museum that mistakes poverty for virtue."),
            ("oa_medessos", "Medessos", "A Halfling vale",
             "A small mountain village in a nested valley of the high green north, ringed by high ground and watered by clean springs, in the country where the Halflings keep their burrow-homes. Its folk are stubborn, self-sufficient and unimpressed by the Empire's golden age, which has never had much reason to reach this high. Travellers pass through on the way to somewhere that matters, and almost no one stays."),
        ])],
    },
    {
        "id": "beyond", "name": "Beyond the Empire", "kicker": "Rivals and the edge of the map",
        "intro": "Past the Titan's Sword the Empire meets peoples it has barely begun to understand. The Dwarves of Athregal are a cold, clan-ruled, seafaring folk of feuding houses, raiders and skalds, hardened by an endless war against the giants of the ice and masters of iron long before anyone else. Out on the western reefs, deserters and exiles are making a free people of their own, and north of the Aldari mountains the goblinoid tribes of the Wildlands answer to no one.",
        "groups": [(None, None, [
            ("oa_athregal", "Athregal", "Realm of the Dwarven clans",
             "A cold, clan-ruled realm north of the Azurian Ocean, running up into the glaciers where the Dwarves wage an endless war against the giants of the ice. Athregal forged iron and steel while the rest of the world still cast bronze, which is the reason the Empire courts it at all."),
            ("oa_warchief", "The Iron Gates", "Dwarven strongholds",
             "Athregali halls are cut into the mountains behind great carved gates. The few Armisian envoys who have seen them came back talking about the forges."),
            ("oa_adamantis", "Adamantis", "The contested isle",
             "A large, dangerous, unexplored island in the western waters, where the reaches of all three powers overlap. To Armis it is <em>Adamantis</em>, the Untamed; to Athregal <em>Rei&eth;rey</em>, the Wrath-Isle; to Ziramat <em>Ti&acirc;mtu</em>, after the World-Mother of dragons. All three have footholds on its shores, and it bleeds raw Aether. None has reached its heart."),
            ("oa_reef", "Borkum Reef", "Haven of the cast-off",
             "A maze of low islets, hidden channels and drowned wrecks two days west of the Titan's Sword, astride the sea-lanes the western voyages depend on. Deserters, exiles, smugglers and escaped bondsmen have made it a haven, and the Reef-Born are becoming a power."),
            ("oa_wildlands", "The Wildlands", "Beyond the Mountains of Roderic",
             "The cold, empty country north of Wallia: highland, peat bog and tundra, then a second mountain wall. The tribes who live there are goblinoids, and the land is as dangerous as they are. Only two high passes lead south."),
        ])],
    },
]

# Neutral/contested frontiers on the Old Armis hub (do not belong to a single culture)
FRONTIERS = [
    ("oa_adamantis", "Adamantis", "The contested isle",
     "A large, dangerous, unexplored island in the western waters, where the reaches of all three powers overlap. To Armis it is <em>Adamantis</em>, the Untamed; to Athregal <em>Rei&eth;rey</em>, the Wrath-Isle; to Ziramat <em>Ti&acirc;mtu</em>, after the World-Mother of dragons. All three have footholds on its shores, and it bleeds raw Aether. None has reached its heart."),
    ("oa_reef", "Borkum Reef", "Haven of the cast-off",
     "A maze of low islets, hidden channels and drowned wrecks two days west of the Titan's Sword, astride the sea-lanes the western voyages depend on. Deserters, exiles, smugglers and escaped bondsmen have made it a haven, and the Reef-Born are becoming a power."),
    ("oa_wildlands", "The Wildlands", "Beyond the Mountains of Roderic",
     "The cold, empty country north of Wallia: highland, peat bog and tundra, then a second mountain wall. The tribes who live there are goblinoids, and the land is as dangerous as they are. Only two high passes lead south."),
]

# (image key or None, name, subtitle, text, culture page href)
PEOPLES = [
    ("oa_rhetor", "Armisians", "Children of the Empire",
     "Merchants, philosophers, shipwrights and admirals of a confederation more than a monolith: an imperial core ringed by proud, half-independent city-states, each with a god of its own. Restless, brilliant and certain that the horizon is a promise.",
     "oa-armis.html"),
    ("oa_anhiseret_people", "An'Hisereti", "The old south",
     "A conquered people who were ancient when Armis was a fishing town. They bow to the Empire's governors and keep their own rites of the dead, and they remember the centuries when their god-princes did not die.",
     "oa-anhiseret.html"),
    ("oa_aldari", "The Aldari", "People of the grove",
     "Hill and forest clans of the northwestern peninsula, who kept the faith of Elda under their clan-mothers long before Armis existed. Armisians call them barbarians. Every Aldari alive can name the year their family stopped being free.",
     "oa-aldari.html"),
    ("oa_elves", "The Elves", "The elder people",
     "A conquered people, assimilated into a younger empire, who live two or three thousand years. Humans call them deathless. They tend monuments older than their own memory and remember first-hand ages that Armisians know only as myth.",
     "oa-elves.html"),
    ("oa_halflings", "The Halflings", "The quiet hill-folk",
     "Small, stubborn farmers and singers of the high green valleys around Medessos, who dig their homes into the hillsides and keep songs older than any empire. They are the oldest neighbours of the Fae, and they have survived by being too quiet and too remote for Armis to bother conquering.",
     "oa-elves.html#halflings"),
    ("oa_orcenfolk", "Orcenfolk", "Horse-lords of the Eastern Steppes",
     "Nomad riders and mounted archers of the vast grass plains east of the heartland, worshipping the Endless Sky and moving with their herds and felt tents. Divided, they trade horses and eastern wares at imperial gates; united under a Great Kha, they are the frontier the Empire buys off and calls it gifts.",
     "oa-steppes.html"),
    ("oa_dwarf", "Dwarves of Athregal", "The newest neighbours",
     "Iron-masters from across the ocean. First contact at Zergas began as a war and became an uneasy trade; small Dwarven quarters are only now appearing in Pattis and Armis. Their craft is a new luxury, and a new dependency.",
     "oa-athregal.html"),
    ("oa_dragonkin", "Ziramati Dragonkin", "Brood of the Dragon-Queen",
     "Scaled, draconic folk of the crimson deserts, reckoned the lesser kin of the Dragon-Queen they serve. Their society passes authority through the female line, and they weave Aether in ways the Empire's scholars cannot yet account for.",
     "oa-ziramat.html"),
]

WEAVE_INTRO = "Two and a half centuries ago Armisian arcanists learned to command the Weave at full flood, drawing power directly and reliably from the elemental planes. Everything that defines the Empire's height, its fleets, its wealth, its wonders, flows from that single breakthrough."

# (title, text)
WEAVE = [
    ("Wizards and academies",
     "Before the Awakening there were only intuitive weavers: sorcerers, druids and their like. The Awakening produced the first <strong>Wizards</strong> and the first <strong>academies</strong>. Wizardry is the youngest kind of weaving: logical and scientific, unlike the magic of the gods, the Elves or the old traditions."),
    ("Water and Air",
     "Armisian seafaring is command of two planes. <strong>Water</strong> calms the swells, parts the currents and draws ships through the deep. <strong>Air</strong> summons and steers the winds and fills the sails on a dead sea. A planar fleet crosses in weeks what no ship could cross before."),
    ("The weave of the dead",
     "An'Hiseret's power was a different tradition altogether: a necromantic weave that blurred the line between life and death. The Empire broke it, but did not entirely understand it."),
    ("The weave of dragons",
     "The Dragonkin of Ziramat weave in ways no Armisian scholar can explain. What powers their weaving is an open and pressing question in every academy of the Empire."),
]

GODS_INTRO = "Thirteen gods, Three great and Ten lesser, each deeply and uncomfortably human: capable of great kindness and great savagery, driven by vanity, grief, obsession and love. Every city has its god, and the sea-gods loom largest in an empire of ships."

# (name, domain, patron city)
THREE = [
    ("Anaru", "Open sky, mandate, oaths, measure", "Armis"),
    ("Thalassos", "The deep, currents, fortune, sailors' vows", "Pattis"),
    ("Eanna", "Death, the dead, soul-judgment, oaths sworn on death", "Caen"),
]
TEN = [
    ("Aetheon", "War, common soldiers, blood, battle's aftermath", "Orierba"),
    ("Kothar", "Fine craft, jewellery, artisans, the forge", "Venagillium"),
    ("Elenn&emacr;", "Desire, love, beauty, the sea's abundance", "Lyx"),
    ("Kerdous", "Trade, luck, travel, thieves, messages, deception", "Triverium"),
    ("Setharis", "Wisdom, strategy, ideas, writing, scribes", "Himilkos"),
    ("Thespis", "Stories, theatre, myth, memory, the performed lie", "Thespis"),
    ("Kythera", "Childbirth, mothers, children, vengeance", "Lissipos"),
    ("Aelun", "Moon, night, tides, dreams, madness", "Aelunos"),
    ("Terra", "Harvest, earth, seasons, grief, endurance", "Ezaro"),
    ("Korax", "Scavengers, ravens, battlefield aftermath, spies, secrets", "No city: a wayside shrine in every one"),
]

# (title, text)
RITES = [
    ("The Harbour-Libation", "Before casting off, wine and a measure of fresh water are poured into the harbour for Thalassos, and a portion burned for Anaru and Kythera. The captain speaks the ship's name and destination aloud, so the gods know which hull to guard."),
    ("The Reading of Signs", "A voyage's fortune is read before departure: in the flight of harbour-birds, in the entrails of a sacrificed beast, in the behaviour of the sea at the harbour-mouth. A bad omen can delay a fleet for days."),
    ("The Ship's Shrine", "Every vessel carries a small shrine at the stern, tended daily. A ship that loses its shrine is thought cursed, and is hard to crew."),
    ("The Vow", "Crews promise the gods a share of what they bring home, <em>if</em> they return. The harbour-temples of Pattis are rich on vows fulfilled, and haunted by the debts of those who never came back to pay."),
]

# (image key, title, text)
HOOKS = [
    ("oa_adamantis2", "Adamantis", "Break into the interior of the untamed isle, and claim its raw Aether before the rivals do."),
    ("oa_dragon", "The Dragonkin of Ziramat", "Learn the secrets of their strange weaving, and how to turn it against them."),
    ("oa_seretis", "The Source of the Seretis", "Follow An'Hiseret's sacred river inland, to the unknown civilisations at its head."),
    ("oa_warchief", "The Divided Dwarves", "Keep Athregal at war with itself, lest its clans ever unite against the Empire."),
    ("oa_forum", "The Fracture at Home", "Smother the whispers of secession in the halls of Pattis and Armis&ndash;Caen."),
    ("oa_reef", "The Reef-Born", "Deal with the pirates gathering on Borkum Reef, astride the western trade: deserters, exiles and cast-offs becoming a power."),
    ("oa_edges", "The Edges of the Map", "Chart what lies south of Ziramat, and west of the Azure, where no Armisian ship has returned with answers."),
]

# (when, title, text) -- only what a citizen of 4850 AF knows
CHRONICLE = [
    ("Year 0", "The Founding", "Armis conquers the other city-states of the Messenian League and founds the Armisian Kingdom. All years are counted from this one."),
    ("0&ndash;200", "The Kingdom expands", "Armis takes the Lyxite Kingdom to the west, Orierba to the north and the Krean coast to the east, and subjugates its neighbour Caen. The two cities begin their slow merger into one capital."),
    ("c. 500", "The Republic", "After five centuries of kings, the Kingdom becomes a Republic."),
    ("c. 1450", "The Great Eruption", "Mount Alexion, the mountain over Armis&ndash;Caen, explodes. The legends say the gods sent heroes to break the mountain and to teach the first weavers fire and wind, and that the survivors of Krea fled to found a new city on the cliffs."),
    ("c. 1500", "The Empire", "Fifty years after the Eruption, the Republic begins to become an Empire."),
    ("c. 4065", "The Elevation of Lyx", "The Empire names Lyx, seat of the Aldari kingdom of Aurelia, a regional capital in all but name. The kingdom of Erbe has disputed it ever since."),
    ("4312&ndash;4333", "The Conquest of the Aldari", "Losing a war against Erbe, Aurelia invites the Empire in. The legions take the peninsula in twenty-one years: Aurelia submits, Orierba falls, Wallia fights for years in its passes, and Aldar's sea-lanes are the last to yield."),
    ("4600", "The Aetherweave Awakening", "Armisian weavers master the strong-flowing Weave. The first Wizards and academies appear. The golden age begins."),
    ("After 4600", "The Western Voyages", "Planar fleets sail from Pattis across the Azurian Ocean and return with the riches of a new world."),
    ("After 4600", "The Fall of An'Hiseret", "Armed with the Awakening, the Empire subdues the ancient necromantic empire of the southern coasts."),
    ("Living memory", "First Contact", "At Zergas-by-Azure, Armisian and Dwarven colonists clash. The early wars give way to uneasy trade."),
    ("Recent years", "The Crimson Coast", "Armisian voyages reach the desert empire of Ziramat, south of the Azurian Ocean."),
    ("Recent years", "The Scramble for the Isle", "Armis, Athregal and Ziramat all plant footholds on Adamantis and begin the race for its Aether."),
    ("4850", "Now", "The Empire at its height. The sails are full. The horizon is open."),
]

CLOSING = "The sails are full. The horizon is open. <strong>Where will you go first?</strong>"
