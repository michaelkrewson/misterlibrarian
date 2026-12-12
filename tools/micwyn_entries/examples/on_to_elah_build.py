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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iOn=isb('O/on-%281%29','On (1)','M. G. Kyle'); jHe=ej('heliopolis','Heliopolis','Alan Richard Schulman')
iZi=isb('Z/zion','Zion','E. W. G. Masterman')
iOl=isb('O/olives-mount-of','Olives, Mount of','E. W. G. Masterman')
iGa=isb('G/galilee-sea-of','Galilee, Sea of','W. Ewing')
iEl=isb('E/elah-vale-of','Elah, Vale of','E. W. G. Masterman')

on=f"""**On** was the Egyptian city of the sun cult, known to the Greeks as Heliopolis, whose priest Potiphera was the father of Joseph's wife Asenath.«mt:Genesis 41:45»{iOn}{jHe}

## In the Bible

Pharaoh gave Joseph "Asenath the daughter of Potiphera priest of On as a wife".«mt:Genesis 41:45» She bore Joseph two sons before the famine,«mt:Genesis 41:50» Manasseh and Ephraim.«mt:Genesis 46:20»

## On in the reference works

The Encyclopaedia Judaica article by Schulman puts the city at the village of El Matariyah and calls it from earliest times the center of the worship of the sun god, above all as Re.{jHe} It counts the Genesis references, Ezekiel 30:17 on the destruction of the city, and probably Jeremiah 43:13, where the name is Beth-shemesh, house of the sun god; some scholars also read Isaiah 19:18 as naming the city of the sun.{jHe}

The International Standard Bible Encyclopedia article by Kyle distinguishes two cities called On, one in Upper Egypt, and takes the other, in Lower Egypt, to be the biblical one.{iOn} Kyle says it was a seat of government from the earliest dynasties, kept its religious importance when the capital moved away, and has been deserted since the Persian invasion of 525 BC.{iOn} Kyle notes that Usertsen I set up a great obelisk before the temple, and that Ezekiel's Aven is almost certainly the same name with different vowels.{iOn}

## Where the works differ

The two give different distances. Kyle places the city about 20 miles north of the site of old Memphis and about 10 miles northeast of modern Cairo, while Schulman puts it about six miles north of Cairo.{iOn}{jHe}
"""

zi=f"""**Zion** was at first the stronghold of the Jebusite city of Jerusalem that David captured, and the name came to stand for the temple hill, the whole city and its people.«mt:2 Samuel 5:7»{iZi}

## In the Bible

"And David captured the stronghold of Zion — that is, the city of David."«mt:2 Samuel 5:7» Hebrews speaks of coming "to Mount Zion and to the city of the living God, the heavenly Jerusalem".«mt:Hebrews 12:22»

## Zion in the reference work

The International Standard Bible Encyclopedia article by Masterman says nothing certain is known about the meaning of the name, though several derivations have been offered, among them a root meaning to be dry, and an Arabic word for a ridge or citadel.{iZi} Masterman places the Jebusite citadel on the long ridge running south of the temple, the southeastern hill, on the grounds that it is near the one spring, easy to defend, of a size that fits an early town, rich in early pottery, and agreeable to the biblical notices.{iZi}

In the pre-exilic prophets, Masterman argues, the name appears to mean the temple hill, perhaps because it moved there with the ark; in later poetry it often means Jerusalem, and it can stand for the people.{iZi} The article notes that Ezekiel, Chronicles, Ezra and Nehemiah do not use the name, apart from the mention of David's capture, and that in the fourth century writers began to place Zion on the southern part of the western hill, a tradition that stood until recent times.{iZi}
"""

mo=f"""**The Mount of Olives** is the ridge east of Jerusalem, across the Kidron, where David went up weeping and where much of the last week of Jesus' life took place.«mt:2 Samuel 15:30»{iOl}

## In the Bible

David, fleeing from Absalom, was "going up the ascent of the Olives, going up and weeping".«mt:2 Samuel 15:30» Zechariah says Jehovah's feet "will stand on the Mount of Olives, which is in front of Jerusalem on the east", and that the mountain will be split in two.«mt:Zechariah 14:4» After the ascension, the apostles returned to Jerusalem "from the mount called Olivet", a sabbath day's journey away.{P("Acts",1)}

## The Mount of Olives in the reference work

The International Standard Bible Encyclopedia article by Masterman describes a ridge that leaves the central range and runs about two miles south, higher than the site of ancient Jerusalem, with soft chalky limestone that breaks down into soil good for olives.{iOl} Its main summits reach about 2,723 feet, and Masterman notes that the strong northwest wind bends most trees there.{iOl}

Masterman finds the Old Testament notices surprisingly few, and sees evidence of a high place on the summit, where David used to worship; Solomon built shrines for foreign gods on the hill east of the city.{iOl} In the Gospels, the incidents named as taking place there fall almost all in the last week, and Masterman thinks it likely that on other occasions too Jesus chose to stay outside the walls, at Bethany.{iOl}
"""

ga=f"""**The Sea of Galilee** is the freshwater lake in the deep trough of the Jordan valley, beside which Jesus called fishermen to follow him.«mt:Matthew 4:18»{iGa}

## In the Bible

Matthew says that "walking beside the sea of Galilee" Jesus saw Simon Peter and Andrew casting a net into the sea.«mt:Matthew 4:18» John calls it "the Sea of Galilee, that is, of Tiberias".«mt:John 6:1» After the resurrection Jesus showed himself to the disciples "at the Sea of Tiberias".«mt:John 21:1»

## The Sea of Galilee in the reference work

The International Standard Bible Encyclopedia article by Ewing lists its other names: the lake of Gennesaret, the sea, the lake, and in the Old Testament the sea of Chinnereth.{iGa} Ewing gives the surface as 680 feet below the Mediterranean, the depth as 130 to 148 feet, the length as about 13 miles and the greatest width as a little over 7, narrowing southward into the shape of a great pear.{iGa} The water is clear and sweet, and hot springs and earthquakes show the volcanic character of the country.{iGa}

Ewing explains the sudden storms by cool air from the uplands rushing down the gorges, and reports having seen two severe ones in more than five years.{iGa} The lake holds many kinds of fish, and Ewing notes that four of the apostles were fishermen there, and that the shores, now quiet, once carried a busy and populous life.{iGa}
"""

el=f"""**The Valley of Elah**, the valley of the terebinth, was where Saul and Israel drew up against the Philistines and David met Goliath.«mt:1 Samuel 17:2»{iEl}

## In the Bible

"Saul and the men of Israel were gathered, and encamped in the valley of Elah".«mt:1 Samuel 17:2» The Philistines stood on the mountain on one side and Israel on the other, "with the ravine between them".«mt:1 Samuel 17:3» Later the priest offers David the sword of Goliath, "whom you struck in the valley of Elah".«mt:1 Samuel 21:9»

## The Valley of Elah in the reference work

The International Standard Bible Encyclopedia article by Masterman has no doubt that this is the Wady es-Sunt, or part of it, the southernmost of the great valleys that cut through the Shephelah.{iEl} It begins near Hebron, runs north as the Wady es-Sur, turns sharply west near Beit Nettif, and widens into a level floor about half a mile across.{iEl} Masterman locates the site of Socoh on a steep hill on its southern side, with the Philistines on the southern hills and the Israelites to the north or northeast.{iEl} Masterman reports the view of a Principal Miller of Madras, who studied the ground, that the small valley climbing northeast to Beit Nettif was probably the actual valley of Elah, and finds that account of the story most convincing.{iEl}
"""
pub([("on-heliopolis","On (Heliopolis)","The Egyptian city of the sun",on,[]),("zion","Zion (the holy hill)","David's stronghold, then the name of the holy city",zi,[]),("mount-of-olives","Mount of Olives","The ridge east of Jerusalem",mo,[]),("sea-of-galilee","Sea of Galilee","The lake where Jesus called fishermen",ga,[]),("valley-of-elah","Valley of Elah","Where David met Goliath",el,[])])
