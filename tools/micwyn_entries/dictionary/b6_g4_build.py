from ld import *
import lemma

# tannin: the spelling is shared with tan, the jackal (BDB lists those verses under תַּן). Drop the twelve jackal verses.
_TAN = {('Isaiah',13,22),('Isaiah',34,13),('Isaiah',35,7),('Isaiah',43,20),('Jeremiah',9,10),('Jeremiah',10,22),('Jeremiah',14,6),('Jeremiah',49,33),('Jeremiah',51,37),('Micah',1,8),('Psalms',44,20),('Job',30,29)}
_orig_hits = lemma.hits
def _hits_no_tan(keys):
    H, forms, weak = _orig_hits(keys)
    if list(keys) == ['8577']:
        H = [x for x in H if (x[0], x[1], x[2]) not in _TAN]
    return H, forms, weak
lemma.hits = _hits_no_tan

# kisse
intro,md,N=every('*Kisse*',['3678'],'is tagged in','')
body=f'''**Kisse** (כִּסֵּא) is the Hebrew noun for a seat of honour: a throne, or a chair for a person who is to be honoured. Klein gives "chair, throne".«klein» Brown–Driver–Briggs gives "seat of honour, throne", usually "of king", and then sorts the rest: the throne of Jehovah, the seat of a priest, a guest, a judge, and, in a figure, royal power itself.«bdb» Klein notes that the word is probably a loan from the Akkadian *kussu*.«klein»

## At a glance

| | |
|---|---|
| Hebrew | כִּסֵּא (*kisse*) |
| Written in English | kisse |
| Part of speech | masculine noun |
| The king's throne | Pharaoh's throne; Solomon on David's throne |
| A chair of honour | a mother's seat; an honoured guest's chair; a priest's seat |
| Jehovah's throne | in heaven; the heavens as a throne |
| Royal power | a throne established, overthrown or lost |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## A throne for a ruler

The first use is of the king's own seat. Pharaoh tells Joseph, "only as to the throne will I be greater than you".«mt:Genesis 41:40» The tenth plague is spoken of from the top down: "from the firstborn of Pharaoh who sits on his throne to the firstborn of the slave girl who is behind the millstones".«mt:Exodus 11:5» A Persian king "was sitting on his royal throne in the royal house".«mt:Esther 5:1» And a conquered city loses it: "sit on the ground, with no throne, daughter of the Chaldeans".«mt:Isaiah 47:1»

## Solomon on David's throne

For Israel the throne means the succession. "And Solomon sat on the throne of David his father; and his kingdom was established greatly".«mt:1 Kings 2:12» And the promise to David: "your throne shall be firm forever".«mt:2 Samuel 7:16» A psalm repeats it: "their sons too shall sit on your throne forever and ever".«mt:Psalms 132:12»

## A chair of honour

The word is not only for kings. Solomon honours his mother: the king "sat on his throne, and had a throne set for the king’s mother".«mt:1 Kings 2:19» Brown–Driver–Briggs counts this as the seat of the queen-mother.«bdb» The woman of Shunem says of the prophet, "let us set for him there a bed and a table and a chair and a lampstand", and the lexicon groups that chair with the seat of an honoured guest.«mt:2 Kings 4:10»«bdb» Eli the priest sat on the seat at the temple of Jehovah in Shiloh,«mt:1 Samuel 1:9» and later "was sitting on the seat beside the road, watching, for his heart trembled for the ark of God".«mt:1 Samuel 4:13»

## Jehovah's throne

Brown–Driver–Briggs gives a separate group for the throne of Jehovah as "heavenly king".«bdb» "In the year that King Uzziah died, I saw the Lord sitting on a throne, high and lifted up".«mt:Isaiah 6:1» "I saw Jehovah sitting on his throne, and all the host of heaven standing by him".«mt:1 Kings 22:19» "Jehovah is in his holy temple; Jehovah, his throne is in the heavens".«mt:Psalms 11:4» "The heavens are my throne and the earth is my footstool".«mt:Isaiah 66:1» "Your throne is established from of old; from everlasting you are".«mt:Psalms 93:2» And "you have sat on the throne, judging righteousness".«mt:Psalms 9:4»

## A throne set up or overturned

The lexicon calls the throne, in a figure, "royal dignity, authority, power".«bdb» A proverb says, "for by righteousness a throne is established".«mt:Proverbs 16:12» "Kindness and faithfulness guard the king, and he upholds his throne by kindness".«mt:Proverbs 20:28» And the other side: "I will overthrow the throne of kingdoms".«mt:Haggai 2:22» A throne can also be the thing that is wrong. "Can a throne of destruction be allied with you, which frames trouble by statute?"«mt:Psalms 94:20» And a proud king's boast is, "above the stars of God I will raise my throne".«mt:Isaiah 14:13»

## Related words

Klein gives the Aramaic and Syriac forms as of the same origin, with the Akkadian *kussu* the probable source.«klein»
'''
pub('kisse','Kisse (Hebrew word)','The Hebrew word for a throne or seat of honour: what it means and every verse',body,'כסא',intro,md)

# gibbor
intro,md,N=every('*Gibbor*',['1368'],'is tagged in','')
body=f'''**Gibbor** (גִּבּוֹר) is the Hebrew word for a strong, mighty man: a warrior, a hero, one who is strong in battle. Klein gives "mighty, courageous, valiant, heroic" and "warrior, hero".«klein» Brown–Driver–Briggs gives "strong, mighty", as an adjective, and then "strong, valiant man" as a noun.«bdb» Klein derives it from the verb *gavar*.«klein»

## At a glance

| | |
|---|---|
| Hebrew | גִּבּוֹר (*gibbor*) |
| Written in English | gibbor |
| Part of speech | adjective, also used as a noun |
| Mighty (adjective) | mightiest among beasts; a mighty hunter |
| Warrior, hero (noun) | the mighty men of old; David's mighty men |
| Mighty man of valour | a fixed phrase for a strong and capable man |
| A mighty God | the attribute of God as fighting for his people |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## Mighty: the adjective

Brown–Driver–Briggs gives the adjective use first, and one of its examples is the lion, "mightiest among beasts".«bdb» "the lion, mightiest among beasts, who does not turn back before anything".«mt:Proverbs 30:30» The word is also of a man: Nimrod "was the first to become a mighty man on the earth".«mt:Genesis 10:8» "He was a mighty hunter before Jehovah" — "that is why it is said," and the saying is "Like Nimrod, a mighty hunter before Jehovah."«mt:Genesis 10:9» Brown–Driver–Briggs puts this verse among its adjective uses and glosses it as "mighty in hunting".«bdb»

## The warrior and the hero

In the noun use the word is a warrior. "These were the mighty men of old, the men of renown".«mt:Genesis 6:4» "Gibeon was a great city, like one of the royal cities … and all its men were warriors".«mt:Joshua 10:2» David's court has a roster: "These are the names of the mighty men whom David had".«mt:2 Samuel 23:8» A psalm uses the warrior for a picture of a child's value: "Like arrows in the hand of a warrior, so are the sons of one’s youth".«mt:Psalms 127:4» And a bridegroom "rejoices like a warrior to run his course".«mt:Psalms 19:5»

## A mighty man of valour

Brown–Driver–Briggs lists a fixed phrase, *gibbor chayil*, "mighty man of valour".«bdb» The angel greets Gideon, "Jehovah is with you, mighty man of valour".«mt:Judges 6:12» The young man who recommends David says that he is "a mighty man of valour, and a man of war".«mt:1 Samuel 16:18» Boaz is described the same way: "a mighty man of valour, of the clan of Elimelech".«mt:Ruth 2:1» And Naaman, "the man was a mighty man of valor".«mt:2 Kings 5:1»

## The strength that fails

The word is also used to say that strength is not enough. "The bows of the mighty are shattered".«mt:1 Samuel 2:4» "No king is saved by a great army; a mighty man is not delivered by great strength".«mt:Psalms 33:16» "Better one slow to anger than a mighty man".«mt:Proverbs 16:32» And "the race is not to the swift, nor the battle to the mighty".«mt:Ecclesiastes 9:11»

## God as a mighty one

Brown–Driver–Briggs gives a group for the attribute of God, "especially as fighting for his people".«bdb» "Who is this King of glory? Jehovah, strong and mighty; Jehovah, mighty in battle".«mt:Psalms 24:8» "Jehovah goes out like a warrior; like a man of war he rouses zeal".«mt:Isaiah 42:13» "Jehovah your God is in the midst of you, a mighty one who saves".«mt:Zephaniah 3:17» Moses calls him "the great God, the mighty and the fearsome".«mt:Deuteronomy 10:17» Jeremiah's prayer has "the great, the mighty God, Jehovah of armies is his name".«mt:Jeremiah 32:18» The name in Isaiah, "Mighty God", is *el gibbor*, and Brown–Driver–Briggs lists it as a name of the Messiah.«mt:Isaiah 9:6»«bdb» "A remnant will return, the remnant of Jacob, to the Mighty God".«mt:Isaiah 10:21»

## Related words

Klein gives the Aramaic and Syriac forms, which mean "hero", and the Arabic *jabbar*, "omnipotent, giant".«klein» He adds the modern sense, the central character in a novel or a drama.«klein»
'''
pub('gibbor','Gibbor (Hebrew word)','The Hebrew word for mighty, valiant or a warrior: what it means and every verse',body,'גבור',intro,md)

# tannin
intro,md,N=every('*Tannin*',['8577'],'is tagged in','The plural forms are included. Twelve verses that carry the same spelling for the jackal, *tan*, are left out. ')
body=f'''**Tannin** (תַּנִּין) is the Hebrew noun for a large creature of the water or of the dust: a serpent, a dragon, a sea-monster. Klein gives "sea monster", "serpent", "dragon" and "crocodile".«klein» Brown–Driver–Briggs gives "serpent, dragon, sea-monster", and arranges the entry under serpent, dragon and sea- or river-monster.«bdb» A separate, similar Hebrew word, *tan*, is the jackal; this entry is about *tannin*.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | תַּנִּין (*tannin*) |
| Written in English | tannin |
| Part of speech | masculine noun |
| Serpent | Aaron's staff; the venom of serpents; a creature to trample |
| Sea-monster | the great sea-beasts of the deep |
| A figure for a power | Pharaoh as the great sea-beast; the sea-beast pierced |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## A serpent

The word is the serpent in Exodus. "and Aaron threw down his staff before Pharaoh and before his servants, and it became a serpent".«mt:Exodus 7:10» And when the Egyptian magicians did the same, "they became serpents; but Aaron's staff swallowed up their staffs".«mt:Exodus 7:12» In the song of Moses the venom is that of the *tannin*: "Their wine is the venom of serpents, the cruel poison of cobras".«mt:Deuteronomy 32:33» And in the psalm of protection: "On lion and cobra you will tread; you will trample young lion and serpent".«mt:Psalms 91:13» Brown–Driver–Briggs puts these three under "serpent".«bdb»

## A sea-beast

In Hebrew the *tannin* is also the great creature of the sea and the river. Brown–Driver–Briggs gives it under "sea- (or river-) monster", and names Genesis 1:21 first in that group.«bdb» "So God created the great sea-beasts, and every living, moving creature with which the waters swarm".«mt:Genesis 1:21» Job protests, "Am I the sea, or a sea-beast, that you set a guard over me?"«mt:Job 7:12» And a psalm calls on creation to praise: "Praise Jehovah from the earth, great sea-beasts and all deeps".«mt:Psalms 148:7»

## The sea-beast as a power to be struck

The prophets use the sea-beast for a power that God overcomes. "You broke apart the sea by your strength; you smashed the heads of the great sea-beasts on the waters".«mt:Psalms 74:13» Isaiah says, "he will kill the great sea-beast that is in the sea".«mt:Isaiah 27:1» And, "Was it not you who hewed Rahab in pieces, who pierced the sea-beast?"«mt:Isaiah 51:9» Brown–Driver–Briggs calls these figures, and for Psalm 74 the figure of the Egyptians.«bdb»

## Pharaoh as the sea-beast

Ezekiel names Egypt's king with the word. "Look, I am against you, O Pharaoh king of Egypt, the great sea-beast that lies down in the midst of his canals".«mt:Ezekiel 29:3»

## Later usage

Klein derives the word from a base *tnn*, and gives the Jewish Aramaic and Syriac forms of the same word.«klein» Jastrow gives "sea-monster, crocodile; large snake" for the later word.«jastrow»
'''
pub('tannin','Tannin (Hebrew word)','The Hebrew word for a serpent, dragon or sea-monster: what it means and every verse',body,'תנין',intro,md)

# naqam
intro,md,N=every('*Naqam*',['5359'],'is tagged in','The verb "to avenge" has its own Strong\'s number (5358) and is not listed. ')
body=f'''**Naqam** (נָקָם) is the Hebrew noun for vengeance: the paying back of a wrong. Klein and Brown–Driver–Briggs both give "vengeance".«klein»«bdb» The verb *naqam*, to avenge or take vengeance, is a separate entry in the lexicons, and gives the noun its sense.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | נָקָם (*naqam*) |
| Written in English | naqam |
| Part of speech | masculine noun |
| Vengeance taken by God | the covenant, the adversaries, a day of vengeance |
| Personal vengeance | Samson against the Philistines; a jealous husband |
| Vengeance of nations | Edom and Philistia against Judah |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## Vengeance belongs to God

The use most often quoted is in the song of Moses: "Vengeance is mine, and recompense, for the time when their foot will slip".«mt:Deuteronomy 32:35» Brown–Driver–Briggs lists the verse among the uses of vengeance "taken by God".«bdb» The same song ends with it twice: "I will render vengeance to my adversaries, and repay those who hate me".«mt:Deuteronomy 32:41» "for he will avenge the blood of his servants; he will render vengeance to his adversaries".«mt:Deuteronomy 32:43» And the law of the covenant says what comes of breaking it: "I will bring on you a sword that avenges the vengeance of the covenant".«mt:Leviticus 26:25»

## The day of vengeance

In Isaiah the noun sits in a set phrase. "For Jehovah has a day of vengeance, a year of repayments, for the lawsuit of Zion".«mt:Isaiah 34:8» "To proclaim a year of favor for Jehovah, and a day of vengeance for our God".«mt:Isaiah 61:2» And, "For a day of vengeance was in my heart, and the year of my redeemed had come".«mt:Isaiah 63:4» Brown–Driver–Briggs gives *yom naqam*, the day of vengeance, and names these three verses, all in Isaiah, as its examples.«bdb»

The same prophet pictures it as a coming, "Vengeance comes, the recompense of God; he himself comes and will save you",«mt:Isaiah 35:4» and as a garment: "he put on garments of vengeance for clothing".«mt:Isaiah 59:17» Of Babylon he says, "I will take vengeance, and I will meet no man with kindness".«mt:Isaiah 47:3» In Ezekiel the word is God's own: "To bring up fury, to take vengeance, I have put her blood on the bare rock".«mt:Ezekiel 24:8» And the psalmist says, "The righteous will rejoice when he sees vengeance".«mt:Psalms 58:10»

## Vengeance carried out by an army

A related noun, *neqamah*, is the word of Moses' order at Midian, and has its own entry in the lexicons. "Avenge the children of Israel on the Midianites".«mt:Numbers 31:2» And he tells the people to arm men "to execute Jehovah’s vengeance on Midian".«mt:Numbers 31:3»

## Vengeance taken by people

Brown–Driver–Briggs gives a separate group for individuals and enemies. Samson prays, "that I may be avenged on the Philistines with one vengeance for my two eyes".«mt:Judges 16:28» The wise man says of a jealous husband, "he will not spare on the day of vengeance".«mt:Proverbs 6:34» Ezekiel charges Edom and Philistia with it against Judah: "Edom has acted by taking vengeance on the house of Judah".«mt:Ezekiel 25:12» "the Philistines have acted in vengeance, and have taken vengeance with scorn of soul".«mt:Ezekiel 25:15»

## Related words

Klein gives the Aramaic, Syriac and Arabic forms of the verb, and lists the noun among the words derived from it.«klein»
'''
pub('naqam','Naqam (Hebrew word)','The Hebrew word for vengeance, a payment for a wrong: what it means and every verse',body,'נקם',intro,md)

# qesem
intro,md,N=every('*Qesem*',['7081'],'is tagged in','The verb to practise divination (7080) has its own Strong\'s number and is not listed. ')
body=f'''**Qesem** (קֶסֶם) is the Hebrew noun for divination: the reading of the future or the will of the gods by signs, lots or omens. Klein gives "divination, magic".«klein» Brown–Driver–Briggs gives "divination", and groups its uses under the divination of the nations, the divination of false prophets, and one use in a good sense.«bdb» The verb, *qasam*, to practise divination, is a separate entry.«bdb» Klein says the root's original meaning was "to cut, break, divide, distribute", and that the Arabic cognate means to divide by drawing lots at the sanctuary.«klein»

## At a glance

| | |
|---|---|
| Hebrew | קֶסֶם (*qesem*); plural קְסָמִים (*qesamim*) |
| Written in English | qesem; qesamim |
| Part of speech | masculine noun |
| Divination by the nations | Balaam; the elders of Moab; Babylon's king at the fork |
| Forbidden | the one who divines divinations |
| False prophets | emptiness and a lying divination |
| Divination in a good sense | a king's lips as oracle |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## Divination among the nations

The word belongs first to the nations around Israel. When Balak sends for Balaam, "the elders of Moab and the elders of Midian went, with the fees of divination in their hand".«mt:Numbers 22:7» Brown–Driver–Briggs lists this verse, with the *qesamim* in the elders' hands, among the divination of the nations.«bdb» And Balaam himself says of Israel, "there is no omen in Jacob, and no divination in Israel".«mt:Numbers 23:23» Babylon uses it too. Ezekiel says the king of Babylon "has stood at the mother of the way, at the head of the two ways, to practice divination".«mt:Ezekiel 21:21»

## Divination forbidden

The law forbids the practice among Israel. "There shall not be found in you one who makes his son or his daughter pass through the fire, one who divines divinations, a soothsayer, one who reads omens, a sorcerer".«mt:Deuteronomy 18:10» Brown–Driver–Briggs gives the plural *qesamim* from this verse, and names it as "prohibited".«bdb» And the prophet Samuel puts it in the same breath as rebellion: "For rebellion is the sin of divination, and presumption is iniquity and teraphim".«mt:1 Samuel 15:23»

## False prophets and their divination

In Ezekiel the word is used of false prophets of Israel. "They have seen emptiness and lying divination, those who say, 'Declares Jehovah,' when Jehovah has not sent them".«mt:Ezekiel 13:6» Brown–Driver–Briggs puts these under the divination of false prophets.«bdb»

## A king's word as oracle

Once the word is used well. "Divination is on the lips of a king; in judgment his mouth does not act faithlessly".«mt:Proverbs 16:10» Brown–Driver–Briggs calls this a use "in good sense", the king's lips as oracle.«bdb»

## Related words

Klein gives the related noun *qassam*, "diviner, charmer, magician, sorcerer", and for the verb, "he practiced divination" and "he bewitched, charmed, enchanted, fascinated".«klein»
'''
pub('qesem','Qesem (Hebrew word)','The Hebrew word for divination, the reading of the future by signs: what it means and every verse',body,'קסם',intro,md)

# tohu
intro,md,N=every('*Tohu*',['8414'],'is tagged in','')
body=f'''**Tohu** (תֹּהוּ) is the Hebrew noun for emptiness: a waste, a formlessness, a nothing. Klein gives "emptiness, waste, desert, chaos, confusion" and then "vanity, nothingness, worthlessness".«klein» Brown–Driver–Briggs gives "formlessness, confusion, unreality, emptiness", and says the primary meaning is "difficult to seize".«bdb»

## At a glance

| | |
|---|---|
| Hebrew | תֹּהוּ (*tohu*) |
| Written in English | tohu |
| Part of speech | masculine noun |
| Waste, wilderness | an empty, trackless waste |
| Formlessness, chaos | the world before form; a ruined city |
| Nothing, unreal | idols; a thing of nought; an empty word |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## A trackless waste

The first sense is a place with nothing in it. "He found him in a desert land, in the waste of a howling wilderness".«mt:Deuteronomy 32:10» In Job the paths wind off and are lost: "they go up into the waste and are lost".«mt:Job 6:18» And God "makes them wander in a wasteland with no road".«mt:Job 12:24» The psalm repeats it: "he pours contempt on nobles, and makes them wander in a trackless waste where there is no way".«mt:Psalms 107:40» Brown–Driver–Briggs gives these as "empty, trackless waste".«bdb»

## Formlessness and chaos

In Brown–Driver–Briggs the first group is formlessness, as of the primaeval world in Genesis 1:2 and of a land reduced to chaos.«bdb» The verse reads, "The earth was formless and empty, darkness lay over the face of the deep".«mt:Genesis 1:2» Isaiah uses the word of a ruined place: "The city of chaos is broken down; every house is shut up, so that no one can go in".«mt:Isaiah 24:10» And "he will stretch over it the line of formlessness, and the stones of emptiness".«mt:Isaiah 34:11» The word is used of the earth's creation too: God "did not create it empty chaos; he formed it to be lived in".«mt:Isaiah 45:18» Job says "he stretches out the north over emptiness; he hangs the earth on nothing".«mt:Job 26:7»

## Nothing, unreal

The same word is used for what has no substance. "All the nations are as nothing before him; they are counted by him as less than nothing, and empty chaos".«mt:Isaiah 40:17» God "makes the judges of the earth like empty chaos".«mt:Isaiah 40:23» Idols are called this: "Those who form carved images are all of them emptiness".«mt:Isaiah 44:9» And Samuel tells the people, "do not turn aside after the empty things, which cannot profit and cannot deliver, for they are empty".«mt:1 Samuel 12:21» Brown–Driver–Briggs puts these under what is empty and unreal, as idols.«bdb»

## Emptiness as worthlessness and falsehood

The servant of Jehovah says, "For nothing I have toiled; for emptiness and vapor I have spent my strength".«mt:Isaiah 49:4» The prophet charges the people: "they trust in emptiness and speak what is worthless".«mt:Isaiah 59:4» And of the courts: "turn aside the righteous with emptiness".«mt:Isaiah 29:21» And God denies that he told Jacob's seed, "Seek me in vain".«mt:Isaiah 45:19»

## Related words

Klein gives the Arabic words for a waterless desert and for going astray as related, and the Aramaic and Syriac for being astonished.«klein»
'''
pub('tohu','Tohu (Hebrew word)','The Hebrew word for emptiness, waste and chaos: what it means and every verse',body,'תהו',intro,md)
