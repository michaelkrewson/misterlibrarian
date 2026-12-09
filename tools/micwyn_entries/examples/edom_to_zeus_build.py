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
iEd=isb('E/edom-edomites','Edom; Edomites','W. Ewing'); iMo=isb('M/moab-moabites','Moab; Moabites','H. Porter'); iZe=isb('Z/zeus','Zeus','S. Angus'); iJo=isb('J/joash-%281%29','Joash (1)','D. F. Roberts'); iGo=isb('G/goshen-%282%29','Goshen (2)')
jEd=ej('edom','Edom','I. Avishur'); jMoA=ej('moab','Moab','M. Avi-Yonah'); jMoO=ej('moab','Moab','B. Oded')
G36=P("Genesis",36); Ob=P("Obadiah",1); Jg3=P("Judges",3); Ru1=P("Ruth",1); Jg6=P("Judges",6); Jg7=P("Judges",7); Ac14=P("Acts",14)

edo=f"""**Edom** is the name of Esau, of the land south-east of the Dead Sea where he settled, and of his descendants.{G36}{iEd}{jEd}

## Esau who is Edom

When Esau asked Jacob for "that red stuff" to gulp down, "therefore his name was called Edom."«mt:Genesis 25:30» "And these are the generations of Esau — that is, Edom."«mt:Genesis 36:1» Esau took his wives from the daughters of Canaan and Ishmael's daughter.«mt:Genesis 36:2»«mt:Genesis 36:3» He went "to a land away from the face of his brother Jacob," for "their possessions were too great for them to dwell together," and "Esau dwelt in the hill country of Seir — Esau is Edom."«mt:Genesis 36:6»«mt:Genesis 36:7»«mt:Genesis 36:8»

W. Ewing says the name means "red" and may come from the red sandstone cliffs, or be applied to Esau for the color of his skin or of the pottage, and that the name is probably much older, appearing as Udumu in the Tell el-Amarna letters and in Assyrian inscriptions.{iEd}

## The land and its names

I. Avishur says the territory had several names, among them "the field of Edom," Seir and Mount Seir, that Seir seems to be the older name and to be related to the Horites, and that the land lay in the mountain that extends from the Dead Sea in the north to the Red Sea in the south, with the Zered River as its northern border, the desert to the east, and Elath and Ezion-geber in the south. Avishur says the capital was probably Bozrah.{jEd} Ewing says mountains rise steeply on either side of the Arabah valley, that Seir is the name applied to the eastern range in Genesis 36:8, and that among the rough rocky heights there are breadths of fertile land where wheat, grapes, figs, pomegranates and olives are grown.{iEd}

## Chiefs and kings

"And these are the kings who reigned in the land of Edom before any king reigned over the sons of Israel."«mt:Genesis 36:31» "Bela the son of Beor reigned in Edom, and the name of his city was Dinhabah."«mt:Genesis 36:32» Avishur distinguishes a period of chiefs from a period of kings, says the list in Genesis 36 includes eight kings, and says the monarchy was not dynastic, with no single capital. Avishur calls the Horites the ancient ethnic element, later joined by descendants of Esau of West Semitic origin.{jEd} Ewing says the Horite government was by "dukes," succeeded by dukes of the house of Esau and then by an elective monarchy.{iEd}

## Israel and Edom

Moses sent messengers from Kadesh to the king of Edom asking to pass through the land; Edom answered: "You shall not pass through me, or I will come out to meet you with the sword."«mt:Numbers 20:14»«mt:Numbers 20:18» "And Edom refused to let Israel pass through his border, and Israel turned away from him."«mt:Numbers 20:21» Ewing says the king then reigning would not permit Israel to pass through the land, while Avishur says the source of Numbers 20 is late and that "the king of Edom" is an anachronism, since an older poetic source speaks of the chiefs of Edom.{iEd}{jEd} The law says: "You shall not abhor an Edomite, for he is your brother," and that the third generation of their children may enter the assembly of Jehovah.«mt:Deuteronomy 23:7»«mt:Deuteronomy 23:8»

David "set garrisons in Edom; in all Edom he set garrisons, and all Edom became servants to David."«mt:2 Samuel 8:14» Joab and all Israel stayed six months "until he had cut off every male in Edom."«mt:1 Kings 11:16» Hadad the Edomite, "of the king's seed in Edom," was raised up as an adversary against Solomon; he had gone to Egypt and asked Pharaoh to send him back to his land.«mt:1 Kings 11:14»«mt:1 Kings 11:21»«mt:1 Kings 11:22» In Jehoshaphat's time "there was no king in Edom; an officer was king."«mt:1 Kings 22:47» The king of Edom marched with Israel and Judah against Moab, taking the way of the wilderness of Edom.«mt:2 Kings 3:8»«mt:2 Kings 3:9» In the days of Jehoram of Judah "Edom rebelled from under the hand of Judah and made a king over themselves," and Jehoram struck Edom at Zair; "so Edom has been in rebellion from under the hand of Judah to this day."«mt:2 Kings 8:20»«mt:2 Kings 8:21»«mt:2 Kings 8:22»

Ewing and Avishur both say that the verse reading "Aram" in the account of David's victory in the Valley of Salt, where eighteen thousand fell,«mt:2 Samuel 8:13» should be read "Edom."{iEd}{jEd}

## Obadiah

"The vision of Obadiah. Thus says the Lord Jehovah concerning Edom." The word of Jehovah in the book is: "Look — I have made you small among the nations; you are utterly despised," and of its dwelling in the clefts of the rock: "Though you soar like the eagle, and though you set your nest among the stars, from there I will bring you down, declares Jehovah."{Ob} Ewing says that the Edomites exulted in the destruction of Jerusalem, stirring bitter indignation in the Jews.{iEd}

## Assyrian rule

Avishur says that from the time of Ahaz, Edom became an Assyrian vassal state, naming Qosmalaku, king of Edom, in the inscriptions of Tiglath-Pileser III, Aiarammu in those of Sennacherib, and Qosgabri in those of Esarhaddon.{jEd}

## Idumaea

Ewing says that the country west of the Arabah came to be called Idumaea, that Hebron, its chief city, was taken by Judas Maccabeus in 165 BC, that in 126 BC John Hyrcanus compelled the people to become Jews and be circumcised, and that Antipater, governor of Idumaea, was made procurator of Judea and paved the way for his son Herod the Great. Avishur says that in Second Temple times the name Idumaea covered a considerable part of the old territory of Judah, including Hebron, and that John Hyrcanus conquered the whole of Idumaea and forced its inhabitants to convert to Judaism.{jEd} Ewing adds that about 300 BC Mount Seir and its capital Petra fell into the hands of the Nabateans.{iEd}
"""

moa=f"""**Moab** is the name of the son born to Lot's elder daughter, of the land east of the Dead Sea, and of its people.«mt:Genesis 19:37»{iMo}{jMoA}{jMoO}

## Origin

"And both of Lot's daughters became pregnant by their father."«mt:Genesis 19:36» "And the firstborn bore a son and called his name Moab; he is the father of Moab to this day."«mt:Genesis 19:37» B. Oded says the Targum Jonathan and the Septuagint give the meaning "from my father," and that the story of the birth of Moab and Ammon to Lot explains the two names in a popular midrashic manner, though the tradition of kinship between the children of Lot and Israel is not based merely on geography.{jMoO} H. Porter says the Moabites were of Semitic stock and of kin to the Hebrews, with a language practically the same as Hebrew, as the Moabite Stone shows.{iMo}

## The land

Porter says Moab was the district east of the Dead Sea, a high tableland about 50 miles long and 30 wide, cut by the gorge of the Arnon and bounded on the south by the valley of Zered. Porter gives Kir of Moab, now Kerak, as the most important of its towns.{iMo} M. Avi-Yonah says the highland extends south to the Zered, and that Moabite tribes settled the country in about the mid-fourteenth century BC.{jMoA} Oded says the capital was Kir-hareseth, that the economy rested on agriculture and cattle raising and on trade along the desert routes, and that the King's Highway passed through the plateau.{jMoO}

## Moab and Israel

"And the children of Israel journeyed, and camped in the plains of Moab beyond the Jordan at Jericho."«mt:Numbers 22:1» Balak son of Zippor was king of Moab; Moab said to the elders of Midian: "Now this assembly will lick up everything around us," and Balak sent for Balaam.«mt:Numbers 22:3»«mt:Numbers 22:4»«mt:Numbers 22:5» "And Israel settled in Shittim, and the people began to whore with the daughters of Moab."«mt:Numbers 25:1» A law says: "An Ammonite or a Moabite shall not enter the assembly of Jehovah."«mt:Deuteronomy 23:3»

"Jehovah strengthened Eglon king of Moab against Israel," and the sons of Israel served him eighteen years; Ehud son of Gera, a left-handed Benjaminite, was raised up as a deliverer.{Jg3} Ehud said, "Jehovah has given your enemies the Moabites into your hand," and they struck down about ten thousand Moabites, "and the land had rest eighty years."{Jg3} In the days when the judges judged, a famine sent a man of Bethlehem in Judah, with his wife and two sons, to sojourn in the fields of Moab.{Ru1} David asked the king of Moab to take in his father and mother, "and they stayed with him all the days that David was in the stronghold."«mt:1 Samuel 22:3»«mt:1 Samuel 22:4» Porter places this when David was persecuted by Saul.{iMo} Later David "struck Moab, and measured them with the line," and Moab became servants to David, bearers of tribute.«mt:2 Samuel 8:2»

"And Mesha king of Moab was a sheep-breeder," and rebelled after the death of Ahab.«mt:2 Kings 3:4»«mt:2 Kings 3:5» Porter says Mesha's stele records that he built a high place for Chemosh, who saved him from his enemies.{iMo} Oded says Mesha's inscription records his conquest of the tableland after the death of Ahab, including Medeba, Ataroth and Nebo.{jMoO}

## Religion and language

Porter says the chief god of Moab was Chemosh, the national god as Molech was of Ammon, though there were also Baals, as place names such as Baal-peor show.{iMo} Oded likewise names Chemosh as the national god, with burnt offerings of animals and, in special circumstances, of a human being, and says the Moabite language belongs to the northwest Semitic family and is close to the northern dialect of Hebrew.{jMoO}

## Later history

Porter names from the Assyrian monuments Salamanu and Chemosh-nadab, the latter subject to Sargon, and Mutsuri, subject to Esarhaddon.{iMo} Oded says Salaman the Moabite is listed among the kings who brought tribute to Tiglath-Pileser III, that Chemosh-nadab came to Sennacherib in 701 BC bearing gifts, and that Moab was apparently made a Babylonian province, with the Nabatean tribes later taking over the land.{jMoO} Porter says the Moabites were overrun by the Nabatean Arabs, lost their identity as a nation and were confounded with the Arabs. Porter says Alexander Janneus built the stronghold of Machaerus in Moab, which later became the scene of the imprisonment and death of John the Baptist, and that Kir became a fortress of the Crusaders, which Saladin captured in 1188.{iMo}
"""

joa=f"""**Joash the Abiezrite** was the father of Gideon, of the clan of Abiezer in Manasseh, who defended his son when the men of his city demanded his death for breaking down the altar of Baal.{Jg6}{iJo}

## In the book of Judges

The angel of Jehovah "came and sat under the terebinth that was in Ophrah, which belonged to Joash the Abiezrite; and his son Gideon was beating out wheat in the winepress, to hide it from the Midianites."{Jg6} When the men of the city learned that "Gideon son of Joash did this thing," they said to Joash: "Bring out your son, that he may die, for he has broken down the altar of Baal and cut down the Asherah beside it."{Jg6} Joash answered all who stood against him: "Will you contend for Baal? Will you save him?"{Jg6} He said: "If he is a god, let him contend for himself, because someone has broken down his altar."{Jg6} In the Midianite camp a man's companion answers his dream: "This is nothing but the sword of Gideon son of Joash, a man of Israel."{Jg7} "Gideon son of Joash died in a good old age and was buried in the tomb of his father Joash, at Ophrah of the Abiezrites."«mt:Judges 8:32»

## Joash in the reference works

D. F. Roberts says Joash would have been a man of standing and wealth, since Gideon could command ten servants, and that the altar was used by the community, so that Joash would be priest of the community as well as of his family. Roberts also lists five other men named Joash in the first of two articles on the name, among them the man called "the king's son," to whose custody Ahab handed the prophet Micaiah, a Benjamite recruit of David at Ziklag, and the kings of Judah and of Israel.{iJo}
"""

gos=f"""**Goshen** in the south of Judah is a district and a town named in the book of Joshua, apart from the Goshen of Egypt.{iGo}

## In the book of Joshua

"And Joshua struck them from Kadesh-barnea as far as Gaza, and all the land of Goshen as far as Gibeon."«mt:Joshua 10:41» "So Joshua took all this land — the hill country, and all the Negev, and all the land of Goshen, and the Shephelah, and the Arabah."«mt:Joshua 11:16» A town named Goshen is in the list of the cities of Judah, "and Goshen, and Holon, and Giloh; eleven cities, with their villages."«mt:Joshua 15:51»

## Goshen in the reference works

The International Standard Bible Encyclopedia lists the country in the south of Judah, distinct from the hill country, the Negeb and the Shephelah, as unidentified, and a town in the southwest part of the hill country of Judah, very probably connected in some way with the district.{iGo}
"""

zeu=f"""**Zeus** was the supreme god of Greek religion, whose name stands in the text of Acts when the crowds of Lystra call Barnabas by it.{Ac14}{iZe}

## In the book of Acts

In Lystra there was a man lame from his mother's womb, who had never walked.«mt:Acts 14:8» The crowds, seeing what Paul had done, raised their voice, saying in Lycaonian: "The gods, made like humans, have come down to us!"«mt:Acts 14:11» "And they began calling Barnabas Zeus, and Paul Hermes, since he was the one leading the speaking."«mt:Acts 14:12» "And the priest of the Zeus that was before the city, having brought bulls and garlands to the gates, was wanting to sacrifice with the crowds."«mt:Acts 14:13»

## Zeus in the reference works

S. Angus calls Zeus the supreme god of Hellenic theology, "king of gods and of men," and says that the King James Version and the Revised Version put a different god's name in Acts 14:12, where the Revised Version margin has Zeus. Angus says that in 168 BC Antiochus Epiphanes sent an old man of Athens to pollute the sanctuary at Jerusalem and give it the name Olympius, and the one at Gerizim the name Xenius, according to 2 Maccabees; that Olympius, from Mount Olympus, is the favorite epithet of Zeus; and that the same Antiochus began the splendid temple of Zeus Olympius, finished under Hadrian.{iZe}
"""
pub([("edom","Edom","Esau's land and people south-east of the Dead Sea",edo,[]),
("moab","Moab","The land and people east of the Dead Sea",moa,[]),
("joash","Joash the Abiezrite","The father of Gideon",joa,[]),
("goshen-judah","Goshen (in Judah)","A district and a town in the south of Judah",gos,[]),
("zeus","Zeus (Greek god)","The supreme god of the Greeks, named in Acts 14",zeu,[])])
