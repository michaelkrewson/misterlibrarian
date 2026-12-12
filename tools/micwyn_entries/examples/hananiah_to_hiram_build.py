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
iHa=isb('H/hananiah','Hananiah','J. J. Reeve'); iJa=isb('J/jason-%282%29','Jason (2)','S. F. Hunter'); iHi=isb('H/hiram','Hiram','Jesse L. Cotton'); iHu=isb('H/huram','Huram')

hn=f"""**Hananiah son of Azzur** was a prophet from Gibeon who contradicted Jeremiah in the temple and broke the yoke-bar Jeremiah wore.«mt:Jeremiah 28:1»{iHa}

## In the Bible

In the fourth year of Zedekiah, "Hananiah son of Azzur the prophet, who was from Gibeon, said to me in the house of Jehovah, in the sight of the priests and all the people".«mt:Jeremiah 28:1» Then "the prophet Hananiah took the bar from off the neck of the prophet Jeremiah, and broke it."«mt:Jeremiah 28:10» Hananiah was then told: "This year you will die, because you have spoken rebellion against Jehovah."«mt:Jeremiah 28:16»

## Hananiah in the reference work

The International Standard Bible Encyclopedia article by Reeve lists fourteen men of the name, and calls the sixth a false prophet of Gibeon, son of Azzur, who opposed Jeremiah by predicting that the yoke of Babylon would be broken within two years and the king, the people and the temple vessels brought back.{iHa} Reeve says Jeremiah answered that the prophets of the past had prophesied evil and their words came true, so the prophet of good must wait for fulfillment before being accredited, and that after Hananiah broke the yoke Jeremiah received a message that the wooden bar would be replaced by a bar of metal.{iHa} Reeve adds that Hananiah was told he would die in that year (Jeremiah 28:1-17).{iHa}
"""

ja=f"""**Jason** was the man at Thessalonica in whose house Paul and Silas were staying, and whom the mob dragged before the city authorities.«mt:Acts 17:5»{iJa}

## In the Bible

The Jews became jealous, formed a mob, and "standing over the house of Jason, they were seeking to bring them out to the people".«mt:Acts 17:5» The charge was that "Jason has taken in" men acting against the decrees of Caesar.«mt:Acts 17:7» In the end, "after taking security from Jason and the rest, they released them."«mt:Acts 17:9» A Jason is also among those who send greetings in Romans: "Timothy, my fellow worker, greets you, and so do Lucius, Jason, and Sosipater, my relatives."«mt:Romans 16:21»

## Jason in the reference work

The International Standard Bible Encyclopedia article on this Jason, by Hunter, begins by saying the name was a Greek name assumed by Jews who bore the Hebrew name Joshua, and describes Jason as Paul's host at Thessalonica who, with other brethren, was handled severely by the mob and dragged before the politarchs on a charge of treason for receiving those who said there is another king, Jesus.{iJa} Hunter says the magistrates, troubled, took security, and records two explanations: that Conybeare and Howson take it as money deposited against any attempt on the supremacy of Rome, and that Ramsay takes it as security to keep Paul from returning, to which Paul refers in 1 Thessalonians 2:18.{iJa} Hunter concludes that the immediate departure of Paul and Silas seems to show the security was given that the strangers would leave and stay away.{iJa} Hunter judges the Jason of Romans 16:21 to be probably the same man, and takes the word relative to mean a Jew.{iJa}
"""

hi=f"""**Hiram the bronze-worker** was the craftsman whom Solomon sent for from Tyre to do the bronze work of the temple.«mt:1 Kings 7:13»{iHi}

## In the Bible

"King Solomon sent and took Hiram from Tyre."«mt:1 Kings 7:13» He "was the son of a widow woman, of the tribe of Naphtali, and his father was a man of Tyre, a worker in bronze".«mt:1 Kings 7:14»

## Hiram in the reference work

The International Standard Bible Encyclopedia article by Cotton explains that the form of the name varies, Hiram in Samuel and Kings with Hirom in some margins, and Huram uniformly in Chronicles, and treats first the king of Tyre who was on friendly terms with David and Solomon.{iHi} Cotton then describes the second Hiram as a skillful worker in brass and other materials, whom Solomon obtained from the king of Tyre for the temple, whose father was a brass-worker of Tyre and whose mother was of the tribe of Naphtali (1 Kings 7:14), though 2 Chronicles 2:14 describes her differently.{iHi} The article on Huram (unsigned) adds that this Tyrian artisan is called Huram in 2 Chronicles 2:13 and 4:11 and 4:16 and Hiram elsewhere.{iHu}
"""

pub([("hananiah-prophet","Hananiah son of Azzur","The prophet of Gibeon who broke Jeremiah's yoke-bar",hn,[]),
("jason","Jason of Thessalonica","Paul's host, dragged before the city authorities",ja,[]),
("hiram-bronze-worker","Hiram the bronze-worker","The craftsman Solomon fetched from Tyre for the temple",hi,[])])
