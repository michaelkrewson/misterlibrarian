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
iJw=isb('J/jacobs-well',"Jacob's Well",'W. Ewing'); iSe=isb('S/sennacherib','Sennacherib','A. T. Clay'); iZe=isb('Z/zenas','Zenas','John Rutherfurd'); iPe=isb('P/pethor','Pethor','T. G. Pinches'); iLi=isb('L/linus','Linus','John Rutherfurd')

jw=f"""**Jacob's Well** is the well near Sychar in Samaria where Jesus sat, tired from the journey, and spoke with a woman who came to draw water.«mt:John 4:5»{iJw}

## In the Bible

John writes that Jesus came "to a town of Samaria called Sychar, near the plot of ground that Jacob gave to his son Joseph."«mt:John 4:5» The woman says, "you have nothing to draw with and the shaft is deep," and asks, "You are not greater than our father Jacob, are you, who gave us the shaft and drank from it himself, and his sons, and his livestock?"«mt:John 4:11»«mt:John 4:12» Jacob had come "to the city of Shechem" and "bought the parcel of the field where he had pitched his tent".«mt:Genesis 33:18»«mt:Genesis 33:19»

## Jacob's Well in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, identifies it with the well universally known as Bir Yaqub, at the base of Gerizim in the fork of the road at the east end of the pass of Shechem, and finds that it meets the narrative's requirements perfectly. Ewing notes that the Old Testament does not say Jacob dug it, suggests he may have done so for water rights in the interest of peace despite the copious springs nearby, and holds that the agreement of Jew, Samaritan, Muslim and Christian creates a strong presumption in favor of the tradition. Ewing, citing Major Anderson, describes a narrow neck about four feet long opening into a cylindrical shaft about seven and a half feet across, now not more than 75 feet deep, fed by no spring but by rainfall and percolation, so that the Greek word for "spring" does not strictly apply and "reservoir" does. Ewing adds that churches were built over it, the last probably destroyed after 1187, and that in the early twentieth century the Greek church owned the plot, with a chapel built over the well.{iJw}
"""

se=f"""**Sennacherib** was king of Assyria, whose army threatened Jerusalem in Hezekiah's reign and who was later killed by his sons.«mt:2 Kings 19:16»{iSe}

## In the Bible

Hezekiah prays, "hear the words of Sennacherib, which he has sent to taunt the living God."«mt:2 Kings 19:16» That night "the angel of Jehovah went out and struck in the camp of Assyria a hundred and eighty-five thousand",«mt:2 Kings 19:35» and "Sennacherib king of Assyria set out and went and returned, and dwelt in Nineveh."«mt:2 Kings 19:36» "As he was bowing down in the house of Nisroch his god, Adrammelech and Sharezer his sons struck him with the sword; and they escaped to the land of Ararat. And Esarhaddon his son reigned in his place."«mt:2 Kings 19:37»

## Sennacherib in the reference work

A. T. Clay, in the International Standard Bible Encyclopedia, gives the dates 704-682 BC and follows Sennacherib's campaigns: against Babylon and Merodach-baladan, then in 701 BC against the west, where he ravaged Phoenicia, defeated the Egyptians at Eltekeh, destroyed Ekron and claims to have taken 46 strongholds of Hezekiah. Clay says he did not capture Jerusalem, whose king he describes in his annals as "like a bird in a cage", and that the tribute Hezekiah sent, 30 talents and 800 talents of precious metal, matches the Bible. Clay notes that the Assyrian account differs considerably from the Biblical account (2 Kings 18:13 to 19:37; Isaiah 36-37) while corroborating it in many details, and that Sennacherib later took and razed Babylon, and was murdered by two sons in 681 BC.{iSe}
"""

ze=f"""**Zenas** was a man called "the lawyer" whom Paul asks Titus to send on his way with Apollos, so that they lack nothing.«mt:Titus 3:13»{iZe}

## In the Bible

Paul writes: "Diligently send Zenas the lawyer and Apollos on their way, so that they lack nothing."«mt:Titus 3:13» In the Gospels a lawyer "stood up to test" Jesus, saying, "Teacher, what must I do to inherit eternal life?"«mt:Luke 10:25»

## Zenas in the reference work

John Rutherfurd, in the International Standard Bible Encyclopedia, gives the name as a short form of Zenodorus, "the gift of Zeus", and takes "the lawyer" to mean one who before becoming a Christian had been a Jewish expounder of the Law of Moses, not a practical lawyer as Zahn argues. Rutherfurd notes that the verb in Titus 3:13 means "set forward" in the Revised Version and not "bring", so the verse may or may not mean that Paul wished the two men to join him at Nicopolis, and that nothing more is known of Zenas than this passage.{iZe}
"""

pe=f"""**Pethor** was the home of Balaam, "by the River", from which Balak sent for him.«mt:Numbers 22:5»{iPe}

## In the Bible

Balak "sent messengers to Balaam son of Beor, to Pethor, which is by the River, in the land of the children of his people".«mt:Numbers 22:5» Moses recalls that Moab "hired against you Balaam son of Beor from Pethor of Aram-naharaim, to curse you."«mt:Deuteronomy 23:4»

## Pethor in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, identifies Pethor with the Pedru of the geographical lists of Thothmes III and with the Pitru of Shalmaneser II, who says he took it in 857 BC and that it lay on the western bank of the Euphrates by the Sagura River, now the Sajur, and was important enough to receive tribute from the kings of Carchemish and other districts. Pinches discusses the difficulties of this identification: Pitru is about 400 miles from Moab, which is a three or four weeks' journey for Balaam, and the Assyrian form lacks the o that Pethor suggests, though Shalmaneser calls Pitru the Hittite name.{iPe}
"""

li=f"""**Linus** was a believer at Rome who joins in the greetings at the end of Paul's second letter to Timothy.«mt:2 Timothy 4:21»{iLi}

## In the Bible

Paul writes, "Do your best to come before winter. Eubulus greets you, and Pudens and Linus and Claudia and all the brothers."«mt:2 Timothy 4:21» The letter was written when Paul says, "the time for me to cast off has come."«mt:2 Timothy 4:6»

## Linus in the reference work

John Rutherfurd, in the International Standard Bible Encyclopedia, counts Linus among the few friends who stayed with Paul in his last imprisonment, and reports the tradition that he was the first bishop of Rome: Irenaeus names Linus as entrusted with the bishopric by the apostles and identifies him with the Linus of Paul. Rutherfurd quotes Lightfoot that no more can safely be assumed than that Linus held a prominent position in the Roman church, and quotes Zahn's refutation of the English theory that makes the Claudia of the verse a daughter of a British king.{iLi}
"""
pub([("jacobs-well","Jacob's Well","The well near Sychar",jw,[]),("sennacherib","Sennacherib","King of Assyria",se,[]),("zenas","Zenas","The lawyer sent on his way",ze,[]),("pethor","Pethor","Home of Balaam",pe,[]),("linus","Linus","Believer at Rome",li,[])])
