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
iCr=isb('C/crispus','Crispus'); iTh=isb('T/theophilus','Theophilus','C. M. Kerr'); iBr=isb('B/beth-rehob','Beth-rehob','C. H. Thomson'); iBz=isb('B/bezer','Bezer','A. L. Breslich'); iEn=isb('E/enaim','Enaim','E. W. G. Masterman')

cr=f"""**Crispus** was the ruler of the synagogue at Corinth who believed with his whole household, and whom Paul recalls baptizing.«mt:Acts 18:8»{P("1 Corinthians",1)}{iCr}

## In the Bible

Luke writes that "Crispus, the ruler of the synagogue, believed the Lord with his whole household".«mt:Acts 18:8» Paul himself recalls, "I thank God that I baptized none of you except Crispus and Gaius".{P("1 Corinthians",1)} Afterward the crowd "seized Sosthenes, the ruler of the synagogue".«mt:Acts 18:17»

## Crispus in the reference work

The International Standard Bible Encyclopedia gives the name as meaning curled, counts him among the few Corinthians Paul baptized, and says that he withdrew from the synagogue after following Paul. It says Crispus seems to have been succeeded by Sosthenes and records the tradition that he became bishop of Aegina.{iCr}
"""

th=f"""**Theophilus** was the person to whom Luke addressed both his Gospel and the Acts of the Apostles.{P("Luke",1)}{iTh}

## In the Bible

Luke writes that it seemed good to him "to write them out for you in orderly sequence, most excellent Theophilus".{P("Luke",1)} Acts opens, "The first account I composed, Theophilus, was about all that Jesus began both to do and to teach".{P("Acts",1)}

## Theophilus in the reference work

C. M. Kerr, in the International Standard Bible Encyclopedia, gives the name as meaning loved of God. Kerr notes the suggestion that Theophilus is a generic term for all Christians, but argues that the title "most excellent" implies a definite person, probably a Roman official held in high respect. Kerr mentions two later figures that have been proposed, a presbyter in the Acts of Paul and a magistrate in the Acts of James, and judges that these and other identifications lack sufficient evidence.{iTh}
"""

br=f"""**Beth-rehob** was an Aramean town and district in whose valley lay the city of Laish.«mt:Judges 18:28»{iBr}

## In the Bible

When the Ammonites hired allies against David, they "sent and hired Aram of Beth-rehob and Aram of Zobah".«mt:2 Samuel 10:6» Of the city of Laish, Judges says, "it was in the valley that belongs to Beth-rehob."«mt:Judges 18:28» The spies went "from the wilderness of Zin as far as Rehob, at Lebo-hamath."«mt:Numbers 13:21»

## Beth-rehob in the reference work

C. H. Thomson, in the International Standard Bible Encyclopedia, says the town and district joined Zobah and Maacah in aiding Ammon against David and is probably the same as the Rehob of the spies' journey. Thomson places Laish (probably Tell el-Kadi) near it and says the site is unknown, conjecturally Hunin, west of Banias, and more plausibly Banias itself.{iBr}
"""

bz=f"""**Bezer** was a city of refuge east of the Jordan, on the tableland, set apart for the tribe of Reuben.«mt:Deuteronomy 4:43»{iBz}

## In the Bible

Moses designated "Bezer in the wilderness, on the tableland, for the Reubenites".«mt:Deuteronomy 4:43» Joshua's list repeats that they "gave Bezer in the wilderness, on the tableland, out of the tribe of Reuben".«mt:Joshua 20:8»

## Bezer in the reference work

A. L. Breslich, in the International Standard Bible Encyclopedia, adds that the city was later given to the Merarite Levites (Joshua 21:36; 1 Chronicles 6:63, 78), reports Driver's suggestion that it is the Bozrah of Jeremiah 48:24, and names Besheir as a proposed site. Breslich also says that Mesha is said to have fortified it, and lists a second Bezer, a son of Zophah of Asher (1 Chronicles 7:37).{iBz}
"""

en=f"""**Enaim** was a place on the road to Timnah where Tamar sat veiled, in the lowland of Judah.«mt:Genesis 38:14»{iEn}

## In the Bible

Tamar "sat at the entrance of Enaim, which is on the way to Timnah".«mt:Genesis 38:14» The men of her place were later asked about the consecrated woman at Enaim.«mt:Genesis 38:21» The Judahite town list includes "Tappuah, and Enam".«mt:Joshua 15:34» Masterman takes Enam to be the same place.

## Enaim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the name as meaning place of a fountain, places Enaim between Adullam and Timnah in the Shephelah of Judah and takes it to be probably the same as Enam. Masterman records a Kephar Enaim in the Talmud and Conder's proposal of Khurbet Wady Alin, an ancient site of great strength on a lofty, almost isolated hill; Masterman notes the chief objection, that no fountain lies nearby, though one may once have existed.{iEn}
"""
pub([("crispus","Crispus","Ruler of the synagogue at Corinth",cr,[]),("theophilus","Theophilus","Addressee of Luke and Acts",th,[]),("beth-rehob","Beth-rehob","Aramean town north of Israel",br,[]),("bezer","Bezer","City of refuge for Reuben",bz,[]),("enaim","Enaim","Place on the road to Timnah",en,[])])
