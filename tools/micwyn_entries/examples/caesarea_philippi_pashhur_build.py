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
iCa=isb('C/caesarea','Caesarea','W. Ewing'); iPa=isb('P/pashhur-pashur','Pashhur, Pashur','Henry Wallace')

cp=f"""**Caesarea Philippi** was a city at the southwest base of Mount Hermon, near a source of the Jordan, rebuilt by the tetrarch Philip and named in honor of the emperor; it is the setting for Peter's confession.«mt:Matthew 16:13»{iCa}

## In the Bible

Matthew writes: "Jesus came into the region of Caesarea Philippi".«mt:Matthew 16:13» Mark says that "Jesus went out, and his disciples, to the villages of Caesarea Philippi."«mt:Mark 8:27»

## Caesarea Philippi in the reference work

The International Standard Bible Encyclopedia article by Ewing, which treats it as the second of two cities of the name, places the ruins on a rocky terrace 1,150 feet above sea level at the southwest base of Mount Hermon.{iCa} Ewing says it was a center for the worship of Pan, whence the older name Paneas, applied to the city and to the district.{iCa}

Ewing relates that Augustus gave the district to Herod the Great in 20 BC, that Herod built a white marble temple in honor of the emperor, and that Philip, whose tetrarchy included it, rebuilt the town and called it Caesarea, adding his own name to tell it from the Caesarea on the coast.{iCa} Ewing adds that Agrippa II renamed it Neronias, though the old name outlived both and survives as the Arabic Banias.{iCa} Ewing says the Jordan's fountain rises just north of the town, formerly from a cave now filled with debris, with two niches cut in the rock recalling the old idolatry, and that a castle on the hill behind, which must have been a place of strength from the earliest times, commands the valley to the west.{iCa} Ewing mentions the confession of Peter here (Matthew 16:13 and following; Mark 8:27 and following) and notes that some think the transfiguration took place on a height near the city.{iCa}
"""

pm=f"""**Pashhur son of Malchiah** was a prince of Judah sent by King Zedekiah to Jeremiah; he is a different man from Pashhur son of Immer, the priest who put Jeremiah in the stocks.«mt:Jeremiah 21:1»{iPa}

## In the Bible

The word came to Jeremiah "when King Zedekiah sent to him Pashhur son of Malchiah, and Zephaniah son of Maaseiah, the priest".«mt:Jeremiah 21:1» A Pashhur is also named in Jeremiah 38:1.

## Pashhur son of Malchiah in the reference work

The International Standard Bible Encyclopedia article by Wallace explains the Hebrew name as meaning a splitter or cleaver, and calls it the name of several persons difficult to individuate.{iPa} Wallace lists first the priest, son of Immer and chief governor in the Lord's house, who persecuted Jeremiah by putting him in the stocks in the Benjamin gate, and whose name Jeremiah changed to one meaning terror on every side (Jeremiah 20:1-3).{iPa}

Wallace lists second the son of Malchiah, a prince of Judah and one of the delegation Zedekiah sent to consult Jeremiah (Jeremiah 21:1).{iPa} Wallace thinks this Pashhur belongs to a larger and later deputation, similarly sent, whose record is given in Jeremiah 38:1-13, in which this Pashhur is accompanied by Gedaliah, son of another Pashhur, who may be the person mentioned in 1 Chronicles 9:12 and Nehemiah 11:12.{iPa} Wallace also lists a priest who sealed Nehemiah's covenant and the head of a priestly family whose sons are listed in Ezra 2:38 and some of whom had foreign wives (Ezra 10:22).{iPa}
"""

pub([("caesarea-philippi","Caesarea Philippi","The city at the base of Hermon where Peter confessed Jesus",cp,[]),
("pashhur-malchiah","Pashhur son of Malchiah","A prince of Judah sent by Zedekiah to Jeremiah",pm,[])])
