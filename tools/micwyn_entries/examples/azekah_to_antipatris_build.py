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
iAz=isb('A/azekah','Azekah','E. W. G. Masterman'); jAz=ej('azekah','Azekah','M. Avi-Yonah')
iSh=isb('S/shunem','Shunem','W. Ewing'); jSh=ej('shunem','Shunem','M. Avi-Yonah')
iTa=isb('T/taanach','Taanach','W. Ewing'); jTa=ej('taanach','Taanach','M. Avi-Yonah')
iZa=isb('Z/zarephath','Zarephath','W. Ewing'); jZa=ej('zarephath','Zarephath','M. Avi-Yonah')
iAn=isb('A/antipatris','Antipatris','W. Ewing'); jAn=ej('antipatris','Antipatris','M. Avi-Yonah and S. Gibson')

aze=f"""**Azekah** was a fortified town of Judah in the Shephelah, near Socoh, between which and Azekah the Philistines camped before David met Goliath and which was among the last cities of Judah to hold out against Babylon.«mt:Joshua 15:35»«mt:1 Samuel 17:1»{iAz}{jAz}

## In the Bible

Azekah appears in a list of Judah's towns: "Jarmuth, and Adullam, Socoh, and Azekah."«mt:Joshua 15:35» In Joshua's battle, Jehovah "threw great stones down on them from the heavens as far as Azekah, and they died."«mt:Joshua 10:11» Before the combat with Goliath, "the Philistines gathered their camps for war, and they were gathered at Socoh, which belongs to Judah, and they encamped between Socoh and Azekah, in Ephes-dammim."«mt:1 Samuel 17:1» Azekah is also named among the cities Rehoboam fortified (2 Chronicles 11:9), as one of the two fortified cities of Judah still standing when Nebuchadnezzar attacked (Jeremiah 34:7), and among the places resettled after the exile (Nehemiah 11:30).{iAz}

## Azekah in the reference works

E. W. G. Masterman holds that all the data suit Tell Zaqareyeh, on the north side of the Vale of Elah about 3 miles northwest of Socoh, a site of great natural strength, partially excavated by the Palestine Exploration Fund, with a summit about 350 by 150 yards. Masterman writes that the excavations showed it was a very ancient and powerfully fortified site, with the rock beneath the city cut into underground chambers usable as refuges, and that its position as a frontier fortress is comparable with that of Lachish and the name Zaqareyeh seems to be a survival of Azekah.{iAz}

M. Avi-Yonah, in the Encyclopaedia Judaica, places Azekah on the road leading north from Lachish to Beth-horon, and reports that in the Ashdod-led rebellion of 713–712 BC part of the Assyrian army invading Philistia captured it (Sargon II's inscription), that in 588 BC Lachish and Azekah were the last two provincial fortresses of Judah to hold out against Nebuchadnezzar, and that a Lachish ostracon from the period seems to imply that Lachish was still standing after Azekah had fallen. Avi-Yonah says Azekah is generally identified with Tell Zakariyeh, the same mound Masterman calls Tell Zaqareyeh, where excavations in 1899–1900 uncovered a rectangular fortress with square towers from the period of the kingdom of Judah.{jAz}
"""

shu=f"""**Shunem** was a town in the territory of Issachar in the Jezreel Valley, where the Philistines camped before the battle of Gilboa and where Elisha was hosted by the woman whose son he raised.«mt:Joshua 19:18»«mt:1 Samuel 28:4»«mt:2 Kings 4:8»{iSh}{jSh}

## In the Bible

Shunem is on the border of Issachar: "their border was Jezreel, and Chesulloth, and Shunem."«mt:Joshua 19:18» "The Philistines gathered, and came and camped at Shunem; and Saul gathered all Israel, and they camped at Gilboa."«mt:1 Samuel 28:4» David's companion was "Abishag the Shunammite."{P("1 Kings",1)} The prophet Elisha "passed over to Shunem, and there was a great woman there, and she took hold of him to eat bread."«mt:2 Kings 4:8» She proposed to her husband, "Let us make, please, a little upper chamber of wall"«mt:2 Kings 4:10» for him. When her son died, Elisha "went in and shut the door behind the two of them, and prayed to Jehovah"«mt:2 Kings 4:33», and said to her, "Take up your son."«mt:2 Kings 4:36»

## Shunem in the reference works

W. Ewing writes that Eusebius describes Shunem as a village called Sulem, 5 Roman miles south of Mount Tabor, which points to the modern Solam on the southwestern slope of the "Hill of Moreh," commanding a view across the plain of Esdraelon to Carmel and across the Jezreel valley to Gilboa, and so meeting the conditions of Joshua and 1 Samuel. Ewing notes, however, that a question has been raised whether this is the Shunem of Elisha, since Elisha's home was in Samaria and the village would lie far off his route to Carmel; the Sanim of Eusebius in the territory of Samaria, or Salim, fully a mile north of Taanach, might suit better, though Ewing adds that nothing shows Elisha's visits were made on that journey, and concludes that no certain conclusion can rest on the materials.{iSh}

M. Avi-Yonah, in the Encyclopaedia Judaica, says Shunem appears in the list of cities conquered by Thutmose III (fifteenth century BC), that in the Amarna period it was destroyed by Labaia, king of Shechem, and its fields cultivated by the king of Megiddo with forced labor, and that Shishak overran it in 925 BC. Avi-Yonah reports that in Eusebius's time the "house of Elisha" was shown to pilgrims there and that it was a benefice of the abbey of Mount Tabor in crusader times. Avi-Yonah identifies the biblical site with a Muslim Arab village at the foot of the hill of Moreh, 3 miles southeast of Afula, which appears to be Ewing's Solam, with surface pottery on the ancient mound dating from the Middle Bronze Age to the Arab period.{jSh}
"""

taa=f"""**Taanach** was a Canaanite royal city on the southern edge of the plain of Esdraelon, close to Megiddo, named in the song of Deborah as the place where the kings of Canaan fought.«mt:Joshua 12:21»{P("Judges",5)}{iTa}{jTa}

## In the Bible

Taanach is among the defeated Canaanite kings: "the king of Taanach, one; the king of Megiddo, one."«mt:Joshua 12:21» Manasseh held "the inhabitants of Taanach and its towns,"«mt:Joshua 17:11» and "out of the half-tribe of Manasseh, Taanach with its pasture-land"«mt:Joshua 21:25» was a Levitical city. But Manasseh "did not drive out Beth-shean and its daughter-towns, nor Taanach and its daughter-towns."{P("Judges",1)} In the song of Deborah: "the kings of Canaan fought, at Taanach by the waters of Megiddo."{P("Judges",5)} In Solomon's administration, "Baana son of Ahilud" held "Taanach and Megiddo."«mt:1 Kings 4:12»

## Taanach in the reference works

W. Ewing writes that Taanach appears in Thutmose III's list at Karnak, that Shishak records plundering it, and that Eusebius calls it a very large village 3 miles from Legio; Ewing identifies it with the modern Taannek on a hill at the southwestern edge of Esdraelon, 5 miles southeast of Megiddo, and says the two places, on the great road from Babylon and Egypt, were of high strategic importance. Ewing reports Sellin's excavations and quotes Driver that there is no evidence of a break or abrupt change in civilization between the Canaanite and Israelite occupation, the Canaanites gradually assimilating the Israelites; Avi-Yonah, below, instead reports a destruction about 1125 BC followed by a century in ruins.{iTa}

M. Avi-Yonah, in the Encyclopaedia Judaica, gives a longer sequence: an Early Bronze Age city abandoned about 2500 BC, reoccupied in the second millennium, under Egyptian domination in the Late Bronze Age, with twelve cuneiform tablets of the fifteenth to fourteenth century BC in which an Egyptian governor orders the king of Taanach to supply men and materials to Megiddo and Gaza. Avi-Yonah says Albright concluded from Judges 5:19 that Taanach was predominant in the Jezreel Valley during an eclipse of Megiddo, while others doubt this because the latest excavations indicate the city was destroyed about 1125 BC and lay in ruins for most of the eleventh century. Avi-Yonah reports that it revived under the United Monarchy, that a pillared building possibly of that period resembles those at Megiddo and Hazor and has been regarded by some as a stable, and that excavations were conducted by E. Sellin (1902–04) and P. W. Lapp (1963–68), the latter finding a cuneiform tablet in Ugaritic script and an early Israelite high place.{jTa}
"""

zar=f"""**Zarephath** was a Phoenician town between Tyre and Sidon, where the prophet Elijah was sustained by a widow during the drought and raised her son.«mt:1 Kings 17:9»«mt:1 Kings 17:22»«mt:Luke 4:26»{iZa}{jZa}

## In the Bible

Jehovah told Elijah: "Rise, go to Zarephath, which belongs to Sidon, and live there. Look, I have commanded a widow there to sustain you."«mt:1 Kings 17:9» "He rose and went to Zarephath, and he came to the gate of the city, and look, a widow was there gathering sticks."«mt:1 Kings 17:10» When her son died, Elijah "called to Jehovah"«mt:1 Kings 17:21» and asked that the child's life return. "Jehovah listened to the voice of Elijah,"«mt:1 Kings 17:22» and the boy lived. The woman said, "Now this I know: that you are a man of God."«mt:1 Kings 17:24» Jesus recalled that Elijah was sent "only to Zarephath of Sidon, to a woman who was a widow."«mt:Luke 4:26» Obadiah foresees the exiles of Israel "among the Canaanites, as far as Zarephath."{P("Obadiah",1)}

## Zarephath in the reference works

W. Ewing writes that Josephus puts Zarephath between Sidon and Tyre, that it can be no other than the modern Sarafend, about 13 miles north of Tyre, and that the ancient town lay in ruins along the shore south of the modern village, about 8 miles south of Sidon, with an ancient harbor and a second group of ruins of columns and sarcophagi indicating a city of considerable importance. Ewing adds that the town passed from the Sidonians to the Tyrians after Shalmaneser IV's invasion in 722 BC, fell to Sennacherib in 701 BC, and that the Crusaders probably built a chapel on what they took to be the site of the widow's house. Ewing notes that some identify it with Misrephoth-maim but that Joshua 13:6 implies that place was at the limit of Sidonian territory, which Zarephath was not in Joshua's day.{iZa}

M. Avi-Yonah, in the Encyclopaedia Judaica, cites the papyrus Anastasi I from the time of Ramesses II as locating it between Sidon, Ush (Palaetyrus) and Tyre, and says the miracle was depicted in the wall paintings of the synagogue at Dura-Europos. Avi-Yonah reports that Pliny says purple dye was produced there, that in Byzantine times it was called a "large village," and that in crusader times it was a walled village and the seat of a bishop, known as Sarepta. Avi-Yonah adds that the name is also used in Hebrew for France.{jZa}
"""

ant=f"""**Antipatris** was a city of the coastal plain, built by Herod the Great and named for his father Antipater, through which soldiers escorted Paul by night on the road from Jerusalem to Caesarea.«mt:Acts 23:31»{iAn}{jAn}

## In the Bible

"The soldiers, as had been ordered them, took Paul up and brought him through the night to Antipatris;"«mt:Acts 23:31» "on the next day, letting the horsemen go on with him, they returned to the barracks."«mt:Acts 23:32»

## Antipatris in the reference works

W. Ewing writes that Antipatris is mentioned in Scripture only once, in connection with Paul's journey, that it was built by Herod the Great and called after his father Antipater, and that it is probably identical with the modern Ras el-Ain, a large mound with ruins at the source of the Nahr el-Aujeh, northeast of Jaffa, with remains of a crusading castle that may be the Mirabel of those times.{iAn}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, say Antipatris stood on the site of biblical Aphek, known as Pegae in Hellenistic times, close to the Via Maris, at the junction of highways to Jerusalem, Caesarea and Jaffa, and was the northern boundary of Judea. They report that in the war against Rome the Romans left it unharmed, that it declined in the fourth century, and that it was hit by a massive earthquake in AD 363. Excavations by M. Kochavi from 1975 to 1985 revealed a defensive system from the Early Bronze Age, Middle Bronze Age palaces destroyed by fire in the mid-sixteenth century BC, a Late Bronze Age palace, a Philistine settlement of the twelfth century BC, dwellings of the tenth and eighth centuries BC, and, from the Roman city, a cardo maximus with an odeon at its southern end, a marketplace and a residential quarter.{jAn}
"""

pub([("azekah","Azekah","The Judean fortress above the Vale of Elah",aze,[]),
("shunem","Shunem","The Jezreel town of Elisha's host",shu,[]),
("taanach","Taanach","The Canaanite city beside Megiddo",taa,[]),
("zarephath","Zarephath","The Phoenician town of Elijah's widow",zar,[]),
("antipatris","Antipatris","Herod's city on the road to Caesarea",ant,[])])
