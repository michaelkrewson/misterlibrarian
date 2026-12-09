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
iAs=isb('A/ashdod','Ashdod','H. Porter'); iHz=isb('H/hazor','Hazor','W. Ewing'); iJz=isb('J/jezreel','Jezreel','W. Ewing'); iKJ=isb('K/kiriath-jearim','Kiriath-jearim','E. W. G. Masterman'); iMd=isb('M/midian-midianites','Midian; Midianites','W. Ewing')
jAs=ej('ashdod','Ashdod','Michael Avi-Yonah and Moshe Dothan'); jAm=ej('ashdod','Ashdod','Efraim Orni and Shaked Gilboa'); jHz=ej('hazor-0','Hazor','Yigael Yadin'); jHzL=ej('hazor-0','Hazor','Shimon Gibson'); jJz=ej('jezreel','Jezreel','Michael Avi-Yonah and Shimon Gibson'); jKJ=ej('kiriath-jearim','Kiriath-jearim','Michael Avi-Yonah'); jMd=ej('midian-midianites','Midian, Midianites','Samuel Abramsky'); jMa=ej('midian-midianites','Midian, Midianites')
S5=P("1 Samuel",5); Jo11=P("Joshua",11); Jg4=P("Judges",4); S29=P("1 Samuel",29); K21=P("1 Kings",21); K9=P("2 Kings",9); Jo9=P("Joshua",9); S7=P("1 Samuel",7); Ex2=P("Exodus",2); Jg6=P("Judges",6); Jg8=P("Judges",8); N31=P("Numbers",31)

ash=f"""**Ashdod** was one of the five chief cities of the Philistines, in the southern coastal plain,{jAs} where the captured ark of God was taken to the house of Dagon.{S5}{iAs}

## The ark and Dagon

The Philistines took the ark from Eben-ezer to Ashdod and set it beside Dagon in his house. The next morning Dagon had fallen on his face before the ark; on the following morning his head and both palms lay cut off on the threshold, and only his trunk was left. "That is why the priests of Dagon and all who come into the house of Dagon do not tread on the threshold of Dagon in Ashdod, to this day." The hand of Jehovah was heavy on the people of Ashdod and struck them with tumours, and the men of Ashdod said that the ark would not stay with them. The lords of the Philistines then had it moved around to Gath and then to Ekron.«mt:1 Samuel 5:1»«mt:1 Samuel 5:2»«mt:1 Samuel 5:3»«mt:1 Samuel 5:4»«mt:1 Samuel 5:5»«mt:1 Samuel 5:6»«mt:1 Samuel 5:7»«mt:1 Samuel 5:8»«mt:1 Samuel 5:10»

## In Joshua

When Joshua cut off the Anakim from the hill country, "only in Gaza, in Gath, and in Ashdod, some remained."«mt:Joshua 11:22» The land that remained included "the five lords of the Philistines: the Gazite, and the Ashdodite, the Ashkelonite, the Gittite, and the Ekronite."«mt:Joshua 13:3»

## History

H. Porter says the name means stronghold or fortress, and that Psammetichus I of Egypt besieged it, according to Herodotus, for 29 years.{iAs} Porter dates the revolt against Sargon to 711 BC and says Augustus presented the city to Salome, Herod's sister.{iAs} Michael Avi-Yonah and Moshe Dothan record that it capitulated to Tiglath-pileser III in 734 BC and that Sargon crushed a rebellion led by Ashdod in 712 BC, after which it became the capital of an Assyrian province; that in the Hellenistic period it was called Azotus; that Jonathan burned its suburbs and John Hyrcanus captured it; and that Herod gave it to Salome.{jAs} In the New Testament Philip "was found at Azotus."«mt:Acts 8:40»

## Excavation

The Encyclopaedia Judaica reports that a joint Israeli and American expedition, led by Moshe Dothan, began digging the mound in 1962 and found 22 strata, with nearly continuous occupation from the seventeenth century BC to the end of the Byzantine period. The excavators found that the Late Bronze Age city was destroyed by the Philistines, and verified the biblical tradition of destruction by Uzziah and by Sargon II.{jAs}

## The modern city

The modern city was founded in 1956 at the mouth of Nahal Lachish, about 4 miles north of the mound. Its port opened in 1965, and at the end of 2002 it had 187,500 residents, the fifth largest city in Israel.{jAm}
"""

haz=f"""**Hazor** was a large Canaanite and Israelite city in Upper Galilee, the royal city of Jabin, taken and burned by Joshua.{Jo11}{iHz}{jHz}

## The city of Jabin

Jabin king of Hazor sent to the kings of the north, and they camped together at the waters of Merom to fight Israel. After Joshua defeated them, he "turned back at that time, and captured Hazor, and struck its king with the sword; for Hazor was formerly the head of all these kingdoms." He burned it with fire; "as for the cities standing on their own mound, Israel did not burn any of them, except Hazor alone."«mt:Joshua 11:1»«mt:Joshua 11:5»«mt:Joshua 11:10»«mt:Joshua 11:11»«mt:Joshua 11:13» Later Jehovah sold Israel into the hand of Jabin king of Canaan, who reigned in Hazor and whose army commander was Sisera.{Jg4} Jabin was at peace with the house of Heber the Kenite.{Jg4} God subdued Jabin that day, and Israel pressed on until they had destroyed him.{Jg4}

## Solomon

The account of Solomon's forced labor names "Hazor and Megiddo and Gezer" among the cities he built.«mt:1 Kings 9:15» Yigael Yadin says the fortifications found at Hazor, a casemate wall and a gate with three chambers on either side, are identical with those at Gezer and Megiddo.{jHz} Shimon Gibson notes that attempts have recently been made to lower the tenth-century date that Yadin gave them.{jHzL}

## Excavation

[[picture 1]]

Yigael Yadin says that Hazor is identified with a tell about 8¾ miles north of the Sea of Galilee and 5 miles southwest of Lake Huleh. The site has two parts: the tell, about 30 acres, and a large plateau of about 175 acres to the north.{jHz} He says that Hazor was the largest city in the land of Canaan in the fifteenth and fourteenth centuries BC, and that its final Canaanite destruction before the end of the thirteenth century is to be ascribed to the Israelite tribes.{jHz} Shimon Gibson says the exact date of that destruction is still unclear.{jHzL}

## Mentions outside the Bible

The Encyclopaedia Judaica says Hazor appears in the Egyptian Execration Texts, in the Mari documents of the eighteenth century BC, and in the el-Amarna letters, where the kings of Ashtaroth and Tyre accuse its king Abdi-Tirshi of taking several of their cities, while in other letters he proclaims his loyalty to Egypt.{jHz} It records that Tiglath-pileser III conquered it in 732 BC.{jHz}

## Other places named Hazor

W. Ewing lists, besides the city of Jabin, towns of the name in the south of Judah and in Benjamin, and an unidentified place in Arabia.{iHz} He says no certain conclusion can be reached on the site of the northern city, and that its name is preserved in Merj el-Chadireh, southwest of Qedes.{iHz}
"""

jez=f"""**Jezreel** was a city on the border of Issachar that became a royal residence, the place of Naboth's vineyard and of Jezebel's death.{K21}{K9}{iJz}{jJz}

## Early mentions

Its name stands in the border of Issachar, with Chesulloth and Shunem.«mt:Joshua 19:18» Abner made Ish-bosheth king "over Gilead and over the Ashurites and over Jezreel and over Ephraim and over Benjamin and over Israel."«mt:2 Samuel 2:9» "Israel was camping by the spring that is in Jezreel,"«mt:1 Samuel 29:1» which the Encyclopaedia Judaica places before the disastrous battle with the Philistines at Mount Gilboa.{jJz}

## Ahab and Naboth

Naboth the Jezreelite had a vineyard in Jezreel beside the palace of Ahab king of Samaria. Ahab asked for it as a garden of greens; Two men testified against Naboth, "Naboth has blessed God and the king," and he was brought outside the city and stoned.«mt:1 Kings 21:1»«mt:1 Kings 21:2»«mt:1 Kings 21:13» Jehovah spoke of Jezebel: "The dogs shall eat Jezebel in the rampart of Jezreel."«mt:1 Kings 21:23» W. Ewing says Ahab made Jezreel one of his royal residences, while the Encyclopaedia Judaica says Omri chose it as the winter capital and that all the kings of his dynasty, down to Joram, lived there.{iJz}{jJz}

## Jehu

Jehu came to Jezreel and Jezebel looked down from a window; she was let fall, and he trampled her. They found of her only the skull, the feet and the palms of the hands; Jehu said that this was the word of Jehovah by Elijah, that in the plot of Jezreel the dogs would eat the flesh of Jezebel.«mt:2 Kings 9:30»«mt:2 Kings 9:33»«mt:2 Kings 9:35»«mt:2 Kings 9:36» W. Ewing places the gate that Jehu entered below the quarters of Jezebel, and the tower in Jezreel as a lookout up the valley from Beth-shean.{iJz}

## Site and excavation

Michael Avi-Yonah and Shimon Gibson say the ancient remains are at the site of the kibbutz Yizre'el, and that excavations by Tel Aviv University and the British School of Archaeology between 1990 and 1995 found, from the ninth century BC, a large rectangular enclosure of 332 by 184 meters, surrounded by a casemate wall with corner towers and a rock-cut moat. They report that it appears to have served as a royal center during the Omride dynasty.{jJz} W. Ewing says that Macalister's excavations at the modern village of Zer'in found no evidence of ancient Israelite occupation, which casts doubt on the long-standing identification, and that further excavation is needed.{iJz}

## Another Jezreel

Ewing lists a second, unidentified Jezreel in the uplands of Judah, the home of Ahinoam.{iJz}
"""

kir=f"""**Kiriath-jearim** was a Gibeonite city on the border of Judah and Benjamin, where the ark of Jehovah stayed in the house of Abinadab for twenty years.{S7}{jKJ}

## The Gibeonite cities

The cities of the Gibeonites were Gibeon, Chephirah, Beeroth and Kiriath-jearim.«mt:Joshua 9:17» It is also called Baalah and Kiriath-baal: a border described in Joshua curved "to Baalah — that is Kiriath-jearim," and its ends were at "Kiriath-baal — that is Kiriath-jearim, a city of the sons of Judah."«mt:Joshua 15:9»«mt:Joshua 18:14»

## The ark

After the men of Beth-shemesh sent messengers to the inhabitants of Kiriath-jearim, the men of Kiriath-jearim came, brought up the ark into the house of Abinadab on the hill, and consecrated Eleazar his son to guard it.«mt:1 Samuel 6:21»«mt:1 Samuel 7:1» From the day the ark settled there the days grew many, "and they came to twenty years."«mt:1 Samuel 7:2» David then went to bring up the ark from Baale-judah, which E. W. G. Masterman identifies with Kiriath-jearim,{iKJ} and Uzzah and Ahio, the sons of Abinadab, drove the new cart that carried it.«mt:2 Samuel 6:2»«mt:2 Samuel 6:3»

## The site

E. W. G. Masterman says the exact position has never been satisfactorily settled, lists Kuriet el 'Enab (Abu Ghosh) and Khurbet 'Erma among earlier proposals, and suggests a hill northwest of Beth-shemesh, with the village of Beit Machcir below the summit, as one that meets the conditions better.{iKJ} Michael Avi-Yonah says the identification with a tell about 8 miles west of Jerusalem, in the village of Abu Ghosh, is generally accepted.{jKJ}
"""

mid=f"""**Midian** was the name of a son of Abraham and Keturah, of the land where Moses took refuge, and of the people who oppressed Israel in the time of Gideon.«mt:Genesis 25:2»{Ex2}{Jg6}

## Descent

Abraham's wife Keturah bore him Midian among others, and the sons of Midian were Ephah, Epher, Hanoch, Abida and Eldaah. Abraham sent the sons of the concubines away from Isaac "eastward, to the land of the east."«mt:Genesis 25:2»«mt:Genesis 25:4»«mt:Genesis 25:6» When "Midianite men, traders, passed by," Joseph was drawn up and lifted out of the pit and sold "to the Ishmaelites for twenty pieces of silver."«mt:Genesis 37:28»

## Moses in Midian

Moses fled from Pharaoh "and settled in the land of Midian, and sat down by the well." The priest of Midian had seven daughters; Moses saved them from the shepherds and watered their flock, and the priest gave Zipporah his daughter to Moses.«mt:Exodus 2:15»«mt:Exodus 2:16»«mt:Exodus 2:17»«mt:Exodus 2:21»

## The Midianites and Israel

Moab said to the elders of Midian that Israel would lick up everything around them, and the elders of Moab and of Midian went to Balaam with the fees of divination.«mt:Numbers 22:4»«mt:Numbers 22:7» Jehovah told Moses to avenge Israel on the Midianites; a thousand from each tribe went to war with Phinehas, killed every male, and killed the five kings of Midian, Evi, Rekem, Zur, Hur and Reba, and Balaam son of Beor.{N31}«mt:Numbers 31:7»«mt:Numbers 31:8»

In the time of Gideon, Jehovah gave Israel into the hand of Midian for seven years. Israel made dens in the mountains because of Midian; whenever they sowed, Midian and Amalek and the sons of the east came up, destroyed the produce as far as Gaza, and came "like locusts for number."{Jg6} Gideon struck the army at Karkor and took the two kings of Midian, Zebah and Zalmunna, and killed them.«mt:Judges 8:10»«mt:Judges 8:12»«mt:Judges 8:21» Samuel Abramsky says that after this war the Midianites ceased to be a political or military factor.{jMd}

## Who they were

W. Ewing says the Kenites appear to have been a branch of the Midianites, and that the tribesmen are named indifferently Ishmaelites and Midianites.{iMd} The Encyclopaedia Judaica notes that the Bible calls the Midianites Ishmaelites in the Gideon story and describes them as shepherds, traders and, from time to time, raiders.{jMd} Gideon asked for the golden earrings of the plunder, "because they were Ishmaelites."«mt:Judges 8:24»

## The land

W. Ewing says no boundaries can now be assigned to the land of Midian, which included territory on both sides of the Gulf of Aqaba, and that a trace of the name is found in Madyah, east of the gulf.{iMd} Samuel Abramsky adds that Greek, Roman and Arabic sources place Midian in Arabia, on the shore of the Red Sea, and that there has been no systematic scientific research of Midian in North Arabia.{jMd}

## In the aggadah

The Encyclopaedia Judaica reports that Midian and Moab, always enemies, made an alliance out of fear of Israel, and that the Midianite princess Cozbi was slain by Phinehas.{jMa}
"""
pub([("ashdod","Ashdod","One of the five chief cities of the Philistines",ash,[]),
("hazor","Hazor (city in Galilee)","The large Canaanite city burned by Joshua",haz,[("Tel Hazor","Excavations at Tel Hazor, in Upper Galilee")]),
("jezreel","Jezreel (city of Issachar)","The city of Ahab's palace, Naboth's vineyard and Jezebel's death",jez,[]),
("kiriath-jearim","Kiriath-jearim","The Gibeonite city where the ark stayed twenty years",kir,[]),
("midian","Midian","The land and people of Moses' father-in-law and of Gideon's enemies",mid,[])])
