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
iBn=isb('B/beth-nimrah','Beth-nimrah'); iCr=isb('C/crescens','Crescens'); iAc=isb('A/achaicus','Achaicus'); iAr=isb('A/artemas','Artemas')

bn=f"""**Beth-nimrah** was a fortified town east of the Jordan, in the territory of Gad, also called simply Nimrah.«mt:Numbers 32:36»{iBn}

## In the Bible

Gad built "Beth-nimrah, and Beth-haran".«mt:Numbers 32:36» The request of Reuben and Gad had earlier named "and Nimrah, and Heshbon".«mt:Numbers 32:3» Joshua's list for Gad, from the former kingdom of Sihon, reads, "and in the valley, Beth-haram, and Beth-nimrah, and Succoth, and Zaphon".«mt:Joshua 13:27»

## Beth-nimrah in the reference work

The International Standard Bible Encyclopedia gives the name as meaning house of the leopard, notes that Numbers 32:3 has only Nimrah, and says Isaiah 15:6 calls it Nimrim, identified with Tell Nimrim between Jericho and the eastern mountains, where a large fountain rises. It records that the town was assigned to Gad and that in the fourth century AD it was located five Roman miles north of Livias, Eusebius calling it Bethamnaram.{iBn}
"""

cr=f"""**Crescens** was a companion of Paul who had gone to Galatia when 2 Timothy was written.«mt:2 Timothy 4:10»{iCr}

## In the Bible

Paul writes, "Crescens to Galatia, Titus to Dalmatia."«mt:2 Timothy 4:10»

## Crescens in the reference work

The International Standard Bible Encyclopedia gives the Greek name as meaning increasing and calls him an assistant of Paul. It says the traditions that he was one of the Seventy and founded the church of Vienna in Gaul have no trustworthy basis.{iCr}
"""

ac=f"""**Achaicus** was one of three men from Corinth who visited Paul at Ephesus and relieved his anxiety for the Corinthian church.{P("1 Corinthians",16)}{iAc}

## In the Bible

Paul writes, "I rejoice at the coming of Stephanas and Fortunatus and Achaicus, because they have made up for your absence."{P("1 Corinthians",16)}

## Achaicus in the reference work

The International Standard Bible Encyclopedia notes that the name was an honor conferred on L. Mummius, conqueror of Corinth and Achaia, and infers from 1 Corinthians 16:15 and following that Achaicus was a leader of the Corinthian church, whom Paul urges its members to acknowledge, as he does the other two, for their work.{iAc}
"""

ar=f"""**Artemas** was a companion of Paul, named with Tychicus as one Paul expects to send to Titus.«mt:Titus 3:12»{iAr}

## In the Bible

Paul writes, "When I send Artemas or Tychicus to you, do your best to come to me at Nicopolis".«mt:Titus 3:12»

## Artemas in the reference work

The International Standard Bible Encyclopedia reports a tradition from Dorotheus that Artemas was one of the Seventy and bishop of Lystra. It says the name is probably Greek, either a masculine form of Artemis or a short form of Artemidorus, and that such contracted forms were common in the Greek world, as the orator Lysias was named after his grandfather Lysanias.{iAr}
"""
pub([("beth-nimrah","Beth-nimrah","Fortified town of Gad east of the Jordan",bn,[]),("crescens","Crescens","Companion of Paul who went to Galatia",cr,[]),("achaicus","Achaicus","Corinthian visitor to Paul at Ephesus",ac,[]),("artemas","Artemas","Companion of Paul named in Titus",ar,[])])
