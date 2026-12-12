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
iSa=isb('S/salem-%281%29','Salem (1)','T. G. Pinches')
iSh=isb('S/shemaiah','Shemaiah','Horace J. Wolf')
iDi=isb('D/dionysius','Dionysius','J. E. Harry')
iVj=isb('J/jehoshaphat-valley-of','Jehoshaphat, Valley of','E. W. G. Masterman'); iGi=isb('G/gihon-%282%29','Gihon (2)','E. W. G. Masterman')

sa=f"""**Salem** was the city of Melchizedek, the king and priest who met Abram, and is generally identified with Jerusalem.«mt:Genesis 14:18»{iSa}

## In the Bible

"And Melchizedek king of Salem brought out bread and wine; he was priest of God Most High."«mt:Genesis 14:18» Hebrews explains his title "king of Salem" as "king of peace".«mt:Hebrews 7:2»

## Salem in the reference work

The International Standard Bible Encyclopedia article by Pinches says that the city lay, to all appearance, near the Vale of Shaveh, and that the general opinion among the Jews, stated by Josephus, was that it was Jerusalem.{iSa} The Targums and early Christians accepted the identification, while the Samaritans always identified it with Salim, east of Nablus; Pinches judges the Jewish and Christian tradition more likely right, supported as it is by Psalm 76:2.{iSa}

Pinches finds the evidence of the Amarna letters, which mention the land of Urusalim, apparently negative on the point, and notes that the Assyrian form of the name in Sennacherib's inscriptions treats it as a single word.{iSa}
"""

sh=f"""**Shemaiah** was the man of God who told Rehoboam not to make war on the northern tribes, and was obeyed.«mt:1 Kings 12:22»{iSh}

## In the Bible

"And the word of God came to Shemaiah the man of God",«mt:1 Kings 12:22» telling Rehoboam and Judah: "You shall not go up or fight against your brothers the children of Israel; return each man to his house, for this thing is from me."«mt:1 Kings 12:24» "And they listened to the word of Jehovah, and turned back to go".«mt:1 Kings 12:24»

## Shemaiah in the reference work

The International Standard Bible Encyclopedia article by Wolf lists him first of the many bearers of the name, a prophet who, with Ahijah, protested against Rehoboam's intended war and declared that the rebellion had divine sanction.{iSh} Wolf notes that a second Greek account knows nothing of Ahijah here and has Shemaiah tear a garment and give ten parts to Jeroboam, but says that version is not taken very seriously because of its many inconsistencies.{iSh} Shemaiah also prophesied at Shishak's invasion, that because the princes had humbled themselves God's anger would not be poured out on Jerusalem through Shishak (2 Chronicles 12:5-7), and is named as the author of a history of Rehoboam (2 Chronicles 12:15).{iSh}
"""

di=f"""**Dionysius the Areopagite** was an Athenian who believed after Paul spoke before the Areopagus.«mt:Acts 17:34»{iDi}

## In the Bible

"But some men joined him and believed, among whom were also Dionysius the Areopagite and a woman named Damaris, and others with them."«mt:Acts 17:34» This is the only mention of him.

## Dionysius in the reference work

The International Standard Bible Encyclopedia article by Harry calls him one of the few Athenians converted by Paul and says nothing more is known of him.{iDi} Later accounts make him the first bishop of the church at Athens, or a martyr there under Domitian, or have him go to Rome and on to Paris, where he was beheaded on Montmartre.{iDi} Harry adds that the mystical writings that circulated in the Middle Ages under the name of Dionysius are judged by the best authorities to be forgeries dating from no earlier than the fifth century.{iDi}
"""

vj=f"""**The Valley of Jehoshaphat** is the place where, in the book of Joel, Jehovah gathers the nations to judge them.«mt:Joel 3:2»{iVj}

## In the Bible

"I will gather all the nations and bring them down to the valley of Jehoshaphat".«mt:Joel 3:2» "Let the nations be stirred up and come up to the valley of Jehoshaphat; for there I will sit to judge all the nations round about."«mt:Joel 3:12» The place is also called "the valley of decision".«mt:Joel 3:14»

## The Valley of Jehoshaphat in the reference work

The International Standard Bible Encyclopedia article by Masterman says the name means that Jehovah judges, and finds it improbable that this is the valley of Beracah, where King Jehoshaphat won a great victory.{iVj} Since the fourth century the Kidron valley has carried the name; the tradition is now strongest among Muslims, and pious Jews wish to be buried on its slopes.{iVj}

Masterman sees not the slightest reason to think the Kidron is the spot Joel meant, noting that it is a ravine and not a broad valley, and suggests that the prophet may have had only an ideal place in mind.{iVj} The article also suspects a link between the traditional name and a village called Shaphat near the head of the valley.{iVj}
"""

gi=f"""**The Gihon spring** is the spring of Jerusalem, on the east side below the temple area, where Solomon was made king.«mt:1 Kings 1:38»{iGi}

## In the Bible

David told his men to mount Solomon on the king's mule "and bring him down to Gihon".{P("1 Kings",1)} Zadok, Nathan and the others did so,{P("1 Kings",1)} and the report reached Adonijah that they "have come up from there rejoicing, and the city is in an uproar".{P("1 Kings",1)}

## The Gihon spring in the reference work

The International Standard Bible Encyclopedia article by Masterman identifies it beyond doubt with the spring called the Virgin's Fount, in the Kidron valley on the east side of Ophel, and calls it the one true spring of Jerusalem and the original attraction of the site for the early settlers.{iGi} It is intermittent, bursting up at intervals, which may account for the name and for its sacred character.{iGi}

Masterman describes a descent of some thirty steps to the water, made necessary by the rubbish that now fills the valley, and the aqueduct of Hezekiah, now the Siloam tunnel, that leads the water to the pool of Siloam, its first part older than Hezekiah.{iGi} The number of rock cuttings, walls and channels about the spring shows the importance it had to the earliest inhabitants.{iGi}
"""
pub([("salem","Salem (city of Melchizedek)","The city of Melchizedek",sa,[]),("shemaiah","Shemaiah the man of God","The prophet who stopped Rehoboam's war",sh,[]),("dionysius-areopagite","Dionysius the Areopagite","An Athenian convert of Paul",di,[]),("valley-of-jehoshaphat","Valley of Jehoshaphat","Joel's place of judgment",vj,[]),("gihon-spring","Gihon Spring","The spring of Jerusalem where Solomon was made king",gi,[])])
