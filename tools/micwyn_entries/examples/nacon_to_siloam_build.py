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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
jSl=ej('shiloah-siloam','Shiloah, Siloam','Michael Avi-Yonah and Shimon Gibson')
iNa=isb('N/nacon-the-threshing-floor-of','Nacon, the Threshing Floor of','E. W. G. Masterman'); iNy=isb('N/nymphas','Nymphas','John Rutherfurd'); iPi=isb('P/pirathon-pirathonite','Pirathon; Pirathonite','W. Ewing'); iSi=isb('S/siddim-vale-of','Siddim, Vale of','George Frederick Wright'); iSl=isb('S/siloam-siloah-shelah-shiloah','Siloam; Siloah; Shelah; Shiloah','E. W. G. Masterman')

na=f"""**Nacon**, in the phrase "the threshing floor of Nacon", was the place where Uzzah was struck as the ark was carried to Jerusalem.«mt:2 Samuel 6:6»{iNa}

## In the Bible

The procession "came as far as the threshing floor of Nacon; and Uzzah put out his hand to the ark of God and took hold of it, for the oxen let it slip."«mt:2 Samuel 6:6» David "called that place Perez-uzzah, to this day."«mt:2 Samuel 6:8»

## Nacon in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, notes that the parallel passage in 1 Chronicles 13:9 reads Chidon, as does Josephus in the form Cheidon, that the word is translated as an adverb elsewhere in Samuel, and that it is uncertain whether it is a place-name at all. Masterman says no identification of Nacon or Chidon has succeeded and suggests that both may be personal names.{iNa}
"""

ny=f"""**Nympha** was a believer at Laodicea whom Paul greets together with the congregation that met at her house.«mt:Colossians 4:15»{iNy}

## In the Bible

Paul writes, "Greet the brothers in Laodicea, and Nympha and the congregation at her house."«mt:Colossians 4:15»

## Nympha in the reference work

John Rutherfurd, in the International Standard Bible Encyclopedia, writes the name Nymphas and notes that editors such as Westcott and Hort read Nympha, a woman. Rutherfurd says the person was of outstanding worth in the Laodicean church, having granted the use of a dwelling for its weekly meetings, and infers some means from the room needed, since the church was large and influential, as Revelation 3:17 suggests. Rutherfurd adds that nothing more is known, this being the only passage naming the person.{iNy}
"""

pi=f"""**Pirathon** was a town in the land of Ephraim, the home and burial place of the judge Abdon, and the home of Benaiah, one of David's mighty men.«mt:Judges 12:15»{iPi}

## In the Bible

"Abdon son of Hillel the Pirathonite died and was buried in Pirathon, in the land of Ephraim, in the hill country of the Amalekites."«mt:Judges 12:15» David's mighty men include "Benaiah a Pirathonite".«mt:2 Samuel 23:30»

## Pirathon in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, suggests that the Amalekite name may have clung to a district once held by the Amalekites, and identifies Pirathon probably with Fer'ata, about six miles southwest of Nablus, with Fir'on, fifteen miles west of Nablus, as a possible rival. Ewing reports G. A. Smith's proposal of the head of Wady Far'ah, Moore's thought that it may have lain in Benjamin, and the possibility that it is the Pharathon fortified by Bacchides (1 Maccabees 9:50).{iPi}
"""

si=f"""**The Valley of Siddim** was the battlefield of Chedorlaomer and the kings of the plain, identified in the text with the Salt Sea.«mt:Genesis 14:3»{iSi}

## In the Bible

"All these joined forces at the Valley of Siddim (that is, the Salt Sea)."«mt:Genesis 14:3» The text adds that "the Valley of Siddim was pit after pit of tar".«mt:Genesis 14:10»

## Valley of Siddim in the reference work

George Frederick Wright, in the International Standard Bible Encyclopedia, sets out two views: the traditional one, that the valley lay at the south end of the Dead Sea, and a later view, held in Wright's time by some authorities, that it lay at the north end near Jericho, argued from the views of the plain in the stories of Lot and of Moses on Pisgah. Wright says the tendency is to return to the traditional view, on the strength of the name of Jebel Usdum, the salt mountain, which still echoes the name of Sodom, and of Zoar near the mouth of Wady Kerak, always counted a Moabite city. Wright adds that the south end is shallow, with a ford at low water, while the north end is some 1,300 feet deep, and suggests that the Dead Sea may have risen since Abraham's time so that shoal water now covers much of the valley.{iSi}
"""

sl=f"""**Siloam** was a pool in Jerusalem where Jesus sent a blind man to wash, and the name of the waters brought from the Gihon spring.«mt:John 9:7»{iSl}

## In the Bible

Jesus tells the man to "wash in the pool of Siloam".«mt:John 9:7» Jesus also speaks of "those eighteen on whom the tower in Siloam fell and killed them".«mt:Luke 13:4» The International Standard Bible Encyclopedia cites Isaiah 8:6 for the waters of the Shiloah and 2 Kings 20:20 for Hezekiah's conduit.

## Siloam in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the name as meaning sent, or conducted, and says the modern village of Silwan lies along the Kidron valley, opposite the Virgin's Fount, the ancient Gihon. Masterman describes Hezekiah's winding tunnel, about 1,700 feet long, and the great rock-cut pool excavated by Bliss, about 71 by 75 feet with an arcade around it, which may in part be Hezekiah's work and was probably in its Herodian form at the time of the healing in John 9. Masterman identifies it probably with the Pool of Shelah of Nehemiah 3:15, and describes the tunnel inscription found in 1880, six lines of archaic Hebrew telling how the two parties of diggers met, which Masterman counts the earliest known Hebrew inscription of any length. Masterman calls it a workmen's graffito with no king's name or date and says the character of its Hebrew, matched by the Samaria ostraca dated to the time of Ahab, supports the view that Hezekiah's workmen made it.{iSl}

## Where the works differ

The Encyclopaedia Judaica (Michael Avi-Yonah and Shimon Gibson) gives the name as probably from a root meaning to send forth and says that the pool of Shelah (Nehemiah 3:15) is the pool formed by the overflow of Hezekiah's tunnel, though archaeology shows an older open channel from the Middle Bronze Age already carried the Gihon's water along the Kidron slope. It adds that the 2004 excavations by Reich and Shukrun uncovered the pool of Second Temple times, apparently trapezoidal and stepped on at least three sides, built in its present form probably in the late first century BCE or the first century CE. Masterman, writing earlier, describes the pool Bliss excavated and thinks it may in part be Hezekiah's work.{iSl}{jSl}
"""
pub([("nacon","Nacon","Threshing floor where Uzzah died",na,[]),("nympha","Nympha","Believer at Laodicea with a church in her house",ny,[]),("pirathon","Pirathon","Ephraimite home of Abdon and Benaiah",pi,[]),("siddim","Valley of Siddim","Battlefield of the kings of the plain",si,[]),("siloam","Siloam","Pool fed from the Gihon spring",sl,[])])
