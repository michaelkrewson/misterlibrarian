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
iMk=isb('M/makkedah','Makkedah','W. Ewing'); jMk=ej('makkedah','Makkedah','M. Avi-Yonah')
iLi=isb('L/libnah','Libnah','E. W. G. Masterman'); jLi=ej('libnah','Libnah','M. Avi-Yonah')
iMr=isb('M/mareshah','Mareshah','W. Ewing'); jMr=ej('mareshah','Mareshah','M. Avi-Yonah')
iTe=isb('T/tekoa','Tekoa','E. W. G. Masterman'); jTe=ej('tekoa','Tekoa','M. Avi-Yonah and S. Gibson')
iTi=isb('T/tiberias','Tiberias','W. Ewing'); jTi=ej('tiberias','Tiberias','M. Avi-Yonah, A. J. Brawer, E. Orni and S. Gibson')

mak=f"""**Makkedah** was a Canaanite royal city in the Shephelah of Judah, where the five Amorite kings hid in a cave after Joshua's victory at Gibeon and where Joshua had them executed.«mt:Joshua 10:16»«mt:Joshua 10:28»«mt:Joshua 15:41»{iMk}{jMk}

## In the Bible

"These five kings fled, and hid themselves in the cave at Makkedah."«mt:Joshua 10:16» Told they had been found, Joshua said: "Roll great stones to the mouth of the cave, and appoint men over it to guard them."«mt:Joshua 10:18» The people "returned to the camp, to Joshua at Makkedah, in peace."«mt:Joshua 10:21» "Makkedah Joshua captured on that day, and struck it with the edge of the sword."«mt:Joshua 10:28» The list of defeated kings includes "the king of Makkedah, one"«mt:Joshua 12:16», and the city appears among Judah's towns: "Gederoth, Beth-dagon, and Naamah, and Makkedah."«mt:Joshua 15:41»

## Makkedah in the reference works

W. Ewing writes that the city lay in the Shephelah of Judah and was brought into prominence by the flight of the five kings of the Amorites. Ewing notes that the neighboring towns of Joshua 15:41 are probably represented by Qatrah, Dajan and Naaneh, so that Makkedah may be sought in that district, and that the Palestine Exploration Fund officers suggest el-Mughar, "the cave," on the north bank of Wady es-Surar, where the village is built in front of caves cut in the sandstone and no other place nearby has caves. Ewing raises the objection that the narrative speaks of "the cave" as notable, whereas this village has many, and answers that the events may have lent distinction to one particular cave; Ewing concludes that no certainty is possible.{iMk}

M. Avi-Yonah, in the Encyclopaedia Judaica, writes that Makkedah marked the farthest limit of the Israelite pursuit of the five kings, that they were captured and executed by hanging in the Israelite camp, that Eusebius places the city 8 miles east of Eleutheropolis (Bet Guvrin), and that the identification of the ancient site is uncertain; the Judaica places it with Lachish in the southern Shephelah, a different district from Ewing's near the coastal dunes.{jMk}
"""

lib=f"""**Libnah** was a Canaanite city in the Shephelah of Judah, captured by Joshua after Makkedah and before Lachish, later a Levitical city that rebelled against Joram and was besieged by Sennacherib; the name was also borne by an Israelite wilderness camp.«mt:Joshua 10:29»«mt:Joshua 21:13»«mt:2 Kings 8:22»«mt:Numbers 33:20»{iLi}{jLi}

## In the Bible

"They journeyed from Rimmon-perez, and camped in Libnah."«mt:Numbers 33:20» Of the city: "Joshua passed on from Makkedah, and all Israel with him, to Libnah, and fought against Libnah."«mt:Joshua 10:29» Afterward, "Joshua passed on from Libnah, and all Israel with him, to Lachish."«mt:Joshua 10:31» It appears in Judah's list: "Libnah, and Ether, and Ashan"«mt:Joshua 15:42», and was given "to the sons of Aaron the priest."«mt:Joshua 21:13» When Edom rebelled against Judah, "Libnah rebelled at the same time."«mt:2 Kings 8:22» Later "Rabshakeh returned and found the king of Assyria fighting against Libnah, for he had heard that he had set out from Lachish."«mt:2 Kings 19:8» Hamutal, mother of Jehoahaz and Zedekiah, came from Libnah (2 Kings 23:31).{iLi}

## Libnah in the reference works

E. W. G. Masterman distinguishes a desert camp between Rimmon-perez and Rissah, probably the same as a place named in Deuteronomy 1:1, from the town in the Shephelah. Masterman says the site of the town remains unknown, that Eusebius describes it as Lobana near Eleutheropolis, and that all the indications point to the southwest of the Shephelah, not far from Lachish. Masterman lists the proposals of Palestine Exploration Fund surveyors, a white chalky mound north of the village of Arak el-Menshiyeh, of Stanley, who proposed Tell es Cafi, and of Conder, a ruin called el-Benawy, 10 miles southeast of Lachish; the first two arise from reading the name as meaning "whiteness."{iLi}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it a Canaanite city-state in the eastern Shephelah, included in the fourth district of Judah, and reports that Eusebius identifies it with Lobana. Avi-Yonah says the identification with the crusader Blanche-Garde, a mound now identified with Gath, has been superseded in scholarly opinion by a mound 2 miles northwest of Bet Guvrin or by nearby Tell al-Judayda.{jLi}
"""

mar=f"""**Mareshah** was a town in the Shephelah of Judah, fortified by Rehoboam, the home of the prophet Eliezer and, in Persian or Hellenistic times, a city with a Sidonian colony.«mt:Joshua 15:44»{P("Micah",1)}{iMr}{jMr}

## In the Bible

Mareshah is in Judah's list: "and Keilah, and Achzib, and Mareshah; nine cities, with their villages."«mt:Joshua 15:44» Micah speaks to its people: "inhabitant of Mareshah — Possession-town."{P("Micah",1)} Mareshah is also said to be among the cities Rehoboam fortified (2 Chronicles 11:8), the place where Asa routed Zerah (2 Chronicles 14:9), and the home of the prophet Eliezer (2 Chronicles 20:37).{iMr}

## Mareshah in the reference works

W. Ewing writes that Mareshah was plundered and burned by Judas Maccabeus (the Judaica's Judah Maccabee), was taken by John Hyrcanus, who allowed the inhabitants to remain on condition that they adopt circumcision and the Jewish law, and was demolished by the Parthians when they invaded Judea in support of Antigonus. Ewing says it was thought that Khirbet Mirash, where the old name lingers, was the ancient city, but that Bliss's excavations show it must be located at Tell Sandahannah, about a mile south of Beit Jibrin (the Judaica's Bet Guvrin), where a series of remarkable tombs was found; the Judaica credits Robinson with the identification, with Bliss and Macalister excavating in 1900.{iMr}{jMr}

M. Avi-Yonah, in the Encyclopaedia Judaica, says that in Persian or Hellenistic times a Sidonian colony settled there and it served as an administrative center, while the population was mostly Edomite, so that it served as a base for the Seleucid armies at war with Judah Maccabee. Avi-Yonah reports that Bliss and Macalister excavated the Hellenistic stratum in 1900, uncovering a nearly square city wall about 520 by 500 feet, a town laid out in the Hippodamic plan with streets intersecting at right angles, a marketplace and a temple, and that painted Hellenistic tombs found in 1902 bear inscriptions of Apollophanes, head of the Sidonians at Mareshah, and his family, which indicate a gradual assimilation of the Sidonians into the Idumean and Jewish populations. Avi-Yonah adds that after the Parthians destroyed it in 40 BC, Bet Guvrin became the center of the region.{jMr}
"""

tek=f"""**Tekoa** was a town of Judah south of Bethlehem on the edge of the Judean wilderness, the home of the wise woman Joab sent to David and of the prophet Amos.«mt:2 Samuel 14:2»{P("Amos",1)}{iTe}{jTe}

## In the Bible

"Joab sent to Tekoa, and took from there a wise woman"«mt:2 Samuel 14:2», who fell on her face and said to David, "Save, O king!"«mt:2 Samuel 14:4» Amos is introduced as one "who was among the sheep-breeders of Tekoa."{P("Amos",1)} Jeremiah 6:1 calls to sound the trumpet in Tekoa because of the enemy from the north, and Tekoa is among the cities Rehoboam fortified (2 Chronicles 11:6) and in the wilderness of Tekoa, Masterman says, Jehoshaphat took counsel before advancing against the Ammonites and Moabites (2 Chronicles 20:20).{iTe}

## Tekoa in the reference works

E. W. G. Masterman writes that Josephus and Jerome call Tekoa a village, that Jerome places it 12 miles from Jerusalem, visible from Bethlehem, and says the tomb of Amos was there, and that a monastery was founded there in the sixth century. Masterman says the site is without doubt Khirbet Tequa, a very extensive ruin of 4 or 5 acres about 6 miles south of Bethlehem, where the surface remains are chiefly of large cut stone and all apparently medieval, with fragments of pillars indicating that a church stood there and many tombs and cisterns of a much earlier period nearby; Masterman reports that it was pillaged by Turks in 1138 and afterward lay desolate.{iTe}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, say that Rehoboam included Tekoa in a line of fortifications to safeguard the road from En-gedi to Jerusalem, that its people but not its nobles repaired sections of Jerusalem's wall (Nehemiah 3:5, 6, 27), that Bacchides fortified it, and that Simeon Bar-Giora and later the Roman commander Cerealis encamped there in the First Jewish War. They describe a ruin southeast of Bethlehem, 2,760 feet (850 m) above sea level, surveyed by M. Kochavi in 1968 and Y. Hirschfeld in 1981–82, covering about 17 acres, whose visible ruins are mainly Byzantine, with two churches, houses and hostels or markets, and with pottery from the Hellenistic to medieval periods. The two works differ in scale and date: Masterman gives 4 or 5 acres and remains apparently all medieval, the Judaica about 17 acres and mainly Byzantine; they note that a church was built in honor of Amos in the Byzantine period, and that Jehoshaphat warded off an invasion of Moabites and Ammonites there.{jTe}
"""

tib=f"""**Tiberias** is a city on the western shore of the Sea of Galilee, founded by Herod Antipas and named for the emperor Tiberius, which gave the lake its other name and became a center of Jewish learning where the Jerusalem Talmud was composed largely.«mt:John 6:1»«mt:John 6:23»{iTi}{jTi}

## In the Bible

"After this Jesus went away to the other side of the Sea of Galilee, that is, of Tiberias."«mt:John 6:1» "Other boats from Tiberias came near the place where they had eaten the bread after the Lord had given thanks."«mt:John 6:23» "Jesus revealed himself again to the disciples at the Sea of Tiberias."«mt:John 21:1» Ewing observes that the city figures little in the Gospels.{iTi} The list of fortified cities in Naphtali includes "Hammath, Rakkath, and Chinnereth."«mt:Joshua 19:35»

## Tiberias in the reference works

W. Ewing writes that Herod Antipas built the city about AD 26 on the southern part of a crescent-shaped plain on the shore, calling it Tiberias in honor of the emperor, that tombs were disturbed in clearing the ground, and that Herod had trouble finding occupants for a city built over an old cemetery, gathering a mixed company of poorer people and foreigners. Ewing says that with its stadium, palace and senate it was a Greek city, which accounts for its small part in the Gospels, and that only excavation can show whether the Talmud is right in saying it was built on the site of Rakkath and Chinnereth. Ewing reports that, after the fall of Jerusalem, the Sanhedrin settled at Tiberias, that the Mishnah was codified there under Judah the Prince before about AD 220, that the Jerusalem Talmud was compiled there, and that the city fell to the Muslims in 637 and finally in 1247. (The Judaica dates the Muslim capture to 636.){iTi}{jTi}

The Encyclopaedia Judaica entry, by M. Avi-Yonah, A. J. Brawer, E. Orni and S. Gibson, differs on the founding date: it says the city was built between AD 14 and 18 and inaugurated in 18, on the remains of biblical Rakkath, probably at a ruin north of the modern city, and that it was planned in the Hellenistic style with a palace at the highest point. The entry says that Nero gave the city to Agrippa II in AD 61, that in 66 it split between Zealots and the well-to-do who surrendered to Vespasian, and that in the first half of the second century a rabbi purified it and the patriarch and Sanhedrin chose it as their residence; thirteen synagogues are mentioned in the sources. The same entry reports that the Masoretes developed a special vocalization there in the seventh century, that Maimonides was buried there in 1206, and that the Jewish community regarded Tiberias as one of the four holy cities of the Land of Israel.{jTi}
"""

pub([("makkedah","Makkedah","The city of the cave of the five kings",mak,[]),
("libnah","Libnah","The Shephelah city Joshua took before Lachish",lib,[]),
("mareshah","Mareshah","The Judean town of Rehoboam's fortress and the Sidonian colony",mar,[]),
("tekoa","Tekoa","The wilderness town of Amos and the wise woman",tek,[]),
("tiberias","Tiberias","Herod Antipas's lake city",tib,[])])
