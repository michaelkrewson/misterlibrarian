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
iNe=isb('N/nehemiah','Nehemiah','R. Dick Wilson')
iHe=isb('H/hezekiah-%282%29','Hezekiah (2)','John Franklin Genung'); jHe=ej('hezekiah','Hezekiah','Bustanay Oded and S. David Sperling')
iZe=isb('Z/zechariah-book-of','Zechariah, Book of','George L. Robinson')
iSo=isb('S/sodom','Sodom','George Frederick Wright'); iCi=isb('C/cities-of-the-plain-ciccar','Cities of the Plain; Ciccar'); iSi=isb('S/siddim-vale-of','Siddim, Vale of')
jNb=ej('nabonidus','Nabonidus','Laurentino Jose Afonso')

ne=f"""**Nehemiah** son of Hacaliah was the cupbearer of the Persian king Artaxerxes I who went to Judah as governor and rebuilt the wall of Jerusalem.{P("Nehemiah",1)}{iNe}

## In the Bible

The book opens with "The words of Nehemiah son of Hacaliah", when he was in Susa.{P("Nehemiah",1)} He asked the king to "send me to Judah, to the city of my fathers' tombs, that I may build it."«mt:Nehemiah 2:5» At Jerusalem he urged the leaders, "Come, and let us build the wall of Jerusalem".«mt:Nehemiah 2:17» The builders worked with one hand and held a weapon with the other.«mt:Nehemiah 4:17»

## Nehemiah in the reference work

R. Dick Wilson, in the International Standard Bible Encyclopedia, notes that everything known about Nehemiah from sources of his own time comes from the book that bears his name.{iNe} Of his family it is known only that his father was Hacaliah and that one brother was called Hanani.{iNe} Some have inferred that he was a priest or of the royal line; Wilson does not regard the arguments for royal or noble birth as proved.{iNe}

Wilson places the king's permission in 444 BC and takes the king to be Artaxerxes I, who reigned from 464 to 424 BC.{iNe} Nehemiah was opposed by Sanballat, governor of Samaria, and by others, some of them in Jerusalem itself.{iNe} Once the wall and gates were up he turned to reforms: officers, public reading of the Law, the Sabbath, support for the temple, and the settling of one in ten of the country people in the city, with Ezra assisting him.{iNe}

## His end

Nothing is known of when or where Nehemiah died. Wilson finds it certain that he was no longer governor by 407 BC, when an Aramaic letter from Elephantine shows another man in the office.{iNe}
"""

he=f"""**Hezekiah** son of Ahaz was the king of Judah who was on the throne when Sennacherib of Assyria invaded, and who prayed in the temple over the Assyrian king's letter.«mt:2 Kings 19:14»{iHe}{jHe}

## In the Bible

When Hezekiah heard the Assyrian demand, "he tore his clothes and covered himself with sackcloth and went into the house of Jehovah."«mt:2 Kings 19:1» Later he spread the messengers' letter before Jehovah and prayed,«mt:2 Kings 19:14»«mt:2 Kings 19:15» and that night the angel of Jehovah struck the Assyrian camp.«mt:2 Kings 19:35»

## His reforms and works

John Franklin Genung, in the International Standard Bible Encyclopedia, calls him one of the greatest kings of Judah and traces his reforms to the influence of Isaiah.{iHe} He broke down the high places and pillars, cut down the sacred groves, and broke up the bronze serpent that had come down from the time of Moses.{iHe} He also strengthened the walls and defenses of Jerusalem.{iHe}

The Encyclopaedia Judaica article by Oded and Sperling adds a political side to the reform: making the Jerusalem temple the only lawful place of worship would tie the people more closely to the house of David.{jHe} To secure the water supply, the king had the outlet of the Gihon spring closed and the water led by a tunnel to the pool of Siloam, a work to which the Siloam inscription bears witness.{jHe}

## The Assyrian crisis

Sennacherib's campaign of 701 BC is described both in the Bible and in Assyrian records, and Genung notes that the longest Assyrian account, on the Taylor Cylinder, in the main agrees with the biblical history or is at least not inconsistent with it.{iHe} Hezekiah had allied himself with Egypt, over the opposition of Isaiah.{jHe} Oded and Sperling caution that the exact course of the campaign has not been cleared up.{jHe}

## Where the works differ

Genung dates the reign from about 715 to about 690 BC.{iHe} The Judaica article sets out two starting points that the biblical figures allow, 727 or 726 BC and 715 or 714 BC, each with support.{jHe}
"""

ze=f"""**Zechariah** son of Berechiah was the prophet who, with Haggai, urged the returned exiles to finish the second temple, and whose book stands among the Twelve.{P("Zechariah",1)}{iZe}

## In the Bible

His call is dated to the second year of Darius, and opens with the appeal "Return to me".{P("Zechariah",1)} The book is known for the word to Zerubbabel, "Not by might, and not by power, but by my spirit",«mt:Zechariah 4:6» for the king who comes "lowly and riding on a donkey",«mt:Zechariah 9:9» for the one "whom they pierced",«mt:Zechariah 12:10» and for the command "Strike the shepherd, and the flock will be scattered".«mt:Zechariah 13:7» Matthew quotes the saying about the king and the donkey when Jesus enters Jerusalem.«mt:Matthew 21:5»

## The prophet in the reference work

George L. Robinson, in the International Standard Bible Encyclopedia, says that the grandfather, Iddo, seems to be the Iddo listed among the returning priests, which would make Zechariah a priest as well as a prophet.{iZe} The dates in the book run from the second to the fourth year of Darius, beginning in 520 BC.{iZe} The people had laid the foundations of the temple and then fallen into apathy; Haggai set them working, and Zechariah's chief task was to see the building through.{iZe}

## The book

The book falls into two parts, chapters 1 to 8 and chapters 9 to 14.{iZe} The first contains eight night visions meant to encourage the rebuilding.{iZe} Robinson calls the book unusually hard to interpret, noting that both Jewish and Christian expositors have admitted losing their way in it, and judges it the most messianic of the writings of the Old Testament.{iZe}

## The question of the second part

No one doubts that the first eight chapters are Zechariah's, but the last six have been assigned by some to the period before the exile and by others to a time as late as the third century BC.{iZe} Robinson rejects both. He concludes that they were written after the exile, shortly before the temple was completed in 516 BC, and probably by Zechariah himself.{iZe}
"""

so=f"""**Sodom and Gomorrah** were two of the cities of the plain near the Dead Sea, destroyed by fire from heaven in the time of Abraham and Lot, and a byword for wickedness and ruin ever after.«mt:Genesis 19:24»{iSo}

## In the Bible

Genesis says that "the men of Sodom were wicked".«mt:Genesis 13:13» Abraham pleaded for the city down to ten righteous people.«mt:Genesis 18:32» Then "Jehovah rained on Sodom and on Gomorrah sulfur and fire" and overthrew the cities and all the plain.«mt:Genesis 19:24»«mt:Genesis 19:25» Isaiah told Judah that without a few survivors it "would have been like Sodom".{P("Isaiah",1)}

## Where the cities stood

The International Standard Bible Encyclopedia counts five cities of the plain: Sodom, Gomorrah, Admah, Zeboiim and Zoar.{iCi} The traditional view puts them at the south end of the Dead Sea, where the salt mountain Jebel Usdum still preserves the name of Sodom and where medieval writers knew Zoar.{iCi} Others have argued for the north end, chiefly because that is the district that can be seen from the heights of Bethel, from which Abraham and Lot looked down.{iCi}

George Frederick Wright, in the article on Sodom, judges that the city was probably in a plain south of the Dead Sea that is now covered with water.{iSo} The article on the Vale of Siddim, where the kings of the cities fought, reports that opinion was returning to the southern site.{iSi}
"""

nb=f"""**Nabonidus** was the last king of Babylon, reigning from 556 to 539 BC, and the father of Belshazzar.{jNb}

## Nabonidus and the Bible

The book of Daniel speaks of Belshazzar the king and his great feast.«mt:Daniel 5:1» Belshazzar governed in Babylon as regent during his father's long absence.{jNb}

## His reign

The Encyclopaedia Judaica article by Afonso says that Nabonidus came from Haran and was a military commander in his sixties when he took the throne.{jNb} He restored temples, among them the ziggurat at Ur, and wished to rebuild the temple of the moon god at Haran.{jNb} In the third year of his reign he raised troops and marched into Arabia, took the oasis of Tema, and lived there for several years.{jNb} Why he stayed so long still puzzles historians; the most accepted explanation is that he meant to revive the old worship of the moon.{jNb}

## The fall of Babylon

In the autumn of 539 BC Cyrus of Persia invaded, with the approval of the Babylonian priesthoods.{jNb} Sippar surrendered without a battle, Nabonidus fled, and Babylon opened its gates; the king was later arrested.{jNb} His end is obscure, though Josephus says that the conqueror treated him humanely and settled him in Carmania.{jNb}

## The text from Qumran

Aramaic fragments found at Qumran have Nabonidus tell of a skin disease that held him for seven years at the oasis, until a Jewish soothsayer advised him to pray to the God of heaven.{jNb} Afonso takes the fragments to show what speculation the king's long absence aroused, and suggests that the story of Nebuchadnezzar's seven years in Daniel goes back to such talk about Nabonidus.{jNb}«mt:Daniel 4:33»
"""
pub([("nehemiah","Nehemiah","The governor who rebuilt Jerusalem's wall",ne,[]),("hezekiah","Hezekiah","The king of Judah in the Assyrian crisis",he,[]),("zechariah","Zechariah (the prophet)","The prophet of the rebuilding",ze,[]),("sodom-gomorrah","Sodom and Gomorrah","The overthrown cities of the plain",so,[]),("nabonidus","Nabonidus","The last king of Babylon",nb,[])])
