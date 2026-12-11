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
iGa=isb('G/gallim','Gallim','E. W. G. Masterman'); iBh=isb('B/beth-haram','Beth-haram','W. Ewing'); iBj=isb('B/beth-jeshimoth','Beth-jeshimoth','W. Ewing'); iBb=isb('B/beth-barah','Beth-barah','S. F. Hunter'); iDa=isb('D/dalmatia','Dalmatia','Marcus N. Tod')

ga=f"""**Gallim** ("heaps") was the home of Palti son of Laish, to whom Saul gave Michal after she had been David's wife.«mt:1 Samuel 25:44»{iGa}

## In the Bible

"And Saul had given Michal his daughter, David's wife, to Palti son of Laish, who was from Gallim."«mt:1 Samuel 25:44»

## Gallim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, thinks there were probably two places. One is a town among eleven additional cities of Judah that appear in the Septuagint after Joshua 15:59 but have vanished from the Hebrew text, between Karem and Baither, probably the village of Beit Jala near Bethlehem. The other is the Gallim of Isaiah 10:30, near Laishah and Anathoth and certainly north of Jerusalem, the home of Palti, which many authorities identify with the Gilgal on Judah's northern border (Joshua 15:7), the Geliloth of Joshua 18:17 and the Beth-gilgal of Nehemiah 12:29.{iGa}
"""

bh=f"""**Beth-haram** was a city east of the Jordan, fortified by the tribe of Gad among the cities of the old kingdom of Sihon.«mt:Joshua 13:27»{iBh}

## In the Bible

Gad's land included "in the valley, Beth-haram, and Beth-nimrah, and Succoth, and Zaphon, the rest of the kingdom of Sihon king of Heshbon".«mt:Joshua 13:27» An earlier list reads "Beth-nimrah, and Beth-haran; fortified cities, and folds for flocks."«mt:Numbers 32:36»

## Beth-haram in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, calls it an Amorite city taken and fortified by the Gadites, takes Beth-haran in Numbers 32:36 as probably the original form, and identifies it with the Bethramphtha of Josephus, which Eusebius says was the Syrian name. Ewing relates that it held a palace of Herod, was called Livias according to Eusebius, and was fortified by Herod Antipas, who named it Julias for the wife of Augustus. Ewing places it at Tell er-Rameh in Wady Chesban, about six miles east of the Jordan.{iBh}
"""

bj=f"""**Beth-jeshimoth** was the southern end of Israel's last camp before the Jordan, in the plains of Moab.«mt:Numbers 33:49»{iBj}

## In the Bible

Israel "camped by the Jordan, from Beth-jeshimoth to Abel-shittim, in the plains of Moab."«mt:Numbers 33:49» Sihon's kingdom, as Joshua lists it, reached "the way to Beth-jeshimoth",«mt:Joshua 12:3» and Reuben's allotment included "Beth-peor, and the slopes of Pisgah, and Beth-jeshimoth".«mt:Joshua 13:20»

## Beth-jeshimoth in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, reads Joshua 12:3 as placing it south of the Arabah, near the Dead Sea, and notes that it lay in Reuben's lot but belonged to Moab by Ezekiel's time (Ezekiel 25:9), so that how long Israel held it is unknown. Ewing suggests it may be Khirbet es-Suweimeh, with ruins and a well about three miles east of the mouth of the Jordan.{iBj}
"""

bb=f"""**Beth-barah** was a ford of the Jordan, or of its tributary waters, which Gideon told the men of Ephraim to seize to cut off the fleeing Midianites.{P("Judges",7)}{iBb}

## In the Bible

Gideon sent messengers through the hill country of Ephraim, saying: "Come down to meet Midian, and seize the waters ahead of them as far as Beth-barah and the Jordan."{P("Judges",7)} The narrative adds that "all the men of Ephraim were called out, and they seized the waters as far as Beth-barah and the Jordan."{P("Judges",7)}

## Beth-barah in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, suggests the name may be Beth-abharu with a lost guttural, takes "the waters" as the streams emptying into the Jordan, and treats the words "even the Jordan" in the older rendering as a gloss on them. Hunter reasons that an enemy could be trapped between the Jordan and the modern Wady Fariah and that Beth-barah was therefore probably on that stream near its entrance into the Jordan, and refers readers to Bethabara.{iBb}
"""

da=f"""**Dalmatia** was a district on the east shore of the Adriatic to which Paul's letter says Titus went.«mt:2 Timothy 4:10»{iDa}

## In the Bible

Paul writes: "Demas has forsaken me, having loved the present age, and has gone to Thessalonica; Crescens to Galatia, Titus to Dalmatia."«mt:2 Timothy 4:10»

## Dalmatia in the reference work

Marcus N. Tod, in the International Standard Bible Encyclopedia, dates the letter, in Ramsay's chronology, to 66 or 67 AD during Paul's second imprisonment, and says nothing is recorded of Titus's mission, so that it cannot be known whether he was breaking new ground or visiting existing churches. Tod traces the name from the land of the warlike Illyrian Dalmatae, to the southern part of the province of Illyricum, to the whole province, and thinks the last sense most probable in Paul's letter.{iDa}
"""
pub([("gallim","Gallim","Home of Palti son of Laish",ga,[]),("beth-haram","Beth-haram","Gadite city east of the Jordan",bh,[]),("beth-jeshimoth","Beth-jeshimoth","End of Israel's camp in Moab",bj,[]),("beth-barah","Beth-barah","Ford seized by Ephraim",bb,[]),("dalmatia","Dalmatia","Adriatic district of Titus",da,[])])
