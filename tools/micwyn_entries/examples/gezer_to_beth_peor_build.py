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
iGe=isb('G/gezer','Gezer','E. W. G. Masterman'); iGo=isb('G/golan-gaulonitis','Golan; Gaulonitis','W. Ewing'); iRa=isb('R/ramoth-gilead','Ramoth-gilead','W. Ewing'); iPi=isb('P/pisgah','Pisgah','W. Ewing'); iBe=isb('B/beth-peor','Beth-peor','W. Ewing')
jGe=ej('gezer','Gezer','M. Avi-Yonah'); jGeG=ej('gezer','Gezer','S. Gibson'); jGo=ej('golan','Golan','M. Avi-Yonah and S. Gibson'); jRa=ej('ramoth-gilead','Ramoth-gilead','M. Avi-Yonah'); jPi=ej('pisgah','Pisgah','M. Avi-Yonah')
Jg1=P("Judges",1); N21=P("Numbers",21)

gez=f"""**Gezer** was a Canaanite city in the northern Shephelah, named in Joshua, Judges and Kings, which Pharaoh captured and gave to his daughter, Solomon's wife, and which Solomon built.«mt:1 Kings 9:16»«mt:1 Kings 9:17»

## In the Bible

"Then Horam king of Gezer came up to help Lachish; and Joshua struck him and his people until he had left him no survivor."«mt:Joshua 10:33» "But they did not drive out the Canaanites who lived in Gezer."«mt:Joshua 16:10» Of the Levites' cities: "They gave them Shechem with its pasture-land in the hill country of Ephraim, the city of refuge for the manslayer; and Gezer with its pasture-land."«mt:Joshua 21:21» "And Ephraim did not drive out the Canaanite who dwelt in Gezer; and the Canaanite dwelt in his midst, in Gezer."{Jg1}

David "struck the Philistines from Geba until you come to Gezer."«mt:2 Samuel 5:25» Solomon's forced labor built "the house of Jehovah and his own house, and the Millo and the wall of Jerusalem, and Hazor and Megiddo and Gezer."«mt:1 Kings 9:15» "Pharaoh king of Egypt had gone up and captured Gezer and burned it with fire, and the Canaanites who lived in the city he killed; and he gave it as a parting gift to his daughter, Solomon's wife."«mt:1 Kings 9:16» "And Solomon built Gezer and Lower Beth-horon."«mt:1 Kings 9:17»

## Gezer in the reference works

E. W. G. Masterman says Gezer was a city of great military importance, on a narrow hill that projects like an outpost into the plain, at the foot of which runs the great road from Egypt to Syria, with the Vale of Aijalon to the north and the Vale of Sorek to the south.{iGe} M. Avi-Yonah places the city at Tell Jazar in the northern Shephelah and says it was first settled in the fourth millennium BC.{jGe}

Masterman says the site was found by Clermont-Ganneau in 1873, who confirmed it by three bilingual inscriptions in Hebrew and Greek, one with the expression "the boundary of Gezer."{iGe} Masterman says Macalister excavated it from 1904 to 1907 and again for two further years, while Avi-Yonah gives the excavations of Macalister as 1902 to 1912.{iGe}{jGe} Avi-Yonah and S. Gibson report further excavations between 1964 and 1974.{jGe}{jGeG}

Masterman says the first historical mention is in the list of Palestinian cities captured by Thutmose III, about 1500 BC.{iGe} Avi-Yonah adds that the city appears in the Tell el-Amarna letters, which name Milkilu and Yapahu as its kings, and in the stele of Merneptah.{jGe} Masterman says that, according to Josephus, Gezer was in the hands of the Philistines at the start of Solomon's reign, and that there are no further references during the later monarchy but several in the Maccabean period, when Simon besieged and took it.{iGe} Avi-Yonah says Shishak and Tiglath-Pileser III conquered it, that Simeon took it in 142 BC and made it the military center of his state under John Hyrcanus, and that it was known as Montgisart in the crusader period.{jGe}

Masterman says a graffito on a stone of the palace of Simon Maccabeus seems to mean "Pamphras, may he bring down (fire) on the palace of Simon."{iGe} Avi-Yonah reports a curse scratched on one of the stones of a Hasmonean palace: "May fire descend from heaven and devour the house of Simeon."{jGe}

On the walls, the tunnel and the high place, the sources report as follows. Masterman reports that Macalister was of the opinion that some extensive repairs and 28 inserted towers in the city wall were Solomon's work, and says that eight stone pillars at a high place were used for many centuries.{iGe} Masterman describes a rock-cut tunnel of 80 steps descending to a cave with a spring, which Masterman says must date at least to 2000 BC and was abandoned about 1400 BC.{iGe} Avi-Yonah describes part of a Solomonic city gate and casemate wall, and a stepped tunnel 66 meters long cut to reach the water table that may date to Solomon's time.{jGe} Gibson says the fortifications Macalister excavated were redated in the 1964 to 1974 excavations to Solomonic times, following a suggestion by Yadin that they resembled gates and walls at Hazor and Megiddo, and says the high place of ten standing stones dates from the Middle Bronze Age.{jGeG}
"""

gol=f"""**Golan** was a city in Bashan, in the territory of the half-tribe of Manasseh, set aside as a city of refuge and given to the Levites of the family of Gershon.«mt:Deuteronomy 4:43»«mt:Joshua 21:27»

## In the Bible

The list of the cities of refuge east of the Jordan reads: "Bezer in the wilderness, on the tableland, for the Reubenites; and Ramoth in Gilead, for the Gadites; and Golan in Bashan, for the Manassites."«mt:Deuteronomy 4:43» "And beyond the Jordan at Jericho, eastward, they gave Bezer in the wilderness, on the tableland, out of the tribe of Reuben; and Ramoth in Gilead, out of the tribe of Gad; and Golan in Bashan, out of the tribe of Manasseh."«mt:Joshua 20:8» "And to the sons of Gershon, of the families of the Levites, out of the half-tribe of Manasseh: Golan in Bashan with its pasture-land, the city of refuge for the manslayer."«mt:Joshua 21:27»

## Golan in the reference works

W. Ewing says Golan was the most northerly of the three cities of refuge east of the Jordan, that it must have been a great and important city in its day, but that the site cannot now be determined with certainty, and that it gave its name to a large district, Gaulonitis, which formed the eastern boundary of Galilee.{iGo} Ewing says Schumacher inclines to place Golan at Sahm el-Jaulan, a large village east of the Nahr Allan.{iGo}

M. Avi-Yonah and S. Gibson say Golan appears in the Tell el-Amarna letters as Giluni.{jGo} They report that D. Urman has cast doubt on the Sahm el-Jaulan identification, that other scholars have proposed a more northerly location in the region of Maacah, and that W. F. Albright held that the city must have been within the present-day Golan.{jGo} They say Josephus was the first to use the name Golan for a region as well as a town.{jGo}
"""

ram=f"""**Ramoth-gilead** was a city in Gilead in the territory of Gad, a city of refuge and a Levitical city, which Aram held in the days of Ahab.«mt:Deuteronomy 4:43»«mt:Joshua 21:38»«mt:1 Kings 22:3»

## In the Bible

Ramoth in Gilead is listed as a city of refuge "for the Gadites."«mt:Deuteronomy 4:43» "And out of the tribe of Gad, Ramoth in Gilead with its pasture-land, the city of refuge for the manslayer."«mt:Joshua 21:38» One of Solomon's officers was "the son of Geber, in Ramoth-gilead; to him belonged the villages of Jair son of Manasseh, which are in Gilead; to him belonged the region of Argob, which is in Bashan."«mt:1 Kings 4:13»

The king of Israel said to his servants: "Do you know that Ramoth-gilead is ours, and we are keeping still, and not taking it from the hand of the king of Aram?"«mt:1 Kings 22:3» The Arameans struck Joram at Ramoth-gilead, where he went to war against Hazael king of Aram.«mt:2 Kings 8:28» Elisha said to one of the sons of the prophets: "Gird up your loins, and take this flask of oil in your hand, and go to Ramoth-gilead."«mt:2 Kings 9:1» "Now Joram had been guarding Ramoth-gilead, he and all Israel, because of Hazael king of Aram."«mt:2 Kings 9:14»

## Ramoth-gilead in the reference works

W. Ewing calls Ramoth-gilead a great and strong city east of the Jordan in the territory of Gad, which played an important part in the wars of Israel.{iRa} Ewing lists proposed sites: Jerash, which Merrill favored on the strength of a Talmudic pairing of the cities of refuge; Reimun, which Conder suggested, and which Ewing says lacks a source of good water; el-Jil'ad, which Buhl favored; es-Salt, which Ewing says lies ten miles south of the Jabbok; er-Remtheh, which Guthe favored; and Beit Ras, for which Hauser argued.{iRa} Ewing notes that Solomon's officer at Ramoth-gilead had authority over Argob and the towns of Jair, so that a site north of Mahanaim must be sought, and concludes that the question must be left open for the present.{iRa}

M. Avi-Yonah says Solomon chose Ramoth-gilead as the capital of his sixth district, that its fall to the Arameans was regarded as a grievous blow, that Ahab, king of Israel, tried to retake it with Jehoshaphat, king of Judah, but fell in the battle, that his son Joram was wounded in another attempt, and that Jehu was proclaimed king by a messenger of the prophet Elisha in the camp before Ramoth-gilead.{jRa} Avi-Yonah says Eusebius identified it with a village on the Jabbok, and that modern scholars locate it at a site in Ajlun or at a tell south of Edrei, near the village of al-Ramta, where a fortress of the Israelite period was discovered in recent excavations.{jRa}
"""

pis=f"""**Pisgah** is a mountain ridge in Moab, east of the Dead Sea, whose top overlooks the wasteland and from which Moses looked over the land before his death.«mt:Numbers 21:20»«mt:Deuteronomy 34:1»

## In the Bible

The itinerary of Israel reaches "the valley that is in the field of Moab, at the top of Pisgah, which looks down over the wasteland."«mt:Numbers 21:20» In the account of Balaam: "he took him to the Field of Zophim, to the top of Pisgah, and built seven altars."«mt:Numbers 23:14» Moses reports that Jehovah said to him:«mt:Deuteronomy 3:26» "Go up to the top of Pisgah, and lift up your eyes westward, and northward, and southward, and eastward, and see it with your eyes, for you shall not cross over this Jordan."«mt:Deuteronomy 3:27»

"And Moses went up from the plains of Moab to Mount Nebo, to the top of Pisgah, which is opposite Jericho."«mt:Deuteronomy 34:1» "So Moses, the servant of Jehovah, died there in the land of Moab, by the mouth of Jehovah."«mt:Deuteronomy 34:5» The territory of Reuben included "Beth-peor, and the slopes of Pisgah."«mt:Joshua 13:20»

## Pisgah in the reference works

W. Ewing says Pisgah always has the definite article and appears only with "top" or with the word translated "slopes," that it is identified with Nebo in Deuteronomy 34:1, and that Balak brought Balaam there to the field of Zophim.{iPi} Ewing says many scholars take Pisgah as the mountain range in which the Moab plateau ends on the west, with its top the point where the ridge culminates, and that the slopes of Pisgah are the steep slopes of the mountain descending into the contiguous valleys.{iPi} Ewing adds that Jerome's derivation suggests a mountain whose steep sides look cut out, which describes Jebel Neba as seen from the Dead Sea.{iPi}

M. Avi-Yonah says Pisgah lay on the border between the land of Sihon the Amorite and the territory of Reuben, that the slopes referred to are probably the western slope near the Dead Sea, and that the top of Pisgah is identified with a site west of Mount Nebo, the place from which Moses viewed the land.{jPi}
"""

bet=f"""**Beth-peor** is a place in the land of Moab, east of the Jordan, opposite which lay the valley where Israel stayed while Moses spoke and where Moses was buried.«mt:Deuteronomy 3:29»«mt:Deuteronomy 34:6»

## In the Bible

"So we remained in the valley opposite Beth-peor."«mt:Deuteronomy 3:29» Moses spoke "beyond the Jordan, in the valley opposite Beth-peor, in the land of Sihon king of the Amorites."«mt:Deuteronomy 4:46» "And he buried him in the valley, in the land of Moab, opposite Beth-peor; and no one knows his burial place to this day."«mt:Deuteronomy 34:6» In the list of the territory of Reuben: "and Beth-peor, and the slopes of Pisgah."«mt:Joshua 13:20»

## Beth-peor in the reference works

W. Ewing says that, according to Eusebius, Beth-peor was situated near Mount Peor, opposite Jericho, six miles above Livias.{iBe} Ewing says some height commanding a view of the plain east of the river is clearly intended by Mount Peor, but that thus far no identification is possible.{iBe} Ewing says Conder suggested the cliff at Minyeh for that height, and Beth-peor at el-Mareighat, an ancient place of worship with a stone circle and standing stones, about four miles east on the same ridge, but that this seems too far south and too hard to reach from Shittim.{iBe}
"""
pub([("gezer","Gezer (city in the Shephelah)","The Canaanite city given to Solomon's wife",gez,[]),
("golan","Golan (city in Bashan)","The northern city of refuge east of the Jordan",gol,[]),
("ramoth-gilead","Ramoth-gilead","The city of refuge in Gad held by Aram",ram,[]),
("pisgah","Pisgah","The ridge in Moab from which Moses saw the land",pis,[]),
("beth-peor","Beth-peor","The place opposite which Moses was buried",bet,[])])
