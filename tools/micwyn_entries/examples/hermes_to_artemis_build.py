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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')

iHm=isb('M/mercury-mercurius','Mercurius','M. O. Evans'); iH2=isb('H/hermes-%282%29','Hermes (2)')
he=f"""**Hermes** was, among the Greeks, the messenger and spokesman of the gods; in the Bible his name is the one that the crowd at Lystra gave to Paul.«mt:Acts 14:12»{iHm}

## In the Bible

After Paul healed a man at Lystra, the people "began calling Barnabas Zeus, and Paul Hermes, since he was the one leading the speaking".«mt:Acts 14:12» The priest of the Zeus whose temple stood before the city brought bulls and garlands to the gates and wanted to offer sacrifice with the crowds.«mt:Acts 14:13»

## The god

M. O. Evans, in the International Standard Bible Encyclopedia, describes Hermes as the god of eloquence, and also of theft, who served the gods as attendant, messenger and spokesman.{iHm} The Romans had their own name for him, and it is the Roman one that the King James Version prints in this passage.{iHm}

## Why Paul and Barnabas

Evans suggests that Barnabas was probably taken for Zeus because of his more commanding presence, while Paul's gift of speech suggested Hermes.{iHm}

## A man of the same name

Paul's letter to the Romans sends greetings to a Christian at Rome who was also called Hermes.«mt:Romans 16:14» Nothing else is known of this person, and the name was among the commonest given to slaves.{iH2}
"""

iMd=isb('M/mediterranean-sea','Mediterranean Sea','William Arthur Heidel')
md=f"""**The Mediterranean Sea**, called in the Hebrew Bible "the Great Sea" or simply "the sea", formed the western edge of the land of Israel.«mt:Numbers 34:6»{iMd}

## In the Bible

"And as for the sea border: you shall have the Great Sea and its coast; this shall be your sea border."«mt:Numbers 34:6» Joshua is told that the territory will reach "to the Great Sea, the going-in of the sun".{P("Joshua",1)} The stretch off the southern coast is once called "the Sea of the Philistines".«mt:Exodus 23:31» Jonah went down to Joppa to find a ship for Tarshish, and a great storm arose on the sea.{P("Jonah",1)} In the New Testament it is the sea of Paul's voyages, as when he sailed along Cilicia and Pamphylia on the way to Rome.«mt:Acts 27:5»

## Names

William Arthur Heidel, in the International Standard Bible Encyclopedia, explains that because the Hebrews faced east to take their bearings, the west counted as the back, and so the Mediterranean is also called the hinder or western sea, in contrast with the Dead Sea as the eastern one.{iMd}

## Geography

The sea is some 2,300 miles long and about 1,080 miles across at its widest, with an area of about a million square miles.{iMd} It is nearly enclosed, joined to the Atlantic only by the Straits of Gibraltar, and a shallower ridge between Tunis and Sicily divides it into western and eastern halves.{iMd} Most of the ancient civilizations that shaped the Western world grew up around it, apart from those of the Tigris and Euphrates valleys.{iMd}
"""

iNj=isb('J/jerusalem-new','Jerusalem, New','Geerhardus Vos')
nj=f"""**The New Jerusalem** is the holy city that John, near the end of the book of Revelation, sees coming down out of heaven from God.«mt:Revelation 21:2»{iNj}

## In the Bible

"And I saw the holy city, new Jerusalem, coming down out of heaven from God, prepared like a bride adorned for her husband."«mt:Revelation 21:2» It has a great high wall with twelve gates bearing the names of the tribes of Israel, and twelve foundations bearing the names of the apostles.«mt:Revelation 21:12»«mt:Revelation 21:14» Its length, breadth and height are equal.«mt:Revelation 21:16» It has no sanctuary, "for Jehovah God the Almighty is her sanctuary, and the Lamb",«mt:Revelation 21:22» and it needs neither sun nor moon.«mt:Revelation 21:23» Earlier in the book the one who overcomes is promised that the name of this city will be written on him.«mt:Revelation 3:12»

## The idea

Geerhardus Vos, in the International Standard Bible Encyclopedia, says that the picture rests on prophecies of a glorious future for Jerusalem after judgment.{iNj} In Revelation, Vos holds, it does not describe any actual place but depicts in allegory the final state of the church, called the bride and the wife of the Lamb.{iNj} Vos sees two lines in the picture: Paradise restored, and the ideal of God's rule among his people realized.{iNj} That the city comes down from heaven marks it as both God's own work and the goal of the history of redemption.{iNj}

## Related passages

Elsewhere in the New Testament the true Jerusalem is pictured as being in heaven: Paul speaks of "the Jerusalem above",{P("Galatians",4)} and the letter to the Hebrews of "the heavenly Jerusalem".«mt:Hebrews 12:22»
"""

iMb=isb('M/massah-and-meribah','Massah and Meribah','W. Ewing')
mb=f"""**Meribah** (*strife*) is the name given in the Pentateuch to places where the Israelites quarrelled over lack of water and water was brought out of the rock.«mt:Exodus 17:7»«mt:Numbers 20:13»{iMb}

## Near Horeb

Soon after leaving Egypt the people had no water at Rephidim.«mt:Exodus 17:1» Moses was told to strike the rock at Horeb with his staff, and water came out.«mt:Exodus 17:6» "And he called the name of the place Massah and Meribah, because of the strife of the children of Israel, and because they tested Jehovah".«mt:Exodus 17:7»

## At Kadesh

A second account belongs to the end of the wandering: "These are the waters of Meribah, where the children of Israel quarrelled with Jehovah".«mt:Numbers 20:13» Deuteronomy calls them "the waters of Meribah of Kadesh, in the wilderness of Zin", and gives the failure of Moses and Aaron there to sanctify God as the reason for their punishment.«mt:Deuteronomy 32:51»

## Later memory

A psalm warns: "do not harden your heart as at Meribah, as on the day of Massah in the wilderness".«mt:Psalms 95:8»

## Two places or one

W. Ewing, in the International Standard Bible Encyclopedia, notes that Massah and Meribah are applied to a single place only in Exodus 17, and elsewhere are kept distinct and belong to two separate narratives; the pairing there may come from the combining of sources, though the double name may also have been given as stated.{iMb} In the second story, Ewing explains, Moses seemed to glorify himself and his brother, and struck the rock twice instead of speaking to it.{iMb} Ewing places Meribah of Kadesh at Ain Qadis, the site of Kadesh-barnea, on the southern border of the land in Ezekiel's vision.{iMb}
"""

iAr=isb('D/diana-artemis','Diana; Artemis','E. J. Banks')
ar=f"""**Artemis** of the Ephesians was the great goddess of Ephesus, the capital of the Roman province of Asia, whose temple there was famous throughout the ancient world.«mt:Acts 19:27»{iAr}

## In the Bible

A silversmith named Demetrius, who made little temples of Artemis, gathered the craftsmen of his trade and warned them that Paul was persuading people that "the ones made through hands are not gods".«mt:Acts 19:24»«mt:Acts 19:26» The crowd rushed into the theater and for about two hours cried "Great is Artemis of the Ephesians!"«mt:Acts 19:34» The town clerk quieted them by saying that everyone knew the city to be the keeper of her temple and "of the thing that fell from heaven".«mt:Acts 19:35»

## The goddess

E. J. Banks, in the International Standard Bible Encyclopedia, stresses that the Ephesian goddess should not be confused with the Greek Artemis.{iAr} She was an Asian mother goddess, to be identified with the Cybele of the Phrygians, to whom the Greeks who took over Ephesus gave a Greek name.{iAr} The King James Version uses the Latin form of that name.{iAr}

## Image and worship

Her oldest images were roughly carved in wood; later statues showed a crown in the shape of a city wall, a breast-covered upper body meant to mark her as the mother of all life, and a lower part like a rough block.{iAr} Her cult was headed by a chief priest and served by numerous priestesses known as *Melissai*, or *bees*, and the bee was the symbol of the city on its coins.{iAr}

## The shrines

Pilgrims carried small shrines of the goddess to their homes, and their sale brought the temple great revenue.{iAr} Banks reports that crude examples in marble and clay had turned up in the ruins, but none of the costlier kind that Demetrius made.{iAr}
"""

E=[("hermes","Hermes","The Greek god whose name the crowd at Lystra gave to Paul.",he,[]),
("mediterranean-sea","The Mediterranean Sea","The Great Sea of the Hebrew Bible, the western border of the land.",md,[]),
("new-jerusalem","The New Jerusalem","The holy city that comes down out of heaven at the end of Revelation.",nj,[]),
("meribah","Meribah","The waters of strife, where water came from the rock in the wilderness.",mb,[]),
("artemis-of-the-ephesians","Artemis of the Ephesians","The goddess of Ephesus whose silversmiths raised a riot against Paul.",ar,[])]
pub(E)
