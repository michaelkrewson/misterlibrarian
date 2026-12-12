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

iT1=isb('T/temple-a1','Temple, A1','W. Shaw Caldecott and James Orr'); iT2=isb('T/temple-a2','Temple, A2','W. Shaw Caldecott and James Orr'); jTe=ej('temple','Temple')

t1=f"""**The First Temple** is the house of Jehovah that Solomon built in Jerusalem, which stood until the Babylonians burned it in 586 BC.«mt:1 Kings 6:1»{iT1}{jTe}

## In the Bible

Solomon began it in the fourth year of his reign«mt:1 Kings 6:1» and finished it after seven years.«mt:1 Kings 6:38» Its length was sixty cubits, its width twenty and its height thirty.«mt:1 Kings 6:2» The inner sanctuary, a cube of twenty cubits, held the ark of the covenant.«mt:1 Kings 6:19»«mt:1 Kings 6:20» Two pillars at the porch were named Jachin and Boaz.«mt:1 Kings 7:21» At the dedication a cloud filled the house,«mt:1 Kings 8:10»«mt:1 Kings 8:11» and Solomon asked, "But will God indeed dwell on the earth? Look, heaven and the heaven of heavens cannot contain you".«mt:1 Kings 8:27»

## The building

At about 18 inches to the cubit, the interior measured roughly 90 by 30 by 45 feet, twice the length and breadth of the tabernacle and three times its height.{iT1}

## The site

The threshing floor of Araunah the Jebusite, where David had built an altar, was chosen for it.{jTe} The Encyclopaedia Judaica explains that Jerusalem, newly conquered and on the line between Judah and Benjamin, belonged to no one tribe and so could satisfy the claims of all.{jTe} It stresses too that God was not held to dwell there as in a foreign shrine: the Temple was where he chose to have his presence rest, to turn people's hearts to him.{jTe}

## The end

Nebuchadnezzar carried off treasures of the Temple, and in 586 BC, after an eighteen-month siege, the Babylonians destroyed both the city and the building.{iT1} They burned it to the ground after stripping it of its bronze and precious vessels.{jTe}
"""

t2=f"""**The Second Temple** is the house built in Jerusalem after the return from Babylon, enlarged and rebuilt by Herod, and destroyed by the Romans in AD 70.{jTe}{iT2}

## In the Bible

Cyrus of Persia proclaimed that Jehovah had appointed him to build him a house in Jerusalem, and invited the exiles to go up and build it.{P("Ezra",1)} Haggai asked those who remembered the first house whether the new one was not "as nothing in your eyes",«mt:Haggai 2:3» and promised: "Greater shall be the latter glory of this house than the former".«mt:Haggai 2:9»

In the Gospels it had been under building for forty-six years.«mt:John 2:20» A disciple marveled at its great stones, and Jesus answered that not one would be left upon another.«mt:Mark 13:1»«mt:Mark 13:2» At his death the curtain of the sanctuary was torn in two.«mt:Matthew 27:51»

## Zerubbabel's house

The returned exiles first set up the altar and then began the house.{jTe} Opposition from their neighbors stopped the work until the second year of Darius, when the prophets Haggai and Zechariah stirred up the builders, and it was finished about 515 BC.{jTe}{iT2} In later centuries it was desecrated by Antiochus and cleansed again under Judas Maccabeus, and when the Roman general Pompey conquered Jerusalem he entered the Holy of Holies, though he left everything undisturbed.{jTe}

## Herod's rebuilding

Herod undertook a far grander temple, gathering the materials before the old one was taken down, and training a thousand priests as masons and carpenters for the inner parts.{iT2}{jTe} Work began about 20 BC; the sanctuary itself took a year and a half and the courts eight years, with building continuing long after.{iT2} Josephus compared the white marble building to a snow-covered mountain.{iT2} Around it lay courts of the priests, of Israel and of the women, and outside them the court of the Gentiles.{iT2}

## The destruction

In the war with Rome John of Giscala fortified himself in the Temple.{jTe} In AD 70 it went up in flames; Josephus dates the disaster to the tenth of the month Av, the Talmud to the ninth.{jTe} Some of its vessels were saved and are shown on the arch of Titus at Rome.{jTe}
"""

iQ=isb('E/ecclesiastes-the-preacher','Ecclesiastes, the Preacher','Willis J. Beecher'); jQ=ej('ecclesiastes','Ecclesiastes','H. L. Ginsberg and Michael V. Fox')
qo=f"""**Qoheleth** (also Qohelet) is the speaker of the book of Ecclesiastes, who calls himself "son of David, king in Jerusalem".{P("Ecclesiastes",1)}{jQ}

## In the Bible

"Vapor of vapors, said Qohelet; vapor of vapors, all of it is vapor."{P("Ecclesiastes",1)} He says that he was king over Israel in Jerusalem,{P("Ecclesiastes",1)} and tells of building houses and planting vineyards.«mt:Ecclesiastes 2:4» The closing lines speak about him: besides being wise, "he also taught the people knowledge; and he weighed, and searched out, and set in order many proverbs."«mt:Ecclesiastes 12:9»

## The name

Qoheleth is not a proper name. The Encyclopaedia Judaica explains it as something like one who acts in an assembly, or who teaches the public; the Greek *Ecclesiastes* renders it as a member of an assembly.{jQ}

## Is he Solomon?

He never calls himself Solomon, though he describes himself in terms that suggest Solomon, and tradition identified the two.{jQ} The Judaica article holds that the language and content rule out Solomon as the author, pointing to Persian and Aramaic words and to signs of Greek thought.{jQ} It notes that Qoheleth may be a fictional figure, the author's mouthpiece.{jQ} Willis J. Beecher, in the International Standard Bible Encyclopedia, likewise holds that the speaking king is a character into whose mouth the author puts what he wishes to say, and that the author need not be that king.{iQ}

## His thought

The speaker examines toil, wisdom and pleasure to find what is good for people to do in their few days, and finds much of it senseless; he also urges his hearers to seize life's good things while death is still ahead of them.{jQ} Near its very end the book says: "fear God, and keep his commandments; for this is the whole of man."«mt:Ecclesiastes 12:13»
"""

E=[("first-temple","The First Temple","Solomon's house in Jerusalem, from its building to the Babylonian destruction.",t1,[]),
("second-temple","The Second Temple","The temple of the return, rebuilt by Herod and destroyed in AD 70.",t2,[]),
("qoheleth","Qoheleth","The speaker of Ecclesiastes: a title, a king's voice and a question of authorship.",qo,[])]
pub(E)
