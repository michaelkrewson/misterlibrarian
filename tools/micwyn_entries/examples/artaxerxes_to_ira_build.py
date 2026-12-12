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
iAr=isb('A/artaxerxes','Artaxerxes','R. Dick Wilson'); iMa=isb('M/matthias','Matthias','C. M. Kerr'); iSb=isb('S/shebna','Shebna','David Francis Roberts'); iJo=isb('J/jotham','Jotham','Burton Scott Easton'); iIr=isb('I/ira','Ira','F. K. Farr')

ar=f"""**Artaxerxes** is the Greek form of the name of a Persian king; the Artaxerxes at whose court Nehemiah served was Artaxerxes I, who reigned from 465 to 424 BC.«mt:Nehemiah 2:1»{iAr}

## In the Bible

Nehemiah dates his request to the king: "in the twentieth year of King Artaxerxes, when wine was before him".«mt:Nehemiah 2:1»

The book of Ezra also names an Artaxerxes (Ezra 4:7), and the International Standard Bible Encyclopedia counts both Ezra and Nehemiah as officials at his court.{iAr}

## Artaxerxes in the reference work

The International Standard Bible Encyclopedia article by Wilson says all are agreed that the Artaxerxes at whose court Ezra and Nehemiah were officials is Artaxerxes I, called Longimanus, the third son of Xerxes, raised to the throne by Artabanus, the murderer of Xerxes.{iAr} Wilson recounts a reign of troubles: the execution of an older brother, the killing of Artabanus, the revolt of another brother, the Egyptian revolt of 460 BC, helped by the Athenians and put down after five years under the general Megabyzus, and a Syrian revolt about 448 BC.{iAr} Wilson adds that some think the destruction of Jerusalem lamented by Nehemiah occurred during the Syrian rebellion, and that Artaxerxes I died in 424 BC.{iAr}

Wilson takes up two other identifications.{iAr} Ewald and others thought the Artaxerxes of Ezra 4:7 was the pseudo-Smerdis, but Wilson finds this improbable, since there is no evidence that either Smerdis was called Artaxerxes, and holds that Artaxerxes I is more likely meant.{iAr} The Septuagint and Josephus render the Ahasuerus of Esther as Artaxerxes; Wilson says the Hebrew name is the same as the Greek Xerxes, and that the reason for the confusion will probably remain a mystery.{iAr}
"""

ma=f"""**Matthias** was the man on whom the lot fell to fill the place among the twelve apostles left vacant by Judas.{P("Acts",1)}{iMa}

## In the Bible

The condition stated is that the replacement be one "of the men who went about with us during all the time that the Lord Jesus went in and went out among us".{P("Acts",1)} The company prayed: "show which one of these two you have chosen".{P("Acts",1)} The account ends: "they gave lots for them, and the lot fell on Matthias, and he was counted in with the eleven apostles."{P("Acts",1)}

## Matthias in the reference work

The International Standard Bible Encyclopedia article by Kerr says Matthias was put forward with Joseph Barsabbas, that the meeting at Jerusalem was presided over by Peter, and that the election was made by lot with prayer.{iMa} Kerr then collects later traditions: Hilgenfeld identifies Matthias with Nathanael; a lost Gospel of Matthias, known to Origen, Eusebius and Jerome, was ascribed to Matthias; the Gnostic Basilides and his son Isidor claimed to ground their doctrine on teaching Matthias received directly from the Savior; and the apocryphal Contendings of the Apostles tell of his imprisonment and blinding by Ethiopian cannibals and his rescue by Andrew.{iMa} Kerr adds that, according to the Martyrdom of Matthias, Matthias was sent to Damascus and died at Phalaeon, a city of Judea, while other sources name Jerusalem as the place of his ministry and burial.{iMa}
"""

sb=f"""**Shebna** was an officer of King Hezekiah in Jerusalem, called the scribe when Hezekiah sent him with Eliakim to Isaiah, and, the International Standard Bible Encyclopedia argues, probably the steward whom Isaiah 22 condemns.«mt:2 Kings 19:2»{iSb}

## In the Bible

Hezekiah "sent Eliakim, who was over the household, and Shebna the scribe, and the elders of the priests, covered with sackcloth, to Isaiah the prophet, son of Amoz."«mt:2 Kings 19:2» The parallel account in Isaiah 36-37 names Shebna the scribe too, and Isaiah 22:15 addresses a Shebna who is over the house.{iSb}

## Shebna in the reference work

The International Standard Bible Encyclopedia article by Roberts begins with Isaiah 22:15, where Shebna is the one over the house, that is, a steward or governor of the palace, a high officer who had splendid chariots, though Roberts says the exact office is uncertain.{iSb} In 2 Kings 18-19 (the parallel of Isaiah 36-37) Shebna is the scribe, a minister of state, while Eliakim is over the household.{iSb} Roberts asks whether the two are the same man, grants that two officers of one name is possible, but notes that the coincidence is rare and that two such officers would probably have been distinguished.{iSb}

Roberts reads Isaiah 22:15-18 as an invective against Shebna, who was hewing out a tomb in Jerusalem, and takes this as a sign that Shebna was a parvenu, since a native would have an ancestral burial place.{iSb} Roberts reports that some suppose Shebna led a pro-Egyptian party and others a pro-Assyrian one.{iSb} For the date, Roberts prefers the view that Isaiah 22:15-18 was spoken before 701 BC, so that by 701 the second part, in which Eliakim receives the post, had already come to pass and Shebna held only the office of scribe.{iSb} Roberts sets aside the alternative that the oracle was spoken under Manasseh, because it assumes a plot to put Eliakim on the throne for which there is no proof.{iSb}
"""

jo=f"""**Jotham** was the youngest son of Jerubbaal (Gideon), the one of the seventy brothers who escaped Abimelech's massacre by hiding.«mt:Judges 9:5»{iJo}

## In the Bible

Abimelech "killed his brothers, the seventy sons of Jerubbaal, on one stone; but Jotham the youngest son of Jerubbaal was left, for he hid himself."«mt:Judges 9:5» Jotham "stood on the top of Mount Gerizim, lifted up his voice and cried out" to the men of Shechem.«mt:Judges 9:7» Afterward he "went to Beer and lived there, for fear of his brother Abimelech."«mt:Judges 9:21» The narrative closes: "the curse of Jotham son of Jerubbaal came upon them."«mt:Judges 9:57»

## Jotham in the reference work

The International Standard Bible Encyclopedia article on Jotham, whose first section is by Easton, names Jotham as the sole survivor of the seventy and, by Judges 8:22, the legitimate ruler of Shechem after their death, powerless to assert the claim, so that Jotham delivers a fable from the summit of Gerizim and flees to Beer.{iJo} Easton summarizes the fable of the trees seeking a king, which only the bramble accepts, and takes it as a parody of the worthless Abimelech and the Shechemites, ending in destruction for all concerned.{iJo} Easton notes that the fable and its application are loosely connected, and that the fable taken alone looks like a protest against kings as a class, so that either the fable or its application may have been expanded in transmission, or an older fable may have been reused for a single salient point.{iJo} The same International Standard Bible Encyclopedia article goes on to treat the later king of Judah of that name.{iJo}
"""

ir=f"""**Ira the Jairite** was a man named among David's officers as a priest to David.«mt:2 Samuel 20:26»{iIr}

## In the Bible

The list of David's officials ends: "Ira the Jairite was a priest to David."«mt:2 Samuel 20:26» A different Ira, "Ira son of Ikkesh the Tekoite", appears in the list of David's warriors.«mt:2 Samuel 23:26»

## Ira in the reference work

The International Standard Bible Encyclopedia article by Farr says the rendering priest is the only possible one, but that, according to the text, Ira was a Jairite and so of the tribe of Manasseh (Numbers 32:41), not eligible for the priesthood.{iIr} Farr reports two ways out: on the basis of the Peshitta some would correct Jairite to Jattirite, after Jattir, a priestly city of Judah (Joshua 21:14); others point to 2 Samuel 8:18 (margin), where David's sons are called priests, as a sign that in David's time some who were not Levites served in some sense as priests.{iIr} Farr distinguishes two others of the name: an Ithrite or Jattirite among David's thirty, possibly the same man, and the son of Ikkesh of Tekoa, also one of the thirty and a captain of the temple guard (1 Chronicles 27:9).{iIr}
"""

pub([("artaxerxes","Artaxerxes","The Persian king of Ezra and Nehemiah",ar,[]),
("matthias","Matthias (apostle)","The man chosen by lot to replace Judas",ma,[]),
("shebna","Shebna","Hezekiah's scribe, and the steward of Isaiah 22",sb,[]),
("jotham","Jotham (son of Gideon)","The youngest son of Jerubbaal, who escaped Abimelech and told the fable of the trees",jo,[]),
("ira-the-jairite","Ira the Jairite","A priest to David, named last among his officers",ir,[])])
