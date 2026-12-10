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
iSa=isb('S/sardis','Sardis','E. J. Banks'); jSa=ej('sardis','Sardis')
iPa=isb('P/pamphylia','Pamphylia','E. J. Banks'); jPa=ej('pamphylia','Pamphylia','I. Gafni')
iIb=isb('I/ibleam','Ibleam','W. Ewing'); jIb=ej('ibleam','Ibleam','M. Avi-Yonah')
iIj=isb('I/ijon','Ijon','W. Ewing'); jIj=ej('ijon','Ijon','M. Avi-Yonah')
iJa=isb('J/jarmuth','Jarmuth','E. W. G. Masterman'); jJa=ej('jarmuth','Jarmuth','M. Avi-Yonah')

sa=f"""**Sardis** was the capital of the ancient kingdom of Lydia in western Asia Minor and later the home of one of the seven congregations addressed in the book of Revelation.{P("Revelation",1)}«mt:Revelation 3:1»{iSa}{jSa}

## In the Bible

The vision's command is "What you see, write in a scroll and send to the seven congregations: to Ephesus, and to Smyrna, and to Pergamum, and to Thyatira, and to Sardis, and to Philadelphia, and to Laodicea."{P("Revelation",1)} The letter to Sardis says, "I know your works, that you have a name that you are alive, and you are dead."«mt:Revelation 3:1» It urges, "Become watchful, and strengthen what remains,"«mt:Revelation 3:2» warns "I will come like a thief,"«mt:Revelation 3:3» and notes that "you have a few names in Sardis who have not soiled their garments, and they will walk with me in white, because they are worthy."«mt:Revelation 3:4»

Obadiah's last verses speak of "the exiles of Jerusalem who are in Sepharad";{P("Obadiah",1)} the Encyclopaedia Judaica says Sardis is most probably this Sepharad.{jSa}

## Sardis in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, describes Sardis as one of the oldest and most important cities of Asia Minor and capital of Lydia until 549 BC, on the northern slope of Mount Tmolus with its acropolis on a spur and the river Pactolus at its base. Banks says the acropolis was scaled by a Median soldier in 549 BC and by a Cretan in 218 BC (compare Revelation 3:2-3), that the Ionians burned the city in 501 BC, that it surrendered to Alexander in 334 BC, passed to Antigonus in 322 and the Seleucids in 301, became free in 190 BC as part of the empire of Pergamos and then part of the Roman province of Asia, and was destroyed by an earthquake in AD 17 after which Tiberius remitted its taxes and rebuilt it. Banks says it became the capital of Lydia again in AD 295, had a bishop in the early Christian age, and was so completely destroyed by Tamerlane in 1402 that it was never rebuilt; Banks notes the temple of Cybele, the gold of the Pactolus, and the first striking of gold and silver coins there.{iSa}

The Encyclopaedia Judaica entry (unsigned) dates Sardis's greatness as a world capital under the Mermnad dynasty (about 680-547 BC), culminating under Croesus, and notes its role as a Hellenistic royal capital, its rebuilding after the earthquake of AD 17, and its destruction by Khosrau II of Persia in AD 616. It says that after Antiochus III destroyed and then refounded the city (215-213 BC) his viceroy Zeuxis brought in Jewish settlers from Mesopotamia, and that Roman decrees cited by Josephus show a Jewish place of assembly "from the beginning" and a synagogue by the first century BC. The entry describes the huge synagogue discovered in 1962, over 120 meters long and 18 meters wide, on the main avenue as part of the Roman gymnasium complex, with a forecourt, a prayer hall estimated to hold up to a thousand, mosaics, 80 Greek donor inscriptions and fragments of 18 menorahs; it was renovated about AD 400 and destroyed in 616.{jSa}
"""

pa=f"""**Pamphylia** was a coastal district on the southern shore of Asia Minor, passed through by Paul and his companions and named in the list of lands in Acts 2.«mt:Acts 2:10»«mt:Acts 13:13»{iPa}{jPa}

## In the Bible

A list of peoples in Acts 2 includes "Phrygia and Pamphylia, Egypt and the parts of Libya around Cyrene."«mt:Acts 2:10» Paul and his companions, "putting out to sea from Paphos, came to Perga in Pamphylia; but John, withdrawing from them, returned to Jerusalem."«mt:Acts 13:13» Having "passed through Pisidia, they came into Pamphylia,"«mt:Acts 14:24» and later Paul insisted that they should not take along "this man, who had deserted them in Pamphylia and had not gone with them to the work."«mt:Acts 15:38» On the voyage to Rome the party sailed "across the open sea along Cilicia and Pamphylia."«mt:Acts 27:5»

## Pamphylia in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, describes a country along the southern coast of Asia Minor, bounded by Pisidia on the north, Isauria on the east and Lycia on the west, at first a narrow low-lying strip about 20 miles long, enclosed by the Taurus Mountains and watered by the Cestrus and Cataractes. Banks says it was, unless in prehistoric times, never an independent kingdom, passing successively to Lydia, Persia, Macedonia, Pergamos and Rome; that a Greek colony settled there in the fifth century BC but Greek ceased to be spoken before Alexander; that Perga became the center of the worship of Artemis of Perga, that Attalia, founded by Attalus III Philadelphus (159-138 BC), became the chief port, and that about the beginning of the Christian era Side was the chief city. Banks adds that Christianity was introduced by Paul and Barnabas but was slow to be established.{iPa}

I. Gafni, in the Encyclopaedia Judaica, notes that Pamphylia is among the countries named in a Roman decree quoted in 1 Maccabees 15 (142 BC), from which many scholars infer a Jewish community there, but says there is only sparse information: Side in 1 Maccabees 15:23, a late Byzantine inscription from Side, Philo, and Acts 2:10. Gafni says Josephus mentions no such community and refers to the area mainly in connection with Herod, who was nearly shipwrecked not far from Pamphylia on his way to Rome in 40 BC.{jPa}
"""

ib=f"""**Ibleam** was a Canaanite town assigned to Manasseh within the territory of Issachar, by which King Ahaziah of Judah was struck down as he fled from Jehu.«mt:Joshua 17:11»«mt:2 Kings 9:27»{iIb}{jIb}

## In the Bible

Manasseh's holdings included "Ibleam and its towns,"«mt:Joshua 17:11» but "Manasseh did not drive out" its inhabitants, and "the Canaanite was determined to dwell in that land."{P("Judges",1)} When Jehu pursued Ahaziah king of Judah, he said, "Strike him in the chariot"«mt:2 Kings 9:27» — "at the ascent of Gur, which is by Ibleam."«mt:2 Kings 9:27» Ahaziah then fled to Megiddo and died there.«mt:2 Kings 9:27» Both reference works note that the Levitical list of 1 Chronicles 6 names the town Bileam.{iIb}{jIb}

## Ibleam in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the name appears as Bileam in 1 Chronicles 6:70 and probably corresponds to Belmen in Judith. Ewing identifies it with the ruin of Bel'ameh, west of the valley through which the road runs south, about half a mile from Jenin, proposes that in 2 Kings 15:10 the awkward Hebrew "before the people" be read "in Bileam" (where Shallum killed Zechariah), and suggests that "Gath-rimmon" in Joshua 21:25 may be a clerical error for Ibleam.{iIb}

M. Avi-Yonah, in the Encyclopaedia Judaica, notes that Ibleam appears as no. 43 after Taanach in the list of Thutmose III (about 1469 BC), that it was tributary and not conquered according to Judges 1:27, that the Lucian version of the Septuagint places Zechariah's killing by Shallum at Ibleam, and that Judith 4:4 and 7:3 mention Belmain near Dothan. Avi-Yonah locates the name at Wadi and Tell Balameh, 12½ miles (20 km) south of Afulah, where the large tell guards the ascent to the valley of Dothan and sherds from the Early Bronze Age to the Israelite period and a rock-cut tunnel to a spring have been found.{jIb}
"""

ij=f"""**Ijon** was a town in the far north of Israel, in Naphtali, captured by Ben-hadad of Aram in the reign of Baasha and later taken by Tiglath-pileser III of Assyria.«mt:1 Kings 15:20»{iIj}{jIj}

## In the Bible

When Ben-hadad "listened to King Asa," he "sent the chiefs of his armies against the cities of Israel, and struck Ijon and Dan and Abel-beth-maacah and all Chinneroth, with all the land of Naphtali."«mt:1 Kings 15:20» W. Ewing cites 2 Kings 15:29 for a similar fate at the hands of Tiglath-pileser in the reign of Pekah.{iIj}

## Ijon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the name survives in Merj A'yun, "meadow of springs," a rich oval plain northwest of Tell el Qady where the Litany turns sharply west, and that the ancient city may be represented by Tell Dibbin, an important site north of the plain.{iIj}

M. Avi-Yonah, in the Encyclopaedia Judaica, lists two. The northern city is possibly named in Egyptian Execration Texts (nineteenth-eighteenth century BC) and in the list of Thutmose III (about 1469 BC), appears in the Bible in the campaign of Ben-hadad (about 895 BC), and fell again to Tiglath-pileser III in 733/2 BC; it appears in rabbinic sources as Nikbatah de-Iyun among the borders of the land held by the returnees from Babylon, early Arabic writers give it a name of their own, and it was apparently abandoned in early Arabic times. Avi-Yonah identifies it with a tell near a source of the Jordan. The second Ijon was a village of Hippos (Susitha) east of the Sea of Galilee, inhabited by Jews and declared free of tithes, which some scholars take for the Ain on Canaan's eastern border (Numbers 34:11).{jIj}
"""

ja=f"""**Jarmuth** was a Canaanite royal city in the Judean Shephelah whose king, Piram, joined the coalition against Gibeon in Joshua's time, and the name of a Levitical town in Issachar.«mt:Joshua 10:3»«mt:Joshua 21:29»{iJa}{jJa}

## In the Bible

"Adoni-zedek king of Jerusalem sent to Hoham king of Hebron, and to Piram king of Jarmuth, and to Japhia king of Lachish, and to Debir king of Eglon,"«mt:Joshua 10:3» saying that they should help against Gibeon. The five kings, "the king of Jerusalem, the king of Hebron, the king of Jarmuth, the king of Lachish, the king of Eglon,"«mt:Joshua 10:5» were defeated, and Joshua's men later had them brought out "from the cave."«mt:Joshua 10:23» The list of defeated kings includes "the king of Jarmuth, one."«mt:Joshua 12:11» In Judah's Shephelah list, the town appears as "Jarmuth, and Adullam, Socoh, and Azekah."«mt:Joshua 15:35» The Levitical list for Gershon's families names "Jarmuth with its pasture-land, En-gannim with its pasture-land."«mt:Joshua 21:29» Masterman notes that Nehemiah 11:29 names Jarmuth with Zorah, Zanoah and Adullam{iJa}, and Avi-Yonah reads the verse as a resettlement of the town in Nehemiah's time.{jJa}

## Jarmuth in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, separates the Shephelah city of Piram, killed at Makkedah, from the Issachar Jarmuth, which Masterman says was probably "Remeth" or "Ramoth" and has never been identified with certainty. Masterman reports Cheyne's suggestion that "Maroth" in Micah 1:12 may be a copyist's error for Jarmuth, cites Eusebius's Iermochos or Jermucha 10 Roman miles northeast of Eleutheropolis, and locates the site at Khirbet el Yarmuk, a ruin with many old walls and cisterns on a hill 1,465 feet above sea level, nearly 2 miles northwest of Beit Nattif.{iJa}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the royal city is mentioned in a fourteenth-century BC Akkadian letter, and that Piram was defeated at Aijalon and killed at Makkedah (Masterman puts the defeat at Gibeon). Avi-Yonah says it later belonged to the northern Shephelah district of Judah, was resettled in Nehemiah's time, and is identified with Khirbet el Yarmuk, east of Kafr Zakariyya, a large mound where surveys found a city with a massive Early Bronze Age wall and a smaller, higher mound with pottery from the Late Bronze Age to the Byzantine period. Avi-Yonah adds that the Jarmuth of Joshua 21:29 should be read Ramoth (1 Chronicles 6:58) or Remeth (Joshua 19:21).{jJa}
"""

pub([("sardis","Sardis","The Lydian capital and a congregation of Revelation",sa,[]),
("pamphylia","Pamphylia","The southern coast of Asia Minor",pa,[]),
("ibleam","Ibleam","The town by the ascent of Gur",ib,[]),
("ijon","Ijon","The northern town struck by Ben-hadad",ij,[]),
("jarmuth","Jarmuth","The Shephelah city of King Piram",ja,[])])
