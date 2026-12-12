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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)

iRs=isb('R/red-sea','Red Sea','George Frederick Wright'); jRs=ej('red-sea','Red Sea','Moshe Brawer and Michael Avi-Yonah')
rs=f"""**The Red Sea** is the long arm of the Indian Ocean between Arabia and Africa, and in the Bible the water through which Israel passed on leaving Egypt. The Hebrew name, *yam suf*, means literally *Sea of Reeds*.{jRs}

## In the Bible

God led the people by the way of the wilderness of the Red Sea.«mt:Exodus 13:18» The Egyptians overtook them camped by the sea near Pi-hahiroth.«mt:Exodus 14:9» Moses stretched out his hand, "and Jehovah drove the sea back by a strong east wind all night, and made the sea into dry land; and the waters were split."«mt:Exodus 14:21» Israel crossed on dry ground,«mt:Exodus 14:22» and the song that follows says that Pharaoh's captains "are sunk in the Red Sea".«mt:Exodus 15:4» The same name is used of the water at Eloth where Solomon built a fleet.«mt:1 Kings 9:26»

## The sea

Two gulfs at its northern end, those of Suez and Aqaba, enclose the Sinai peninsula.{jRs} The Gulf of Aqaba was the outlet to the south for the kings of Israel and Judah, and Solomon's ships sailed from its head.{jRs}{iRs}

## Where the crossing was

The identification with the Red Sea goes back to the Greek translation of the third century BC.{jRs} George Frederick Wright, in the International Standard Bible Encyclopedia, argues that the Gulf of Suez then reached much farther north, toward Ismailia, and that the Israelites crossed this extension, where an east wind could have opened a path.{iRs} Wright calls the event a miracle worked through natural forces, shown in its timing.{iRs}

## Where the works differ

The article by Moshe Brawer and Michael Avi-Yonah in the Encyclopaedia Judaica doubts that an east wind could have driven back the water at Suez or at the Great Bitter Lake, and reports that the majority opinion identifies the sea of the Exodus with one of the lagoons on the Mediterranean shore, such as the Sirbonic Lake.{jRs} Wright places the crossing in the line of the Gulf of Suez.{iRs}
"""

iSt=isb('P/punishments','Punishments','Frank E. Hirsch'); jSt=cite('The Jewish Encyclopedia, "Capital Punishment"',JE+'4005-capital-punishment')
st=f"""**Stoning**, putting a person to death by throwing stones, was in the Bible the ordinary form of execution.{iSt}

## In the Law

The one who cursed the Name was to be taken outside the camp and stoned by the whole congregation,«mt:Leviticus 24:14» as was a man who broke the sabbath.«mt:Numbers 15:35» So were the person who enticed others to other gods«mt:Deuteronomy 13:10» and the rebellious son.«mt:Deuteronomy 21:21» The witnesses' hands were to be first against the condemned, and afterwards the hands of all the people.«mt:Deuteronomy 17:7»

## In the narratives

Achan was stoned for taking what was forbidden,«mt:Joshua 7:25» and Naboth on false testimony.«mt:1 Kings 21:13» In the New Testament Jesus answered those who brought a woman to him, "Let the one among you who is without sin be the first to throw a stone at her."«mt:John 8:7» Stephen died by stoning,«mt:Acts 7:59» and Paul was stoned at Lystra and left for dead.«mt:Acts 14:19»

## Procedure

Frank E. Hirsch, in the International Standard Bible Encyclopedia, says that at least two witnesses were required, who cast the first stones, and that the body was afterwards hung up until sunset.{iSt}

## In rabbinic law

The Jewish Encyclopedia reports that the rabbis assigned stoning to eighteen offenses and that most of them counted it the severest of the four modes of execution.{jSt} In their account the condemned was first thrown down from a platform twice a person's height by one of the witnesses; if that did not kill, the second witness dropped a heavy stone on the chest, and only then did the bystanders join in.{jSt} The same law required a regular court's verdict and sought to spare the condemned suffering and the body mutilation as far as possible.{jSt}
"""

iSe=isb('S/sela','Sela','W. Ewing')
se=f"""**Sela** is a Hebrew word for a rock or crag, used in the Bible both of natural rock and as the name of a stronghold of Edom.{iSe}

## In the Bible

The border of the Amorites is said to have run "from the Ascent of Scorpions, from the Rock and upward".{P("Judges",1)} Obadiah addresses Edom as "you who dwell in the clefts of the rock, whose seat is on high".{P("Obadiah",1)} According to 2 Kings 14:7, Amaziah of Judah took Sela after a victory in the Valley of Salt and renamed it Joktheel; the name also occurs in Isaiah 16:1.{iSe}

## Which rock

W. Ewing, in the International Standard Bible Encyclopedia, holds that the word cannot always refer to the Edomite capital.{iSe} In Judges it must be some crag toward the southern end of the Dead Sea, and Ewing thinks it probable that Amaziah's stronghold was a high cliff commanding the road from the Valley of Salt into Edom.{iSe} The narratives in which it is named, in Ewing's judgment, rule out Petra, though the reference in Isaiah may perhaps be to that city.{iSe} In Obadiah the phrase is a vivid description of the mountains of Edom.{iSe}

## Petra

Later writers applied the Greek name *Petra*, *rock*, to the great city in the Wadi Musa, approached through a narrow gorge about a mile long and famous for its temples and tombs cut from the living rock.{iSe} The Nabateans took it about the end of the fourth century BC, and it flourished as a center of the caravan trade.{iSe}
"""

jSn=ej('sin-wilderness','Sin, Wilderness of','Michael Avi-Yonah')
sn=f"""**The Wilderness of Sin** is the stretch of desert between Elim and Sinai that the Israelites crossed after leaving Egypt.«mt:Exodus 16:1»{jSn}

## In the Bible

The whole congregation came to it "on the fifteenth day of the second month after their departure from the land of Egypt".«mt:Exodus 16:1» There they complained that they had been brought out to die of hunger,«mt:Exodus 16:3» and Jehovah promised to rain bread from heaven.«mt:Exodus 16:4» Quail came up in the evening, and in the morning there was a fine flaky thing on the ground;«mt:Exodus 16:13»«mt:Exodus 16:14» seeing it, they asked one another, "What is it?"«mt:Exodus 16:15» From this wilderness they moved on to Rephidim,«mt:Exodus 17:1» or, in the list of stages, to Dophkah.«mt:Numbers 33:12»

## Location

Michael Avi-Yonah, in the Encyclopaedia Judaica, explains that where Sin lay depends on the route one takes the Exodus to have followed.{jSn} On the traditional southern route it would be the plain of al-Markha on the western coast of the Sinai peninsula, between Elim and Dophkah.{jSn}

## Another Sin

A Sin also appears in Ezekiel 30 as a stronghold of Egypt; Avi-Yonah says that it is probably the same as Syene (Aswan), the fortress on Egypt's southern border.{jSn}
"""

iAb=isb('A/arabia','Arabia','Thomas Hunter Weir'); jAb=ej('arabia','Arabia',"Haïm Z'ew Hirschberg"); jNb=ej('nabateans','Nabateans','Martha Sharp Joukowsky')
ab=f"""**Arabia** is the great peninsula bounded by the Red Sea, the Indian Ocean, the Persian Gulf and, on the north, the Syrian desert.{iAb}

## In the Bible

Kings of Arabia are among those to whom Jeremiah is to pass the cup.«mt:Jeremiah 25:24» Geshem the Arab is one of those who mocked Nehemiah's rebuilding.«mt:Nehemiah 2:19» Arabs were among the hearers at Pentecost.«mt:Acts 2:11» Paul says that after his call he "went away into Arabia",{P("Galatians",1)} and he speaks of Mount Sinai as being there.{P("Galatians",4)}

## The name

Thomas Hunter Weir, in the International Standard Bible Encyclopedia, says that the Hebrew *arab* strictly denotes not a country but its people, especially the nomads; the name of the land does not occur in the Old Testament, and in the New it is used of the Syrian desert or the peninsula of Sinai.{iAb} Ancient geographers divided it into Arabia Petraea (around the city of Petra), Arabia Deserta and Arabia Felix.{iAb}

## The land

Most of it is desert, sandy in the south and coarser in the north, and the Encyclopaedia Judaica notes that developed states existed in the southwest, while the peoples of the north raided the lands of the Fertile Crescent when they could.{iAb}{jAb}

## Peoples and Israel

The genealogies of Genesis list sons of Joktan, of Abraham and Keturah, of Ishmael and of Esau whose names can be matched with tribes and places of the peninsula.{jAb}{iAb} To the south and east of the land of Israel, the Nabateans, an Arab people who grew rich on the trade in frankincense and myrrh, built a kingdom with Petra at its hub, which the Romans took over in AD 106.{jNb}
"""

E=[("red-sea","The Red Sea (Sea of Reeds)","The water Israel crossed on leaving Egypt, and the question of where.",rs,[]),
("stoning","Stoning","Execution by stones in the Law of Moses, the Bible narratives and rabbinic law.",st,[]),
("sela","Sela (the Rock of Edom)","The crag or stronghold called the Rock, and its relation to Petra.",se,[]),
("wilderness-of-sin","Wilderness of Sin","The desert between Elim and Sinai where the manna was first given.",sn,[]),
("arabia","Arabia","The great peninsula east of the Red Sea and its peoples in the Bible.",ab,[])]
pub(E)
