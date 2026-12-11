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
jLa=ej('deborah','Deborah')
iKa=isb('K/kabzeel','Kabzeel'); iBh=isb('B/beth-hoglah','Beth-hoglah','George Frederick Wright'); iHe=isb('H/helam','Helam'); iGe=isb('G/geder','Geder'); iLa=isb('L/lappidoth','Lappidoth','John A. Lees')

ka=f"""**Kabzeel** was a town at the southern end of Judah toward Edom, the home of Benaiah, one of David's mighty men.«mt:Joshua 15:21»{iKa}

## In the Bible

The cities at the end of Judah's tribe "toward the border of Edom in the Negev, were Kabzeel, and Eder, and Jagur".«mt:Joshua 15:21» Benaiah son of Jehoiada is "son of a man of valor, great in deeds, from Kabzeel".«mt:2 Samuel 23:20»

## Kabzeel in the reference work

The International Standard Bible Encyclopedia gives the name as meaning (whom) God collects, calls the town one of the uttermost cities of Judah, and adds that Jekabzeel, one of the places the men of Judah reoccupied (Nehemiah 11:25), appears to be the same place. It states that the site is unknown.{iKa}
"""

bh=f"""**Beth-hoglah** was a town on the boundary between Judah and Benjamin, near the mouth of the Jordan at the Salt Sea.«mt:Joshua 15:6»{iBh}

## In the Bible

Judah's border "went up to Beth-hoglah, and passed along north of Beth-arabah".«mt:Joshua 15:6» On Benjamin's side, "the border passed along to the shoulder of Beth-hoglah on the north", and "the ends of the border were at the tongue of the Salt Sea on the north, at the south end of the Jordan."«mt:Joshua 18:19»

## Beth-hoglah in the reference work

George Frederick Wright, in the International Standard Bible Encyclopedia, gives the name as house of the partridge and identifies the town with Ain Haijab, partridge spring, between Jericho and the Jordan, where a ruined Greek monastery called Kasr Hajlah, of the twelfth century, still stood in 1874 and has since been destroyed. Wright says that although the border text puts it at the mouth of the Jordan, it now lies several miles inland, probably because the Jordan has silted up a delta.{iBh}
"""

he=f"""**Helam** was the place where David met and defeated the Arameans whom Hadadezer brought from beyond the River.«mt:2 Samuel 10:16»{iHe}

## In the Bible

"Hadadezer sent and brought out Aram who were beyond the River; and they came to Helam, with Shobach the commander of Hadadezer's army before them."«mt:2 Samuel 10:16» David "gathered all Israel and crossed the Jordan and came to Helam".«mt:2 Samuel 10:17»

## Helam in the reference work

The International Standard Bible Encyclopedia says that the site of Helam is unknown. It reports that Cornill and others, following the Septuagint, introduce it into Ezekiel 47:16, which would place it between the territories of Damascus and Hamath, and that some identify it with Aleppo, which the article finds too far north.{iHe}
"""

ge=f"""**Geder** was a royal Canaanite city whose king Joshua struck.«mt:Joshua 12:13»{iGe}

## In the Bible

Joshua's list of defeated kings includes "the king of Geder, one".«mt:Joshua 12:13»

## Geder in the reference work

The International Standard Bible Encyclopedia says Geder was taken along with Lachish, Eglon, Gezer, Debir and Hormah. It suggests that Geder may be the Beth-gader of 1 Chronicles 2:51 and the birthplace of a man who had charge of David's olives and sycamores (1 Chronicles 27:28), and states that the site is unidentified.{iGe}
"""

la=f"""**Lappidoth** was the husband, or by another reading the description, of Deborah the prophetess.{P("Judges",4)}{iLa}

## In the Bible

"Now Deborah, a prophetess, the wife of Lappidoth, was judging Israel at that time."{P("Judges",4)}

## Lappidoth in the reference work

John A. Lees, in the International Standard Bible Encyclopedia, gives the name as meaning flames or torches and notes that its form is a feminine plural like Jeremoth and Naboth, probably an intensive plural. Lees reports that Jewish interpreters identified Lappidoth with Barak, whose name means lightning, and that some have read the Hebrew phrase as a description of Deborah, either a woman of lights, a maker of wicks for the sanctuary, or a woman of flames, for her prophetic zeal. Lees judges these explanations more interesting than probable.{iLa}

## Where the works differ

The Encyclopaedia Judaica, in its article on Deborah, notes that the Bible tells nothing about her husband, while the Aggadah identifies Lappidoth with Barak and derives the name from his making candles for the sanctuary, adding that, according to one view, this was his only merit because he was an ignorant man. Lees reports the same identification with Barak but applies the candle-making reading to Deborah herself, as the woman of lights, and calls these explanations less probable.{iLa}{jLa}
"""
pub([("kabzeel","Kabzeel","Southern Judahite town of Benaiah",ka,[]),("beth-hoglah","Beth-hoglah","Border town near the mouth of the Jordan",bh,[]),("helam","Helam","Site of David's battle with Hadadezer's Arameans",he,[]),("geder","Geder","Canaanite royal city",ge,[]),("lappidoth","Lappidoth","Husband of Deborah",la,[])])
