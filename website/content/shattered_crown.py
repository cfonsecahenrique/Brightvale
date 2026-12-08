"""The Shattered Crown page content (player-facing).

Written from inside the Aldari Realm in 5107 AF (107 years after the Sack of Armis-Caen):
what a frontier villager or a well-read traveller could know. No GM notes, no secrets of
the Crown, nothing about what the age is heading toward.
Edit freely; build.py reads it. Strings may contain simple inline HTML.
"""

NAME = "The Shattered Crown"
TITLE = "The Shattered Crown"
KICKER = "The Aldari Realm &middot; 5107 AF"
TAGLINE = "The Empire is gone. On the northern frontier, a broken circlet remembers who should rule."

PREMISE = [
    "The Armisian Empire is gone. A century ago the Aldari rose, sacked its capital, and took back their homeland, raising their own realm in the stones of the old imperial city of <strong>Ezaro</strong>. The realm is still young, and the old imperial world has not settled into peace. Across the lands the Empire once held, loyalties are shifting and old claims are being remembered, while far across the sea <strong>Pattis</strong> still calls itself the Empire's only rightful heir, feeding a cold rivalry through envoys, treaties, and contested free cities.",
    "On the northern frontier, the quiet village of <strong>Thornfield</strong> is pulled into a struggle over a lost crown. What begins with a raid and a missing child leads through the <strong>Whispering Woods</strong>, the ruins of the <strong>Old King's keep</strong>, and the story of a broken circlet whose pieces were meant to stay lost.",
    "This is a story about ordinary people caught in the wake of empire: who deserves loyalty, what a kingdom owes its people, and whether an old symbol can unite a land without consuming it.",
]

START = "Your story begins in <strong>Thornfield</strong>, at dusk."

# (image key, name, kind, text)
REALM = [
    ("sc_ezaro", "Ezaro", "Capital of the Aldari Realm",
     "Pale walls and terraces rise straight out of dark rock on both headlands of the River Kytherion, where the highlands come down to the sea. A tall beacon guides ships between the cliffs; above them, six colossal robed women carved as pillars front the high sanctuary, and their gaze seems to follow every ship in the channel. The stonework is imperial. The crown, the rites and the daily life are Aldari."),
    ("sc_himilkos", "Himilkos", "A free city",
     "The old city of archives and oracles, climbing a misted gorge where two rivers meet. Its records and its oracle make it a prize, and both Ezaro and Pattis would like it on their side. Which way it leans is the talk of every court."),
    ("sc_lissipos", "Lissipos", "A free city",
     "A close-knit harbour city sacred to Kythera, goddess of mothers and vengeance. Its priestesses keep the rolls of every child born under the temple's care, and a registry of grievances that has outlived the Empire. Whoever wins Lissipos wins its harbour, and its long memory of names."),
    ("sc_lyx", "Lyx", "The old door",
     "Seat of the old kingdom of Aurelia and once the Empire's regional capital on the peninsula, now a city of the Aldari Realm. Everyone has had a hand on Lyx. Nobody has ever fully closed it."),
]

# (image key, name, kind, text)
FRONTIER = [
    ("sc_thornfield", "Thornfield", "Aldar's landward march",
     "A quiet farming village on the northern edge of the realm, paid for by stipend twice a year and otherwise left to look after itself. Its elder keeps the peace, its notice board keeps the bounties, and everyone knows everyone."),
    ("sc_krieghorn", "Krieghorn", "The northern port",
     "A trading port at the mouth of the River Solas, close under the mountains. It does a healthy trade with whatever comes down out of the passes, and keeps a wary eye on it."),
    ("sc_woods", "The Whispering Woods", "The old forest",
     "The deep forest on the road north of Thornfield. The road runs through it because there is no other way to go."),
    ("sc_mountains", "The Mountains of Roderic", "The edge of the world",
     "The great range that walls off the north and still carries the name of the only king who ever ruled all the Aldari. The tribes beyond the passes still raid when the snow allows. Somewhere in those mountains stand the ruins of his keep."),
    ("sc_pass", "Wulfsgard", "The fortress in the passes",
     "As much fortress as town, deep in the highlands at the foot of Mount Aonach. Here Hazi Winter Falcon refused the Empire's recall and broke its skyships, and the Aldari rising began."),
    ("sc_alder", "Alder", "The crowning grove",
     "The grove-town in the high hills that gave the Aldari their name. It belongs to no lord. Kings were acknowledged here, in the grove, by the clan-mothers, and the old Aldari still say authority is acknowledged rather than taken."),
]

LEGEND = [
    "<strong>Roderic</strong> united the Aldari tribes when the horde came over the northern range, threw it back through the passes, and was acknowledged in the grove at Alder as the first King of all the Aldari.",
    "He went bad. A civil war followed. A hero killed him, the kingdom broke into pieces, and the Crown was shattered so that no single successor could ever wear it.",
    "Ever since, there has been a prophecy, vague enough to be useful and old enough to be respectable, that the Aldari will one day be reunited under one king. It is quoted at feasts. It has started wars and settled none.",
]

# (numeral, title, text) -- history as the Aldari tell it
HISTORY = [
    ("I", "The Tribes",
     "Before any of it, the Aldari were clans of hill, forest and river valley, with a grove-town called Alder at their heart. They kept the faith of Elda under their clan-mothers and shared the northern forests with the Elves. They had no capital, no coinage, and no reason to want either."),
    ("II", "The One Crown",
     "Roderic united the clans against the horde from the north, and for one lifetime the peninsula was one kingdom. Then his own nobles rose against him, he was killed, and his crown was broken."),
    ("III", "The Thirteen Kingdoms",
     "The realm came apart into dozens of jarldoms, which over generations became the legendary Thirteen Kingdoms, and through marriages, murders, sieges and unions were ground down to four. One, the Lost Kingdom of Ulm, was overrun by the goblinoids of the north, and its lands became the Wildlands."),
    ("IV", "The Four Kingdoms",
     "<strong>Aldar</strong> of the western coasts and the Solas trade. <strong>Aurelia</strong>, rich and imperial in its manners, at Lyx. <strong>Wallia</strong>, the cold highland plateau that held the passes. <strong>Erbe</strong>, at Orierba, which never forgave Aurelia for taking Lyx. Each believed the peninsula was owed a single crown again. Each had a different idea of who should wear it."),
    ("V", "The Conquest by Invitation",
     "Losing a war against Erbe, Aurelia invited the Empire in for ships. The Empire came, and stayed. In twenty-one years it held the whole peninsula; Wallia fought longest, in its passes."),
    ("VI", "The Deathless Lords",
     "In its last century the Empire was ruled by lords who did not age, and the Aldari provinces paid for their glory first, in tribute and in conscripts. The common soldier still grew old and died. His lords did not."),
    ("VII", "The Sundering",
     "At Wulfsgard, Hazi Winter Falcon refused the Empire's recall and broke its skyship assault. While the Empire tore itself apart in its own civil war, Aldari armies and the Winter Horde came down from the plateau and sacked Armis&ndash;Caen."),
    ("VIII", "The Founding of the Realm",
     "The Aldari took Ezaro and made it their capital. Pattis, across the sea, declared itself the Empire's only legitimate heir, and has never withdrawn the claim."),
    ("IX", "The Young Realm",
     "A century of wary rebuilding has followed, the Aldari Realm in Ezaro on one side and Pattis across the sea on the other. Neither power is ready for open war; instead, both court the old free cities and measure each other through envoys, trade, and quiet pressure."),
    ("X", "Now &middot; 5107 AF",
     "A hundred and seven years after the Sack of Armis&ndash;Caen, the cold war with Pattis is still brewing through international politics. The free cities are being asked to choose, old claims are being dusted off, and on the northern frontier the story of the Old King's crown is about to matter again."),
]

FAITH_INTRO = "The Aldari keep no marble temples. Their faith is practised in grove sanctuaries, spoken in verse, and kept by clan-mothers who hold the old ways."

# (title, text)
FAITH = [
    ("Elda", "The Elder, the land herself given presence. Every clan holds its land on loan from her, never in ownership, and a chief who squanders the land may be deposed for it."),
    ("The Clan-Mothers", "Sacred authority passes through the clan-mothers. Kings are not crowned by priests: they are acknowledged in the grove, or they are not acknowledged at all."),
    ("The Turning Year", "Four great feasts mark Elda's passage through the seasons: planting, midsummer, harvest, and the long dark."),
    ("The Dead in the Earth", "The dead go into the earth, into Elda's keeping, and the honoured dead are not gone. The Aldari refuse the old imperial pyres, which would scatter the dead out of her care."),
]

# (title, posted by, text)
NOTICES = [
    ("The Ancient Mine", "Mayor Alvaric Reeve of Harvel",
     "Wanted: an accurate map of the old workings in the hills. The bounty pays for the map, not for clearing anything."),
    ("The Old Barrow", "Thornfield's board",
     "Something has moved into the old barrow. The notice does not say what, because nobody knows."),
    ("The Road Bandits", "Both boards: Harvel pays, Thornfield posts",
     "Bandits are working the road between Harvel and Thornfield. Both villages want it safe again."),
    ("The Wizard's Cache", "Mayor Alvaric Reeve of Harvel",
     "A Krieghorn antiquarian offers good coin for proof that an old wizard's cache exists, and for whatever can be brought out of it. The mayor does not particularly believe it."),
]

CLOSING = "The Crown was broken so that no one could ever wear it again. <strong>Its story is not over.</strong>"
