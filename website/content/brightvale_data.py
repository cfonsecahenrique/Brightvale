"""Brightvale page data (player-facing). Edit freely; website/build.py reads this.
Seeded from the old WestmarchesWebsite/_build/build.py."""

ANCESTRIES = [('humankind',
  'Humankind',
  'Heirs of the Armisian Empire',
  'Short-lived, ambitious, obsessed with lineage. The most numerous people in the Vale, carriers of the '
  "Empire's architecture, law, and habit of organizing everything into Houses.",
  'Their magic, before the Elves taught them otherwise, was pure conviction — fire because you needed fire '
  "enough that reality provided it. The Dawnfather's Beacon is the supreme example. Modern human mages use "
  'the Arcanum, a borrowed and adapted Elven framework.',
  'Kaleb · Florian · Lucien · Petyr · Matthias · Reinhardt · Narcissa · Liana · Lilianne · Wyll · Azi · '
  'Nayar · Thalia · Shadia · Neera'),
 ('elves',
  'Elves',
  'Children of the Severed Threshold',
  'Long-lived, precise, and still mourning the Faewilds. Four centuries on, the wound is unresolved. Three '
  'philosophical paths fracture them: the Seekers, who would restore the connection; the Scholars, who would '
  'solve the Apostasy first; and the Urban Elves, who have made peace with neither.',
  'Their tradition is Formulaic — a spell as the inevitable conclusion of correct reasoning. The hazard is '
  "the Arcane Lock: a perfectly consistent framework that one's own mind has ruled out the next step from. "
  'Aeldenbarrow, half-concealed by glamours, remains their cultural heart.',
  'Cillian · Ciara · Eira · Maeve · Aodhán · Faolan · Fíadh · Elowen · Enriel · Cirdan · Hwynfer · Taliesin'),
 ('dwarvenkind',
  'Dwarvenkind',
  'Rune-Keepers from the Great Sea',
  'They arrived on the Armisian coastline less than a century before the Apostasy — recent enough that the '
  'first generation had made the crossing themselves. They knew where home was. The march north severed them '
  'from every coast. Brightvale is landlocked, and the Dwarves have not forgotten that.',
  "Hvergi's three ruling clans: Clan Brumdain reads the deep rock and drives the search for a passage "
  'northeast; Clan Hjalrim forges the finest blades in Brightvale — crystal-shard steel that glows in the '
  "Umbra and burns what it touches; Clan Sigr manages the crystal trade that feeds the Academy's "
  'Lumen-craft. The prophecy of Heimsfar — the Homeward Voyage — holds them all: one day they will reach '
  'open water, build ships, and return.',
  'Storvald · Hjalrim · Merlos · Brumdain · Dain · Thormor · Tyr · Gyrid · Brigitte · Dyanna · Freyr · Eivor '
  '· Sigr'),
 ('halflings',
  'Halflings',
  'Guardians of Hearth and Field',
  'Agrarian, communal, tending the Hearthlands and the stories that keep them fertile. They blend practical '
  'farming with ritual storytelling they believe keeps the lingering Fae woven into the soil. The harvests '
  'do not entirely make sense without it.',
  'Like Elves, they retain a Fae-adjacent connection to the natural world. They are not political the way '
  'Humans and Dwarves are political. They tend joy as maintenance, not luxury — work that requires active '
  'hands, especially in dark times.',
  'Rosie · Bramble · Tobias · Merric · Calla · Fen · Aldric · Petal · Oswin · Brix'),
 ('orcenfolk',
  'Orcenfolk',
  'The Nomadic Senshi',
  "Martial artists and horse-stewards, carriers of the Verse of the Blade. The Vale's surviving horse "
  "bloodlines pass through their hands. Through House Kaze, they own the Vale's fastest communication "
  'network. Outside Medsen, their clans hold significant autonomy.',
  'The Verse of the Blade — the dominant philosophy among Slayers — is theirs. Combat as craft, craft as '
  'identity. A warrior who fights without soul is no better than the things in the Wastes.',
  'Musha · Ryuujin · Orochi · Kasai · Kenshi · Haru · Rin · Hana · Hama · Goro · Goryo · Sakae · Nari · Jin '
  '· Nantai'),
 ('infernis',
  'Infernis',
  'The Shard-Kin',
  'Children of desperate Apostasy-era pacts, marked in blood and skin. The Infernis did not exist before the '
  'cataclysm. They are its inheritance — the consequence of bargains struck in the worst hours of the '
  'collapse.',
  'Red-skinned Infernis descend from diabolical pacts: order, contracts, hierarchy. Gray and blue-skinned '
  'Infernis descend from demonic pacts: raw power, primal resonance, the chaos of those final hours. House '
  'Lugner carries the latter most prominently — and considers it a feature.',
  'Standard human names are common; Caretaker-devoted Infernis often adopt Latinate names: Dante · Maximus · '
  'Beatrice · Gabriel · Vergil · Lucia · Augustus · Cassius · Sylvia · Orpheus')]

COMMUNITIES = [('Highborne',
  'Noble House circles in Medsen — ballrooms, inheritance politics, the weight of a family name.'),
 ('Loreborne', "Aurore's Peak among Academy scholars, or a family of archivists and chroniclers."),
 ('Orderborne',
  'Within the structure of the Emberguard, the Caretakers, or another institutional framework.'),
 ('Ridgeborne', 'Mountain edges — Hvergi, the mining camps, or remote plateau settlements.'),
 ('Slyborne',
  'A Slyborne character may have grown up in a group that operates outside of the law, including all manner '
  'of criminals, grifters and con artists.'),
 ('Underborne', "Medsen's lower districts, its tunnels, its underside — places people don't talk about."),
 ('Wanderborne',
  'Moved between settlements — Orcish relay riders, traveling merchants, displaced families that never quite '
  'settled.'),
 ('Wildborne',
  "Outside the walls: Aeldenbarrow's druidic enclaves, the Hearthlands' outer edges, where the Beacon's "
  'light barely reaches.')]

STANDINGS = [('None',
  'No Noble Affiliation',
  'Most Venturers. Common-born, guild-raised, or simply from families that never had titles to lose. You owe '
  'nothing to anyone except the guild that trained you. The most dangerous position — no patron, no safety '
  'net — and in some ways, the most free.'),
 ('Minor',
  'Minor or Unknown Nobility',
  'A small estate, a rural title, a name that once meant something three generations ago. You are noble in '
  'the legal sense but not in any way that opens doors in Medsen. Your claim is real but quiet, and you may '
  'be the only person who cares about it.'),
 ('Recent',
  'A Recent House',
  'Your family was elevated <em>after</em> the Apostasy — for services rendered, debts called in, or '
  'strategic marriages. Houses Ashwood, Drevorn, Kaze, Ravenna, and Thalum are respected, but the Old Houses '
  'never let them forget the difference.'),
 ('Old',
  'An Old House',
  'Your lineage predates the end of the world. Houses Aerincorvus, Aurelian, Iyengar, Kaewdyn, Lugner, and '
  'Von Zoltraak carry the weight of Armisian legacy. You were born into expectation, obligation, and a name '
  "people recognize. Whether that's a gift or a cage depends on you.")]

OLD_HOUSES = [('Aerincorvus',
  'Between two worlds, we are the door.',
  'Crow on silver ivy. Half-Elven lineage, deep ties to druidic communities and Fae researchers. Their '
  'defining project is the <strong>Concordance</strong> — a living archive of folk magic, Fae-contact '
  'records, and druidic practice, housed in Aeldenbarrow. It is the largest such repository in the known '
  'world. The Aetherweaver Academy classifies it as folklore. The Council regards it with polite '
  'indifference. Aerincorvus regards those opinions as data points, and keeps documenting. They believe the '
  'Faewilds were sealed, not destroyed, and they are quietly gathering the evidence to prove it.',
  'Elven heritage · druidic connections · Faewilds research · long-game scholars'),
 ('Aurelian',
  'We remember the sky.',
  "Golden eagle above a half-submerged sun. Former agricultural nobility. Manage the Vale's seed vaults and "
  'experimental greenhouses, cultivating crops to thrive under Beacon-light. Reliable conservative votes. '
  'Genuinely optimistic — occasionally easy to exploit.',
  'Religious conviction · agrarian background · grief for the lost world'),
 ('Iyengar',
  'In every tongue, one word: endure.',
  'Crossed blade and quill over an open fist. Half-orc lineage — descended from an ancient marriage with an '
  "Orcish Prince. Brightvale's neutral arbitrators. Their Paladins draw power from personal ideals, not "
  'divine light — which the Caretakers find quietly offensive.',
  'Diplomatic · legal · Orcish heritage · Paladins of conviction'),
 ('Kaewdyn',
  'The blood remembers what the mind forgets.',
  "Silver lion holding a pale dragon's scale. Carries draconic resonance from a union with extinct House "
  "Rjioha. Their Ashen-Heirs sense the Umbra's resonance directly — a gift with a heavy psychological toll. "
  'Mandatory Emberguard service before any leadership claim.',
  'Draconic heritage · martial · innate Umbra-sense'),
 ('Lugner',
  'Truth is buried. We dig.',
  "A lidded eye over a burning candle. Magisters and deep-weave scholars. Their ancestral matriarch's pact "
  'with a Void-Binder produced the Azure Stain — many Lugners are Infernis with gray-blue skin and dark '
  'horns. Funds the Old Magic faction at the Academy.',
  'Infernis · scholarly · pre-Apostasy magical history'),
 ('Von Zoltraak',
  'The old lamp lit the road to the cliff. We build a new one.',
  'Flame in an open hand. Unsentimental about Armisian lineage. Old Magic failed; the Apostasy proves it. '
  'Funds Progressive Aetherweaving. Their strategist Drago was sacrificed to the Beacon by Queen Wendreda '
  'after the Brightblood War — a portrait hangs in the Crucible, facing the door.',
  'Progressive mages · engineers · practical survival over reverence')]

RECENT_HOUSES = [('Ashwood',
  'The grove outlasts the storm.',
  'A great oak with extending roots. Elevated from foresters who defended the wilderness after the Apostasy. '
  'Supplies the Lumen-infused wood the Academy depends on. Three Council cycles spent fighting for a '
  'permanent Forested Reserve. The trees, at least, are patient.',
  'Rangers · druids · roots in the common people · conservation'),
 ('Drevorn',
  'What is held cannot be taken.',
  "Closed fist gripping scales. Out-logisticed the old elite during the Apostasy. Half the Vale's "
  'aristocracy owes them money. Patriarch Corvin Drevorn intends to secure a permanent Council seat in his '
  'lifetime, and has twenty years of favors to spend.',
  "Merchants · information brokers · Medsen's political underworld"),
 ('Kaze',
  '(none recorded)',
  'Predominantly Orcenfolk. Rose to nobility through an absolute monopoly on speed — the horse messenger '
  'relay. Emberfort to Medsen in under four hours. They know exactly what indispensability is worth.',
  'Orcish characters · messengers · spies · transportation'),
 ('Ravenna',
  'Every road leads somewhere. We know where.',
  'Crow in flight over a forked road. Couriers and intelligence both. No one lies in a Ravenna post; their '
  'clerks recognize inconsistencies. Quiet ambition: become a state-funded, Council-protected intelligence '
  'body.',
  'Rogues · information traders · scouts · shadowy connections'),
 ('Thalum',
  'The mountain holds. So shall we.',
  "Pickaxe and mason's level crossed. Built Brightvale before the Apostasy — literally. Engineering corps "
  "designed the plateau's walls. Permanently frustrated by politicians who defer maintenance until "
  'structures fail.',
  'Engineers · soldiers · working-class Medsen · little patience for theater')]

DWARVEN_CLANS = [('Stiórmund',
  'The seam runs where the seam runs. Follow it.',
  'The eldest family and the deepest miners. Their patriarch Elder Storvald is driving a secret northeastern '
  'tunnel he believes is the first step of Heimsfar. What has silenced any doubt is wealth: the tunnel keeps '
  'breaking into ore veins whose mining rights all remain with Stiórmund. They are the richest they have '
  'been in living memory, and Storvald has not yet been wrong.',
  'Strong family values · the long game · geological expertise · characters who follow a leader on faith and '
  'results'),
 ('Hjalrim',
  'The gate holds, or nothing does.',
  'Warriors, gatekeepers, and the finest weaponsmiths in Brightvale. Their crystal-shard blades — roughly '
  'one hundred in existence, each named and tracked — have become so sought after that the clan recently '
  'began selling them for the first time. The master smiths say the work cannot be scaled. Elder Gyrid '
  'disagrees. The argument is unresolved. When a blade goes missing from their records, Hjalrim sends '
  'dedicated hunter-investigators to retrieve it — wherever that takes them.',
  'Warriors · weaponsmiths · proud craftspeople · blade hunters · internal conflict between tradition and '
  'ambition'),
 ('Sigr',
  'The crystal is worth what someone will pay for it. Know who is paying.',
  'The most outward-facing clan — and the most ambitious. The Sigrs have learned to store Aether in crystal '
  'matrix, turning raw stone into rechargeable magical batteries. They are now in active collaboration with '
  "House Von Zoltraak, House Thalum's engineers, and the Aetherweaver Academy to build what comes next. "
  'Where Stiórmund follows the rock and Hjalrim perfects the blade, Sigr is asking what the crystal can '
  'actually become.',
  'Aether-gadgetry · artificer-adjacent characters · practical magic · collaboration across factions · the '
  'future of arcane engineering')]

GUILDS = [('caretakers',
  'The Caretakers',
  'Order of the Eternal Hearth',
  'Maintain the Beacon. Without them, the holy fire dims. Without the holy fire, everything else is '
  'academic. They perform the Last Rites that prevent Revenants. They distill light into Lumen-Casks. They '
  "run the Vale's most extensive charity network. They ask only that you not question what they do behind "
  'closed doors.',
  'High Caretaker Kaelen · The Dawnfather Temple, Medsen'),
 ('emberguard',
  'The Emberguard',
  'Shield of the Vale',
  "The Vale's military and police. Border defense, civil order, first response when something comes down "
  'from the mountains. Their tactical doctrine is the Chain of Flame — overlapping defensive auras that '
  'create a temporary pocket of Beacon-adjacent protection in the field. The Ashen Oath leaves a silvery '
  'Embermark on the forearm.',
  'Lord Commander Varis Lugner · Emberfort'),
 ('slayers',
  'The Slayers',
  'Elite of the Wastes',
  'Specialists called when soldiers are not enough. They hunt Rotlords, Arch-Revenants, Warp-Nests, and '
  "things that don't yet have names. The Ingress of Ash leaves them no longer entirely human. Admission "
  'requires Venturing into the Wastes and returning with a new piece of knowledge about the Umbra-touched. '
  'Hearsay is not sufficient.',
  'First Slayer Makjar One-Eyed · The Pit, Emberfort'),
 ('explorers',
  "The Explorers' Guild",
  'Trailblazers of the End-Times',
  'Administrative backbone of every expedition into the Wastes. They set the task boards, maintain the '
  'checkpoints, record the maps, and push the Council to be more aggressive about reclaiming what was lost. '
  'The highest mortality rate of any institution in Brightvale, and the warmest hall in the coldest '
  'profession.',
  'Grand Explorer Mira Ravenna · The Guild-Hall, Emberfort'),
 ('aetherweavers',
  'The Aetherweaver Academy',
  'What Was Made Can Be Understood',
  "Carved into the cliffs of Aurore's Peak. Teaches structured arcane magic. Site of the Vale's most "
  'significant ideological war — House Lugner backing the Old Magic faction, House Von Zoltraak backing '
  'Progressive Aetherweaving. Many scholars have simply relocated to the Crucible to avoid the politics.',
  "The Arch-Aetherweavers · Aurore's Peak")]

CLASSES = [('Bard',
  ['explorers', 'slayers', 'caretakers', 'aetherweavers', 'emberguard'],
  'Power flows through expression, persuasion, and the manipulation of narrative. Every guild needs people '
  'who can inspire, coordinate, and communicate under pressure.'),
 ('Druid',
  ['explorers', 'aetherweavers'],
  "A tertiary division of the Academy on paper; in practice, most working Druids end up in the Explorers' "
  'Guild, where their affinity for terrain and living systems is invaluable in the Wastes.'),
 ('Guardian',
  ['explorers', 'slayers', 'caretakers', 'emberguard'],
  "The backbone of any guild that puts bodies in harm's way. The immovable anchor around which a hunting "
  'party pivots.'),
 ('Ranger',
  ['explorers', 'slayers'],
  'Scouts, pathfinders, and wilderness specialists who map the Wastes and maintain the checkpoint network. '
  'Some end up as Slayers — the finest ones do.'),
 ('Rogue',
  ['explorers', 'slayers', 'emberguard'],
  'Infiltration, trap-handling, ruin-delving. No home in the Academy or among the Caretakers — institutions '
  "that value transparency, neither of which is a Rogue's strong suit."),
 ('Seraph',
  ['slayers', 'caretakers', 'emberguard'],
  'Power from conviction and radiant faith. Spiritual home with the Caretakers; practical use as divine '
  'wrath against Umbra-touched horrors with the Slayers.'),
 ('Sorcerer',
  ['caretakers', 'aetherweavers'],
  'Power innate rather than learned, shaped by bloodline or exposure. The Academy both trains and studies '
  'them; the Caretakers employ them where raw luminous energy is needed.'),
 ('Warrior',
  ['explorers', 'slayers', 'caretakers', 'emberguard'],
  'The generalists of violence. Every guild except the Academy counts Warriors in its ranks. The skillset is '
  'universally in demand.'),
 ('Wizard',
  ['caretakers', 'aetherweavers'],
  'Power from study, formulae, and deep arcane principles. The Academy trains them. The Caretakers employ '
  'them for ward maintenance and the rituals around the Beacon.')]

UMBRA_STAGES = [('The Blight',
  'Sickness of the marrow. Skin shedding. Translucency spreading beneath the surface. Withdrawal to clean '
  'air and Beacon light can still halt progression.'),
 ('The Warp',
  'Extra sensory organs bud. Bone-spurs break through skin. Violet ichor replaces blood. Reversal is '
  'possible, but difficult — significant Caretaker intervention.'),
 ('Unnatural Melding',
  'In the deepest Umbra, distinct living things fuse into a single, agonized mass of flesh and shadow. No '
  'recorded reversal exists.')]

PLACES = [('medsen',
  'Medsen',
  "The seat of the Beacon and the Noble Houses. Its spires rise at the plateau's northern end — ballrooms, "
  'inheritance politics, and a light that has not gone out in four hundred years.'),
 ('aetherweavers',
  'Aurore & the Aetherweaver Academy',
  "Carved into the cliffs of Aurore's Peak. The Vale's school of structured arcane magic, and the site of "
  'its deepest ideological war — Old Magic against Progressive Aetherweaving.'),
 ('hvergi',
  'Hvergi',
  'Dwarven stronghold in the eastern peaks. Three ruling clans govern it: Brumdain reads the deep rock, '
  'Hjalrim forges the finest blades in Brightvale — crystal-shard steel that glows in the Umbra and burns '
  "what it touches — and Sigr manages the crystal trade that feeds the Academy's Lumen-craft. All three "
  'carry Heimsfar: the prophecy that one day they will reach open water and sail home.'),
 ('ruin',
  'Aeldenbarrows',
  'The Elven cultural heart, half-concealed by glamours. Neither entirely in this world nor the Faewilds it '
  'once bordered. The Concordance is here — the largest archive of folk magic, druidic practice, and '
  'Fae-contact documentation in the known world, curated by House Aerincorvus. The Academy calls it '
  'folklore. The Council calls it a curiosity.'),
 ('emberfort',
  'Emberfort',
  "The Vale's southern gate and military stronghold. Every expedition into the Wastes begins and ends here. "
  "Home to the Emberguard, the Slayers, and the Explorers' Guild — the last wall between the Enduring and "
  'the dark.'),
 ('hearthlands',
  'The Hearthlands',
  'Halfling farmland in the southwest of the plateau, tended with practical agriculture and ritual '
  'storytelling. The harvests do not entirely make sense without the stories. The Vale eats because of the '
  'Hearthlands.'),
 ('other_villages',
  'Other Villages',
  'Relay posts, mining camps, druidic enclaves, and small communities scattered across the plateau — '
  "settlements that chose not to live in Medsen's shadow, and make do on their own terms.")]

ICONS = {'humankind': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" '
              'cy="7" r="3.5"/><path d="M5 21c1-4.5 4-7 7-7s6 2.5 7 7"/></svg>',
 'elves': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" '
          'cy="9" r="3"/><path d="M8 9l-3-3M16 9l3-3M6 22c1.5-4 4-6 6-6s4.5 2 6 6"/></svg>',
 'dwarvenkind': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle '
                'cx="12" cy="8" r="3"/><path d="M9 11c-1 2-1.5 4-1.5 6h9c0-2-.5-4-1.5-6M10 14l-2 6M14 14l2 '
                '6"/></svg>',
 'halflings': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" '
              'cy="9" r="3"/><path d="M7 21c1-3.5 3-5.5 5-5.5s4 2 5 5.5M9 21l-1 1M15 21l1 1"/></svg>',
 'orcenfolk': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" '
              'cy="9" r="3"/><path d="M8 6L6 4M16 6l2-2M6 21c1-4 3-6 6-6s5 2 6 6"/></svg>',
 'infernis': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="12" '
             'cy="10" r="3"/><path d="M9 8C8 5 6 4 5 4c0 3 1 5 3 6M15 8c1-3 3-4 4-4 0 3-1 5-3 6M6 21c1-4 3-6 '
             '6-6s5 2 6 6"/></svg>',
 'ember': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 3c1.5 '
          '3 5 5 5 9a5 5 0 01-10 0c0-2 1-3 2-4 0 1 1 2 2 2 0-2-1-4 1-7z"/></svg>',
 'umbra': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 3c-2 '
          '4-6 6-6 11a6 6 0 0012 0c0-5-4-7-6-11z" opacity=".4"/><path d="M12 3c-2 4-6 6-6 11a6 6 0 0012 '
          '0c0-5-4-7-6-11z"/></svg>',
 'caretakers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 '
               '3v18M3 12h18M7 7l10 10M17 7L7 17"/></svg>',
 'emberguard': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 '
               '3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6l8-3z"/><path d="M12 8v8M9 12h6"/></svg>',
 'slayers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 '
            '19l9-9M14 5l5 5M11 8l5 5M5 19h3v-3"/></svg>',
 'explorers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" '
              'cy="12" r="9"/><path d="M12 3v18M3 12h18M8 8l8 8M16 8l-8 8" opacity=".5"/></svg>',
 'aetherweavers': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle '
                  'cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 '
                  '16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/></svg>',
 'scroll': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 4h11a3 '
           '3 0 013 3v10a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3z"/><path d="M8 9h7M8 13h7M8 17h4"/></svg>',
 'compass': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" '
            'cy="12" r="9"/><path d="M15 9l-2 6-4 1 2-6z" fill="currentColor" opacity=".5"/></svg>'}

# (era, title, description, signpost, year)
TIMELINE = [('founding',
  'The Apostasy',
  'The end of the golden age. The crimson veil descends and chokes the world. The Armisian Empire falls into '
  'shadow.',
  '',
  '0 AA'),
 ('founding',
  'The Sacrifice',
  "The Dawnfather's soul creates the Beacon — a pillar of divine fire that holds back the Umbra. Survivors "
  'establish the first haven in Medsen.',
  '',
  'c. 50 AA'),
 ('founding',
  'The Eastern Hearth',
  'Founding of Hvergi in the eastern mountain-roots as Dwarven refugees consolidate their mining operations '
  'and begin to rebuild.',
  '',
  'c. 51 AA'),
 ('founding',
  'The Seared Oracles',
  'A radical sect of Beacon followers is condemned for uncovering a blazing truth. Sealed alive beneath the '
  'Dawnfather Temple, the divine aura slowly burns their souls away. What they found was never made public.',
  'Sealed from record',
  'c. 87 AA'),
 ('founding',
  'The First Archive',
  'Facing the memory-loss effects of Umbra exposure, Arch-Mage Elowen the Wise orders the formal recording '
  'of all history. Without written memory, the Enduring would lose themselves.',
  '',
  '164 AA'),
 ('founding',
  "Founding: Scholars' Guild",
  'An initial organization dedicated to reclaiming lost Armisian knowledge, the precursor to the '
  'Aetherweaver Academy.',
  '',
  '165 AA'),
 ('founding',
  'Ascension: Cynred the Bitter',
  'King Cenwald (The Writer) passes away. His heir Cynred begins a long, isolationist reign over Medsen that '
  'will last 116 years.',
  '',
  '168 AA'),
 ('schism',
  "Founding: Slayers' Guild",
  'Lord Eadmer, the "Paragon of Steel," organizes elite monster hunters following the first major breach of '
  "Emberfort's South Palisades.",
  '',
  '252 AA'),
 ('schism',
  'The Scholastic Schism',
  'First Steward Elowen the Wise resigns following bitter disputes over the "Deep-Weave" study. Arch-Scholar '
  'Solas assumes leadership of the fractured institution.',
  'Rupture in the Academy',
  '270 AA'),
 ('schism',
  "The Academy's Dawn",
  "The Scholars' Guild rebrands as the Aetherweaver Academy, focusing on teaching Aetherweaving to all "
  'capable initiates.',
  '',
  '271 AA'),
 ('schism',
  'The Rise of Aurore',
  'The village of Aurore grows organically into a bustling town as scholars and students flock to the base '
  "of Aurore's Peak.",
  '',
  '275 AA'),
 ('schism',
  'Death of Cynred the Bitter',
  "End of the Bitter's 116-year reign. His grandson King Aldhelm inherits a realm corroded by institutional "
  'neglect and deepening factional resentment.',
  '',
  '284 AA'),
 ('war',
  'The Brightblood War',
  "Civil war erupts between the Crown's Coalition and the Reform Coalition. Noble Houses, Guilds, and the "
  "Dwarves of Hvergi fracture along political lines. The Explorers' Guild remains neutral. Mercenary Orcish "
  'war-clans and Elven glade-companies are employed by both sides.',
  'Civil war',
  '293 AA'),
 ('war',
  'The Amber Court Peace (Failed)',
  "Senna Iyengar convenes emergency peace talks. A loyalist envoy is assassinated within the Court's walls "
  'on the twelfth day, collapsing the ceasefire and resuming the war.',
  '',
  '294 AA'),
 ('war',
  'The Flicker',
  "The Beacon dims as civil strife disrupts the Caretakers' rituals and fractures the population's "
  'collective faith. Umbra-touched activity surges in the outer regions.',
  'The Beacon falters',
  '295 AA'),
 ('war',
  'Fall of Emberfort',
  'Lord-Warden Theron — a legendary Emberguard general Hollowed decades prior — leads a massed Horde through '
  "Emberfort's depleted defenses. The fortress is nearly destroyed after nine days of fighting.",
  'The Horde breaches the walls',
  '296 AA'),
 ('war',
  'Battle of Three Bridges',
  'Suns and Ravens unite against the Horde. King Aldhelm leads the combined force; his Sun-Born radiance '
  "sears the Horde and breaks Theron's hold. Aldhelm dies of his wounds three days later.",
  'End of the civil war',
  '297 AA'),
 ('war',
  'Ascension: Queen Wendreda the Graceful',
  "Aldhelm's consort is crowned. She pardons the Reform Coalition's lesser members and publicly sacrifices "
  'the most nefarious rebel leaders to the Beacon. The fire burns bright and steady.',
  '',
  '297 AA'),
 ('war',
  'The Golden Reprieve',
  "A decade of recovery under Wendreda's rule. The Beacon's strengthened light fuels a renaissance in "
  'aetheric research. Ashgeld Ingots and Ashline wards are developed. Emberfort is rebuilt and fortified.',
  '',
  '297–308 AA'),
 ('war',
  'The Warding Expansion',
  "High-Aetherweaver Brynstan enhances Medsen's magical boundaries, doubling the safe living zone — a direct "
  "product of the Golden Reprieve's research surge.",
  '',
  '300 AA'),
 ('venturer',
  'Ascension: King Oswin I the Venturer',
  "Wendreda's brother; a man of martial obsession who redirects the realm's ambitions outward, toward the "
  'Wastes.',
  '',
  '328 AA'),
 ('venturer',
  "Founding: Explorers' Guild",
  'King Oswin formalizes exploration of the Wastes. Ekbert, Prince of Glass, is named first Grand Explorer — '
  'the beginning of the Venturing tradition.',
  '',
  '329 AA'),
 ('venturer',
  'Ascension: King Raedfryd',
  'Death of King Oswin. Raedfryd, Exarch of Cinders, claims the throne — a reign that will end in '
  'catastrophe and constitutional change.',
  '',
  '349 AA'),
 ('venturer',
  'The Glass Tragedy',
  'Grand Explorer Ekbert dies in the Wastes. Lorenzo succeeds him as Grand Explorer.',
  '',
  '353 AA'),
 ('venturer',
  'The Great Famine',
  "A three-year period of crop failure, attributed to Raedfryd's heavy-handed mismanagement of Medsen's "
  'resources. Thousands starve.',
  'Three years of hunger',
  '354–356 AA'),
 ('venturer',
  'The Cinder Sacrifice',
  "Pressured by a starving population, King Raedfryd sacrifices himself into the Beacon's Great Pyre. The "
  'sunlight surge restores the crops. A king dies so his people may eat.',
  "A king's last act",
  '356 AA'),
 ('council',
  'Birth of the Council',
  "In the wake of Raedfryd's death, the Council of Seven is formed to check the monarchy and lead Medsen. "
  'Power shifts from the crown to an institution.',
  'The new order begins',
  '357 AA'),
 ('council',
  'Ascension: King Edric I the Hollow Crown',
  'The first Sun-Born king to reign entirely under Council authority. The crown becomes ceremonial.',
  '',
  '357 AA'),
 ('council',
  'Crypt of King Zothu',
  'First discovery of a major pre-Apostasy crypt in the lowlands, sparking a surge of interest in the buried '
  'world below.',
  '',
  '366 AA'),
 ('council',
  'Tomb of Cinders',
  "Discovery of a massive buried necropolis, leading to a sharp increase in Slayers' activity throughout the "
  'outer regions.',
  '',
  '369 AA'),
 ('council',
  'Ascension: King Halvard the Patient',
  'Edric I passes. Halvard begins a 12-year reign defined by his single act of defiance against the Council.',
  '',
  '371 AA'),
 ('council',
  'The Ration Refusal',
  'King Halvard refuses to sign a Council ration decree, triggering a three-month governance crisis. The '
  'Council closes the constitutional loophole he exploited. No monarch challenges them again.',
  'The last royal defiance',
  '379 AA'),
 ('council',
  'Ascension: King Aldric the Luminous',
  "King Alfwyn's father. The last fully public monarch, who maintained the theater of engaged kingship even "
  'as the crown held no real power.',
  '',
  '383 AA'),
 ('council',
  'The Age of Grand Explorer Mira Ravenna',
  "Death of Grand Explorer Lorenzo. Mira Ravenna assumes leadership of the Explorers' Guild and begins the "
  'most ambitious expansion of Venturing operations to date.',
  '',
  '385 AA'),
 ('council',
  'Curse of the Blinded Ones',
  'Year of the Oracles. The Caretakers receive a surprisingly clear vision through the Sealed Oracles and '
  'lobby the Council to dispatch an elite expedition. The Council imposes its own roster on the venture, '
  "against the Order's preferred candidates.",
  'The visions stir',
  '386 AA'),
 ('council',
  'The Aldred Commission',
  'The expedition departs Emberfort under Senior Caretaker Aldred Gwyn. It ends in disaster in the '
  'southwestern Wastes. Three members are killed; survivors Zorael Lugner and Yuriko Ruinweaver are '
  'quarantined for months. The Order issues a censored official account, and the seeds of the Cult of the '
  'Goddess are planted.',
  'Disaster — records sealed',
  '387 AA'),
 ('council',
  'The Conservative Cycle',
  "Public sentiment turns sharply against factions blamed for the expedition's roster. House Aerincorvus is "
  'demoted from its Council seat. House Aurelian is elevated, producing the first dual-pious Noble majority '
  'since before the Brightblood War.',
  '',
  '388 AA'),
 ('council',
  'The Frost-Veil Pass',
  'Explorers discover a technical route through the Frost-Veil Peaks leading to elven ruins beyond the icy '
  'deserts — the first confirmed path to the far north.',
  '',
  '388 AA'),
 ('council',
  'The Silent Sovereignty',
  "King Aldric dies. King Alfwyn is crowned and almost immediately retreats into Medsen's Central "
  'Temple-Castle, ceasing all public appearances. The throne goes dark.',
  'The king vanishes',
  '393 AA'),
 ('council',
  'The Desolate City',
  'Venturers report a desolate cityscape six to seven days south, connected by the Idol Hollows (the '
  'southern peaks). No one knows what it once was.',
  '',
  '395 AA'),
 ('council',
  'The Southern Quake',
  'A massive earthquake damages Medsen and shifts the geography of the southern Wastes. Old paths close; new '
  'ones open.',
  'The earth shifts',
  '399 AA'),
 ('council',
  'Discovery: The Chasm',
  'Landslides reveal multiple entrances to "The Chasm," an ancient underground complex beneath Brightvale. '
  'What lies below has not yet been named.',
  'Now — 400 AA',
  '400 AA')]
