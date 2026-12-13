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

iCt=isb('C/captain','Captain','T. Nicol')
ct=f"""**The Captain of the Temple** was the officer in Jerusalem in charge of the priests and Levites who stood guard in and around the temple.{iCt}

## The office

Only Luke among the New Testament writers uses the Greek title *strategos* for these officials.{iCt} Nicol writes that the captain of the temple was himself a priest and second in dignity only to the high priest, and that under him were other officers, also called captains, of the temple police.{iCt}

## In the New Testament

Judas conferred with the chief priests and the captains of the temple about how to hand Jesus over,«mt:Luke 22:4» and captains of the temple were among those who came out to arrest Jesus.«mt:Luke 22:52» Later the priests, the captain of the temple and the Sadducees came upon Peter and John as they were speaking to the people, and put them in custody.«mt:Acts 4:1»«mt:Acts 4:3» When the apostles were found teaching in the temple again after being imprisoned, the captain and his officers brought them in, "not with force, for they feared the people, lest they be stoned".«mt:Acts 5:26»
"""

cM=na('09645c','Marcionites','J. Arendzen, 1910')
mc=f"""**Marcion** (born about AD 110) was a Christian teacher from Sinope in Pontus who broke with the church at Rome and founded a rival church that rejected the Old Testament.{cM}

## Life

Marcion was the son of the bishop of Sinope and is described by early writers as a shipowner. Arriving in Rome about AD 140, Marcion made the Christian community there a large gift of money, which was returned after the breach; the final break came in 144.{cM} Irenaeus tells that when Marcion met Polycarp and asked to be recognized, Polycarp answered that he recognized the first-born of Satan.{cM} The date of Marcion's death is not known.{cM}

A story that Marcion was expelled by his own father for misconduct with a young woman comes from Epiphanius; Arendzen, in the Catholic Encyclopedia, reports that many modern scholars reject it as malicious gossip.{cM}

## Teaching

Marcion held that the God of the Old Testament, the maker of the world, was just but stern, and was not the supreme and good God, the Father of Jesus Christ, who had been unknown until revealed in Christ.{cM} The Old Testament was therefore set aside. Marcion also formed a New Testament of one gospel, a shortened version of Luke, and ten letters of Paul, removing what seemed to support the older Scriptures.{cM} In Marcion's view Christ was God appearing among men but not born in human flesh.{cM}

## Influence

Justin Martyr, writing about 150, already speaks of the teaching as spread everywhere. The movement lasted some three centuries in the West and longer in the East, and Arendzen calls it perhaps the most dangerous foe Christianity has known.{cM}
"""

iDb=isb('D/deborah','Deborah','Max L. Margolis'); jDb=ej('deborah','Deborah')
db=f"""**Deborah** was the nurse of Rebekah, who died near Bethel and was buried there under an oak.«mt:Genesis 35:8»{iDb}

## In Genesis

Genesis mentions a nurse of Rebekah twice. When Rebekah left her family to marry Isaac, they sent her away with her nurse.«mt:Genesis 24:59» Many years later, when Jacob had come back to Bethel and built an altar,«mt:Genesis 35:6»«mt:Genesis 35:7» Genesis records: "And Deborah, Rebekah's nurse, died, and she was buried below Bethel under the oak; and its name was called Allon-bacuth."«mt:Genesis 35:8» The name Allon-bacuth means *the oak of weeping*.{iDb}

## The name

The name Deborah means *bee*.{iDb} She is distinct from the prophetess Deborah of the book of Judges, who judged Israel long afterwards.{iDb}

The prophetess held court under a palm tree between Bethel and Ramah. The Encyclopaedia Judaica notes that popular tradition possibly identified that spot with Allon-bacuth, where the nurse was buried.{jDb}
"""

iBe=isb('B/bethabara','Bethabara','S. F. Hunter'); iBy=isb('B/bethany','Bethany','E. W. G. Masterman')
bt=f"""**Bethany beyond the Jordan** was the place where John was baptizing, distinct from the village of Bethany near Jerusalem.{P("John",1)}{iBe}

## In the Gospel of John

The Gospel names it after the testimony of John the Baptist: "This happened in Bethany beyond the Jordan, where John was baptizing."{P("John",1)} Jesus later went back across the Jordan to the place where John had first baptized, and stayed there.«mt:John 10:40»

## Bethabara

The King James Version reads *Bethabara*, *house of the ford*, in place of *Bethany*.{iBe} Masterman calls this a reading against the majority of the manuscripts, one that Origen supported on grounds of geography.{iBy}

## Location

Masterman states flatly that no such place as Bethany beyond the Jordan is known.{iBy} One proposal is that *Bethany* and *Bethabara* were names of the same place.{iBe} Grove suggested Beth-nimrah, the modern Tell Nimrin, which Masterman finds singularly suitable but hard to fit with the Gospel's account.{iBy} The traditional site is the ford east of Jericho.{iBy} G. Frederick Wright argued from the travel times in the Gospel that the place must have lain well up the river toward Galilee, and pointed to a ford called Abarah near Beisan.{iBe}
"""

iHa=isb('H/haran-%281%29','Haran (1)'); jHa=ej('haran','Haran','William W. Hallo')
ha=f"""**Haran** was a son of Terah, brother of Abram and Nahor, and the father of Lot.«mt:Genesis 11:27»{iHa}

## In Genesis

Terah fathered Abram, Nahor and Haran.«mt:Genesis 11:26» Haran died during his father's lifetime, in the land of his birth, at Ur of the Chaldeans.«mt:Genesis 11:28» Haran also had daughters, Milcah and Iscah, and Milcah became the wife of Nahor.«mt:Genesis 11:29»

After Haran's death Terah set out from Ur for the land of Canaan, taking Abram, Sarai and Haran's son Lot; they came as far as the city of Haran and settled there.«mt:Genesis 11:31» Terah died there.«mt:Genesis 11:32»

## Another of the name

Chronicles mentions another Haran, a Gershonite of the family of Shimei (1 Chronicles 23:9).{iHa}

The son of Terah and the city share a name in English. Hallo, in the Encyclopaedia Judaica, writes that the man's name recalls the town, although the two are spelled differently in Hebrew.{jHa}
"""

pub([("captain-of-the-temple","The Captain of the Temple","The officer over the temple guard",ct,[]),
("marcion","Marcion","Second-century teacher who rejected the Old Testament",mc,[]),
("deborah","Deborah (nurse of Rebekah)","The nurse buried under the oak of weeping",db,[]),
("bethany-jordan","Bethany beyond the Jordan","Where John was baptizing",bt,[]),
("haran-person","Haran son of Terah","The brother of Abram and father of Lot",ha,[])])
