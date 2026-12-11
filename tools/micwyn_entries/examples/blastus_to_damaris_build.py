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
iBl=isb('B/blastus','Blastus','S. F. Hunter'); iCh=isb('C/chephirah','Chephirah'); iFa=isb('F/fair-havens','Fair Havens'); iDi=isb('D/dioscuri','Dioscuri','E. W. Maunder'); iDa=isb('D/damaris','Damaris')

bl=f"""**Blastus** was the chamberlain of Herod Agrippa I, whom the people of Tyre and Sidon won over to plead for peace.«mt:Acts 12:20»{iBl}

## In the Bible

Luke writes that the Tyrians and Sidonians came to the king "with one accord", and that, "having persuaded Blastus, the one over the king's bedchamber, they were asking for peace",«mt:Acts 12:20» for "their country was fed from the king's."«mt:Acts 12:20»

## Blastus in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, gives the Greek name as meaning shoot and the office as chamberlain to Herod Agrippa I. Hunter explains that the two cities depended on Palestine for corn and other provisions, so that when Herod forbade the export of foodstuffs in a commercial dispute they were at his mercy and had to ask for peace, and that they probably won Blastus over by a bribe.{iBl}
"""

ch=f"""**Chephirah** was a town of the Gibeonites, later in the lot of Benjamin, whose site is taken to be the modern Kefireh.«mt:Joshua 9:17»{iCh}

## In the Bible

After the Gibeonites' trick, the Israelites reached the allies' cities on the third day: "their cities were Gibeon, and Chephirah, and Beeroth, and Kiriath-jearim."«mt:Joshua 9:17» The list of Benjamin's towns includes "and Mizpeh, and Chephirah, and Mozah".«mt:Joshua 18:26»

## Chephirah in the reference work

The International Standard Bible Encyclopedia calls Chephirah one of the cities of the Hivites that made an alliance with Israel by guile, assigned to Benjamin (Joshua 18:26), and reoccupied after the return from Babylon (Ezra 2:25; Nehemiah 7:29). It identifies the site with the modern Kefireh, southwest of Gibeon and north of Karyat el-Anab, on high ground with many ancient remains.{iCh}
"""

fa=f"""**Fair Havens** was a roadstead on the south coast of Crete where Paul's ship put in on the voyage toward Rome.«mt:Acts 27:8»{iFa}

## In the Bible

Luke writes that, coasting along Crete with difficulty, "we came to a certain place called Fair Havens, near which was the city of Lasea."«mt:Acts 27:8» After "a considerable time having passed, and the voyage by now being hazardous because the Fast also had already gone by", Paul advised them.«mt:Acts 27:9» Since "the harbor was unsuitable for wintering, the majority gave counsel to set sail from there".«mt:Acts 27:12»

## Fair Havens in the reference work

The International Standard Bible Encyclopedia describes a roadstead on the south coast of Crete, about five miles east of Cape Matala, the island's most southerly point. The bay opens to the east and is sheltered on the southwest by two small islands, giving good anchorage and shelter from north and northwest winds, though not a good place to winter.{iFa}
"""

di=f"""**Dioscuri** is the Greek name of the twin sons of Zeus, Castor and Pollux, the emblem of the Alexandrian ship that carried Paul on from Malta.«mt:Acts 28:11»{iDi}

## In the Bible

Luke writes, "after three months we set sail in an Alexandrian ship that had wintered at the island, with the Dioscuri as its emblem."«mt:Acts 28:11»

## Dioscuri in the reference work

E. W. Maunder, in the International Standard Bible Encyclopedia, identifies the Dioscuri with the two chief stars in the constellation of the Twins and says they were the sign of the ship on which Paul sailed from Malta to Syracuse and Rhegium. Maunder notes that the older English version reads Castor and Pollux and the Revised Version the Twin Brothers. Maunder adds that some four thousand years before Christ these stars served as pointers marking the beginning of the new year, setting together with the first new moon of spring, and that because the Twins were thought favorable to sailors, ships were often placed under the protection of the twin gods.{iDi}
"""

da=f"""**Damaris** was a woman of Athens who believed through Paul's preaching at the Areopagus.«mt:Acts 17:34»{iDa}

## In the Bible

Luke writes that "some men joined him and believed, among whom were also Dionysius the Areopagite and a woman named Damaris, and others with them."«mt:Acts 17:34»

## Damaris in the reference work

The International Standard Bible Encyclopedia says her name may be a corruption of a word for heifer. It adds that her mention beside Dionysius the Areopagite has led some, most probably in error, to take her for his wife, and suggests that singling her out may indicate some personal or social distinction.{iDa}
"""
pub([("blastus","Blastus","Chamberlain of Herod Agrippa I",bl,[]),("chephirah","Chephirah","Gibeonite town later held by Benjamin",ch,[]),("fair-havens","Fair Havens","Roadstead on the south coast of Crete",fa,[]),("dioscuri","Dioscuri","Emblem of the Alexandrian ship",di,[]),("damaris","Damaris","Woman of Athens converted under Paul",da,[])])
