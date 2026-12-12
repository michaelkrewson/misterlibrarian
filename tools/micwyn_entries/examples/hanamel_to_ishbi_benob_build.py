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
iHa=isb('H/hanamel','Hanamel'); iBo=isb('B/bochim','Bochim'); iHo=isb('H/horesh','Horesh'); iTa=isb('T/tahpenes','Tahpenes'); iGe=isb('G/genubath','Genubath'); iHd=isb('H/hadad','Hadad','George Rice Hovey'); iAn=isb('A/anathoth','Anathoth','W. Ewing'); iIs=isb('I/ishbi-benob','Ishbi-benob')

ha=f"""**Hanamel** was the son of Shallum, from whom Jeremiah, during the siege of Jerusalem, bought a field at Anathoth.«mt:Jeremiah 32:9»{iHa}

## In the Bible

Jehovah tells Jeremiah: "Hanamel son of Shallum your uncle is coming to you, saying" that Jeremiah should buy his field in Anathoth.«mt:Jeremiah 32:7» Jeremiah was "of the priests who were in Anathoth, in the land of Benjamin".{P("Jeremiah",1)} Jeremiah reports: "I bought the field from Hanamel", and paid him a price of seven shekels and ten pieces.«mt:Jeremiah 32:9»

## Hanamel in the reference work

The International Standard Bible Encyclopedia article (unsigned) calls Hanamel the son of Shallum, Jeremiah's uncle, from whom the prophet, in prison while Jerusalem was besieged by the Chaldeans, bought a field with due formalities, in token that a time would come when houses and vineyards would once more be bought in the land (Jeremiah 32:6-15).{iHa} The article on Anathoth, by Ewing, places the town between Michmash and Jerusalem in the territory of Benjamin, assigned to the Levites, as the native place of Abiathar and of Jeremiah, and the site of the field Jeremiah bought, and identifies it with 'Anata, about two and a quarter miles northeast of Jerusalem.{iAn}
"""

bo=f"""**Bochim** is the place where the angel of Jehovah came up from Gilgal and spoke to Israel at the start of Judges 2; the name is explained as meaning the weepers.{P("Judges",2)}{iBo}

## In the Bible

"The angel of Jehovah came up from Gilgal to Bochim", and spoke to the people.{P("Judges",2)} The account closes: "they named that place Bochim, and they sacrificed there to Jehovah."{P("Judges",2)}

## Bochim in the reference work

The International Standard Bible Encyclopedia article (unsigned) explains that the name, literally the weepers, was given because Israel wept at the remonstrance of the angel, and places the site on the mountain west of Gilgal.{iBo} The article says no name resembling it has been discovered and suggests that, given on that one occasion, it may not have endured, while many, following the Septuagint, identify the place with Bethel.{iBo}
"""

ho=f"""**Horesh** is the place in the wilderness of Ziph where David stayed when Jonathan came to him, though the International Standard Bible Encyclopedia argues that the Hebrew may be only a word for forest.«mt:1 Samuel 23:15»{iHo}

## In the Bible

"David saw that Saul had come out to seek his life; and David was in the wilderness of Ziph, at Horesh."«mt:1 Samuel 23:15» There Jonathan and David "cut a covenant before Jehovah; and David stayed at Horesh".«mt:1 Samuel 23:18»

## Horesh in the reference work

The International Standard Bible Encyclopedia article (unsigned) notes that the form Horesh stands in 1 Samuel 23:15 and 23:18 only in the margin, that the Septuagint reads a phrase meaning in the new, and that English versions have in the wood.{iHo} The article observes that the same Hebrew word is translated forest elsewhere (2 Chronicles 27:4; Isaiah 17:9; Ezekiel 31:3) and judges it most probable that it should be so translated here, not read as a place name.{iHo}
"""

ta=f"""**Tahpenes** was the queen of the Pharaoh who sheltered Hadad the Edomite; her sister became Hadad's wife.«mt:1 Kings 11:19»{iTa}

## In the Bible

Pharaoh "gave him as wife the sister of his own wife, the sister of Tahpenes the queen."«mt:1 Kings 11:19» Then "the sister of Tahpenes bore him Genubath his son, and Tahpenes weaned him".«mt:1 Kings 11:20»

Jehovah "raised up an adversary against Solomon, Hadad the Edomite".«mt:1 Kings 11:14»

## Tahpenes in the reference work

The International Standard Bible Encyclopedia article (unsigned) describes Tahpenes as the queen of Egypt, the sister of Hadad's wife and the foster-mother of his son Genubath, and refers the reader to its article on Pharaoh.{iTa} The article on Genubath adds that the Pharaoh's court was that of the weak and uninfluential 21st dynasty, that Genubath was born and brought up at the court of Egypt, and that Hadad had fled there when David conquered Edom.{iGe} The article on Hadad, by Hovey, describes this Hadad as a member of the royal family of Edom in David's time who escaped Joab's slaughter of the Edomites as a child and fled to Egypt, returned to Edom on David's death, and made trouble for Solomon.{iHd}
"""

ib=f"""**Ishbi-benob** was one of the Philistine descendants of the Rapha whom David's men killed; Abishai struck him down when he threatened David.«mt:2 Samuel 21:16»{iIs}

## In the Bible

"Ishbi-benob, who was among the born of the Rapha, the weight of whose spear was three hundred shekels of bronze, and he was girded with something new, said that he would strike David down."«mt:2 Samuel 21:16» Then "Abishai son of Zeruiah helped him, and struck down the Philistine, and put him to death."«mt:2 Samuel 21:17»

## Ishbi-benob in the reference work

The International Standard Bible Encyclopedia article (unsigned) counts Ishbi-benob as one of the four said to be born to the giant in Gath who were slain by David and his men (2 Samuel 21:15-22), and says Abishai slew him and so saved David's life.{iIs}
"""

pub([("hanamel","Hanamel","Jeremiah's relative, from whom he bought the field at Anathoth",ha,[]),
("bochim","Bochim","The place of weeping where the angel spoke to Israel",bo,[]),
("horesh","Horesh","Where Jonathan came to David in the wilderness of Ziph",ho,[]),
("tahpenes","Tahpenes","The Egyptian queen whose sister married Hadad the Edomite",ta,[]),
("ishbi-benob","Ishbi-benob","The Philistine giant whom Abishai killed",ib,[])])
