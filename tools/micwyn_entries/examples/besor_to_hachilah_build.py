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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
jBe=ej('besor-brook','Besor, Brook of','Yohanan Aharoni')
iBe=isb('B/besor-the-brook','Besor, the Brook'); iHg=isb('H/hegai-hege','Hegai; Hege'); iSa=isb('S/saph','Saph'); iSb=isb('S/sibbecai-sibbechai','Sibbecai, Sibbechai'); iHa=isb('H/hachilah-hill-of','Hachilah, Hill of')

be=f"""**The brook Besor** was the torrent-bed where part of David's company stayed behind in the pursuit of the Amalekites.«mt:1 Samuel 30:9»{iBe}

## In the Bible

David "went, he and the six hundred men who were with him, and they came to the brook Besor; and the rest stayed."«mt:1 Samuel 30:9» David pursued with four hundred, "but two hundred men stayed behind, who were too faint to cross the brook Besor."«mt:1 Samuel 30:10»

## Brook Besor in the reference work

The International Standard Bible Encyclopedia describes the Besor as a torrent-bed in the account of David's pursuit of the Amalekites, thought to be Wady Ghazza, which enters the sea southwest of Gaza.{iBe}

## Where the works differ

Both give Wady Ghazza. The Encyclopaedia Judaica (Aharoni) calls the brook a wadi in the Negev that David crossed in pursuit after the attack on Ziklag, and places the Wadi Ghazza southwest of Beersheba; the International Standard Bible Encyclopedia instead describes where that wadi reaches the sea, southwest of Gaza.{iBe}{jBe}
"""

hg=f"""**Hegai** was the king's eunuch, keeper of the women, in whose charge Esther and the other young women were placed at Susa.«mt:Esther 2:3»{iHg}

## In the Bible

The king's servants propose to gather the young women "into the hand of Hegai, the king's eunuch, keeper of the women".«mt:Esther 2:3» When her turn came, Esther "asked for nothing except what Hegai, the king's eunuch, keeper of the women, said".«mt:Esther 2:15»

## Hegai in the reference work

The International Standard Bible Encyclopedia lists the name as Hegai in Esther 2:8, 15 and Hege in 2:3, and calls him an officer of the Persian king Ahasuerus, a chamberlain or eunuch, keeper of the women, to whose custody the fair young virgins were delivered, from whom the king intended to choose a queen in place of the discredited Vashti.{iHg}
"""

sb=f"""**Sibbecai** the Hushathite was one of David's warriors, who struck down Saph in the war at Gob.«mt:2 Samuel 21:18»{iSb}

## In the Bible

The text says "there was war again at Gob with the Philistines; then Sibbecai the Hushathite struck down Saph, who was among the born of the Rapha."«mt:2 Samuel 21:18»

## Sibbecai in the reference work

The International Standard Bible Encyclopedia lists Sibbecai, also spelled Sibbechai, simply as one of the valiant men in David's army, named in 2 Samuel 21:18, 1 Chronicles 11:29, 20:4 and 27:11.{iSb} Its article on Saph calls him a Philistine champion of the race of Rapha, slain by Sibbecai, notes the unproved supposition that he was a son of Goliath, and adds that 1 Chronicles 20:4 calls him Sippai.{iSa}
"""

ha=f"""**Hachilah** was a hill in the wilderness of Judah, near Ziph and Maon, where David hid from Saul.«mt:1 Samuel 26:3»{iHa}

## In the Bible

"Saul camped on the hill of Hachilah, which faces the Jeshimon, by the road."«mt:1 Samuel 26:3»

## Hachilah in the reference work

The International Standard Bible Encyclopedia says the hill is placed south of the desert, or Jeshimon, in 1 Samuel 23:19 and on the front edge of the desert in 26:1, near Ziph and Maon. It calls the ridge Dhahret el-Kolah in the wilderness of Ziph, toward the desert of En-gedi, the only plausible identification.{iHa}
"""
pub([("besor","Brook Besor","Torrent-bed in David's pursuit of the Amalekites",be,[]),("hegai","Hegai","Keeper of the women at Susa",hg,[]),("sibbecai","Sibbecai","David's warrior who struck down Saph",sb,[]),("hachilah","Hachilah","Hill in the wilderness of Judah",ha,[])])
