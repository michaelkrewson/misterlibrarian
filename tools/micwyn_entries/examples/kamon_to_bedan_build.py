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
iKa=isb('K/kamon','Kamon'); iMk=isb('M/maktesh-the','Maktesh, The','E. W. G. Masterman'); iNo=isb('N/nod','Nod'); iFo=isb('F/fortunatus','Fortunatus'); iBe=isb('B/bedan','Bedan')

ka=f"""**Kamon** is the place where Jair the Gileadite, one of the judges of Israel, was buried.«mt:Judges 10:5»{iKa}

## In the Bible

"After him arose Jair the Gileadite, and he judged Israel twenty-two years."«mt:Judges 10:3» The account closes: "Jair died and was buried in Kamon."«mt:Judges 10:5»

## Kamon in the reference work

The International Standard Bible Encyclopedia article (unsigned) says the site is possibly represented by the ruins of Kamm or Kumein, which lie about 6 and 7 miles respectively south-southeast of Umm Keis, and refers the reader to the article on Havvoth-jair.{iKa} The article describes the ruins of Kamm as about 200 yards square, crowning a small elevation with large rock-hewn cisterns to the south, and pointing to an important place in the past, while the ruins of Kumein are not considerable, with a few mud huts occupied, the article says, by about 200 people when it was written.{iKa}
"""

mk=f"""**The Maktesh** (Hebrew for "the mortar") was a quarter of ancient Jerusalem named in Zephaniah's oracle.{P("Zephaniah",1)}{iMk}

## In the Bible

Zephaniah announces a cry "from the Fish Gate, a wail from the Second Quarter",{P("Zephaniah",1)} and then: "Wail, you who dwell in the Mortar".{P("Zephaniah",1)}

## The Maktesh in the reference work

The International Standard Bible Encyclopedia article by Masterman explains the Hebrew name as meaning a mortar, and takes the quarter to be so named, it is supposed, from the shape of the ground; Masterman notes that Zephaniah associates it with the Fish Gate and with the Mishneh, or second quarter.{iMk} Masterman reports that most authorities place it in the northern part of the city, many deriving the name from the hollowed form of the Tyropoeon valley just north of the walls, where foreign merchants gathered, while others suggest a hollow farther west, the hollow that the article says is occupied by the Muristan and the three long bazaars.{iMk}
"""

no=f"""**Nod** is the land where Cain settled after leaving the presence of Jehovah, east of Eden.«mt:Genesis 4:16»{iNo}

## In the Bible

"Cain went out from the presence of Jehovah, and settled in the land of Nod, east of Eden."«mt:Genesis 4:16»

## Nod in the reference work

The International Standard Bible Encyclopedia article (unsigned) describes Nod as the land to which Cain migrated after the murder of his brother and his banishment.{iNo} The article judges conjecture about the region useless, calls the ideas of China, India and similar places groundless, and says only that the territory was evidently some distance away and is now undiscoverable.{iNo}
"""

fo=f"""**Fortunatus** was one of three men from Corinth who came to Paul and, in Paul's words, made up for the church's absence.{P("1 Corinthians",16)}{iFo}

## In the Bible

Paul writes: "I rejoice at the coming of Stephanas and Fortunatus and Achaicus, because they have made up for your absence."{P("1 Corinthians",16)} He adds: "they have refreshed my spirit and yours."{P("1 Corinthians",16)}

## Fortunatus in the reference work

The International Standard Bible Encyclopedia article (unsigned) explains the name as a Roman name turned into Greek, the same as the Latin adjective meaning blessed or fortunate, found only once in the Bible.{iFo} The article describes Fortunatus, with Stephanas and Achaicus, as an ambassador of the Corinthian church whose presence at Ephesus refreshed the spirit of Paul.{iFo}
"""

be=f"""**Bedan** is a name in Samuel's farewell speech, listed among the deliverers whom Jehovah sent to Israel.«mt:1 Samuel 12:11»{iBe}

## In the Bible

Samuel says: "Jehovah sent Jerubbaal and Bedan and Jephthah and Samuel, and delivered you from the hand of your enemies all around, and you dwelt in safety."«mt:1 Samuel 12:11»

## Bedan in the reference work

The International Standard Bible Encyclopedia article (unsigned) lists two men of the name, with the Hebrew name tentatively explained as meaning son of judgment.{iBe} The first is the deliverer named in 1 Samuel 12:11 with Jerubbaal, Jephthah and Samuel; the article notes that the text is questioned because the Septuagint, Syriac and Arabic read Barak in its place.{iBe} The second is a son of Ulam of the house of Manasseh (1 Chronicles 7:17).{iBe}
"""

pub([("kamon","Kamon","The burial place of Jair the Gileadite",ka,[]),
("maktesh","Maktesh","'The Mortar': a quarter of ancient Jerusalem in Zephaniah",mk,[]),
("nod","Nod (land of Cain)","The land east of Eden where Cain settled",no,[]),
("fortunatus","Fortunatus","One of the three Corinthians who came to Paul",fo,[]),
("bedan","Bedan","A deliverer named in Samuel's farewell",be,[])])
