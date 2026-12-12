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

iEg=isb('E/egypt','Egypt','W. M. Flinders Petrie')
eg=f"""**Egypt** is the land of the lower Nile, in Hebrew *Mitsrayim*, Israel's great neighbor to the southwest and the scene of the Exodus.«mt:Exodus 20:2»{iEg}

## In the Bible

Abram went down to Egypt in a famine.«mt:Genesis 12:10» Joseph was set "over all the land of Egypt",«mt:Genesis 41:41» and Jacob and his family followed him there.«mt:Genesis 46:6» A new king "who did not know Joseph" put Israel to forced labor on the store-cities Pithom and Raamses.{P("Exodus",1)} The deliverance that followed became the ground of the commandments: "I am Jehovah your God, who brought you out of the land of Egypt, out of a house of slaves."«mt:Exodus 20:2» Israel was also told to love the stranger, "for you were strangers in the land of Egypt".«mt:Deuteronomy 10:19»

Solomon married Pharaoh's daughter,«mt:1 Kings 3:1» and in the fifth year of Rehoboam Shishak king of Egypt came up against Jerusalem.«mt:1 Kings 14:25» In the New Testament Joseph took the child Jesus and his mother there to escape Herod.«mt:Matthew 2:13»«mt:Matthew 2:14»

## Name and land

W. M. Flinders Petrie, in the International Standard Bible Encyclopedia, says that the Hebrew name is usually taken to be a dual, meaning *the two lands*, which is what the Egyptians called their country, though some have denied it.{iEg} The Nile is what makes life possible there; without it, Petrie writes, the country would be only a corner of the Sahara.{iEg}

## Connections with Israel

Petrie holds that nothing in the story of Joseph is at all improbable from what is known of Egyptian history and civilization.{iEg} Petrie takes the store-cities to have been frontier defenses built by Rameses II, places the Exodus about 1220 BC, and notes that an inscription of Merenptah speaks of triumphing over Israelites in Palestine.{iEg} Petrie also matches the list of places in Judah carved at Karnak with the invasion by Shishak.{iEg}
"""

iJ1=isb('J/jerusalem-1','Jerusalem, 1'); iJ2=isb('J/jerusalem-2','Jerusalem, 2'); jJe=ej('jerusalem','Jerusalem'); iJ4=isb('J/jerusalem-4','Jerusalem, 4','E. W. G. Masterman')
je=f"""**Jerusalem** is the city in the hill country of Judah that David made his capital, where Solomon built the temple, and near which Jesus was put to death.«mt:2 Samuel 5:7»

## In the Bible

A king of Salem, Melchizedek, "priest of God Most High", met Abram with bread and wine.«mt:Genesis 14:18» The Jebusites held the city when the tribes settled the land.«mt:Joshua 15:63» David took it: "David captured the stronghold of Zion — that is, the city of David."«mt:2 Samuel 5:7» Solomon brought the ark up into his new temple,«mt:1 Kings 8:1» and Jehovah calls it "the city that I have chosen for myself to put my name there".«mt:1 Kings 11:36»

Jesus called it "the city of the great King",«mt:Matthew 5:35» lamented over it,«mt:Luke 13:34» and wept as he foretold its siege and leveling.«mt:Luke 19:41»«mt:Luke 19:43»«mt:Luke 19:44» After the resurrection his followers were to be witnesses first in Jerusalem and then ever farther from it.{P("Acts",1)}

## Name

The International Standard Bible Encyclopedia reports that the earliest mention is in the Amarna letters, in the form *Uru-salim*, and that the oldest biblical form is *Yerushalem*, shortened in one psalm to Salem.{iJ1} The Encyclopaedia Judaica says that the city is named still earlier, in Egyptian execration texts of the twentieth and nineteenth centuries BC.{jJe}

## Site

It stands high, almost on the watershed of the central range, with higher ground around it on all sides, and its ancient water came chiefly from the spring of Gihon.{iJ1}{jJe} The Jebusite stronghold, afterwards the City of David, lay on the southeastern hill near that spring, and the temple stood on the summit to the north of it.{iJ2}

## History

The Judaica traces settlement near the spring to the Early Bronze Age.{jJe} In David's day taking a Jebusite town that lay outside the tribal territories gave him a capital that could not provoke tribal jealousy.{jJe} The Babylonians destroyed the city in 587 or 586 BC; the exiles were allowed back under Cyrus, the Second Temple was finished about 515, and Nehemiah rebuilt the walls from 445.{jJe} In AD 70 the Romans under Titus besieged the city; E. W. G. Masterman, in the International Standard Bible Encyclopedia, puts the siege at 134 days, while its defenders were divided by their own feuds.{iJ4}
"""

iT1=isb('T/temple-a1','Temple, A1','W. Shaw Caldecott and James Orr'); iT2=isb('T/temple-a2','Temple, A2','W. Shaw Caldecott and James Orr'); jTe=ej('temple','Temple')
E=[("egypt","Egypt","The land of the Nile: Israel's house of slaves, refuge and neighbor.",eg,[]),
("jerusalem","Jerusalem","David's capital, the city of the temple and of the death and resurrection of Jesus.",je,[])]
pub(E)
