# -*- coding: utf-8 -*-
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
iBh=isb('B/beth-horon','Beth-horon','E. W. G. Masterman'); iLy=isb('L/lycaonia','Lycaonia','W. M. Calder'); iHi=isb('H/hierapolis','Hierapolis','E. J. Banks'); iSy=isb('S/syracuse','Syracuse','George H. Allen'); iZi=isb('Z/zin','Zin','W. Ewing')

bh=f"""**Beth-horon** was a pair of towns, Upper and Lower, on the border of Ephraim and Benjamin, guarding the pass that climbs from the plain of Aijalon toward Gibeon.«mt:Joshua 16:3»«mt:Joshua 16:5»{iBh}

## In the Bible

Ephraim's inheritance reached "as far as Beth-horon the upper",«mt:Joshua 16:5» and the border of the sons of Joseph ran "as far as the border of Beth-horon the nether".«mt:Joshua 16:3» After the battle at Gibeon Jehovah "pursued them by the way of the ascent of Beth-horon".«mt:Joshua 10:10» Solomon "built Gezer and Lower Beth-horon".«mt:1 Kings 9:17»

## Beth-horon in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, takes the name as probably "place of the hollow" and says 1 Chronicles 7:24 credits the building of both towns to Sheerah, daughter of Beriah. Masterman records that Beth-horon was among places Shishak took from Rehoboam, that Bacchides repaired it (1 Maccabees 9:50-51), and that the two villages, Beit Ur el-Foqa (the upper) and Beit Ur el-Tahta (the lower), crown hilltops less than two miles apart, the upper about 800 feet higher. Masterman describes the pass as climbing about three-quarters of an hour from the plain of Aijalon to the lower town at 1,210 feet, then along the ridge to the upper at 2,022 feet, and on to the plateau north of el-Jib, a historic highroad where Seron was defeated by Judas Maccabeus, Nicanor was later defeated and slain, and where the Romans under Cestius Gallus were routed in 66 AD.{iBh}
"""

ly=f"""**Lycaonia** was a region in the center and south of Asia Minor, to which Paul and Barnabas fled and in which Luke places Lystra and Derbe.«mt:Acts 14:6»{iLy}

## In the Bible

Luke writes that Paul and Barnabas "fled to the cities of Lycaonia, Lystra and Derbe, and the surrounding region",«mt:Acts 14:6» and that after the healing at Lystra the crowds raised their voice, "saying in Lycaonian",«mt:Acts 14:11» that the gods had come down.

## Lycaonia in the reference work

W. M. Calder, in the International Standard Bible Encyclopedia, describes Lycaonia as a waterless, treeless plain rising at its southern edge into foothills, bounded in Paul's time by Galatia on the north, Cappadocia on the east, Cilicia Tracheia on the south and Pisidia and Phrygia on the west, with the border of Phrygia running between Iconium and Lystra. Calder explains that Acts 14:6 describes only the western part, a region of the Roman province of Galatia, while the eastern part, Lycaonia Antiochiana, lay outside it, and that on the South Galatian view the "Galatian country" of Acts 18:23,«mt:Acts 18:23» which does not name Lycaonia, is this western Lycaonia. Calder adds that of the Lycaonian language only some personal and place names survive.{iLy}
"""

hi=f"""**Hierapolis** was a city near Laodicea and Colossae, on the road from Sardis to Apamea, named once in the New Testament, among the cities for which a fellow worker of Paul takes great pains.«mt:Colossians 4:13»{iHi}

## In the Bible

Paul writes of one who "takes great pains for you and for those in Laodicea and those in Hierapolis."«mt:Colossians 4:13»

## Hierapolis in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, places Hierapolis, "sacred city", six miles from Laodicea and twelve from Colossae, apparently of Lydian origin, with a cult of the Phrygian god Sabazios under the form of a serpent, and a deep shaft from which a vapor poisoned birds. Banks reports that it early became a Christian city, that tradition names Philip as its first evangelist and has him and two daughters buried there, and that Christians filled that opening with stones in the fourth century. Banks describes the modern site, called Pambuk Kalessi, "cotton castle", for the white deposit of its calcareous springs, with extensive ruins that include the walls, the temple, churches, a triumphal arch and the most perfect theater in Asia Minor.{iHi}
"""

sy=f"""**Syracuse** was the great Greek city on the east coast of Sicily, where Paul's ship put in and stayed three days on the way from Malta to Rome.«mt:Acts 28:12»{iSy}

## In the Bible

Luke writes only, "And putting in at Syracuse we stayed three days,"«mt:Acts 28:12» after which the ship sailed on to Rhegium and Puteoli.«mt:Acts 28:13»

## Syracuse in the reference work

George H. Allen, in the International Standard Bible Encyclopedia, calls Syracuse the most brilliant Greek colony on the shores of the western Mediterranean, founded by Corinthians in 734 BC on the islet of Ortygia and later spreading over the promontory. Allen follows its history under the tyrants Gelon and Hieron, the failure of the Athenian siege of 414 BC, the rule of Dionysius from 405 BC, the long alliance of the wise Hieron with Rome, and its fall to Marcellus in 212 BC, after which it was capital of the Roman province of Sicily. Allen quotes Cicero calling it "the greatest of Greek cities and the most beautiful of all cities".{iSy}
"""

zi=f"""**Zin** was the wilderness south of Judah in which Kadesh lay, where Moses committed the offense that cost him entry into the land.«mt:Numbers 20:1»{iZi}

## In the Bible

The southern border of the land ran "from the wilderness of Zin, close beside Edom".«mt:Numbers 34:3» The children of Israel "came into the wilderness of Zin in the first month, and the people settled in Kadesh."«mt:Numbers 20:1» The spies "scouted out the land, from the wilderness of Zin as far as Rehob, at Lebo-hamath."«mt:Numbers 13:21» Jehovah tells Moses that "you rebelled against my mouth in the wilderness of Zin".«mt:Numbers 27:14»

## Zin in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, separates a town of Zin in the extreme south of Judah, on the line with Edom, named between the ascent of Akrabbim and Kadesh-barnea (Numbers 34:4; Joshua 15:3), whose site has not been recovered, from the wilderness of Zin that takes its name from it. Ewing takes the wilderness of Zin to be the wilderness of Kadesh, since Kadesh is said to lie in each, and the uplands north and northwest of the wilderness of Paran, occupied in Ewing's time by the Azazimeh Arabs.{iZi}
"""
pub([("beth-horon","Beth-horon","The Upper and Lower towns on the pass",bh,[]),("lycaonia","Lycaonia","Region of Lystra and Derbe",ly,[]),("hierapolis","Hierapolis","City of the Lycus valley",hi,[]),("syracuse","Syracuse","Greek city of Sicily",sy,[]),("zin","Zin","Wilderness south of Judah",zi,[])])
