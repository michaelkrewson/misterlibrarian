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
iAp=isb('A/aphek','Aphek','W. Ewing'); jAp=ej('aphek','Aphek','M. Avi-Yonah, S. Gibson, E. Orni and S. Gilboa')
iAr=isb('A/arnon','Arnon','W. Ewing'); jAr=ej('arnon','Arnon')
iBe=isb('B/beeroth','Beeroth','W. Ewing'); jBe=ej('beeroth','Beeroth','M. Avi-Yonah')
iBz=isb('B/bezek','Bezek','W. Ewing'); jBz=ej('bezek','Bezek','M. Avi-Yonah')
iCa=isb('C/cabul','Cabul'); jCa=ej('cabul','Cabul','M. Avi-Yonah')

ap=f"""**Aphek** (Hebrew *'apheq*, "fortress" in the International Standard Bible Encyclopedia; the Encyclopaedia Judaica derives it from *afikim*, riverbeds in which swift streams rise after heavy rain) is the name of several places in ancient Canaan and Aram: a Canaanite royal city in the Sharon plain where the Philistines assembled, a city in Asher's allotment, and a town east of the Sea of Galilee where Israel fought Aram.«mt:Joshua 12:18»«mt:1 Samuel 4:1»«mt:1 Kings 20:26»{iAp}{jAp}

## In the Bible

Aphek appears first in the list of kings Joshua defeated: "the king of Aphek, one."«mt:Joshua 12:18» Among the cities of Asher it is listed beside Rehob,«mt:Joshua 19:30» and the account of Asher's incomplete conquest says Asher "did not drive out the inhabitants of Acco" and others, Aphik among them.{P("Judges",1)}

In Samuel's time "the Philistines camped at Aphek,"«mt:1 Samuel 4:1» and again before the last battle of Saul: "The Philistines gathered all their camps at Aphek; and Israel was camping by the spring that is in Jezreel."«mt:1 Samuel 29:1»

In the Aramean wars of Ahab's reign, "Ben-hadad mustered Aram and went up to Aphek, for battle with Israel."«mt:1 Kings 20:26» After the battle, "those who were left fled to Aphek, into the city; and the wall fell on twenty-seven thousand men who were left."«mt:1 Kings 20:30» W. Ewing says the same place may be intended in 2 Kings 13:17, and the Encyclopaedia Judaica assigns to this Aphek both the battle of Ahab's reign (1 Kings 20:26-30) and the one in the days of Joash (2 Kings 13:14-17).{iAp}{jAp}

## Aphek in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, distinguishes four Apheks. (1) In Joshua 12:18 Ewing would read, with the Septuagint, "the king of Aphek in Sharon," a royal Canaanite city that may be the Aphek of 1 Samuel 4:1 and the Aphek Josephus places near Antipatris; Ewing says the name has perished and suggests Kakon, a strong position at the main entrance to Samaria. (2) A city in Asher's lot whose inhabitants Asher did not expel; it may be represented by 'Afqa on Nahr Ibrahim, though Ewing thinks that probably lies farther north than expected. (3) The Philistine gathering place of 1 Samuel 29:1; Ewing finds no place answering the description in the plain of Esdraelon, and says that if this was only the rallying point from which the Philistines went up to Jezreel, it may be identical with the Sharon Aphek. (4) A city on the plateau east of the Jordan where Ben-hadad met disaster, probably represented by the modern Fiq or Afiq, east of the Sea of Galilee.{iAp}

The Encyclopaedia Judaica entry also treats three places. For the Sharon Aphek, M. Avi-Yonah and S. Gibson report that it is possibly named in Egyptian Execration Texts of the early eighteenth century BC, that it appears in the list of Thutmose III (about 1469 BC), and that it was the first city taken by Amenhotep II on his second campaign (about 1430 BC). They say it became a stronghold on the Philistines' northern border, that Esarhaddon of Assyria took "Aphek in the land of Samaria" in 671 BC, and that from the time of Herod it was known as Antipatris. They identify it with Tell Ras el-Ain (Rosh ha-Ayin) at the source of the Yarkon River, excavated by Tel Aviv University between 1975 and 1985, which produced Bronze Age fortifications and palaces and the remains of a Philistine city. For the Aramean Aphek of 1 Kings 20 and 2 Kings 13 they note the survival of the name in the village of Fiq in the Golan, near Susita (Hippos), where a settlement of the fourth century has been found but, so far, no older remains; they report that the nearby large fortified city of the tenth to eighth centuries BC at Khirbet el-Asheq, at Ein Gev, has been proposed as the Aramean Aphek, and that it was apparently destroyed by Tiglath-Pileser III in 732 BC. For the Asher Aphek the entry gives Tell Kurdana, at the foot of which rises Nahr Namein (the Belus), with pottery and weapons from the Middle Bronze Age to the early first millennium BC.{jAp}
"""

ar=f"""**The Arnon** (Hebrew *Arnon*; modern Wady el-Mojib) is a river and deep gorge in Transjordan that flows into the Dead Sea from the east and served in the Bible as the border between Moab and the Amorites, and later between Moab and Israel's Reubenite territory.«mt:Numbers 21:13»«mt:Judges 11:18»{iAr}{jAr}

## In the Bible

The Israelites "journeyed" on and "camped beyond the Arnon, which is in the wilderness that comes out of the border of the Amorite."«mt:Numbers 21:13» The text adds that "the Arnon is the border of Moab, between Moab and the Amorite,"«mt:Numbers 21:13» and the Book of the Wars of Jehovah is quoted as naming "the valleys of the Arnon."«mt:Numbers 21:14»

Moses is told, "Rise up, set out, and cross the brook Arnon."«mt:Deuteronomy 2:24» Israel took the land of Sihon "from the Arnon to the Jabbok."«mt:Numbers 21:24» Moses recalls giving the Reubenites and Gadites the land "from Aroer, which is by the brook Arnon."«mt:Deuteronomy 3:12» Balak met Balaam "at Ir-moab, which is on the border of the Arnon."«mt:Numbers 22:36»

Jephthah's message to the king of Ammon says that Israel "camped beyond the Arnon; but they did not enter the border of Moab, for the Arnon was the border of Moab,"«mt:Judges 11:18» and argues that Israel had held "all the cities along the Arnon"«mt:Judges 11:26» for three hundred years. The prophets Isaiah (16:2) and Jeremiah (48:20) mention the Arnon in oracles about Moab, and 2 Kings 10:33 records Hazael's conquests reaching it.{iAr}{jAr}

## The Arnon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, observes that the Arnon formed the southern boundary of the land assigned to Reuben, that the city of Aroer stood on the northern edge of the valley, and that the Mesha inscription (the Moabite Stone) shows Moab established north of the Arnon before the time of Omri, then confined to the south under Omri and Ahab, and reclaiming the lost land under Mesha. Ewing identifies the stream with Wady el-Mojib, entering the Dead Sea about 11 miles north of el-Lisan, formed by the junction of Seil es-Sa'ideh and Wady Enkeileh with a network of smaller wadis (the "valleys of Arnon"), and suggests the "fords of the Arnon" lay by the old Roman road and bridge near 'Ara'ir, the ancient Aroer, where Mesha's highway crossed.{iAr}

The Encyclopaedia Judaica entry (unsigned) describes a river about 50 miles (80 km) long, rising east of the al-Karak region, flowing south to north and then west, entering the Dead Sea through a gateway 44 yards (40 m) wide of red and rose-colored sandstone, and one of the few rivers in Israel's region that carries water all year. It says that Hazael of Damascus took the region north of the Arnon from Jehu and that Tiglath-Pileser III annexed it in 733 BC; that the fords were an important link in the King's Highway between Elath and Damascus; and that in Hasmonean times, after John Hyrcanus and Alexander Yannai subdued the region, the Arnon formed the border with the Nabateans. It adds that a Roman legion at "Castra Arnonensia" guarded the road where it crossed the valley, and that rabbinic sources list the fords among places at which a blessing for the miracles worked for the forefathers is pronounced (Berakhot 54b).{jAr}
"""

be=f"""**Beeroth** (Hebrew *be'eroth*, "wells") was a Hivite town of the Gibeonite league that deceived Joshua, later counted to Benjamin; it was the home of the two chiefs who killed Ish-bosheth and of Joab's armor-bearer Naharai.«mt:Joshua 9:17»«mt:2 Samuel 4:2»«mt:2 Samuel 23:37»{iBe}{jBe}

## In the Bible

When the people of Gibeon heard what Joshua had done to Jericho and Ai, "they too acted with cunning: they went and posed as envoys."«mt:Joshua 9:3»«mt:Joshua 9:4» Israel's men spoke to them as to "the Hivites."«mt:Joshua 9:7» After the treaty, "their cities were Gibeon, and Chephirah, and Beeroth, and Kiriath-jearim."«mt:Joshua 9:17» Benjamin's town list includes it: "Gibeon, and Ramah, and Beeroth."«mt:Joshua 18:25»

Ish-bosheth, Saul's son, had "two men, chiefs of raiding bands," Baanah and Rechab, "sons of Rimmon the Beerothite, of the sons of Benjamin — for Beeroth also is reckoned to Benjamin."«mt:2 Samuel 4:2» The next verse explains that "the Beerothites fled to Gittaim, and have been sojourners there to this day."«mt:2 Samuel 4:3» The list of David's mighty men includes "Naharai the Beerothite, armor-bearer of Joab son of Zeruiah."«mt:2 Samuel 23:37» Beeroth was resettled after the exile (Ezra 2:25; Nehemiah 7:29).{iBe}{jBe}

## Beeroth in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the Beerothites were apparently Hivites, that Eusebius's Onomasticon places the town under Gibeon, seven Roman miles from Jerusalem on the way to Nicopolis (Amwas), and that the traditional identification with el-Bireh, about eight miles from Jerusalem on the great north road, is "precarious": if the order of the towns in Joshua 9:17 and 18:25 is any guide, el-Bireh is too far northwest. Following the old road by way of Gibeon and Beth-horon, Ewing says, Beeroth would probably lie northwest of el-Jib.{iBe}

M. Avi-Yonah, in the Encyclopaedia Judaica, notes the confederacy of Gibeon, Chephirah, Beeroth and Kiriath-jearim, that Beeroth is commonly identified with the town of el-Bireh near Ramallah, 9 miles (14 km) north of Jerusalem, with Bronze Age remains nearby, and that several attempts to identify it with other sites, including el-Jib, have been disproved by recent excavations. Avi-Yonah reports a proposal to place it at Nebi Samwil, a mile south of el-Jib, which is strengthened by Eusebius but not yet confirmed by excavation, and says that Birea, where Bacchides camped in 161 BC before the battle with Judas Maccabeus (1 Maccabees 9:4), has been identified with the biblical place.{jBe}
"""

bz=f"""**Bezek** (Hebrew *Bezeq*) appears twice in the Bible: as the city where Judah defeated the Canaanite lord Adoni-bezek, and as the muster point where Saul gathered Israel's army to relieve Jabesh-gilead.«mt:1 Samuel 11:8»{iBz}{jBz}

## In the Bible

After Judah went up against the Canaanites, "they struck down ten thousand men at Bezek," where "they found Adoni-bezek."{P("Judges",1)} When Nahash the Ammonite encamped against Jabesh-gilead,«mt:1 Samuel 11:1» Saul "mustered them at Bezek," and "the sons of Israel were three hundred thousand, and the men of Judah thirty thousand."«mt:1 Samuel 11:8»{iBz}{jBz}

## Bezek in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, distinguishes two Bezeks. The first, the city of Adoni-bezek in Judah's territory, is doubtfully identified with Bezqah, about 3 miles northeast of Gezer. For the second, Saul's assembly point, Ewing notes that Eusebius's Onomasticon speaks of two villages of the name 17 Roman miles from Shechem on the way to Scythopolis, and says Khirbet Ibziq is no doubt the place intended; the army probably assembled there or on the neighboring Ras Ibziq, a mountain 2,404 feet above sea level.{iBz}

M. Avi-Yonah, in the Encyclopaedia Judaica, identifies Saul's Bezek, following Eusebius, with Khirbet Ibziq, 15 miles (24 km) north of Shechem on the road to Beth-shean, whose position on the descent from the hill country of Ephraim to the Jordan Valley explains its choice as a mobilization point. Avi-Yonah says attempts to locate the Judges Bezek near Jerusalem have been unsuccessful and that some scholars identify it with the other Bezek, supposing that Judah crossed the Jordan Valley in the direction opposite to Saul's.{jBz}
"""

ca=f"""**Cabul** (Hebrew *Kabul*) was a town on the border of Asher in western Galilee and the name given to the district of twenty cities that Solomon gave to Hiram king of Tyre.«mt:Joshua 19:27»«mt:1 Kings 9:13»{iCa}{jCa}

## In the Bible

Asher's boundary "went out to Cabul on the left."«mt:Joshua 19:27» After Hiram of Tyre supplied cedar, cypress and gold for Solomon's building, "King Solomon gave Hiram twenty cities in the land of Galilee."«mt:1 Kings 9:11» But "Hiram went out from Tyre to see the cities that Solomon had given him; and they were not right in his eyes."«mt:1 Kings 9:12» He asked, "What are these cities that you have given me, my brother?" and "he called them the land of Cabul, to this day."«mt:1 Kings 9:13» The Encyclopaedia Judaica notes that 2 Chronicles 8:2 says instead that Solomon built these cities and settled Israelites in them.{jCa}

## Cabul in the reference works

The International Standard Bible Encyclopedia entry (unsigned) distinguishes the town on the boundary of Asher and Zebulun from a district probably connected with it, containing 20 cities, given by Solomon to Hiram. It identifies the town with Josephus's Chabolo (Life 43) and the modern village of Kabul, about nine miles southeast of Acre.{iCa}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the area of the town probably formed the "land of Cabul" that displeased Hiram, and that the apparent contradiction between 1 Kings 9 and 2 Chronicles 8 may be explained by Cabul's having become the border region between the land of Israel and Phoenician Acre, as in the Second Temple period, when it lay on the border of Galilee and Ptolemais-Acre. Avi-Yonah reports that Cestius Gallus attacked it in AD 66, that it served for a time as Josephus's headquarters in Galilee in AD 67, and that rabbinic sources mention its wine and oil, its synagogue and public baths, and the seat there of a rabbi named Zakkai; after the fall of Jerusalem priests of the Shecaniah family settled there; in the Latin kingdom it was the seat of a seigniory called Cabor. Avi-Yonah adds that the village still bears its ancient name and that Middle Bronze Age, Hellenistic and Roman remains have been found.{jCa}
"""

pub([("aphek","Aphek","Fortress towns of the Sharon, Asher and Aram",ap,[]),
("arnon","Arnon","The gorge on Moab's northern border",ar,[]),
("beeroth","Beeroth","The Gibeonite 'wells' town of Benjamin",be,[]),
("bezek","Bezek","Adoni-bezek's city and Saul's muster point",bz,[]),
("cabul","Cabul","The Galilean land Solomon gave to Hiram",ca,[])])
