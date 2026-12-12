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
iUr=isb('U/ur-of-the-chaldees','Ur of the Chaldees','A. T. Clay')
iCu=isb('C/cush-%281%29','Cush (1)','T. G. Pinches')
jQu=ej('qumran','Qumran','Frederick Fyvie Bruce and Stephen Pfann')
iTa=isb('T/tabernacle-a','Tabernacle, A','W. Shaw Caldecott and James Orr'); jTa=ej('tabernacle','Tabernacle','Israel Abrahams')
iBa=isb('B/babel-tower-of','Babel, Tower of','T. G. Pinches'); jBa=ej('babel-tower','Babel, Tower of','M. J. Siff')

ur=f"""**Ur of the Chaldeans** was the city from which Terah set out with Abram for the land of Canaan.«mt:Genesis 11:31»{iUr}

## In the Bible

Haran died "in the land of his birth, in Ur of the Chaldeans".«mt:Genesis 11:28» From there the family set out for Canaan and settled at Haran.«mt:Genesis 11:31» God later told Abram, "I am Jehovah, who brought you out from Ur of the Chaldeans".«mt:Genesis 15:7»

## The search for the site

A. T. Clay, in the International Standard Bible Encyclopedia, says that efforts to identify the city go back more than two thousand years.{iUr} The Septuagint reads a land instead of a city; the Talmud and some Arabic writers thought of Erech; others have proposed Urfa, the Greek Edessa, because it lies near Haran.{iUr} Clay reports that the most generally accepted theory puts Ur at Mugheir in southern Babylonia, on the edge of the region later called Chaldea.{iUr}

That city was a center of the worship of the moon god, as Haran was too.{iUr} Clay treats this and the other arguments as far from weighty, while noting that more scholars favor Mugheir than any other site.{iUr}
"""

cu=f"""**Cush** is in the Bible both the first of the sons of Ham and the name of a country, usually the land south of Egypt that older English versions call Ethiopia.«mt:Genesis 10:6»{iCu}

## In the Bible

The table of nations lists "Cush, Mizraim, Put, and Canaan" as sons of Ham,«mt:Genesis 10:6» and says that Cush fathered Nimrod,«mt:Genesis 10:8» whose kingdom began at Babel in the land of Shinar.«mt:Genesis 10:10» The river Gihon "winds through the whole land of Cush".«mt:Genesis 2:13» Moses was criticized by Miriam and Aaron over "the Cushite woman he had taken".«mt:Numbers 12:1»

## Cush in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, says that the meaning of the name is uncertain.{iCu} The well-known country of Cush ran southward from Syene, and appears under similar names in Egyptian, Babylonian and Assyrian records; but in many passages it is uncertain whether the land or its people is meant.{iCu}

## The Cush of Eden

Whether the Cush beside the Gihon is the African country is disputed. Pinches thinks it unlikely, because that country is so far from the other rivers of Eden.{iCu} Proposals that place it at Babylon or in Asia Minor are reviewed in the article, which finds neither satisfactory.{iCu}
"""

qu=f"""**Qumran** is a region on the northwest shore of the Dead Sea, known since 1947 for the Dead Sea Scrolls found in caves there, and for the ruin of Khirbet Qumran, which stands on a terrace less than a mile from the water.{jQu}

## The ruin and its excavation

The Encyclopaedia Judaica article by Bruce and Pfann says that early visitors, struck by the likeness of the names, wondered whether the ruin was what remained of Gomorrah.{jQu} After the first scrolls came to light, excavations from 1951 to 1956, led in part by Roland de Vaux, showed that the buildings had been the headquarters of a large and well-organized community.{jQu} A jar of the same kind as those that had held scrolls in the first cave was found set in the floor of one room.{jQu}

## History of the site

There had been a settlement there in the eighth and seventh centuries BC.{jQu} It was occupied again in the Hasmonean period, enlarged with buildings of two and three stories and a system of pools for ritual washing, damaged by the earthquake of 31 BC and fire, and reoccupied about a quarter of a century later.{jQu} That phase ended in AD 68. De Vaux concluded that the Romans stormed the place, though the article allows that revolutionaries may have destroyed it.{jQu}

## Who lived there

De Vaux believed that this was the headquarters of the Essenes described by Pliny the Elder, partly because nothing else in the district answers to Pliny's account.{jQu} The article cautions that archaeology alone cannot settle who the community was.{jQu} A cemetery east of the ruin holds about 1,200 graves, laid out in rows, with no coffins and no offerings.{jQu}
"""

ta=f"""**The Tabernacle** was the portable sanctuary that Israel made in the wilderness, the place where God was to dwell among the people.«mt:Exodus 25:8»{jTa}

## In the Bible

"And let them make me a sanctuary, that I may dwell among them."«mt:Exodus 25:8» Moses was to raise it "according to its plan, which you were shown on the mountain".«mt:Exodus 26:30» When the work was done, "the glory of Jehovah filled the tabernacle."«mt:Exodus 40:34» After the conquest the tent of meeting was set up at Shiloh.«mt:Joshua 18:1» Stephen spoke of it as the tent of the testimony,«mt:Acts 7:44» and Hebrews contrasts it with a greater tent "not made with hands".«mt:Hebrews 9:11»

## Structure

The Encyclopaedia Judaica explains that the sanctuary was partly a tent and partly a wooden enclosure: curtains of violet, purple and scarlet, worked with cherubim, were supported by upright frames of acacia wood.{jTa} It stood in a court that the International Standard Bible Encyclopedia measures at 100 cubits by 50, enclosed by hangings of fine linen.{iTa}

The same article points out that the earlier "tent of meeting" that Moses pitched outside the camp was not yet the Tabernacle, but served in the meantime.{iTa}«mt:Exodus 33:7»

## Historical questions

The Judaica article says that the biblical account is full of difficulties, since many details of measurement and construction are obscure.{jTa} Wellhausen and his followers held that the Tabernacle of the priestly source is wholly unhistorical, a portrayal composed after the exile and modeled on the temple; the article calls this an extreme view.{jTa}
"""

ba=f"""**The Tower of Babel** is the tower that, in Genesis, humanity began to build with a city in the land of Shinar, until Jehovah confused their language and scattered them.«mt:Genesis 11:9»{jBa}

## In the Bible

The builders said, "Come, let us build ourselves a city, and a tower with its top in the sky, and let us make a name for ourselves".«mt:Genesis 11:4» Jehovah confused their language,«mt:Genesis 11:7» and "they stopped building the city."«mt:Genesis 11:8» The name Babel is explained there by that confusion.«mt:Genesis 11:9»

## The temple towers of Mesopotamia

Scholars agree that what the story describes is a ziggurat, the stepped temple tower that stood in the great Mesopotamian cities.{jBa} The use of brick and bitumen shows the writer's knowledge of building methods there, unlike the stone and clay usual in Canaan.{jBa} An older view identified the tower with that of the god Nebo at Borsippa, but most scholars now connect the story with the tower of Marduk's temple in Babylon, called E-temen-anki, the house of the foundations of heaven and earth.{jBa} T. G. Pinches, in the International Standard Bible Encyclopedia, likewise rejects Borsippa because it was not in Babylon.{iBa} The Babylonian tower had six stages on a platform, with a sanctuary at the top.{iBa}

## The builders' offense

The story does not name their sin.{jBa} Many scholars find it in presumption and the wish to make a name; others hold that the builders meant to storm heaven; and others hold, as Samuel ben Meir did long before them, that in wanting to stay together they opposed the command to fill the earth.{jBa}
"""
pub([("ur","Ur of the Chaldeans","The city Abram's family left",ur,[]),("cush","Cush","Son of Ham and land south of Egypt",cu,[]),("qumran","Qumran","The ruin by the Dead Sea Scroll caves",qu,[]),("tabernacle","The Tabernacle","Israel's tent sanctuary",ta,[]),("babel","Tower of Babel","The tower in the land of Shinar",ba,[])])
