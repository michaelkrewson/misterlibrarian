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
iJo=isb('J/josheb-basshebeth','Josheb-basshebeth'); iGa=isb('G/gaash','Gaash'); iLe=isb('L/lebonah','Lebonah'); iBs=isb('B/beth-shittah','Beth-shittah'); iMe=isb('M/mephaath','Mephaath')

jo=f"""**Josheb-basshebeth** was a Tahchemonite who headed the Three among David's mighty men.«mt:2 Samuel 23:8»{iJo}

## In the Bible

"Josheb-basshebeth a Tahchemonite, head of the three",«mt:2 Samuel 23:8» heads the list of David's mighty men.

## Josheb-basshebeth in the reference work

The International Standard Bible Encyclopedia says the Revised Version puts a proper name where the older English version had a phrase about one sitting in the seat, which it calls meaningless, since the text has evidently suffered corruption. It says the parallel passage in 1 Chronicles 11:11 gives the name Jashobeam, that some scholars think that form corrupt too, and that Driver and others, by emendation, reach a different name altogether.{iJo}
"""

ga=f"""**Gaash** was a mountain in Ephraim, north of which Joshua was buried, and the name also of watercourses that were the home of one of David's mighty men.«mt:Joshua 24:30»{iGa}

## In the Bible

Joshua was buried "north of the mountain of Gaash."«mt:Joshua 24:30» Judges has them bury him "north of Mount Gaash."{P("Judges",2)} David's mighty men include "Hiddai of the torrent-valleys of Gaash".«mt:2 Samuel 23:30»

## Gaash in the reference work

The International Standard Bible Encyclopedia connects the name first with Joshua's burial place in Timnath-serah, and then with the brooks or watercourses of Gaash, the native place of Hiddai (2 Samuel 23:30), called Hurai in 1 Chronicles 11:32. It states that no likely identification has been suggested.{iGa}
"""

le=f"""**Lebonah** was a town on the highway between Shiloh and Shechem, named once to fix the place of Shiloh.«mt:Judges 21:19»{iLe}

## In the Bible

The elders say, "there is the feast of Jehovah year by year in Shiloh, which is north of Bethel, east of the highway that goes up from Bethel to Shechem, and south of Lebonah."«mt:Judges 21:19»

## Lebonah in the reference work

The International Standard Bible Encyclopedia places Lebonah on the great north road between Shiloh and Shechem and identifies it with the modern Khan el-Lubban, about three miles west-northwest of Shiloh on the way to Nablus, a wretched village on a hillside with many rock tombs nearby.{iLe}
"""

bs=f"""**Beth-shittah** was a place to which the Midianite camp fled before Gideon's three hundred.{P("Judges",7)}{iBs}

## In the Bible

After the horns and the swords, "The camp fled as far as Beth-shittah toward Zererah, to the border of Abel-meholah, by Tabbath."{P("Judges",7)}

## Beth-shittah in the reference work

The International Standard Bible Encyclopedia gives the name as meaning house of the acacia and says the place is probably the modern Shutta, a village in the Vale of Jezreel about six miles northwest of Beisan.{iBs}
"""

me=f"""**Mephaath** was a town in Reuben's territory east of the Jordan, later given to the Levites.«mt:Joshua 13:18»{iMe}

## In the Bible

Reuben's list includes "Jahaz, and Kedemoth, and Mephaath".«mt:Joshua 13:18»

## Mephaath in the reference work

The International Standard Bible Encyclopedia calls Mephaath a city of the Amorites in Reuben's territory, named with Kedemoth and Kiriathaim (Joshua 13:18), given to the Merarite Levites (Joshua 21:37; 1 Chronicles 6:79), and appearing again as a Moabite town in Jeremiah 48:21. It adds that Eusebius and Jerome knew it as held by a Roman garrison, and that its site has since been lost.{iMe}
"""
pub([("josheb-basshebeth","Josheb-basshebeth","Head of David's Three",jo,[]),("gaash","Gaash","Mountain and watercourses of Ephraim",ga,[]),("lebonah","Lebonah","Town on the road between Shiloh and Shechem",le,[]),("beth-shittah","Beth-shittah","Place on the Midianites' flight",bs,[]),("mephaath","Mephaath","Reubenite and Levitical town",me,[])])
