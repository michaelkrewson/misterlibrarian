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
iM=isb('M/machir-machirite','Machir; Machirite','John A. Lees'); iT=isb('T/talmai','Talmai'); iJ=isb('J/jokneam','Jokneam','W. Ewing')
iD=isb('D/debir-%282%29','Debir (2)','E. W. G. Masterman'); iD1=isb('D/debir-%281%29','Debir (1)'); iO=isb('O/othniel','Othniel','Nathan Isaacs')
jJ=ej('jokneam','Jokneam','Michael Avi-Yonah'); jJc=ej('jokneam','Jokneam','Efraim Orni and Shaked Gilboa'); jD=ej('debir','Debir','Michael Avi-Yonah')
jM=ej('machir','Machir','Bustanay Oded'); jO=ej('othniel','Othniel','Nahum M. Sarna'); jOa=ej('othniel','Othniel')
S2=P("2 Samuel",9); S17=P("2 Samuel",17); S3=P("2 Samuel",3); S13=P("2 Samuel",13); S15=P("2 Samuel",15)
Jo10=P("Joshua",10); Jo12=P("Joshua",12); Jo15=P("Joshua",15); Jo19=P("Joshua",19); Jo21=P("Joshua",21); Jg1=P("Judges",1); Jg3=P("Judges",3)

mac=f"""**[Machir son of Ammiel](https://micwyn.com/t/4765/machir-son-of-ammiel)** was a man of Lo-debar, in whose house Mephibosheth, Jonathan's son, was kept until David sent for him, and who later brought supplies to David at Mahanaim.{S2}

## Not Machir the son of Manasseh

The Bible has an earlier Machir, the eldest son of Manasseh, whom John A. Lees lists as a separate person.{iM} Bustanay Oded calls him the eponym of one of the most important clans of the tribe of Manasseh.{jM}

## Keeper of Mephibosheth

David asked whether any of Saul's house was still alive, so that he might show kindness for Jonathan's sake. Saul's servant Ziba told him of a son of Jonathan, lame in his feet, who was in "the house of Machir son of Ammiel, in Lo-debar." David sent and took him from there.«mt:2 Samuel 9:3»«mt:2 Samuel 9:4»«mt:2 Samuel 9:5» John A. Lees describes Machir as a wealthy landowner who protected Mephibosheth until assured of David's friendly intentions, and cites Josephus on the point.{iM}{S2}

## At Mahanaim

When David came to Mahanaim, three men met him: Shobi son of Nahash from Rabbah of the Ammonites, Machir son of Ammiel from Lo-debar, and Barzillai the Gileadite. They brought beds, basins, a potter's vessel, wheat, barley, flour, parched grain, beans, lentils, honey, curds, sheep and cheese, for they said, "The people are hungry and weary and thirsty in the wilderness."«mt:2 Samuel 17:27»«mt:2 Samuel 17:28»«mt:2 Samuel 17:29» John A. Lees dates the visit to the rebellion of Absalom.{iM}
"""

tal=f"""**Talmai** was the king of Geshur in the days of David, the father of Maacah, who was David's wife and the mother of Absalom, and the man to whom Absalom fled after the killing of Amnon.{S3}

## Father of Maacah

In the list of David's sons born at Hebron, the third is "Absalom son of Maacah daughter of Talmai king of Geshur."«mt:2 Samuel 3:2»«mt:2 Samuel 3:3» The Geshur he ruled is described by the International Standard Bible Encyclopedia as a small Aramean kingdom, and Talmai as a contemporary of David, to whom he gave his daughter Maacah in marriage.{iT}

## Absalom in Geshur

After Amnon was killed,{iT} Absalom "fled, and went to Talmai son of Ammihud, king of Geshur," and he was there three years.«mt:2 Samuel 13:37»«mt:2 Samuel 13:38» Absalom later spoke of the time when he "lived in Geshur in Aram," where he had vowed to serve Jehovah if he were brought back to Jerusalem.{S15}

## The name Talmai

The International Standard Bible Encyclopedia's article on Talmai gives the king as its second sense; its first is a clan, reputed to be of gigantic height, that lived at Hebron when the Israelites entered the land and was driven out by Caleb.{iT}
"""

jok=f"""**Jokneam** was a Canaanite royal city near Mount Carmel, whose king is listed among those Joshua defeated, and later a Levitical city in the territory of Zebulun.{jJ}

## In the Bible

In the list of the kings Joshua and the sons of Israel struck, it appears as "the king of Jokneam in Carmel, one."«mt:Joshua 12:22» The Zebulun border is said to have reached "to the brook that is before Jokneam."«mt:Joshua 19:10»«mt:Joshua 19:11» Among the cities given to the Merarite Levites out of Zebulun was Jokneam with its pasture-land.«mt:Joshua 21:34»

The district of Baana son of Ahilud is said to reach "as far as beyond Jokmeam."«mt:1 Kings 4:12» W. Ewing says that the King James Version there reads Jokneam but that, with the Revised Version, it should read Jokmeam;{iJ} Michael Avi-Yonah says that the city Jokneam is in fact mentioned in this connection.{jJ}

## History and site

Michael Avi-Yonah records that the city is already in the list of conquests of Thutmose III, about 1469 BC, in a form meaning the spring of Jokneam, and that it was apparently destroyed by the Assyrian Tiglath-pileser III in 733/2 BC and does not appear in later sources.{jJ} Eusebius called it Kammona and described it as a village six Roman miles north of Legio.{jJ} It is identified with Tell Qamun, today Tel Jokneam, a prominent mound of 23½ dunams that has yielded Canaanite and Israelite pottery.{jJ} W. Ewing describes the mound as a striking one on the eastern slope of Mount Carmel, about 300 feet above the valley to its north, with fine springs at its foot.{iJ}

## The modern town

The modern Jokneam began in 1935 as a village founded by settlers from Holland, Yemen and Eastern Europe. In 1967 the semi-urban settlement was separated from the moshav, in 1968 it was given municipal council status, and at the end of 2002 it had 16,700 residents.{jJc}
"""

deb=f"""**Debir** was a Canaanite royal city in the hill country of Judah, formerly called Kiriath-sepher, whose capture is told twice in the Bible: once by Joshua and once by Othniel.{jD}

## Capture

Joshua turned back to Debir with all Israel, took it and its king and its towns, and "as he had done to Hebron, so he did to Debir and its king, and as he had done to Libnah and its king."«mt:Joshua 10:38»«mt:Joshua 10:39» The king of Debir is in the list of kings Joshua struck.«mt:Joshua 12:13» Elsewhere "the name of Debir formerly was Kiriath-sepher," and Caleb offered his daughter Achsah as a wife to whoever struck and captured it; Othniel son of Kenaz, "the brother of Caleb," did.«mt:Joshua 15:15»«mt:Joshua 15:16»«mt:Joshua 15:17» The story is repeated in Judges.{Jg1} Michael Avi-Yonah notes that one account gives the capture to Joshua and another to Othniel.{jD}

## Names and standing

Debir is also called Kiriath-sannah, and Michael Avi-Yonah says it was originally inhabited by descendants of the Anakim and was listed among the Levitical cities.{jD} E. W. G. Masterman observes that Kiriath-sepher can be translated "town of books" and that some scholars have guessed at a store of clay tablets there, though he calls the site important "even if the speculations about the books are doubtful"; he thinks Kiriath-sannah is probably a corruption of Kiriath-sepher.{iD}

## Where it stood

[[picture 1]]

The site is uncertain. E. W. G. Masterman says that Edh-Dhaheriyeh, some 11 miles southwest of Hebron, has a good deal of support, and that no other suggestion has any great probability.{iD} Michael Avi-Yonah reports that W. F. Albright's identification with Tell Beit Mirsim is usually accepted, that Albright dug there from 1926 to 1932, and that others reject it because that mound lies in the lowland rather than the hill country; K. Galling's alternative, Khirbat Rabud, about 8 miles southwest of Hebron, appeared probable after a survey by M. Kochavi.{jD}

## Other places and men named Debir

The same name belongs to a locality on the northern border of Judah{jD} and, as the name of a person, to the king of Eglon, one of the five Amorite kings Joshua defeated.{iD1}
"""

oth=f"""**Othniel son of Kenaz** was a hero of Judah who captured Debir and won Caleb's daughter Achsah, and later became the first judge to save Israel.{Jg3}

## The conquest of Debir

When Caleb offered his daughter to whoever took Kiriath-sepher, Othniel the son of Kenaz, "the brother of Caleb, captured it; and he gave him Achsah his daughter as a wife."«mt:Joshua 15:16»«mt:Joshua 15:17» Achsah then urged him to ask her father for a field, and asked her father for springs of water.«mt:Joshua 15:18»«mt:Joshua 15:19» Judges tells it again, calling him "Caleb's younger brother."{Jg1} Nahum M. Sarna reads the relationship, on the evidence of the genealogy in First Chronicles, as most likely that of nephew. He notes that Kenaz is also the name of a clan, and that many scholars believe Caleb and Othniel to be the ancestors of an older and a younger clan of Kenaz that became absorbed into Judah.{jO}

## Judge of Israel

Judges says that Jehovah sold Israel into the hand of Cushan-rishathaim king of Aram-naharaim, and that Israel served him eight years. They cried out, and Jehovah raised up a deliverer, Othniel son of Kenaz, Caleb's younger brother. "The spirit of Jehovah came upon him, and he judged Israel," he went out to war and prevailed over Cushan-rishathaim, "the land had rest forty years," and Othniel died.{Jg3} Nahum M. Sarna calls him the first judge of Israel and the only judge from a southern tribe.{jO}

## His family

First Chronicles gives the sons of Kenaz as Othniel and Seraiah, and the son of Othniel as Hathath.«mt:1 Chronicles 4:13» Nathan Isaacs adds that a family bearing his name appears in David's time, the family from which Heldai, captain for the twelfth month, came.{iO}

## In Jewish tradition

In the aggadah, the Encyclopaedia Judaica reports, Othniel is identified with Jabez, said to have been so called because he counseled the study of Torah, and is credited with restoring the Oral Law forgotten in the mourning for Moses.{jOa}
"""
pub([("machir-son-of-ammiel","Machir son of Ammiel","The man of Lo-debar who kept Mephibosheth and fed David at Mahanaim",mac,[]),
("talmai-king-of-geshur","Talmai king of Geshur","Absalom's maternal grandfather, in whose kingdom Absalom took refuge",tal,[]),
("jokneam","Jokneam","A Canaanite royal city near Mount Carmel, later a Levitical city of Zebulun",jok,[]),
("debir","Debir (city in Judah)","The Canaanite city formerly called Kiriath-sepher",deb,[("Tell Beit Mirsim","Tell Beit Mirsim, one proposed site of Debir")]),
("othniel","Othniel son of Kenaz","Caleb's kinsman who took Debir and became Israel's first judge",oth,[])])
