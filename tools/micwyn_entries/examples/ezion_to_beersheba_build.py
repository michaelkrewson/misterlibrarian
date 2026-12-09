import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'

def P(book,ch): return f"«src:{book} {ch}, Mister Translation|https://mistertranslation.com/{book.lower().replace(' ','-')}-{ch}.html»"
def cite(t,url): return f"«src:{t}|{url}»"
NA='https://www.newadvent.org/cathen/'
def pub(E):
    for n,t,s,body,pics in E:
        build(body+CREDIT,{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iEz=isb('E/ezion-geber','Ezion-geber','W. Ewing'); jEz=ej('ezion-geber','Ezion-Geber','B. Rothenberg')
iNe=isb('N/negeb','Negeb','E. W. G. Masterman'); jNe=ej('negev','Negev','M. Avi-Yonah and S. Gibson')
iNi=isb('N/nineveh','Nineveh','T. G. Pinches'); jNi=cite('New Catholic Encyclopedia, "Nineveh" (L. A. Bushinski)',EJ+'nineveh')
iOp=isb('O/ophir','Ophir','A. S. Fulton'); jOp=ej('ophir','Ophir','J. Gutmann')
iBe=isb('B/beersheba','Beersheba','E. W. G. Masterman'); jBe=ej('beersheba','Beersheba','M. Avi-Yonah')

ez=f"""**Ezion-geber** was a port on the Gulf of Aqaba, an Israelite camping place in the wilderness and later the harbor from which Solomon's fleet sailed to Ophir.«mt:Numbers 33:35»«mt:1 Kings 9:26»{iEz}{jEz}

## In the Bible

The Israelites "journeyed from Abronah, and camped in Ezion-geber."«mt:Numbers 33:35» Moses recalls that they passed Edom "away from the road of the Arabah, from Elath and from Ezion-geber."«mt:Deuteronomy 2:8» "King Solomon made a fleet of ships at Ezion-geber, which is beside Eloth, on the shore of the Sea of Reeds, in the land of Edom."«mt:1 Kings 9:26» "Jehoshaphat made ships of Tarshish to go to Ophir for gold, and they did not go, for the ships were broken at Ezion-geber."«mt:1 Kings 22:48»

## Ezion-geber in the reference works

W. Ewing observes that Ezion-geber is always named with Elath, that the two lay on the sea shore, and that no trace of the place is found on the present coast. Ewing suggests that the sea once covered mud flats at the south end of the Wady el-Arabah and that the site may be sought near the spring Ain el-Ghudyan, about 15 miles north of the present head of the gulf.{iEz}

B. Rothenberg, in the Encyclopaedia Judaica, says that 2 Chronicles 8:17 indicates Solomon was not the founder of Ezion-geber and Elath, and that the archaeological evidence points to Edomites or Midianites as early as the end of the Late Bronze Age. Rothenberg reports that in 1934 F. Frank identified Tell al-Khalayfa, north of the gulf between modern Eilat and Aqaba, with Ezion-geber; that N. Glueck excavated it in 1938–40, identified it with Ezion-geber and Elath as the Solomonic port, and called it an industrial center for copper and iron tools; and that later excavations in the Arabah, including an early port installation on an island 7½ miles (12 km) south of Eilat, led to a reconsideration. On that newer view Tell al-Khalayfa was a fortified site, perhaps a caravanserai rather than a smelter, possibly ancient Elath, while the port and shipyard of Ezion-geber should be sought on the island, the only natural anchorage in the gulf.{jEz}
"""

neg=f"""**Negev** (Hebrew *Negeb*, "dry") is the arid southern region of Judah, where the patriarchs wandered and where David, from Ziklag, raided.«mt:Genesis 12:9»«mt:Genesis 13:1»«mt:1 Samuel 27:10»{iNe}{jNe}

## In the Bible

"Abram journeyed on, traveling by stages toward the Negev."«mt:Genesis 12:9» "Abram went up from Egypt — he, his wife, and all he had, and Lot with him — into the Negev."«mt:Genesis 13:1» The spies "went up into the Negev"«mt:Numbers 13:22» and came to Hebron. A list of Judah's cities begins: "toward the border of Edom in the Negev, were Kabzeel, and Eder, and Jagur."«mt:Joshua 15:21» Achish gave David Ziklag,«mt:1 Samuel 27:6» and David told Achish he had raided "against the Negev of Judah, and against the Negev of the Jerahmeelite."«mt:1 Samuel 27:10» An Egyptian slave later told David that a band of Amalekites had raided "the Negev of the Cherethites, and what belongs to Judah, and the Negev of Caleb."«mt:1 Samuel 30:14»

## Negev in the reference works

E. W. G. Masterman explains that because the Negev lay south of Judah the word came to mean "the south," which obscures passages in which Abram goes "into the South" while traveling north, and that the Revised Version's marginal "Negeb" would be clearer in the text. Masterman describes a parched land of sparse springs and small rainfall, essentially pastoral, a transition between Canaan and the desert, extending about 70 miles south from the neighborhood of Debir, and says the Old Testament names Negevs of Judah, of the Jerahmeelites, of the Kenites, of Caleb and of the Cherethites. Masterman reports that after Nebuchadnezzar took Jerusalem the Edomites occupied the Negev as far as Hebron, and that the Byzantine ruins at Beersheba, Elusa and other sites show a population which Ellsworth Huntington estimated at 45,000 to 50,000 in the large towns alone.{iNe}

The Encyclopaedia Judaica history, by M. Avi-Yonah and S. Gibson, lists five biblical Negevs (Judah, Caleb, the Cherethites, the Kenites, the Jerahmeelites). It says the region was well watered in prehistoric times, that a Chalcolithic culture developed around Beersheba, and that short-lived pastoral settlements appeared around 2000 BC, though the suggestion that these lay along main routes in Abraham's time is refuted by most scholars. It reports that Uzziah made the greatest effort to develop the Negev in the Israelite period (2 Chronicles 26:10), that the Nabateans later used its spice and incense route from Petra and Elath to Gaza, and that the region's most prosperous era in antiquity came in the Byzantine and Umayyad periods, with towns at Elusa, Shivta, Nessana, Avedat, Rehovot-in-the-Negev and Mamshit and about 10,000 acres of the highlands under cultivation by terracing and water channeling.{jNe}
"""

nin=f"""**Nineveh** was the great Assyrian city on the Tigris, last capital of the Assyrian empire, to which Jonah was sent and whose fall the prophet Nahum foretold.{P("Jonah",1)}{P("Nahum",1)}«mt:Zephaniah 2:13»{iNi}{jNi}

## In the Bible

Nineveh is first named among the early cities of Assyria: "From that land he went out to Assyria and built Nineveh, Rehoboth-ir, Calah."«mt:Genesis 10:11» Jehovah's word to Jonah was to "Arise, go to Nineveh, the great city, and call out against it."{P("Jonah",1)} "Jonah arose and went to Nineveh, according to the word of Jehovah. Now Nineveh was a city great to God, a journey of three days."«mt:Jonah 3:3» He cried, "Yet forty days, and Nineveh is overthrown!"«mt:Jonah 3:4» and "the men of Nineveh believed God; and they called a fast, and put on sackcloth, from the greatest of them to the least of them."«mt:Jonah 3:5» The book closes with the question of whether Jehovah should not "pity Nineveh, the great city, in which there are more than twelve ten-thousands of human beings who do not know their right hand from their left, and many beasts."«mt:Jonah 4:11»

Nahum is headed: "The burden of Nineveh."{P("Nahum",1)} It pictures her ruin: "all who see you will flee from you"«mt:Nahum 3:7», and asks who will grieve for her. Zephaniah says "he will make Nineveh a desolation, parched like the wilderness."«mt:Zephaniah 2:13» Jesus said: "The men of Nineveh will rise up in the judgment with this generation and condemn it, because they repented at the preaching of Jonah."«mt:Matthew 12:41»

## Nineveh in the reference works

T. G. Pinches writes that the city lay on the eastern bank of the Tigris where the Khosr joins it, that its name seems to come from the Babylonian Nina near Lagash, and that it was originally governed by viceroys of Assur. Pinches says Nineveh was not the original capital, which was Assur, that one earlier king seems to have preferred Calah and Sargon built at Khorsabad, and that its period of supremacy ran from the beginning of Sennacherib's reign to the end of Ashurbanipal's, including probably the reigns of his successors, about 98 years (704–606 BC). On the city's size, Pinches reports G. Smith's measurement of the inner wall's circuit as about 8 miles and Captain Jones's estimate of 174,000 inhabitants within the walls, notes that Jonah's 120,000 persons would imply a much larger population if only children are counted, and suggests an extension outside the walls toward Calah and Khorsabad, as Jonah 3:3 implies.{iNi}

L. A. Bushinski, in the New Catholic Encyclopedia, says the site was occupied from at least 3800 BC until its destruction by the Medes and Babylonians in 612 BC, that Sennacherib (705–682), Esarhaddon (681–670) and Ashurbanipal (669 to about 633) made it the sole capital, and that the mound of Nebi Yunus, with the reputed tomb of Jonah, covers Sennacherib's palace while the mound of Quyunjik holds the palaces of Esarhaddon and Ashurbanipal. Bushinski gives the excavators from Botta (1842) and Layard to Rassam, who found Ashurbanipal's library of cuneiform tablets, and says the site was first clearly identified by C. J. Rich in 1821. The two encyclopedias differ on the date of the fall: Pinches gives 606 BC, Bushinski 612 BC. Pinches adds that the records are silent on the fall, tells Diodorus Siculus's account of a besieged city whose wall was carried away by a flooded river, and relates it to Nahum 1:8 and 2:6.{jNi}{iNi}
"""

oph=f"""**Ophir** was a land, probably on the sea routes south and east of Israel, famed for its gold, to which Solomon's fleet sailed from Ezion-geber.«mt:1 Kings 9:28»«mt:1 Kings 10:11»«mt:Genesis 10:29»{iOp}{jOp}

## In the Bible

Ophir is named among the sons of Joktan: "Ophir, Havilah, and Jobab — all these were sons of Joktan."«mt:Genesis 10:29» Solomon's fleet from Ezion-geber "came to Ophir and took from there gold, four hundred and twenty talents, and brought it to King Solomon."«mt:1 Kings 9:28» "The fleet of Hiram, which carried gold from Ophir, brought from Ophir very many almug trees and precious stones."«mt:1 Kings 10:11» Jehoshaphat's attempt failed: "Jehoshaphat made ships of Tarshish to go to Ophir for gold, and they did not go, for the ships were broken at Ezion-geber."«mt:1 Kings 22:48»

## Ophir in the reference works

A. S. Fulton lists three principal claims for Ophir's location: India and the Far East, Africa (Sofala, with the ruins at Zimbabwe), and Arabia. Fulton judges the Arabian claim to have on the whole the most support, since the Ophir of Genesis 10:29 belongs to that region, and since Pliny and Strabo describe southeastern Arabia on the Persian Gulf as a famous gold-producing country; Fulton concludes it seems the least assailable view that Ophir was a district on the Persian Gulf in southeastern Arabia, an emporium for trade between East and West. Fulton notes that other wares, such as ivory, apes and peacocks, need not have been native to Ophir.{iOp}

J. Gutmann, in the Encyclopaedia Judaica, reports that Eupolemus took Ophir to be an island in the Red Sea and Josephus placed it in India, and that others locate it on the Arabian coast because of its place beside Sheba and Havilah in Genesis 10. Gutmann writes that the most likely location suggested so far is the region of Somalia on the East African coast, possibly extending to South Arabia, because the products are characteristically African and resemble those of Punt, which was in the area of Somalia. Gutmann cites an inscription "Gold of Ophir for Beth-Horon" on a vessel found at Tell Qasile as evidence of the use of Ophir's gold in Palestine, and says that the Bible records only a single voyage by Solomon's fleet.{jOp}
"""

bee=f"""**Beersheba** was a city and shrine on the southern edge of Judah, where Abraham and Isaac dug wells and made covenants, and the proverbial southern limit of the land, in the phrase from Dan to Beer-sheba.«mt:Genesis 21:31»«mt:Genesis 21:33»«mt:2 Samuel 17:11»{iBe}{jBe}

## In the Bible

After Abraham's covenant with Abimelech: "Therefore that place is called Beersheba — for there the two of them swore."«mt:Genesis 21:31» Abraham "planted a tamarisk at Beersheba, and called there on the name of Jehovah, El Olam — the Everlasting God."«mt:Genesis 21:33» Isaac "went up from there to Beersheba,"«mt:Genesis 26:23» where Jehovah appeared to him that night.«mt:Genesis 26:24» Samuel's sons "were judges in Beersheba."«mt:1 Samuel 8:2» Hushai advised Absalom to gather Israel "from Dan even to Beer-sheba."«mt:2 Samuel 17:11» Elijah "came to Beersheba, which belongs to Judah."«mt:1 Kings 19:3» Amos warns: "do not cross over to Beersheba."«mt:Amos 5:5»

## Beersheba in the reference works

E. W. G. Masterman holds that the most probable meaning of the name is "well of seven," not "seven wells," which would put the numeral first, and notes that Genesis connects it with the root for "swear." Masterman calls it a sacred shrine, citing the theophanies to Hagar, Isaac, Jacob and Elijah and the way Amos classes it with Bethel and Gilgal; says it marked the southern limit of Judah; and thinks it probable that the city of Old Testament times stood on a tell about 2½ miles east of the modern site, which lies 28 miles southwest of Hebron, with the Byzantine city's ruins around the present site.{iBe}

M. Avi-Yonah, in the Encyclopaedia Judaica, writes that Beersheba was first settled in the Chalcolithic period, with cave dwellings excavated by J. Perrot, and that after the rise of Israel it was a city of Simeon later incorporated into Judah and a center of Israelite settlement in the Negev in Samuel's time. Avi-Yonah says the expression "from Dan to Beer-sheba" served until the days of David and Solomon, and was later replaced by "from Geba to Beer-sheba" (2 Kings 23:8) or "from Beer-sheba to the hill-country of Ephraim" (2 Chronicles 19:4). Avi-Yonah identifies the biblical town with Tell Beer-sheba, 2½ miles northeast of the new town, excavated by Y. Aharoni from 1969 and a World Heritage site since 2005; and says that after AD 70 it was part of the Roman frontier defenses against the Nabateans, in the fourth and fifth centuries was joined to the district of Gerar and later to Palaestina Tertia, and was abandoned in the Arab period.{jBe}
"""

pub([("ezion-geber","Ezion-geber","The Red Sea port of Solomon's fleet",ez,[]),
("negev","Negev","The arid south of Judah",neg,[]),
("nineveh","Nineveh","The great capital of Assyria",nin,[]),
("ophir","Ophir","The land of Solomon's gold",oph,[]),
("beersheba","Beersheba","The well and shrine on Judah's southern border",bee,[])])
