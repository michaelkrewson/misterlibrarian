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
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')



iMg=isb('M/magadan','Magadan','W. Ewing')
dal=f"""**Dalmanutha** is the district to which Jesus came by boat after feeding the four thousand.«mt:Mark 8:10» The name has no certain site.{iMg}

## In the Gospels

After the crowd had eaten and been sent away, Jesus "immediately" got into the boat with his disciples "and came into the district of Dalmanutha".«mt:Mark 8:10» There the Pharisees came out to argue with him, asking for a sign from heaven, and he got into the boat again and crossed to the other side.«mt:Mark 8:11»«mt:Mark 8:13»

Matthew tells the same sequence, but there Jesus comes to the region of Magadan.«mt:Matthew 15:39» Some manuscripts read Magdala for Magadan; W. Ewing says that reading is unsupported.{iMg}

## Where it was

Ewing infers from the two Gospels that the borders of Magadan and the parts of Dalmanutha lay next to each other, perhaps on the western shore of the Sea of Galilee, and Ewing looks for both somewhere south of the Plain of Gennesaret at the foot of the western hills.{iMg} Ewing reports a statement that a cave in the steep slopes there bore the name Teliman or Talmanutha; if that is true, it points to a site near Ain el-Fuliyeh.{iMg} Magadan might then be el-Mejdel, a village at the southwest corner of the plain, commonly identified with Magdala, the home of Mary Magdalene, an identification made, Ewing says, without any evidence, though made more probable by the frequent interchange of the letters *l* and *n*.{iMg}
"""

iJb=isb('J/jeroboam','Jeroboam','S. K. Mosiman'); jZe=ej('zeredah','Zeredah','M. Avi-Yonah')
zer=f"""**Zeredah** was the home town of Jeroboam son of Nebat, the first king of the northern kingdom of Israel.«mt:1 Kings 11:26»{jZe}

## In the Bible

Jeroboam is introduced as "an Ephraimite of Zeredah", a servant of Solomon whose mother Zeruah was a widow, who "lifted his hand against the king".«mt:1 Kings 11:26» Solomon had appointed him "over all the burden of the house of Joseph".«mt:1 Kings 11:28» When Solomon sought to kill him he fled to Egypt and stayed there until the king's death.«mt:1 Kings 11:40» S. K. Mosiman writes that on hearing of that death Jeroboam came back and took up residence in Zeredah, his native town in the hill country of Ephraim, a detail Mosiman draws from the Greek translation.{iJb}

## The site

Michael Avi-Yonah gives the accepted identification as Deir Ghassana, about 16 miles northeast of Lydda, where the name of the village spring preserves the old one.{jZe} The area first belonged to Ephraim and was transferred to Judea in the time of Jonathan the Hasmonean.{jZe} In the Talmudic sources Zeredah is also the home of Yose ben Joezer, an early teacher of about 150 B.C.E.{jZe}

## A second Zeredah

The name also appears at 2 Chronicles 4:17, in the account of the casting of the Temple vessels. Avi-Yonah takes it there as a corruption of Zarethan, the name found in the parallel verse of Kings.{jZe}
"""

iJs=isb('J/jeshimon','Jeshimon','E. W. G. Masterman'); iJt=isb('J/judah-territory-of','Judah, Territory of','E. W. G. Masterman'); iJd=isb('J/judaea','Judaea','E. W. G. Masterman')
jw=f"""**The wilderness of Judea** is the barren country bordering the Dead Sea for some miles inland, where John the Baptist appeared as a preacher.«mt:Matthew 3:1»{iJd}

## In the Gospel of Matthew

John came "proclaiming in the wilderness of Judea", calling people to repent.«mt:Matthew 3:1»«mt:Matthew 3:2» Matthew applies to him the words of Isaiah about a voice crying in the wilderness.«mt:Matthew 3:3» People went out to him from Jerusalem, all Judea and the region around the Jordan, and were baptized by him in the river.«mt:Matthew 3:5»«mt:Matthew 3:6»

## The land

E. W. G. Masterman describes the district as a wide belt of waterless desert, known in the English versions of the Old Testament as Jeshimon.{iJt} West of the steep cliffs along the Dead Sea, between the lower slopes of the Judean hills and the oases of the shore, lies a broad strip of soft chalky hills that for all but a few weeks of the year carry practically no vegetation.{iJs} Masterman notes that the Hebrew word *yeshimon* means something far more hopeless than the usual word for wilderness: in the one, animals can be pastured; the other is a desolate waste.{iJs} The hill of Hachilah was on the edge of this desert.{iJs}

## A frontier

The same barren belt guarded Judah. Masterman writes that toward the northeast, where the climb from the plain of Jericho is not especially difficult, the waterless condition of the Jeshimon greatly restricted the routes an enemy could take.{iJt}
"""

iCp=isb('C/cities-of-the-plain-ciccar','Cities of the Plain; Ciccar','George Frederick Wright')
jp=f"""**The Plain of the Jordan** is the well-watered district that Lot chose when he parted from Abram, and in which lay Sodom and its neighbor cities.«mt:Genesis 13:10»{iCp}

## Lot's choice

Lot saw "the whole plain of the Jordan", well watered everywhere "like the garden of Jehovah, like the land of Egypt", before Jehovah destroyed Sodom and Gomorrah.«mt:Genesis 13:10» He chose it for himself and journeyed east,«mt:Genesis 13:11» and while Abram stayed in Canaan, Lot lived among the cities of the plain, pitching his tents as far as Sodom.«mt:Genesis 13:12»

## The word

The Hebrew for the district is *kikkar ha-yarden*, the *circle* of the Jordan; the short form, *the circle*, also occurs.{iCp} The cities connected with it are Sodom, Gomorrah, Admah, Zeboiim and Zoar.{iCp}

## North or south

Where the cities stood has been argued both ways. George Frederick Wright reports that the traditional view put the circle at the south end of the Dead Sea: the name of Sodom seems preserved in Jebel Usdum there, and ancient writers place Zoar southeast of the sea.{iCp} For the north end it is argued that this is the district visible from the heights of Bethel, where Abram and Lot stood, while the south end of the lake is not.{iCp} Wright answers that the words need not be limited to the ground actually in sight, and Wright holds that the region south of the sea was once much more extensive and fertile than now.{iCp}
"""

iPo=isb('P/pool-pond-reservoir','Pool; Pond; Reservoir','Alfred Ely Day'); iFu=isb('F/fullers-field-the',"Fuller's Field, The",'E. W. G. Masterman'); iCi=isb('C/cistern-well-pool-aqueduct','Cistern; Well; Pool; Aqueduct','Arch. C. Dickie')
up=f"""**The upper pool** was a pool at Jerusalem with a conduit, on the highway of the Fuller's Field, where the prophet Isaiah was sent to meet King Ahaz.«mt:Isaiah 7:3»{iFu}

## In the Bible

Jehovah told Isaiah to go out with his son Shear-jashub to meet Ahaz "at the end of the conduit of the upper pool, on the highway of the Fuller's Field".«mt:Isaiah 7:3» The same spot is where the Assyrian officer called the Rabshakeh stood to address Hezekiah's men on the wall, so the highway was clearly within easy earshot of the city.{iFu} The Bible also speaks of a lower pool, a king's pool and an old pool at Jerusalem.{iPo}

## Where it was

E. W. G. Masterman sets out three views.{iFu}

- An old view placed the events near the present Jaffa Gate and took the Birket Mamilla, outside the walls, for the upper pool. These pools and their aqueduct are certainly of later date.{iFu}
- A second view puts the highway on the north side of the city, where there are remains of a conduit, and from which an attacking army would most likely come.{iFu}
- The most probable view, in Masterman's judgment, connects the conduit with the spring of Gihon, the present Virgin's Fountain. That spring was known as the upper spring, and the pool at its source would probably be called the upper pool.{iFu}

On this view the meeting with the Rabshakeh took place somewhere along the Kidron valley, perhaps across it.{iFu}

Arch. C. Dickie, writing elsewhere in the same encyclopedia, identifies it instead with the pool of Siloam, which Dickie describes as a rock-cut reservoir within the walls, about 75 feet by 71.{iCi}
"""
pub([('dalmanutha','Dalmanutha','The district Jesus reached after feeding the four thousand',dal,[]),
('zeredah','Zeredah',"Jeroboam's home town in the hill country of Ephraim",zer,[]),
('judean-wilderness','The Wilderness of Judea','The barren country above the Dead Sea where John preached',jw,[]),
('jordan-plain','The Plain of the Jordan',"The well-watered circle of land that Lot chose",jp,[]),
('upper-pool','The Upper Pool','Where Isaiah met King Ahaz',up,[])])
