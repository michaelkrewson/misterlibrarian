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
iTa=isb('T/taberah','Taberah'); iNi=isb('N/nisroch','Nisroch'); iZe=isb('Z/zeboiim','Zeboiim'); iJa=isb('J/jahaziel','Jahaziel','David Francis Roberts')

ta=f"""**Taberah** ("burning") was a camp of the Israelites in the wilderness, named for the fire of Jehovah that burned among them.«mt:Numbers 11:3»{iTa}

## In the Bible

The record says, "the name of that place was called Taberah — Burning — because the fire of Jehovah burned among them."«mt:Numbers 11:3» Moses later reminds the people, "at Taberah, and at Massah, and at Kibroth-hattaavah, you were provoking Jehovah to wrath."«mt:Deuteronomy 9:22»

## Taberah in the reference work

The International Standard Bible Encyclopedia describes Taberah as a wilderness camp whose site is unidentified, where the people complained and many were destroyed by fire, which is the origin of the name.{iTa}
"""

ni=f"""**Nisroch** was the god in whose house Sennacherib was killed by his sons.«mt:2 Kings 19:37»{iNi}

## In the Bible

Sennacherib was "bowing down in the house of Nisroch his god" when Adrammelech and Sharezer his sons struck him with the sword.«mt:2 Kings 19:37»

## Nisroch in the reference work

The International Standard Bible Encyclopedia calls Nisroch an Assyrian god, says the name is not found elsewhere, cites the parallel account in Isaiah 37:38, and notes that some identify the god with Asshur, the national deity.{iNi}
"""

ze=f"""**Zeboiim** was one of the cities of the plain destroyed with Sodom and Gomorrah, always named next to Admah.«mt:Genesis 14:2»{iZe}

## In the Bible

The border of the Canaanites ran "toward Sodom, Gomorrah, Admah, and Zeboiim, as far as Lasha."«mt:Genesis 10:19» The kings who made war on the cities named "Shemeber king of Zeboiim" among those attacked.«mt:Genesis 14:2» Moses recalls "Admah and Zeboiim, which Jehovah overthrew in his anger and in his wrath".«mt:Deuteronomy 29:23» Hosea has Jehovah ask, "How can I make you like Admah? How can I set you like Zeboiim?"«mt:Hosea 11:8»

## Zeboiim in the reference work

The International Standard Bible Encyclopedia names Zeboiim among the cities of the Vale of Siddim destroyed with Sodom and Gomorrah, always mentioned beside Admah, and warns that it is not the Zeboim of 1 Samuel 13:18 and Nehemiah 11:34. It says the site has not been positively identified and must be settled with the general questions of the Vale of Siddim.{iZe}
"""

ja=f"""**Jahaziel** ("God sees") was the Levite of the sons of Asaph on whom the spirit of Jehovah came to encourage Jehoshaphat; the name is borne by several others.«mt:2 Chronicles 20:14»{iJa}

## In the Bible

The spirit of Jehovah came in the midst of the assembly on the Levite named as "Jahaziel son of Zechariah, son of Benaiah, son of Jeiel, son of Mattaniah, the Levite, of the sons of Asaph".«mt:2 Chronicles 20:14» Another Jahaziel appears among the trumpeters: "Benaiah and Jahaziel the priests with trumpets continually, before the ark of the covenant of God."«mt:1 Chronicles 16:6»

## Jahaziel in the reference work

David Francis Roberts, in the International Standard Bible Encyclopedia, lists five men of the name: a recruit to David at Ziklag, a Benjamite or perhaps a Judahite (1 Chronicles 12:4); one of the priests who sounded trumpets before the ark, where two Septuagint manuscripts read Uzziel; a Kohathite Levite of the line of Hebron (1 Chronicles 23:19; 24:23), whom Kittel, following the Septuagint, also reads as Uzziel; the Asaphite of the reign of Jehoshaphat, who urged the king and his subjects to fight the Moabite and Ammonite invaders; and an ancestor of a family of the Restoration (Ezra 8:5), where Roberts reads probably Sheconiah the son of Jahaziel, of the sons of Zattu, following 1 Esdras.{iJa}
"""
pub([("taberah","Taberah","Wilderness camp named for burning",ta,[]),("nisroch","Nisroch","God in whose house Sennacherib was killed",ni,[]),("zeboiim","Zeboiim","City of the plain beside Admah",ze,[]),("jahaziel","Jahaziel","Asaphite who encouraged Jehoshaphat",ja,[])])
