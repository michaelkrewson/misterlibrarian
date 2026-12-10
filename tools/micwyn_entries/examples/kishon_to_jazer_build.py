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
iKi=isb('K/kishon','Kishon','W. Ewing'); jKi=ej('kishon','Kishon','M. Avi-Yonah')
iRi=isb('R/riblah','Riblah','W. M. Christie'); jRi=ej('riblah','Riblah')
iGi=isb('G/gibbethon','Gibbethon','W. Ewing'); jGi=ej('gibbethon','Gibbethon','M. Avi-Yonah')
iKe=isb('K/kedemoth','Kedemoth'); jKe=ej('kedemoth','Kedemoth','M. Avi-Yonah')
iJa=isb('J/jazer','Jazer','W. Ewing'); jJa=ej('jazer','Jazer','M. Avi-Yonah')

ki=f"""**Kishon** (Hebrew *Qishon*) is the river that drains the Jezreel Valley and reaches the Mediterranean near Haifa; its banks were the scene of the defeat of Sisera and of the slaughter of the prophets of Baal after Elijah's contest on Carmel.{P("Judges",4)}«mt:1 Kings 18:40»{iKi}{jKi}

## In the Bible

Barak is told, "I will draw Sisera, the commander of Jabin's army, with his chariots and his multitude, to you at the brook Kishon."{P("Judges",4)} "Sisera gathered all his chariots," and all the people with him, "from Harosheth-goiim to the brook Kishon."{P("Judges",4)} In Deborah's song, "The brook Kishon swept them away, that ancient brook, the brook Kishon."{P("Judges",5)} After the contest on Mount Carmel, Elijah had the prophets of Baal seized and "brought them down to the brook Kishon and slaughtered them there."«mt:1 Kings 18:40» The border of Zebulun's third lot is described as reaching "the brook that is before Jokneam"«mt:Joshua 19:10»«mt:Joshua 19:11» which Ewing thinks is probably the Kishon and Avi-Yonah reports that some scholars take as another name for it.{iKi}{jKi}

## The Kishon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a stream, now el-MuqaTTa', that drains the plain of Esdraelon west of the watershed, gathering water from the slopes of Gilboa, the spring at Jenin and the fountains near Megiddo, and flowing in a trench about 20 feet deep through the plain to the sea near Haifa. Ewing says the upper reaches dry up in summer, that heavy rain fills the trench and turns the soft soil to mud, which explains the disaster that overtook the heavily armed cavalry and chariots of Sisera, and that Judges 5:21's phrase usually rendered "that ancient river" is not easy to interpret: G. A. Smith reads "torrent of spates," and others think it may refer to a different stream. Ewing adds that the name may mean the "tortuous" stream.{iKi}

M. Avi-Yonah, in the Encyclopaedia Judaica, gives the river a total length of 25 miles (40 km), perennial only for the last 6 miles (10 km), and says its swampy character made it a serious obstacle to transport in early times. Avi-Yonah says the chariots of the Canaanites mired in the swamps of the Kishon basin, that the river is praised in the Song of Deborah, and that the victory is also commemorated in Psalm 83:10. Avi-Yonah notes that Pliny calls it Pacida, the Crusaders Cyson, and that the idea that the biblical Kishon is a stream flowing east from Mount Tabor is usually rejected.{jKi}
"""

ri=f"""**Riblah** was a town in the land of Hamath in Syria, on the highway between Egypt and Mesopotamia, where Pharaoh Neco imprisoned Jehoahaz of Judah and Nebuchadnezzar made his headquarters during the last siege of Jerusalem; the name also occurs in descriptions of Israel's northeastern boundary.«mt:Numbers 34:11»«mt:Ezekiel 6:14»{iRi}{jRi}

## In the Bible

Israel's eastern boundary is described: "the border shall go down from Shepham to Riblah, east of Ain."«mt:Numbers 34:11» Ezekiel's oracle ends in a desolate land "more than the wilderness toward Diblah,"«mt:Ezekiel 6:14» which the International Standard Bible Encyclopedia says should probably be read Riblah and the Encyclopaedia Judaica reads as Riblah. The reference works also tell of events at Riblah recorded in Kings and Jeremiah: Neco's deposing of Jehoahaz (2 Kings 23:33-34) and the taking of Zedekiah to Nebuchadnezzar (2 Kings 25; Jeremiah 39 and 52).{iRi}{jRi}

## Riblah in the reference works

W. M. Christie, in the International Standard Bible Encyclopedia, writes that Riblah first appears in history in 608 BC, when Pharaoh Neco, after defeating Josiah at Megiddo, made it his headquarters, deposed Jehoahaz, fixed the tribute of Judah and appointed Jehoiakim. In 588 BC, Christie says, Nebuchadnezzar made it his headquarters and from it directed the subjugation of Jerusalem; when the city fell, Zedekiah was brought to Riblah, where his sons were slain before him and he was blinded, and he was taken to Babylon. Christie identifies the site with the village of Ribleh, 35 miles northeast of Baalbek, and praises its position by the springs of the Orontes at the dividing point of many routes between north and south Syria. Christie would read Riblah for Diblah in Ezekiel 6:14, and, for a second Riblah in Numbers 34:11, says the Septuagint probably preserves the reading "to Harbel," to be sought near Hermon.{iRi}

The Encyclopaedia Judaica entry (unsigned) places the town between Lebo-Hamath and Kadesh on the Orontes, south of Lake Homs, at the crossroads of the military highways to Mesopotamia and Egypt, and says that, perhaps because it was better known, Ezekiel 6:14 names it instead of Lebo-Hamath as the theoretical northern limit of the land of Israel. It dates the deposing of Jehoahaz to 609 BC, says Nebuchadnezzar chose Riblah as his headquarters in his last campaign against Jerusalem in 588-586 BC, and calls the Shepham Hariblah of Numbers 34:11 a still unidentified boundary point.{jRi}
"""

gi=f"""**Gibbethon** was a Philistine-held town in the plain assigned to Dan and to the Kohathite Levites, where Israel's army twice camped in sieges that were interrupted by the overthrow of a king.«mt:Joshua 19:44»«mt:1 Kings 15:27»«mt:1 Kings 16:15»{iGi}{jGi}

## In the Bible

Dan's town list reads "Eltekeh, and Gibbethon, and Baalath,"«mt:Joshua 19:44» and the Levitical list gives "Eltekeh with its pasture-land, Gibbethon with its pasture-land"«mt:Joshua 21:23» among the Danite cities. Baasha conspired against King Nadab and "struck him at Gibbethon, which belonged to the Philistines, while Nadab and all Israel were besieging Gibbethon."«mt:1 Kings 15:27» Later, "the people were camped against Gibbethon, which belonged to the Philistines,"«mt:1 Kings 16:15» when they heard of Zimri's conspiracy, and "all Israel made Omri, the commander of the army, king over Israel that day in the camp."«mt:1 Kings 16:16»

## Gibbethon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, places Gibbethon in the plain in Dan's lot, notes that it was later in the hands of the Philistines, and suggests it may possibly be identified with Kibbiah, about 16 miles southeast of Jaffa, though no certain identification is possible.{iGi}

M. Avi-Yonah, in the Encyclopaedia Judaica, says its listing as a Levitical city apparently marks it as a Davidic administrative center (it is absent from the parallel list in 1 Chronicles 6), that it may be in the list of Thutmose III (about 1469 BC, no. 103), and that the sieges of Nadab and again of Elah were both unsuccessful because revolutions broke out among the besiegers. Avi-Yonah says it is generally identified with Tell Gibbethon, southwest of Gezer, a prominent mound with pottery from the Chalcolithic to the Arabic periods.{jGi}
"""

ke=f"""**Kedemoth** was a town in Reuben east of the Jordan, assigned to the Merarite Levites, and gave its name to the wilderness from which Moses sent messengers to Sihon king of Heshbon.«mt:Deuteronomy 2:26»«mt:Joshua 13:18»{iKe}{jKe}

## In the Bible

Moses recalls, "I sent messengers from the wilderness of Kedemoth to Sihon king of Heshbon, with words of peace."«mt:Deuteronomy 2:26» Reuben's cities include "Jahaz, and Kedemoth, and Mephaath."«mt:Joshua 13:18» The International Standard Bible Encyclopedia adds that it was assigned to the Merarite Levites (Joshua 21:37; 1 Chronicles 6:79),{iKe} and the Encyclopaedia Judaica that it was a Levitical city of Reuben together with its surrounding open land (1 Chronicles 6:64).{jKe}

## Kedemoth in the reference works

The International Standard Bible Encyclopedia entry (unsigned) gives the Hebrew *qedhemoth*, "eastern parts," says the town must probably be sought on the upper course of the Arnon, and reports Buhl's suggestion of Umm er-Resas.{iKe}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the identification proposed for the wilderness is the desert east of the settled area of Moab where the Arnon River begins, and that the city has been identified with one of two tells in the adjoining cultivated area, both with upper Nabatean levels, one of which also contains the remains of a large Moabite fortress.{jKe}
"""

ja=f"""**Jazer** was an Amorite town east of the Jordan, taken by Israel, held by Gad and assigned to the Merarite Levites, in a fertile pasture country.«mt:Numbers 21:32»«mt:Numbers 32:35»{iJa}{jJa}

## In the Bible

"Moses sent to spy out Jazer, and they captured her daughter-towns."«mt:Numbers 21:32» A list of towns in Numbers 32 includes "Atroth-shophan, and Jazer, and Jogbehah,"«mt:Numbers 32:35» and Gad's border "was Jazer, and all the cities of Gilead."«mt:Joshua 13:25» When the census party crossed the Jordan, they "camped at Aroer, to the right of the city that is in the middle of the wadi of Gad, and toward Jazer."«mt:2 Samuel 24:5»{iJa}{jJa} W. Ewing cites Isaiah 16:8-9 and Jeremiah 48:32 for the fruitfulness of the country,{iJa} and the Encyclopaedia Judaica cites them for its later possession by Moab.{jJa}

## Jazer in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a spacious pasture country that drew the flock-masters of Gad, and says the Onomasticon puts Jazer 10 Roman miles west of Philadelphia ('Amman). Ewing reports that many identify it with Khirbet Car, about 5 miles west of 'Amman, that Cheyne suggests Yajuz on the Wady Zorby with extensive Roman remains, that Yajuz lies north of 'Amman and not west, where Eusebius puts Jazer, and that neither identification is certain.{iJa}

M. Avi-Yonah, in the Encyclopaedia Judaica, says that Eusebius puts it 8 or 10 Roman miles west of Philadelphia, that it is usually identified with a ruin 6 miles (10 km) west of Amman, and that G. M. Landes has suggested a ruin 1¼ miles (2 km) northeast of Amman. Avi-Yonah says that David installed a governor from the Hebronites at Jazer (1 Chronicles 26:31), that the city later fell to the Moabites, and that Judas Maccabeus captured it.{jJa}
"""

pub([("kishon","Kishon","The river of the Jezreel Valley",ki,[]),
("riblah","Riblah","The Syrian headquarters of Neco and Nebuchadnezzar",ri,[]),
("gibbethon","Gibbethon","The besieged Philistine town where Omri was made king",gi,[]),
("kedemoth","Kedemoth","The Reubenite town and wilderness east of the Jordan",ke,[]),
("jazer","Jazer","The Amorite pasture town taken by Israel",ja,[])])
