"""Old Armis page content (player-facing).

Everything here is what a person living in 4850 AF could know. Nothing after the
campaign present, no GM notes, no word of how the age ends. Edit freely; build.py reads it.
Strings may contain simple inline HTML (<em>, <strong>).
"""

NAME = "Old Armis"
TITLE = "An Age of Azure and Gold"
KICKER = "The 4850th year since the Founding"
ROMAN = "MMMMDCCCL"
TAGLINE = "The Armisian Empire at its zenith: sea-lanes, aetherweavers, and an island that fights back."

PREMISE = [
    "It is the <strong>4850th year since the Founding</strong>, and the world has never been brighter.",
    "From the white harbours of the <strong>Central Sea</strong>, the banners of <strong>Armis</strong> fly over the greatest civilisation the world has ever known: a culture of merchants, philosophers, explorers and shipwrights, golden and restless and sure of itself. Every year, fleets sail out past the horizon and return laden with the marvels of distant shores: strange beasts, stranger artefacts, and riches enough to make poets of accountants. The twin capital of <strong>Armis&ndash;Caen</strong> glitters. The wandering island-city of <strong>Pattis</strong>, half above the waves and half beneath them, drifts the western waters under a sky it commands.",
    "Two and a half centuries ago, the Empire's arcanists achieved the <strong>Aetherweave Awakening</strong>: mastery over the deep, strong currents of planar magic. With command of the <strong>Water and Air</strong>, Armisian ships made a highway of the impassable ocean; with that same power, the Empire broke the ancient deathless realm of <strong>An'Hiseret</strong>, whose god-princes had ruled the southern coasts for centuries. The Awakening did not merely enrich the Empire. It made it certain that the world was <em>theirs to take</em>.",
    "And so they are taking it. Beyond the great landmass of the <strong>Titan's Sword</strong> lies the open <strong>Azurian Ocean</strong>, and across it the edges of the map are filling fast: the warlike Dwarven clans of <strong>Athregal</strong> to the north, the crimson, cliff-carved dragon-empire of <strong>Ziramat</strong> to the south. Three proud powers, and between them, ringed by all their landings, <strong>Adamantis</strong>: a vast, unexplored island that bleeds raw Aether and <em>fights back</em>. Everyone wants what the Isle holds. No one yet understands what it is.",
]

WHO = [
    "You are <strong>venturers</strong>, sent west by the Empire's hunger into waters no chart describes and onto a shore that does not want you. You will map the unmappable, treat with peoples your masters mean to conquer, and reach for a power your masters do not comprehend.",
    "The Empire's agenda is plain enough: <em>learn everything, claim everything, divide every rival who might stand in the way.</em> Whether you serve that agenda, subvert it, or merely survive it is yours to decide.",
]

ATLAS_CAPTION = "The Known World, as the Empire's chart-makers have drawn it"

# (image key, name, where, text)
PLACES = [
    ("oa_armis_caen", "Armis&ndash;Caen", "The twin capital",
     "Once two rival cities, now one sprawling lagoon capital of islands, spits and reclaimed banks, ringed by impossibly tall white walls. Armis was the conqueror and Caen the prize; the old boundary between them is a seam of ambition rather than a wall. All roads, all sea-lanes and all returning expeditions answer here. Anaru is enthroned in old Armis, Eanna in old Caen."),
    ("oa_pattis", "Pattis", "The moving city",
     "The westernmost city of the Empire, and the only one that moves. Half of it rises in tiers above the sea and half is built beneath the waves, held dry and breathable by planar mastery. Most of the great western voyages are launched, crewed and financed from its harbours. A free city: it pays the Empire trade and prestige, but not obedience."),
    ("oa_himilkos", "Himilkos", "City of archives",
     "An inland city at the meeting of two rivers, climbing both sides of a misted gorge on bridges and colonnades. One of the first four cities of the Messenian League, sacred to Setharis, and the world's great house of archives, scholarship and the spoken truth. Its oracle is the most reliable in the Empire."),
    ("oa_lissipos", "Lissipos", "Kythera's city",
     "A close-knit city of pale stone stacked above a narrow harbour on the southeastern coast. Its one temple belongs to Kythera, goddess of childbirth, mothers and vengeance. It is famous for its midwives, for the permanent rolls of every child born under the temple's care, and for the long memory of its households."),
    ("oa_lyx", "Lyx", "Door to the Aldari",
     "The harbour city on the southeastern headland of the Aldari peninsula, seat of the client kingdom of Aurelia, and the most Armisian city that has never quite been Armisian. Lyxites, Aldari and the Empire have all had a hand on it. Nobody has ever fully closed it."),
    ("oa_anhiseret", "An'Hiseret", "The subjugated south",
     "The ancient empire of the southern coasts, older and stranger than Armis, brought to heel only after the Awakening. Its power rested on a necromantic weave: god-princes ruled for hundreds of years and its priests outlived whole dynasties. Death, in An'Hiseret, was a station one could hold. Its life is the great river Seretis."),
    ("oa_zergas", "Zergas-by-Azure", "The last port west",
     "A rough, colourful, half-mended town near the tip of the Titan's Sword, facing the open ocean. The Dwarves of Athregal built its stone jetty first; the Empire won the harbour in the war that began first contact, and painted over their stonework, badly. Its market carries four languages and news from places no chart shows."),
    ("oa_athregal", "Athregal", "Realm of the Dwarven clans",
     "A cold, clan-ruled realm north of the Azurian Ocean, running up into the glaciers where the Dwarves wage an endless war against the giants of the ice. Athregal forged iron and steel while the rest of the world still cast bronze, which is the reason the Empire courts it at all."),
    ("oa_ziramat", "Ziramat", "The crimson coast",
     "A desert empire of cliff-carved cities on a great bay south of the Azurian Ocean, only just discovered. It is ruled by Azhda&scaron;ar, the Unwaning Flame, an ancient red dragon worshipped as a living goddess, and governed through the female line by dragon-blooded matriarchs. Contact has barely begun."),
    ("oa_adamantis", "Adamantis", "The isle that fights back",
     "A large, dangerous, unexplored island in the western waters, where the reaches of all three powers overlap. Each names it in its own tongue: to Armis it is <em>Adamantis</em>, the Untamed; to Athregal <em>Rei&eth;rey</em>, the Wrath-Isle; to Ziramat <em>Ti&acirc;mtu</em>, after the World-Mother of dragons. All three have footholds on its shores. None has reached its heart."),
]

# (image key or None, name, subtitle, text)
PEOPLES = [
    ("oa_rhetor", "Armisians", "Children of the Empire",
     "Merchants, philosophers, shipwrights and admirals of a confederation more than a monolith: an imperial core ringed by proud, half-independent city-states, each with a god of its own. Restless, brilliant and certain that the horizon is a promise."),
    ("oa_anhiseret_people", "An'Hisereti", "The old south",
     "A conquered people who were ancient when Armis was a fishing town. They bow to the Empire's governors and keep their own rites of the dead, and they remember the centuries when their god-princes did not die."),
    ("oa_aldari", "The Aldari", "People of the grove",
     "Hill and forest clans of the northwestern peninsula, who kept the faith of Elda under their clan-mothers long before Armis existed. Armisians call them barbarians. Every Aldari alive can name the year their family stopped being free."),
    ("oa_elves", "The Elves", "The elder people",
     "A conquered people, assimilated into a younger empire, who live two or three thousand years. Humans call them deathless. They tend monuments older than their own memory and remember first-hand ages that Armisians know only as myth."),
    ("oa_dwarf", "Dwarves of Athregal", "The newest neighbours",
     "Iron-masters from across the ocean. First contact at Zergas began as a war and became an uneasy trade; small Dwarven quarters are only now appearing in Pattis and Armis. Their craft is a new luxury, and a new dependency."),
    ("oa_dragonkin", "Ziramati Dragonkin", "Brood of the Dragon-Queen",
     "Scaled, draconic folk of the crimson deserts, reckoned the lesser kin of the Dragon-Queen they serve. Their society passes authority through the female line, and they weave Aether in ways the Empire's scholars cannot yet account for."),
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
    ("Anaru", "Sky, thunder, kings, oaths", "Armis"),
    ("Thalassos", "Sea, storms, sailors, voyaging", "Pattis"),
    ("Eanna", "Death, the dead, soul-judgment, oaths sworn on death", "Caen"),
]
TEN = [
    ("Aetheon", "War, common soldiers, blood, battle's aftermath", "Orierba"),
    ("Hevrek", "Forge, craft, fire, Aetherweaving", "Venagillium"),
    ("Elenn&emacr;", "Desire, love, beauty, the sea's abundance", "Lyx"),
    ("Kalvris", "Trade, luck, travel, thieves, messages, deception", "Triverium"),
    ("Setharis", "Wisdom, strategy, ideas, writing, scribes", "Himilkos"),
    ("Thespis", "Stories, theatre, myth, memory, the performed lie", "Thespis"),
    ("Kythera", "Childbirth, mothers, children, vengeance", "Lissipos"),
    ("Aelun", "Moon, night, tides, dreams, madness", "Aelunos"),
    ("Terra", "Harvest, earth, seasons, grief, endurance", "Ezaro"),
    ("Rethis", "Scavengers, ravens, battlefield aftermath, spies, secrets", "No city: a wayside shrine in every one"),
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
    ("oa_adamantis2", "Adamantis", "Break into the interior of the island that fights back, and claim its raw Aether before the rivals do."),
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
