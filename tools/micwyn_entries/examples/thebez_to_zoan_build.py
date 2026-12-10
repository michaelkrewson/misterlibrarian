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
iTh=isb('T/thebez','Thebez','W. Ewing'); jTh=ej('thebez','Thebez','M. Avi-Yonah and E. Orni')
iZa=isb('Z/zaphon','Zaphon','W. Ewing'); jZa=ej('zaphon','Zaphon','M. Avi-Yonah')
iZr=isb('Z/zarethan','Zarethan','G. F. Wright'); jZr=ej('zarethan','Zarethan','M. Avi-Yonah')
iZe=isb('Z/zered','Zered','W. Ewing'); jZe=ej('zered','Zered','M. Avi-Yonah')
iZo=isb('Z/zoan','Zoan','C. R. Conder'); jZo=ej('zoan','Zoan','A. R. Schulman')

th=f"""**Thebez** was a town where Abimelech was killed by a millstone thrown by a woman at the tower; the event was still remembered in David's time.«mt:Judges 9:50»«mt:Judges 9:53»«mt:2 Samuel 11:21»{iTh}{jTh}

## In the Bible

After Shechem, "Abimelech went on to Thebez, encamped against Thebez and took it."«mt:Judges 9:50» He "came to the tower and fought against it, and drew near to the door of the tower to burn it with fire."«mt:Judges 9:52» Then a certain woman "threw an upper millstone on" Abimelech's head and "cracked his skull",«mt:Judges 9:53» and he called the young man who carried his armor to finish him. Later the story is recalled in a message as a warning against going near a wall: "Did not a woman throw an upper millstone on him from the wall, so that he died at Thebez?"«mt:2 Samuel 11:21»

## Thebez in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a city in Mount Ephraim that refused submission to Abimelech, with a strong tower within the city into which the inhabitants gathered, climbing onto its roof. Ewing says Eusebius's Onomasticon places it 13 Roman miles from Neapolis (Nablus) on the road to Scythopolis, that there is no doubt it is represented by Tubas, a village about 10 miles from Nablus in a fertile district with many olive trees and rock-cut cisterns, and that according to the Samaritans the tomb of Neby Toba marks the grave of the patriarch Asher.{iTh}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the city was attacked by Abimelech after he suppressed the revolt of the Shechemites, so that it may be assumed to have been not far from Shechem and perhaps under its jurisdiction. Avi-Yonah says Abimelech captured the city and attacked the tower by burning the doors of the gate, that Eusebius locates the village 13 miles from Neapolis on the way to Scythopolis, that the Crusaders called the place Thopas in 1108, and that it is the present-day village of Tubas. Avi-Yonah adds that the identification of the village with the biblical Thebez is doubtful, since no remains of that time were found there and the similarity of the names is only superficial, and that some scholars view Tirzah as a corruption of Thebez.{jTh}

The Judaica entry continues, under the signature of E. Orni, with the modern village of Tubas, a Muslim-Arab village with municipal council status in Samaria near Nablus, whose population was 5,262 in the census of 1967 and 11,760 by 1997, with an economy based on field crops, vegetables, orchards and flocks.{jTh}

## Location

Both works report Eusebius's village 13 Roman miles from Neapolis on the road to Scythopolis and identify it with the modern Tubas. They differ on certainty: Ewing says there is no doubt, while Avi-Yonah accepts Tubas as Eusebius's village but doubts that it is the biblical Thebez. Ewing places the biblical city in Mount Ephraim, and Avi-Yonah, reasoning from the account, thinks it not far from Shechem.{iTh}{jTh}
"""

za=f"""**Zaphon** was a city of the tribe of Gad east of the Jordan, listed with Succoth among the cities of the kingdom of Sihon, and the place to which the men of Ephraim crossed over to confront Jephthah.«mt:Joshua 13:27»«mt:Judges 12:1»{iZa}{jZa}

## In the Bible

Gad's list of cities reads "and Succoth, and Zaphon, the rest of the kingdom of Sihon king of Heshbon".«mt:Joshua 13:27» After Jephthah's war, the men of Ephraim "were called out, and they crossed over to Zaphon and said to Jephthah" that they would burn his house.«mt:Judges 12:1» A family name appears among the sons of Gad: "Ziphion and Haggi".«mt:Genesis 46:16» Jephthah's burial is given as "in the cities of Gilead."«mt:Judges 12:7»

## Zaphon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a city east of the Jordan in the territory of Gad, named again in the Book of Judges as the place where Jephthah was met; Ewing says the Hebrew *tsaphonah* there should be translated "to Zaphon," not "northward." Ewing says the city must have lain well to the north of Gad, that according to the Talmud Amathus represented Zaphon, that one of the councils created by Gabinius sat there, and that it was a position of great strength. Ewing says Eusebius places it 21 Roman miles south of Pella, and Ewing identifies it with the modern Tell 'Amateh, on the south bank of Wady er-Rujeib, 15 miles south of Pella and nearly 5 miles north of the Jabbok; Ewing reports Buhl's objection that Tell 'Amateh corresponds to the Asophon of Josephus and judges the objection not well founded.{iZa}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Zaphon a city of the tribe of Gad, listed with Succoth and apparently north of it, since the enumeration goes from south to north. Avi-Yonah connects the name with a family in the genealogy of Gad (Ziphion in Genesis, Zephon in Numbers), that the city may have been occupied before the Israelite period, as its name, which recalls a Canaanite deity, suggests, and that it is possibly mentioned in one of the Amarna letters. Avi-Yonah says that some scholars assume Jephthah resided there, and that where the Hebrew text has his burial in a city of Gilead, the Septuagint reads "in his city, Zaphon." Avi-Yonah adds that the Jerusalem Talmud identifies Zaphon with Amathus, placed at a tell in the Wadi Rujeib (apparently Ewing's Tell 'Amateh), though this may be a confusion between a distinguishing epithet and the name (the city was known as "Zaphon near Amathus"), that Josephus calls it Asophon and says Alexander Yannai was defeated there by Ptolemy, king of Cyprus, that Glueck identifies it with Tell al-Qaws, about 3 miles (5 km) north of the assumed site of Succoth, and that Albright identifies it with a mound farther northwest near the Jordan.{jZa}

## Location

Both works report the Talmud's equation of Zaphon with Amathus, but Ewing accepts it and identifies Zaphon with Tell 'Amateh, while Avi-Yonah suspects a confusion and reports Glueck's identification with Tell al-Qaws, near Succoth, and Albright's with a mound near the Jordan. Josephus's Asophon figures differently: in Ewing it is the basis of Buhl's objection, and in Avi-Yonah it is the name of Zaphon itself.{iZa}{jZa}
"""

zr=f"""**Zarethan** was a place in the Jordan Valley near Adam, named in the account of the crossing of the Jordan and in the description of where Solomon's craftsmen cast the Temple vessels; its site is disputed.«mt:Joshua 3:16»«mt:1 Kings 7:46»{iZr}{jZr}

## In the Bible

When Israel crossed the Jordan, the waters "rose up in one heap very far away, from Adam, the city that is beside Zarethan".«mt:Joshua 3:16» Solomon's district list includes "all Beth-shean, which is beside Zarethan below Jezreel".«mt:1 Kings 4:12» The vessels of the Temple were cast in the plain of the Jordan, "in the thickness of the ground, between Succoth and Zarethan."«mt:1 Kings 7:46» The Midianites fled "as far as Beth-shittah toward Zererah",{P("Judges",7)} a name that the reference works treat as a form of Zarethan or Zeredah.

## Zarethan in the reference works

G. F. Wright, in the International Standard Bible Encyclopedia, describes a city near Adam according to the account of the crossing of the Jordan (a name omitted there by the Septuagint), and says Adam is probably to be identified with Tell Damieh at the mouth of the Jabbok. Wright notes that the book of Kings places it in connection with Beth-shean and that, in the verse about the Temple vessels, the Hebrew text has "between Succoth and Zarethan" where some read "the ford of Adamah"; that Chronicles gives the name as Zeredah, which in Kings is the birthplace of Jeroboam son of Nebat; and that Zererah is probably a misreading of Zeredah, from the similarity of the Hebrew letters daleth and resh. Wright says the place has not been positively identified and that the suggestion that the name means a great or lofty rock has without sufficient reason been taken to refer to a conspicuous peak that projects from the mountains of Ephraim.{iZr}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it a site near Adam, mentioned in the damming of the Jordan and the flight of the Midianites (as Zererah). Avi-Yonah says Beth-shean, in Solomon's fifth district, is described as beside Zarethan, but most scholars emend the verse by transposing Zarethan to its end, placing it near Jokneam. Avi-Yonah says the identification is disputed, some scholars placing it west of the Jordan and others east, and that of the latter Mazar identifies it with a large settlement between Adam and Succoth, while Glueck proposed a mound farther north, which Albright identifies with Zaphon. Avi-Yonah reports that excavations at that mound under Pritchard revealed Canaanite occupation and an Israelite city of the tenth to eighth centuries BC with a casemate wall 17 feet thick, houses with pillared courts and a weaving room with 72 loom weights, and, from an earlier period, a roofed staircase of 84 steps leading from the city to the spring.{jZr}

## Location

Both works connect Zarethan with Adam and Succoth and with the forms Zeredah and Zererah. They differ on the site: Wright places it near Adam, which he locates at Tell Damieh, and says the place has not been positively identified, while Avi-Yonah says the question is in dispute and reports proposals on both sides of the Jordan.{iZr}{jZr}
"""

ze=f"""**Zered** is the wadi, called a brook or valley, that Israel crossed before reaching the Arnon; its crossing marked the end of the thirty-eight years of wandering after Kadesh-barnea.«mt:Numbers 21:12»«mt:Deuteronomy 2:14»{iZe}{jZe}

## In the Bible

After setting out from the previous camp, "they journeyed, and camped in the valley of Zered."«mt:Numbers 21:12» In the retelling, "we crossed the brook Zered."«mt:Deuteronomy 2:13» The interval is stated: "the days that we walked from Kadesh-barnea until we crossed the brook Zered were thirty-eight years".«mt:Deuteronomy 2:14»

## Zered in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, calls it a *nachal*, or "torrent valley," where Israel encamped before reaching the Arnon, and says the crossing of the brook Zered marks the end of the thirty-eight years in the desert. Ewing says it has often been identified with Wady el-'Achsa, running up from the southeastern corner of the Dead Sea, but that a fatal objection is that the host had entered the wilderness east of Moab before crossing the Zered, while Wady el-'Achsa must have formed the southern boundary of Moab. Ewing concludes with certainty that one of the branches of Wady Kerak is intended, but which, it is impossible now to say.{iZe}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the Zered is a river valley described as a camping place of the Israelites before the flanking movement that brought them to Jahaz, that the crossing of the deep rift in the mountains made a deep impression on the Israelites, and that it served as the terminal point for the account of the wanderings after Kadesh-barnea. Avi-Yonah reports that later Jewish literature gives the Zered as the border of the area held by the returning exiles, that Eusebius mentions it without localizing it, and that the Madaba map shows it south of Kerak. According to Avi-Yonah, most scholars identify it with a wadi that flows in a deep rift for about 28 miles (45 km) from east to west to the Dead Sea.{jZe}

## Identification

The works appear to differ. Ewing rejects the identification with Wady el-'Achsa, which runs up from the southeast corner of the Dead Sea, and prefers a branch of Wady Kerak; the wadi that Avi-Yonah names appears to be the same, and Avi-Yonah reports it as the identification of most scholars, noting also the Madaba map's placing south of Kerak.{iZe}{jZe}
"""

zo=f"""**Zoan** (Egyptian Djanet, Greek Tanis) was an ancient city in the eastern Nile Delta, named in the Bible as built seven years after Hebron, and as a seat of princes in the prophets' oracles against Egypt.«mt:Numbers 13:22»{iZo}{jZo}

## In the Bible

The account of the spies in the Negev notes: "Now Hebron was built seven years before Zoan in Egypt."«mt:Numbers 13:22» The reference works add that Zoan is named in the prophecies of Isaiah and Ezekiel and, as the field of Zoan, in a psalm.{iZo}{jZo}

## Zoan in the reference works

C. R. Conder, in the International Standard Bible Encyclopedia, says the site is the only one connected with the history of Israel in Egypt before the exodus that is certainly fixed, identified with the present village of San at the old mouth of the Bubastic branch of the Nile, about 18 miles southeast of Damietta. Conder says the name is supposed to mean "migration," that monuments of the sixth Egyptian dynasty have been found there, and that the capital of a later Egyptian dynasty, about 800 to 700 BC, was at this city, which explains why Isaiah mentions its "princes." Conder says the field of Zoan in the psalm appears equivalent to the land of Goshen, that Zoan was the capital of the Hyksos rulers and is probably the site of Avaris, and that the city was rebuilt by Rameses II in the fourteenth century BC and known as Pa-Ramessu. Conder describes the site as a small hamlet west of huge mounds of its ancient temple, where a sphinx, statues, a figure of Rameses II and obelisks have been excavated.{iZo}

A. R. Schulman, in the Encyclopaedia Judaica, gives the Egyptian name Djanet and the modern San, in the eastern Delta, and says attempts have been made to identify it with the Hyksos capital Avaris. Schulman cites an Egyptian text of about 1330 BC commemorating the 400th year of the god Set in Avaris, and says the New Kingdom, particularly the period of Ramses II, is well represented at Tanis, though the city rose to preeminence as the chief city of Egypt only after the New Kingdom, in the Twenty-First Dynasty. Schulman says a Tanite king campaigned against Gezer and gave it as dowry to the daughter who became Solomon's wife, that the prophets' mentions of Tanis refer to a different dynasty, the Twenty-Second (Libyan) Dynasty, some of whose rulers continued to reside and be buried there, and that the field of Zoan attested on late statues and stelae may have been an alternative name for the city but was more probably the name of the surrounding region.{jZo}

## Dynasties and the field of Zoan

The works differ on Avaris and on the field of Zoan. Conder says Zoan was the capital of the Hyksos and probably the site of Avaris, while Schulman says only that attempts have been made to identify it with Avaris; Conder takes the field of Zoan as equivalent to Goshen, while Schulman says it was more probably the region around the city. Both tie the prophets' mentions of Zoan to a later period of the city's prominence, which Schulman names as the Twenty-Second (Libyan) Dynasty.{iZo}{jZo}
"""

pub([("thebez","Thebez","The Ephraimite tower town where Abimelech died",th,[]),
("zaphon","Zaphon","The Gadite city where Ephraim confronted Jephthah",za,[]),
("zarethan","Zarethan","The Jordan Valley place near Adam and Succoth",zr,[]),
("zered","Zered","The wadi at the end of the desert wandering",ze,[]),
("zoan","Zoan","The Nile Delta city of Tanis",zo,[])])
