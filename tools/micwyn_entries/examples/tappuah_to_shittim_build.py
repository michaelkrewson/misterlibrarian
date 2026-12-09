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
iT=isb('T/tappuah-(1)','Tappuah (1)','W. Ewing'); iK=isb('K/kenaz-kenez','Kenaz; Kenez'); iP=isb('P/peor','Peor','W. Ewing'); iC=isb('C/cozbi','Cozbi'); iS=isb('S/shittim','Shittim','W. Ewing')
jT=ej('tappuah','Tappuah','Michael Avi-Yonah'); jC=ej('cozbi','Cozbi'); jZ=ej('zimri','Zimri','Gershon Bacon')
J1=P("Judges",1); J3=P("Judges",3)

tap=f"""**Tappuah** is the name of towns in the Bible, among them a place on the border between Ephraim and Manasseh.«mt:Joshua 17:8»{iT} The word means "apple".{iT}

## The royal city

The king of Tappuah is listed among the kings whom Joshua defeated.«mt:Joshua 12:17»{jT} W. Ewing writes that this may be the border town, but that there is nothing to decide the point;{iT} Michael Avi-Yonah takes the two to be the same.{jT}

## On the tribal border

The boundary of Ephraim ran from Tappuah westward to the brook of Kanah.«mt:Joshua 16:8» The land of Tappuah belonged to Manasseh, while the town itself belonged to the sons of Ephraim.«mt:Joshua 17:8» Avi-Yonah places it south of Shechem and reports as the accepted identification Sheikh Abu Zarad, near a spring.{jT} Ewing held that no identification was possible.{iT}

## In the Shephelah

Another Tappuah, in the Shephelah of Judah, is named with Zanoah, En-gannim and Enam.«mt:Joshua 15:34»{iT} No quite satisfactory identification of it had been suggested when Ewing wrote.{iT}
"""

ken=f"""**Kenaz** is a name borne in the Bible by the father of Othniel and by a grandson of Esau who ranked among the chiefs of Edom.{iK}

## Father of Othniel

The man who captured a town and was given Caleb's daughter Achsah as his wife is called "Othniel the son of Kenaz, the brother of Caleb".«mt:Joshua 15:17» In Judges the wording is "Caleb's younger brother".{J1} Othniel son of Kenaz was raised up as a deliverer of Israel and judged it.{J3}

## Chief in Edom

Kenaz is listed among the sons of Eliphaz, Esau's firstborn, and as one of the chiefs descended from Esau.«mt:Genesis 36:11»«mt:Genesis 36:15»«mt:Genesis 36:42»
"""

peo=f"""**Peor** was a height in Moab, and also the name attached to the god Baal-peor and to Israel's offense in his worship.«mt:Numbers 23:28»«mt:Numbers 25:3»{iP}

## The height

Balak, king of Moab,«mt:Micah 6:5» took Balaam to the top of Peor, overlooking the Jeshimon, the last of three heights from which Balaam was to curse Israel.«mt:Numbers 23:28»{iP} W. Ewing reports that Eusebius placed it on the way between Livias and Heshbon, and that Buhl would identify it with Jebel el-Mashaqqar.{iP}

## The matter of Peor

While Israel was at Shittim the people joined in sacrifices to the gods of Moab and yoked themselves to Baal-peor, and a plague followed.«mt:Numbers 25:1»«mt:Numbers 25:2»«mt:Numbers 25:3»«mt:Numbers 25:9» The episode is recalled simply as "the matter of Peor" or "the iniquity of Peor".«mt:Numbers 31:16»«mt:Joshua 22:17» Ewing notes that in those places Peor is a divine name standing for Baal-peor.{iP} Deuteronomy cites the destruction of those who followed the Baal of Peor as something the people had seen with their own eyes.«mt:Deuteronomy 4:3»
"""

coz=f"""**Cozbi** daughter of Zur was a Midianite woman of a leading family, killed with the Israelite Zimri during the affair at Shittim.«mt:Numbers 25:14»«mt:Numbers 25:15»{iC}

## Her death

While the congregation was weeping at the entrance of the tent of meeting, an Israelite brought the woman near before the eyes of Moses and the people. Phinehas, grandson of Aaron, followed them into the chamber with a spear and ran both through, and the plague was checked.«mt:Numbers 25:6»«mt:Numbers 25:7»«mt:Numbers 25:8» The man was Zimri son of Salu, a chief among the Simeonites; her father Zur was head of the peoples of a father's house in Midian.«mt:Numbers 25:14»«mt:Numbers 25:15»

## Afterward

Israel was told to strike the Midianites, because of their wiles in the matter of Peor and in the matter of Cozbi.«mt:Numbers 25:17»«mt:Numbers 25:18»

## The name

The International Standard Bible Encyclopedia explains it as "deceitful";{iC} the Encyclopaedia Judaica compares an Akkadian word meaning "voluptuous, well developed".{jC}
"""

shi=f"""**Shittim**, "the acacias", was Israel's last camp east of the Jordan before the crossing into Canaan.«mt:Joshua 3:1»{iS}

## The camp

It is also called Abel-shittim, in the plains of Moab.«mt:Numbers 33:49»{iS} There the people began to join the daughters of Moab and the worship of Baal-peor.«mt:Numbers 25:1»«mt:Numbers 25:3» From Shittim Joshua sent two men secretly to look at the land and Jericho, and from there Israel set out for the Jordan.«mt:Joshua 2:1»«mt:Joshua 3:1»

## In Micah

The prophet calls on the people to remember what Balak devised and how Balaam answered him, "from Shittim to Gilgal", so as to know the righteous acts of Jehovah.«mt:Micah 6:5»

## Location

Josephus places the camp near the Jordan where the city of Abila later stood, among palm trees. W. Ewing suggests that it may be Khirbet el-Kefrain, where there are many acacias. Joel's valley of Shittim, he argues, must be a different place, west of the Jordan.{iS}
"""

pub([("tappuah","Tappuah","A town on the border of Ephraim and Manasseh",tap,[]),
("kenaz","Kenaz","Father of Othniel, and a chief of Edom",ken,[]),
("peor","Peor (Moab)","A height in Moab and the offense named after it",peo,[]),
("cozbi","Cozbi","The Midianite woman killed at Shittim",coz,[]),
("shittim","Shittim (place)","Israel's last camp before the Jordan",shi,[])])
