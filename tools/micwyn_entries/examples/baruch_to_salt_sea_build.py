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
iBa=isb('B/baruch','Baruch','T. Witton Davies'); jBa=ej('baruch-0','Baruch','Yehoshua M. Grintz')
jJe=ej('jehu-0','Jehu'); iHn=isb('H/hanani','Hanani','Byron H. Dement')
jTa=ej('tarshish','Tarshish')
iDa=isb('D/damascus','Damascus','C. H. Thomson'); jDa=ej('damascus','Damascus','Abraham Malamat and Shimon Gibson')
iDs=isb('D/dead-sea-the','Dead Sea, The','George Frederick Wright'); jDs=ej('dead-sea','Dead Sea','Michael Avi-Yonah')

ba=f"""**Baruch son of Neriah** was the scribe and companion of the prophet Jeremiah, who held for him the deeds of the field at Anathoth and wrote down his prophecies.«mt:Jeremiah 32:12»{iBa}{jBa}

## In the Bible

When Jeremiah bought the field, he says, "I gave the deed of purchase to Baruch son of Neriah son of Mahseiah".«mt:Jeremiah 32:12» He told Baruch to put the sealed deed and the open one "in an earthenware vessel, so that they may last many days".«mt:Jeremiah 32:14»

## Baruch in the reference works

The International Standard Bible Encyclopedia article by Davies calls him the brother of Seraiah, King Zedekiah's chamberlain, and Jeremiah's devoted friend, secretary and attendant, apparently of noble family.{iBa} Davies says Jeremiah dictated his prophecies to Baruch, who read them to the people; King Jehoiakim had the roll burned and Baruch arrested, and Baruch wrote the oracles out again.{iBa} Davies adds that after the murder of Gedaliah, Baruch was accused of swaying Jeremiah to urge the people to stay in Judah, and was carried with the prophet to Egypt, after which what is known of Baruch is legend.{iBa}

The Encyclopaedia Judaica article by Grintz follows the same course of events and says Baruch may have composed the biographical narrative about Jeremiah.{jBa} It records that Jeremiah declared Baruch would be saved for loyalty, and that later Jewish tradition held Baruch to be a priest and prophet, identified with Ebed-melech.{jBa} Both works note that many later writings were put under Baruch's name.{iBa}{jBa}

## Where the works differ

On the burning of the scroll, Davies says the king had Baruch arrested, while Grintz says the king ordered Jeremiah and Baruch arrested but the two succeeded in hiding.{iBa}{jBa} On the end of Baruch's life, Davies gives a tradition preserved by Jerome that Baruch died in Egypt soon after arriving, and notes two others that place Baruch in Babylon; Grintz reports the Jewish tradition that Baruch was taken from Egypt to Babylon and died there.{iBa}{jBa}
"""

je=f"""**Jehu son of Hanani** was a prophet who announced judgment on Baasha king of Israel and was remembered in the records of Jehoshaphat king of Judah.«mt:1 Kings 16:1»«mt:2 Chronicles 20:34»{jJe}

## In the Bible

"And the word of Jehovah came to Jehu son of Hanani against Baasha".«mt:1 Kings 16:1» The word came "both for all the evil that he did in the eyes of Jehovah" and "because he struck him".«mt:1 Kings 16:7» When Zimri destroyed the house of Baasha, it was "according to the word of Jehovah which he spoke to Baasha by the hand of Jehu the prophet".«mt:1 Kings 16:12» Of Jehoshaphat's acts, the Chronicler says "they are written in the words of Jehu son of Hanani, which were put into the book of the kings of Israel".«mt:2 Chronicles 20:34»

## Jehu in the reference works

The Encyclopaedia Judaica article places Jehu in the time of Baasha (about 906-883 BC) and Jehoshaphat (about 867-846 BC), and says Jehu foretold the destruction of the house of Baasha and censured Jehoshaphat for joining Ahab in the attack on Ramoth Gilead (2 Chronicles 19:2-3).{jJe} It suggests that the father may have been the seer Hanani who rebuked King Asa and was imprisoned for it, and notes that the Chronicler assigns to Jehu son of Hanani the part of the book of Kings that deals with Jehoshaphat.{jJe} The International Standard Bible Encyclopedia article on Hanani, by Dement, takes it that the seer was the father of Jehu and was jailed for his courage in rebuking Asa for relying on Syria.{iHn}
"""

ta=f"""**Tarshish** was a distant port from which fleets brought rich cargoes, and the place Jonah set out for when fleeing from Jehovah.«mt:1 Kings 10:22»{P("Jonah",1)}{jTa}

## In the Bible

Solomon "had a fleet of Tarshish at sea with the fleet of Hiram", which came "once every three years".«mt:1 Kings 10:22» Ezekiel's lament for Tyre says "Tarshish was your merchant", paying for Tyre's wares with metals.«mt:Ezekiel 27:12» Jonah "rose to flee to Tarshish, away from before Jehovah", went down to Joppa and found a ship going there.{P("Jonah",1)} "Jehoshaphat made ships of Tarshish to go to Ophir", but they were broken at Ezion-geber.«mt:1 Kings 22:48»

## Tarshish in the reference work

The Encyclopaedia Judaica article says the location of Tarshish is uncertain, because the biblical references are vague and apparently at odds with one another, and notes that the word may mean a refinery, from an Akkadian term for smelting.{jTa} Since Genesis 10:4 makes Tarshish a son of Javan, the article infers a Mediterranean port, and calls very probable the identification with Tartessus in southwestern Spain.{jTa} Jonah, sent east to Nineveh, sailed west.{jTa}

Against this, Solomon's Tarshish fleet was based at Ezion-geber on the Red Sea, so some take the phrase to mean large ships able to make long voyages, not necessarily to Tarshish; 2 Chronicles 20:36, however, has Jehoshaphat's ships meaning to sail to Tarshish from Ezion-geber, which would put it on the Red Sea or the Indian Ocean.{jTa} The name is also borne by a Benjamite and by one of the seven princes of Persia and Media in Esther.{jTa}
"""

da=f"""**Damascus** is the ancient city of Syria, set in a watered plain at the edge of the desert, that appears from the story of Abram to the conversion of Saul.«mt:Genesis 14:15»«mt:Acts 9:3»{iDa}{jDa}

## In the Bible

Abram pursued the eastern kings "as far as Hobah, which is north of Damascus".«mt:Genesis 14:15» David defeated "Aram of Damascus" and set garrisons there.«mt:2 Samuel 8:6» Ben-hadad offered Ahab streets "in Damascus, as my father set in Samaria".«mt:1 Kings 20:34» Ezekiel says the city traded "wine of Helbon and white wool" with Tyre.«mt:Ezekiel 27:18» Saul asked for letters to its synagogues,«mt:Acts 9:2» was led into the city blind,«mt:Acts 9:8» and was found by Ananias on "the lane called Straight".«mt:Acts 9:11» Paul later writes that the ethnarch of King Aretas was guarding the city to seize him, and that he was let down "in a basket" through the wall.{P("2 Corinthians",11)}

## Damascus in the reference works

The International Standard Bible Encyclopedia article by Thomson describes the city in the northwest corner of a fertile plain about 2,300 feet above sea level, watered by the Barada, and calls it the natural market of inland Syria and harbor of the Syrian desert.{iDa} Thomson records its appearance in Egyptian inscriptions and the Amarna letters, its Aramean kingdom under Rezon and his successors, and the fall of the city to Assyria in 732 BC, when Rezin was executed.{iDa} After a long interval of lesser importance, Pompey annexed the country for Rome in 64 BC, and Thomson holds that the city was afterward in Nabatean hands for a time, under an ethnarch of Aretas who took a hostile attitude to Paul.{iDa}

The Encyclopaedia Judaica article adds that the meaning of the name is obscure, that David posted governors there, and that the city broke away in Solomon's reign, became the capital of a kingdom that was at its height in the ninth century BC, and lost that standing to Tiglath-pileser III in 732 BC.{jDa} It notes that the god Hadad, worshiped there, appears locally under the name Rimmon, and that the ancient city has not yet been uncovered.{jDa}
"""

ss=f"""**The Salt Sea**, commonly called the Dead Sea, is the landlocked lake at the foot of the Jordan valley that marks the eastern end of Canaan's southern border.«mt:Numbers 34:3»{jDs}

## In the Bible

Genesis names it where the kings joined forces "at the Valley of Siddim (that is, the Salt Sea)".«mt:Genesis 14:3» Moses is told that the south border "shall run from the end of the Salt Sea eastward".«mt:Numbers 34:3» At Israel's crossing, the water flowing down toward "the Salt Sea" was cut off.«mt:Joshua 3:16» Ezekiel sees water from the temple go into the sea, "and the waters shall be healed".«mt:Ezekiel 47:8» But its swamps and marshes "are given to salt".«mt:Ezekiel 47:11»

## The Salt Sea in the reference works

The International Standard Bible Encyclopedia article by Wright notes that the Bible also calls it the sea of the Arabah and the eastern sea.{iDs} Wright records that the water is heavy with magnesium and calcium salts as well as common salt, about 26 pounds of salts to 100 pounds of water against 6 in the Atlantic, so that bathers float.{iDs}

The Encyclopaedia Judaica article, by Avi-Yonah, calls it the lowest point on earth.{jDs} It says the Nabateans extracted bitumen from it and sold it to Egypt for embalming, and that the Latin name Lake of Asphalt dates from the Hellenistic period.{jDs}

## Where the works differ

The measurements are not the same. Wright gives a length of 47 miles, a greatest width of 10 and a surface 1,292 feet below the Mediterranean, while the Judaica article gives about 50 miles, about 11 and about 1,305 feet.{iDs}{jDs} Both say the level and size are not fixed.{iDs}{jDs}
"""
pub([("baruch-son-of-neriah","Baruch son of Neriah","Jeremiah's scribe and companion",ba,[]),("jehu-son-of-hanani","Jehu son of Hanani","A prophet against Baasha, remembered in the records of Jehoshaphat",je,[]),("tarshish","Tarshish","The far port of the great ships, and Jonah's intended refuge",ta,[]),("damascus","Damascus","The ancient city of Syria, from Abram to Saul",da,[]),("salt-sea","Salt Sea (Dead Sea)","The lake at the foot of the Jordan valley",ss,[])])
