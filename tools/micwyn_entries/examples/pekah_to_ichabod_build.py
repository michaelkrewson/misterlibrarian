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

ejP=cite('Encyclopaedia Judaica, "Pekah" (B. Oded)',EJ+'pekah')
ejS=cite('Encyclopaedia Judaica, "Shishak" (I. Grumach)',EJ+'shishak')
ejN=cite('Encyclopaedia Judaica, "Nimrod" (N. M. Sarna)',EJ+'nimrod')
ejNa=cite('Encyclopaedia Judaica, "Nimrod", section "In the Aggadah"',EJ+'nimrod')
ejSh=cite('Encyclopaedia Judaica, "Shinar" (M. Lichtenstein)',EJ+'shinar')
isI=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Ichabod" (H. Wallace)','https://www.internationalstandardbible.com/I/ichabod.html')
D1=P("Daniel",1)

pek=f"""**Pekah** son of Remaliah was a king of Israel in the eighth century BC.{ejP}«mt:Isaiah 7:1»

[[picture 1]]

## Seizing the throne

He was a high officer, apparently an army commander, of King Pekahiah, and with fifty men of Gilead he killed his master in Samaria and reigned in his place. Bustanay Oded judges that the twenty years the Bible gives his reign can hardly be accepted as they stand, and some scholars think that he first ruled in Gilead while other kings reigned in Samaria.{ejP}

## War on Judah

With Rezin king of Aram, the stronger partner, he went up against Jerusalem in the days of Ahaz but could not make war against it. Their aim was to set up "the son of Tabeel" as king there.«mt:Isaiah 7:1»«mt:Isaiah 7:6»{ejP} Most commentators think that they were trying to force Ahaz into an alliance against Assyria.{ejP}

## Assyria and his fall

In 733 BC the Assyrians under Tiglath-pileser III besieged Damascus and took northern Transjordan, Gilead and Galilee, deporting their people. Hoshea son of Elah then conspired against Pekah and took the throne, in 732 BC at the latest. Samaria fell about ten years later.{ejP}
"""

shi=f"""**Shishak** is the biblical name of Sheshonq, a king of Egypt who founded its twenty-second dynasty and invaded Palestine in the tenth century BC.{ejS}

[[picture 1]]

## Jeroboam's refuge

When Solomon sought to kill Jeroboam, Jeroboam fled to Shishak and stayed in Egypt until Solomon died.«mt:1 Kings 11:40»

## Against Jerusalem

In the fifth year of Rehoboam, Shishak came up against Jerusalem and took the treasures of the temple and of the royal house, including the gold shields Solomon had made.«mt:1 Kings 14:25»«mt:1 Kings 14:26» The Encyclopaedia Judaica describes it as a ransom that Rehoboam was made to pay from the temple treasury, with Jerusalem and Judah left untouched.{ejS}

## The Karnak relief

A relief at Karnak lists the cities he conquered. His main effort was directed against the north: places such as Gezer, Gibeon and Megiddo suffered, and part of a monument bearing his name was found at Megiddo.{ejS}
"""

nim=f"""**Nimrod**, a son of Cush, is described in Genesis as the first to become a mighty man.«mt:Genesis 10:8»

[[picture 1]]

## In Genesis

He was "a mighty hunter before Jehovah," and the phrase became a saying. His kingdom began with Babel, Erech, Accad and Calneh in the land of Shinar, and from there he went out to Assyria and built Nineveh and Calah.«mt:Genesis 10:9»«mt:Genesis 10:10»«mt:Genesis 10:11»«mt:Genesis 10:12»

## Who was he?

The origin of the name is uncertain, and so is any identification with a figure of history. E. A. Speiser connected him with Tukulti-Ninurta I, the first Mesopotamian ruler to join Babylon and Assyria effectively under one authority. The notice in Genesis suggests that a widely known story about him once existed.{ejN}

## Legend

In rabbinic tradition he became the very type of rebellion against God, the builder of the Tower of Babel, and the persecutor who had Abraham thrown into a furnace.{ejNa}
"""

shn=f"""**Shinar** is a name for Mesopotamia, the land once called Sumer and Akkad.{ejSh}

[[picture 1]]

## In the Bible

Nimrod's kingdom began there, with Babel among its cities.«mt:Genesis 10:10» People journeying from the east found a plain in the land of Shinar and settled there.«mt:Genesis 11:2» To Shinar Nebuchadnezzar took vessels from the house of God.{D1}

## The name

The old Greek translation sometimes renders it as Babylonia. Its origin has been connected in various ways with the name Sumer, and similar forms appear in the Amarna letters and in Egyptian records.{ejSh}
"""

ich=f"""**Ichabod** was the son of Phinehas and grandson of the priest Eli, born when the ark of God had been captured.«mt:1 Samuel 4:19»«mt:1 Samuel 4:21»

## Birth

News came that Israel had fled, that Phinehas and his brother Hophni were dead and the ark taken, and Eli fell and died. The wife of Phinehas, hearing it, went into labor and died after bearing a son.«mt:1 Samuel 4:17»«mt:1 Samuel 4:18»«mt:1 Samuel 4:19»«mt:1 Samuel 4:20»

## The name

She called the boy Ichabod, saying, "The glory has gone into exile from Israel."«mt:1 Samuel 4:21» Henry Wallace gives the meaning of the name as "inglorious," and notes that he is important as a symbol, though little is recorded of him as a person.{isI}

## Family

He had a brother, Ahitub, whose son Ahijah was with Saul, carrying an ephod.«mt:1 Samuel 14:3»{isI}
"""

pub([("pekah","Pekah","A king of Israel",pek,[("Tiglath-Pileser III relief","A relief from the palace of Tiglath-pileser III.")]),
("shishak","Shishak","The Egyptian king who came against Jerusalem",shi,[("Shoshenq I Karnak relief Bubastite portal","A relief at Karnak.")]),
("nimrod","Nimrod (son of Cush)","The mighty hunter",nim,[("Nimrod mighty hunter engraving","Nimrod the hunter.")]),
("shinar","Shinar","A name for Mesopotamia",shn,[("Uruk archaeological site ruins photograph","Ruins at Uruk, the biblical Erech.")]),
("ichabod","Ichabod","The child named for lost glory",ich,[])])
