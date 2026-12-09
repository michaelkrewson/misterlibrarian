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

ejT=cite('Encyclopaedia Judaica, "Tirzah" (M. Avi-Yonah)',EJ+'tirzah')
ejK=cite('Encyclopaedia Judaica, "Kadesh" (Y. Aharoni)',EJ+'kadesh')
ejH=cite('Encyclopaedia Judaica, "Hormah" (M. Avi-Yonah)',EJ+'hormah')
ejA=cite('Encyclopaedia Judaica, "Asaph"',EJ+'asaph')
isC=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Cherethites" (W. Ewing)','https://www.internationalstandardbible.com/C/cherethites.html')
isP=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Pelethites"','https://www.internationalstandardbible.com/P/pelethites.html')
J4=P("Judges",4); J1=P("Judges",1); K1=P("1 Kings",1)

tir=f"""**Tirzah** was a Canaanite city that became a royal seat of the northern kingdom of Israel before Samaria. The name is also that of one of the daughters of Zelophehad.{ejT}«mt:Numbers 26:33»

[[picture 1]]

## Before the monarchy

Its king stands last in the list of those Joshua defeated.«mt:Joshua 12:24» The city seems later to have been joined peacefully to Manasseh, as the story of Zelophehad's daughters indicates.{ejT}«mt:Numbers 36:11»

## A royal city

When Jeroboam's wife came to Tirzah and reached the threshold of the house, the boy died.«mt:1 Kings 14:17» Some hold that mention of Jeroboam's residence there is out of its time, and that the city became the capital only under Baasha.{ejT} Baasha's son Elah reigned there and was drinking himself drunk in his steward's house when Zimri conspired against him.«mt:1 Kings 16:8»«mt:1 Kings 16:9» Zimri reigned seven days; when the city was taken he burned the king's house over himself.«mt:1 Kings 16:15»«mt:1 Kings 16:18» Omri reigned six years at Tirzah, then bought the hill of Samaria and built there.«mt:1 Kings 16:23»«mt:1 Kings 16:24»

## Later history

Menahem marched from Tirzah against Shallum. The city seems to have been destroyed by the Assyrians at the same time as Samaria.{ejT}

## The site

Tirzah has been identified with a mound about 11 km northeast of Shechem near a plentiful spring. Excavations under R. de Vaux from 1946 to 1960 found an important Early Bronze Age town and, from the Israelite period, an apparently unfinished palace, which may reflect the move to Samaria.{ejT}
"""

ked=f"""**Kedesh** in Galilee was one of the principal cities of Upper Galilee in the Canaanite and Israelite periods, and one of the cities of refuge.{ejK}«mt:Joshua 20:7»

[[picture 1]]

## In Joshua

Its king is listed among those Joshua defeated.«mt:Joshua 12:22» It was a fortified city of Naphtali, was set apart as a city of refuge for one who had killed a person, and was given to the Levites.{ejK}«mt:Joshua 19:37»«mt:Joshua 20:7»«mt:Joshua 21:32»

## Conquest and later times

Tiglath-pileser III of Assyria took it in 733 or 732 BC. It continued to exist, eventually becoming a Hellenistic city in the territory of Tyre, and near it Jonathan the Hasmonean defeated the army of Demetrius II.{ejK}

## Barak's Kedesh

Deborah summoned Barak from Kedesh in Naphtali, and there he gathered ten thousand men.{J4} Heber the Kenite pitched his tent near a place of that name.{J4} This Kedesh is generally identified with the Galilean city, but Yohanan Aharoni argued that this seems unsound: the city is far from Mount Tabor, near which the battle was fought. A site east of Tabor has been proposed instead.{ejK}

## The site

Kedesh in Galilee is identified with Tell Qadis, a large mound overlooking the plateau west of the Huleh. A Roman temple there was partly excavated in the 1980s.{ejK} It is not the same place as Kadesh-barnea in the southern wilderness, or Kadesh on the Orontes.{ejK}
"""

hor=f"""**Hormah** was a Canaanite royal city on the border of the Negev of Judah, near Arad.{ejH}«mt:Joshua 12:14»

[[picture 1]]

## In the wilderness years

When Israelites went up into the hill country after Moses told them not to, the Amalekites and Canaanites living there beat them back as far as Hormah.«mt:Numbers 14:41»«mt:Numbers 14:42»«mt:Numbers 14:45» Later Israel vowed to Jehovah to devote the Canaanites' cities to destruction if they were given into its hand, did so, "and the name of the place was called Hormah."«mt:Numbers 21:2»«mt:Numbers 21:3»

## The name

The book of Judges tells that Judah and Simeon struck the Canaanites of Zephath, put the city to the ban, and that it was called Hormah.{J1} The name is thus explained from the Hebrew word for the ban. The Encyclopaedia Judaica holds that this explanation is contradicted by the appearance of Hormah in Egyptian execration texts of the nineteenth century BC.{ejH}

## Tribal town

It is listed among the towns of Simeon and also of Judah's southern district.«mt:Joshua 19:4»«mt:Joshua 15:30»{ejH} David sent part of the spoil taken from the Amalekites to those in Hormah.«mt:1 Samuel 30:30»{ejH}

## The site

Its location is disputed. Scholars are divided between Horvat Masos and Tell al-Milh, two sites at ancient wells east of Beersheba.{ejH}
"""

asa=f"""**Asaph** was a Levite musician of David's time, regarded as the ancestor of one of the chief families of temple singers.{ejA}

[[picture 1]]

## Before the ark

David appointed Levites to give thanks and praise before the ark, with Asaph as chief; he sounded the cymbals.«mt:1 Chronicles 16:4»«mt:1 Chronicles 16:5» He is also numbered among the Levite singers who took part in bringing up the ark to Jerusalem.{ejA} On that day David first appointed the giving of thanks "by the hand of Asaph and his brothers," and he left them there to minister before the ark continually.«mt:1 Chronicles 16:7»«mt:1 Chronicles 16:37»

## The Asaphites

Chronicles traces his descent from Gershom son of Levi and also calls him a seer. Of the singers, only members of his family appear in the list of those who returned from exile, and they evidently played a leading part in the music of the Second Temple.{ejA}

## The psalms of Asaph

Psalm 50 and Psalms 73 to 83 carry a heading that connects them with Asaph. The heading may rest on a tradition that he composed them, but it may also mean that they belonged to a collection the Asaphites sang, or were sung in their style.{ejA}

## Others of the name

The Bible has other men called Asaph, among them the father of Joah, Hezekiah's recorder, and the keeper of the Persian king's park, from whom Nehemiah was to get timber.{ejA}«mt:Nehemiah 2:8»
"""

che=f"""**The Cherethites and the Pelethites** were David's bodyguard, commanded by Benaiah son of Jehoiada.{isP}«mt:2 Samuel 8:18»«mt:2 Samuel 20:23»

[[picture 1]]

## In service

They crossed over with David when he fled Jerusalem before Absalom, and went out in pursuit of Sheba son of Bichri.«mt:2 Samuel 15:14»«mt:2 Samuel 15:18»«mt:2 Samuel 20:7» They went with Zadok, Nathan and Benaiah to bring Solomon on David's mule to Gihon, where Zadok used the horn of oil on him as the people hailed him king.{K1}

## The Cherethites as a people

A young Egyptian, the slave of an Amalekite, told David that his band had raided "the Negev of the Cherethites."«mt:1 Samuel 30:13»«mt:1 Samuel 30:14» Ezekiel and Zephaniah name the Cherethites alongside the Philistines and the seacoast.«mt:Ezekiel 25:16»«mt:Zephaniah 2:5»

## Origins

The International Standard Bible Encyclopedia takes it as certain that the Cherethites were a Philistine clan. The Greek translation of Ezekiel and Zephaniah calls them Cretans, though the translators may have been guided only by the sound; but the encyclopedia adds that "Zeus Cretagenes in Gaza suggests a connection with the island of Crete." Many ancient monarchs, it notes, kept a guard of foreign mercenaries.{isC} The same encyclopedia judges the name Pelethites probably a corrupt form of "Philistines."{isP}
"""

pub([("tirzah","Tirzah (city)","A royal city before Samaria",tir,[("Tell el-Farah North","Remains at the site identified with Tirzah.")]),
("kedesh","Kedesh (Galilee)","A city of refuge in Naphtali",ked,[("Tel Kedesh","Ruins at Tel Kedesh.")]),
("hormah","Hormah","A city on the edge of the Negev",hor,[("Tel Masos excavation","Tel Masos, one of the sites proposed for Hormah.")]),
("asaph","Asaph (musician)","David's chief of the singers",asa,[("David and the Ark of the Covenant Tissot","David dancing before the ark, a drawing by Tissot.")]),
("cherethites","Cherethites and Pelethites","The bodyguard of King David",che,[("anointing of Solomon painting","The anointing of Solomon.")])])
