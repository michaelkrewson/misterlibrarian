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
iKi=isb('K/kiriathaim','Kiriathaim','W. Ewing'); iTo=isb('T/tola','Tola','Ella Davis Isaacs'); iCa=isb('C/carpus','Carpus','Henry E. Dosker'); iSh=isb('S/shemer','Shemer','Horace J. Wolf')

ki=f"""**Kiriathaim** ("two cities") was a town in the uplands of Moab, built up by the Reubenites, and also the name of a Levitical town of Naphtali.«mt:Numbers 32:37»{iKi}

## In the Bible

Numbers records that "the children of Reuben built Heshbon, and Elealeh, and Kiriathaim".«mt:Numbers 32:37» Joshua's list of Reuben's territory also names Kiriathaim, with Sibmah.«mt:Joshua 13:19» Chedorlaomer's coalition struck "the Emim at Shaveh-kiriathaim".«mt:Genesis 14:5»

## Kiriathaim in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the Moabite city had been held by Sihon and was in Moab's hands in the time of Mesha, who claims to have fortified it, and that Jeremiah (48:1, 23) and Ezekiel (25:9) treat it as a Moabite town. Eusebius identified it with the Christian village of Coraitha west of Medeba, now Qaraiyat; Ewing thinks that site may represent Kerioth instead, since the towns named with Kiriathaim point to a place north of the Wady Zerqa Ma'in. Ewing explains Shaveh-kiriathaim as the plain of Kiriathaim. Ewing adds a second Kiriathaim, in Naphtali, assigned to the Gershonite Levites (1 Chronicles 6:76) and corresponding to Kartan in Joshua 21:32.{iKi}
"""

to=f"""**Tola** was a son of Issachar, and also the judge of Israel who followed Abimelech and lived at Shamir in the hill country of Ephraim.«mt:Judges 10:1»{iTo}

## In the Bible

"After Abimelech there arose to save Israel Tola son of Puah, son of Dodo, a man of Issachar",«mt:Judges 10:1» living in Shamir. He judged Israel twenty-three years and "was buried in Shamir."«mt:Judges 10:2» The first Tola is among the sons of Issachar: "Tola and Puvah and Iob and Shimron."«mt:Genesis 46:13» The census names "Tola, the clan of the Tolaites".«mt:Numbers 26:23»

## Tola in the reference work

Ella Davis Isaacs, in the International Standard Bible Encyclopedia, gives the meaning as worm or scarlet stuff, and counts the son of Issachar, who went to Egypt with Jacob and fathered the Tolaites, whose descendants in David's reign included 22,600 mighty men (1 Chronicles 7:2). Isaacs then counts the judge, placed between Abimelech and Jair. Isaacs observes that Tola and Puah are both names of colors and occur together for the judge and for the sons of Issachar, and so may be popular ancestral names of the tribe, though current critical theories seek an explanation in a confusion of texts.{iTo}
"""

ca=f"""**Carpus** was a man of Troas with whom Paul left his cloak, books and parchments.«mt:2 Timothy 4:13»{iCa}

## In the Bible

Paul writes, "When you come, bring the cloak that I left at Troas with Carpus, and the books, especially the parchments."«mt:2 Timothy 4:13»

## Carpus in the reference work

Henry E. Dosker, in the International Standard Bible Encyclopedia, says the name was common in Paul's day and gives its meaning as fruit (Young) or wrist (Davis). Dosker infers that Paul knew the family of Carpus well and probably counted Carpus among his converts, and that Paul trusted Carpus enough to leave the books and parchments in his care; Dosker considers it idle to try to identify Carpus further.{iCa}
"""

sh=f"""**Shemer** was the owner of the hill that Omri bought and built on as the site of Samaria; the name is borne by several other men in the Chronicles.«mt:1 Kings 16:24»{iSh}

## In the Bible

Omri bought the hill from Shemer and "called the name of the city that he built after the name of Shemer, the lord of the hill: Samaria."«mt:1 Kings 16:24»

## Shemer in the reference work

Horace J. Wolf, in the International Standard Bible Encyclopedia, suggests Shemer may be an ancient clan name, but doubts that the city was named after Shemer, since the mountain already bore the name Shomeron when Omri bought it; Wolf calls the passage questionable and, citing Stade, derives Samaria from a word for a watch mountain. Wolf lists three more bearers of the name: a Merarite (1 Chronicles 6:46), an Asherite (1 Chronicles 7:34, also given as Shomer in 7:32) and a Benjamite (1 Chronicles 8:12), whom the Revised Version calls Shemed because the Hebrew manuscripts differ.{iSh}
"""
pub([("kiriathaim","Kiriathaim","Moabite town of the two cities",ki,[]),("tola","Tola","Son of Issachar and judge of Israel",to,[]),("carpus","Carpus","Man of Troas who kept Paul's cloak",ca,[]),("shemer","Shemer","Owner of the hill of Samaria",sh,[])])
