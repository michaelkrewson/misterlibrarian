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
iAt=isb('A/athaliah','Athaliah','W. Shaw Caldecott'); jAt=ej('athaliah','Athaliah','H. Reviv'); jAtA=ej('athaliah','Athaliah')
iAr=isb('A/araunah','Araunah'); jAr=ej('araunah','Araunah')
iAd=isb('A/adullam','Adullam','W. J. Beecher'); jAd=ej('adullam','Adullam','M. Avi-Yonah')
iBa=isb('B/bashan','Bashan','W. Ewing'); jBa=ej('bashan','Bashan','A. J. Brawer and S. Gilboa')
iAi=isb('A/aijalon','Aijalon','E. Mack'); jAi=ej('aijalon','Aijalon')
Mi1=P("Micah",1); Ju1=P("Judges",1)

ath=f"""**Athaliah** was the queen who ruled Judah on her own for six years after her son King Ahaziah was killed.«mt:2 Kings 8:26»{iAt}{jAt}

## In the books of Kings

The text names her as the mother of Ahaziah: "his mother's name was Athaliah, daughter of Omri king of Israel."«mt:2 Kings 8:26» Of her husband Jehoram it says he "walked in the way of the kings of Israel, as the house of Ahab had done, for the daughter of Ahab was his wife."«mt:2 Kings 8:18» Of Ahaziah it says he "was a son-in-law of the house of Ahab."«mt:2 Kings 8:27» Of his end: "he fled to Megiddo, and died there."«mt:2 Kings 9:27» Athaliah's reign is told in 2 Kings 11 and 2 Chronicles 22–24.

## Athaliah in the reference works

H. Reviv says Athaliah was the sole reigning queen of Judah (842–836 BC), the daughter of Ahab and Jezebel or perhaps of Omri, and that her marriage to Jehoram, crown prince of Judah, sealed the alliance between Israel and Judah and led to Baal worship in Jerusalem alongside the worship of Jehovah. Reviv says that when Ahaziah was killed by Jehu, the queen-mother seized power, killing all possible rivals in the royal family, that only one infant son of Ahaziah, Joash, escaped, saved by his aunt Jehosheba, wife of the high priest Jehoiada, and that six years later Jehoiada had Joash crowned in the Temple. Reviv says Athaliah hurried to the scene crying "treason" and was led out and killed, and that the temple of Baal was destroyed and its priest Mattan put to death.{jAt}

Reviv adds that there is some reason to doubt that Joash was really in danger, since a minor on the throne would have given legitimacy to her rule, and that she may herself have placed him in the guardianship of the high priest. Reviv says the aggadah groups Athaliah with Jezebel, Vashti and Semiramis as one of four women who achieved power in the world (Esther Rabbah 1:9).{jAt}

W. S. Caldecott says Athaliah inherited her mother's strength of will and, like her, developed a fanatical devotion to the cult of the Zidonian Baal, and that the marriage was one of political expediency. Caldecott says that after eight years of her husband's reign and one year of Ahaziah's, the only persons between her and the throne were her grandchildren, and that Jehoash escaped, a babe, through his aunt Jehosheba, whom Caldecott calls Athaliah's daughter and the wife of Jehoiada. Caldecott says her first year "may be placed 846 BC (some put later)", says she kept the throne six years, and says that the Chronicles account, with its five named captains, supplements the account in Kings. Caldecott notes that 2 Chronicles 24:7 speaks of her as "that wicked woman," and lists two other persons of the name: a Benjamite who lived in Jerusalem and the father of a man who returned with Ezra.{iAt}

On her death, Reviv says she was led to the "horse entrance" and killed;{jAt} Caldecott says she fled the temple court and fell at the door of the palace.{iAt} The unsigned arts section of the Encyclopaedia Judaica says her story was the subject of Jean Racine's tragedy *Athalie* (1691) and of Handel's oratorio *Athalia* (1733).{jAtA}
"""

ara=f"""**Araunah** was the Jebusite from whom David bought a threshing floor in Jerusalem, on which David built an altar and on which Solomon's Temple later stood.«mt:2 Samuel 24:18»«mt:2 Samuel 24:24»{iAr}{jAr}

## In the second book of Samuel

The angel of Jehovah "was by the threshing floor of Araunah the Jebusite."«mt:2 Samuel 24:16» The prophet Gad "came to David on that day and said to him: 'Go up, raise an altar to Jehovah on the threshing floor of Araunah the Jebusite.'"«mt:2 Samuel 24:18» Araunah asked: "Why has my lord the king come to his servant?"«mt:2 Samuel 24:21» David answered that he had come "to buy the threshing floor from you, to build an altar to Jehovah, that the plague may be checked from upon the people."«mt:2 Samuel 24:21» Araunah offered the oxen and the equipment for the wood: "All of it Araunah the king gave to the king."«mt:2 Samuel 24:23» The king said: "No, but I will surely buy it from you for a price; and I will not offer up to Jehovah my God burnt offerings for nothing."«mt:2 Samuel 24:24» The account ends: "David built there an altar to Jehovah, and offered up burnt offerings and peace offerings. And Jehovah was entreated for the land, and the plague was checked from upon Israel."«mt:2 Samuel 24:25»

## Araunah in the reference works

The International Standard Bible Encyclopedia describes Araunah as a Jebusite from whom David, at the request of the prophet Gad, bought a threshing floor on Mount Moriah as the site for an altar at the time of the great plague, the site on which Solomon later built the Temple. It gives the name as Araunah and Aranyah in Samuel and Ornan in Chronicles, all from a Hebrew root meaning "to be strong."{iAr}

The Encyclopaedia Judaica says Araunah was most probably the last Jebusite ruler of Jerusalem, whom David spared after conquering the city, and that the name is non-Semitic in origin, probably Hurrian and possibly a title, since in 2 Samuel 24:16 it occurs with the definite article. It says Araunah offered to give David the threshing floor and the oxen as a gift, that David refused and paid fifty shekels, and that 1 Chronicles 21:25 gives a different sum, 600 shekels. It compares the transaction with Abraham's purchase of the cave of Machpelah, says Araunah may have been entitled to dispose of the site as the former ruler of the city, and records the rabbinic traditions that Araunah's skull was found on the Temple site, and that he was a "proselyte of the gate."{jAr}
"""

adu=f"""**Adullam** is a city of Judah in the lowland, and the cave or caves near it where David took refuge when he fled from Saul.«mt:1 Samuel 22:1»«mt:Joshua 15:35»{iAd}{jAd}

## In the Bible

The city appears in a list of the cities of Judah: "Jarmuth, and Adullam, Socoh, and Azekah."«mt:Joshua 15:35» In the story of Judah, he "went down from his brothers and turned aside to a man of Adullam whose name was Hirah."«mt:Genesis 38:1» The book of Micah says: "to Adullam the glory of Israel will come."{Mi1}

David "escaped to the cave of Adullam; and his brothers and all his father's house heard, and they went down to him there."«mt:1 Samuel 22:1» The text continues: "there gathered themselves to him every man in distress, and every man who had a creditor," and every embittered man, and "he became ruler over them. And there were with him about four hundred men."«mt:1 Samuel 22:2» Later "three of the thirty chiefs went down, and came in harvest time to David, to the cave of Adullam; and a troop of Philistines was camping in the valley of Rephaim."«mt:2 Samuel 23:13»

## Adullam in the reference works

W. J. Beecher says the city had its own king in ancient times, that it is named five times in the Old Testament, each time in a list with other cities, and that common opinion identifies it with the ruin Aid-el-Ma, 13 miles west-southwest of Bethlehem. Beecher says the Hebrew word for "cave" may be used collectively, for a group or region of caves, and that the cave region found near Aid-el-Ma is probably the cave of Adullam if the identification is right. Beecher reads 2 Samuel 23:13–17 as describing two different events, so that the men who brought David water from Bethlehem were not then at the cave, and argues that the Bible does not support the popular picture of the cave as a gathering of disreputable men, since David's company included his kinsmen, a priest, and some who later held high office.{iAd}

M. Avi-Yonah says Adullam was originally a Canaanite town, the seat of Hirah the Adullamite, that its king was defeated by Joshua, that Rehoboam fortified it, and that it was a Jewish town after the exile and in Hasmonean times. Avi-Yonah says Judah the Maccabee withdrew to Adullam in 163 BC, that Eusebius describes it in the fourth century as a large village ten Roman miles east of Eleutheropolis (Bet Guvrin), and that the region contained many caves that could offer refuge to outlaws. Avi-Yonah says the three mighty men brought David water from the well at Bethlehem at the cave, while Beecher reads the passage as placing that event after David had left the cave.{jAd}{iAd}
"""

bas=f"""**Bashan** is the fertile region east of the Jordan, north of Gilead, that was the kingdom of Og before the Israelite conquest.«mt:Deuteronomy 3:1»«mt:Deuteronomy 3:10»{iBa}{jBa}

## In the Bible

On the way north, the text says, "they turned and went up by the way of Bashan; and Og king of Bashan came out to meet them, he and all his people, to battle at Edrei."«mt:Numbers 21:33» Moses recalls the same event: "Og the king of Bashan came out against us, he and all his people, to battle at Edrei."«mt:Deuteronomy 3:1» The conquered land is described as "all Gilead, and all Bashan, as far as Salcah and Edrei, cities of the kingdom of Og in Bashan."«mt:Deuteronomy 3:10» The Psalmist says: "Many bulls have surrounded me; the mighty ones of Bashan have encircled me."«mt:Psalms 22:12»

## Bashan in the reference works

W. Ewing says the name is probably the same in meaning as the Arabic *bathneh*, "soft, fertile land," and *bathaniyeh*, "this land sown with wheat" ("wheatland"), and that it often occurs with the article to describe the kingdom of Og, the most northerly part of the land east of the Jordan, stretching from the border of Gilead in the south to the slopes of Hermon in the north. Ewing says the western boundary cannot be fixed with certainty, that the region included the wooded slopes of Jebel ed-Druze, the rich plain of el-Chauran, and perhaps the uplands of el-Jaulan with their pasture. Ewing notes its famous oaks (Isaiah 2:13; Ezekiel 27:6), says that with Carmel it stood for the fruitfulness of the land, and says its "bulls" (Psalm 22:12) represent blatant and brutal strength. Ewing lists its history briefly: the defeat of Og at Edrei, the gift of the land to the half tribe of Manasseh, its loss to Israel in the wars with Syria, its recovery by Jeroboam II, and its incorporation into the Assyrian empire by Tiglath-Pileser III.{iBa}

A. J. Brawer and S. Gilboa say Bashan is a region north of the Yarmuk River and east of the Jordan, that most of its area is covered with basalt from lava eruptions, that in some parts the volcanic material has eroded into fertile soil, and that the meaning of the name is not clear, though by analogy with Arabic it may mean a rockless plain. They say the Bible praises it for its lofty trees, its cattle and sheep, and, with the Carmel, as an area of outstanding fertility, and that its ancient inhabitants were the Rephaim, among them Og, whose 60 fortified cities were proverbial. They say Tiglath-Pileser III conquered Bashan in 732 BC, that under the Ptolemies it was divided into Gaulanitis, Batanea and Trachonitis, and that Herod received all of Bashan from Augustus between 30 and 20 BC.{jBa}
"""

aij=f"""**Aijalon** is a city and valley northwest of Jerusalem, allotted to the tribe of Dan, and the name of a second, unlocated town in Zebulun.«mt:Joshua 19:42»«mt:Judges 12:12»{iAi}{jAi}

## In the Bible

Joshua spoke on the day Jehovah gave the Amorites over to Israel, saying to the moon "in the valley of Aijalon."«mt:Joshua 10:12» Among the towns of Dan: "and Shaalabbin, and Aijalon, and Ithlah."«mt:Joshua 19:42» Aijalon appears among the Levitical cities: "Aijalon with its pasture-land."«mt:Joshua 21:24» In Judges, "the Amorite was determined to dwell in Mount Heres, in Aijalon and in Shaalbim; but the hand of the house of Joseph grew heavy, and they became forced labour."{Ju1} In the war with the Philistines, "they struck the Philistines that day from Michmash to Aijalon; and the people were very faint."«mt:1 Samuel 14:31» A second Aijalon is named in the notice of a judge: "Elon the Zebulunite died and was buried in Aijalon, in the land of Zebulun."«mt:Judges 12:12»

## Aijalon in the reference works

E. Mack says the name means "deerplace," that the town was allotted to Dan and designated a Levitical city, that the Danites failed to take it from the Amorites, though the men of Ephraim held it in vassalage, and that it was held at one time by Benjamin, fortified by Rehoboam, and captured by the Philistines in the days of Ahaz, and that Saul and Jonathan won a great victory over the Philistines there. Mack says it has been identified with the modern Yalo, that its antiquity goes back to the Tell el-Amarna Letters, and that it lies northwest of Jerusalem in a valley that leads down from the mountains to the sea. Mack says the second Aijalon, in Zebulun, is of unknown site.{iAi}

The Encyclopaedia Judaica gives the same identification with the village of Yalu, built on a large tell where potsherds show continuous occupation from the Late Bronze Age onward. It says the El-Amarna letters place the region within the kingdom of Gezer in the 15th and 14th centuries BC, that the valley became a field of battle between the tribes of Dan, Ephraim, Judah and Benjamin and the Amorites and Philistines, and that Aijalon appears in Solomon's second administrative district and in the list of cities captured by Shishak of Egypt about 924 BC. It says there is no reference to Aijalon in the Second Temple period, and that in Byzantine times it is mentioned as Ialo, a name preserved in the present-day village of Yalu.{jAi}
"""

pub([("athaliah","Athaliah (queen of Judah)","The queen who ruled Judah alone",ath,[]),
("araunah","Araunah","The Jebusite owner of the threshing floor",ara,[]),
("adullam","Adullam","The city and the cave of David's refuge",adu,[]),
("bashan","Bashan","The kingdom of Og east of the Jordan",bas,[]),
("aijalon","Aijalon","A city and valley northwest of Jerusalem",aij,[])])
