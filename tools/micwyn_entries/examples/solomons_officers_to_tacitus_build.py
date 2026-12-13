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


M='https://mistertranslation.com/'
def L(t,p): return f'[{t}]({M}{p}.html)'
iSo=isb('S/solomon','Solomon','T. H. Weir')
K='1-kings-4'
of=f"""**Solomon's twelve officers** were the officials who supplied the king and his household with provisions, each for one month of the year.«mt:1 Kings 4:7»{iSo}

## The officers and their districts

- {L("The son of Hur",K)}: the hill country of Ephraim.«mt:1 Kings 4:8»
- {L("The son of Deker",K)}: Makaz, Shaalbim, Beth-shemesh and Elon-beth-hanan.«mt:1 Kings 4:9»
- {L("The son of Hesed",K)}: Arubboth, with {L("Socoh",K)} and the land of Hepher.«mt:1 Kings 4:10»
- {L("The son of Abinadab",K)}: the heights of Dor; he married Solomon's daughter Taphath.«mt:1 Kings 4:11»
- {L("Baana son of Ahilud",K)}: Taanach, Megiddo and Beth-shean.«mt:1 Kings 4:12»
- {L("The son of Geber",K)}: Ramoth-gilead, the villages of Jair and the region of Argob.«mt:1 Kings 4:13»
- {L("Ahinadab son of Iddo",K)}: Mahanaim.«mt:1 Kings 4:14»
- {L("Ahimaaz",K)}: Naphtali; he married Solomon's daughter {L("Basemath",K)}.«mt:1 Kings 4:15»
- {L("Baana son of Hushai",K)}: Asher and Bealoth.«mt:1 Kings 4:16»
- {L("Jehoshaphat son of Paruah",K)}: Issachar.«mt:1 Kings 4:17»
- {L("Shimei son of Ela",K)}: Benjamin.«mt:1 Kings 4:18»
- {L("Geber son of Uri",K)}: the land of Gilead.«mt:1 Kings 4:19»

## The system

T. H. Weir sees in the appointment a sign that the machinery of government was growing more complicated than in David's time. The officers' duty was to forward from their districts the supplies for the royal household and stables, and the twelve districts did not coincide with the territories of the twelve tribes.{iSo}
"""
iCu=isb('C/cushi','Cushi','J. O. Boyd')
cu=f"""**The Cushite** was the messenger whom Joab sent to tell David the outcome of the battle against Absalom.«mt:2 Samuel 18:21»{iCu}

## Two runners

Ahimaaz son of Zadok asked to carry the news, but Joab refused because the king's son was dead, and told the Cushite to go and report what he had seen.«mt:2 Samuel 18:19»«mt:2 Samuel 18:20»«mt:2 Samuel 18:21» Ahimaaz then obtained leave to run as well, took the way of the plain and passed him.«mt:2 Samuel 18:22»«mt:2 Samuel 18:23»

## The message

Arriving, the Cushite announced that Jehovah had given David justice against all who rose up against him. When the king asked about Absalom, he answered, "May the enemies of my lord the king, and all who have risen up against you for evil, be as the young man."«mt:2 Samuel 18:31»«mt:2 Samuel 18:32»

## Who he was

The Hebrew word with the article simply marks him as one of the Cushite people. J. O. Boyd finds signs that he was a foreigner: he did not know the shorter path that Ahimaaz took, the watchman did not recognize him, and he knew David's feelings only as those of a king and not of a man.{iCu}
"""
iSe=isb('S/sermon-on-the-mount','Sermon on the Mount','R. B. Miller')
cMt=cite('Catholic Encyclopedia, "Mount of Beatitudes" (J. F. Fenlon)',NA+'02369a.htm'); jTg=ej('tabgha','Tabgha','M. Avi-Yonah')
mb=f"""**The Mount of Beatitudes** is the name given to the place where Jesus delivered the Sermon on the Mount, which opens with the Beatitudes.«mt:Matthew 5:1»{cMt}

## In the Gospels

Seeing the crowds, Jesus went up the mountain and sat down, and his disciples came to him.«mt:Matthew 5:1» When the discourse ended he came down from the mountain, large crowds followed him, and he entered Capernaum.«mt:Matthew 8:1»«mt:Matthew 8:5» Luke's parallel discourse is delivered after Jesus came down and stood on a level place.«mt:Luke 6:17»

## Karn Hattin

J. F. Fenlon writes that the scene is traditionally placed at Karn Hattin, the Horns of Hattin, a low ridge in Galilee with a peak at each end, west of the Sea of Galilee. The tradition holds that the discourse was given on a level place on the southern side, which would answer to Luke's description. Fenlon also reports that the scholar Robinson considered a number of hills west of the lake equally suitable.{cMt} R. B. Miller dates the tradition from the time of the Crusades and finds no means of confirming it; in Miller's view the scene was probably one of the hills northwest of Capernaum, and no data justify a closer identification.{iSe}

## Above Tabgha

At Tabgha, on the northwest shore of the Sea of Galilee, a church and convent of the Mount of Beatitudes stand overlooking the area.{jTg}
"""
nPl=cite('New Catholic Encyclopedia, "Pliny the Younger" (M. R. P. McGuire)',EJ+'pliny-younger'); fPl=cite('Pliny, Letters 10.96-97 (Internet Medieval Sourcebook)','https://sourcebooks.web.fordham.edu/source/pliny1.asp')
pl=f"""**Pliny the Younger** (born A.D. 61 or 62, died before 114) was a Roman orator, letter writer and administrator whose correspondence with the emperor Trajan contains an early account of the Christians.{nPl}

## Life

Born at Comum in northern Italy, he was the nephew and adopted son of Pliny the Elder. He held important financial posts, served as consul in A.D. 100, and was sent by Trajan to set in order the affairs of the province of Bithynia, where he served from 111 to 113.{nPl}

## The letter about the Christians

In the tenth book of his letters, Pliny tells Trajan that he had never taken part in trials of Christians. He had questioned those denounced to him, and ordered the execution of those who persisted in their confession. Former adherents told him that they had been accustomed to meet on a fixed day before dawn, to sing a hymn "to Christ as to a god," and to bind themselves by oath not to commit fraud, theft or adultery. He also tortured two female slaves "who were called deaconesses," and found nothing but what he called superstition.{fPl}

Trajan answered that Pliny had acted properly. Christians were not to be sought out; those denounced and proved guilty were to be punished, but whoever denied being a Christian and proved it by worshiping the Roman gods was to be pardoned, and anonymous accusations were to have no place in any prosecution.{fPl}

## Significance

M. R. P. McGuire calls Pliny's description of the Christian gatherings and Trajan's reply of prime importance, the reply being the first surviving statement of imperial policy toward Christians.{nPl}
"""
nTa=cite('New Catholic Encyclopedia, "Tacitus" (W. R. F. Tongue)',EJ+'tacitus')
tc=f"""**Tacitus** (born about A.D. 56, died shortly after 115) was a Roman historian and, according to W. R. F. Tongue, one of the greatest, as well as the first pagan author to record the execution of Christ.{nTa}

## Life

Cornelius Tacitus came of a senatorial family, probably from north Italy or southern Gaul. He was praetor in 88, consul in 97, and proconsul of the province of Asia in 112-113.{nTa}

## Works

His writings include a biography of his father-in-law Agricola, a monograph on the Germans, the *Histories* and the *Annals*, only parts of which survive.{nTa}

## The Christians

In *Annals* 15.44 Tacitus writes that Nero, to suppress the rumor that he had ordered the burning of Rome, blamed the Christians, and that Christus, from whom they took their name, had been sentenced to death by Pontius Pilate in the reign of Tiberius.{nTa}

## Judea

Tacitus also mentions Felix, the governor to whom Paul was sent,«mt:Acts 23:24» calling him long since set over Judea.{P("Acts",24)}
"""
pub([('solomons-twelve-officers',"Solomon's Twelve Officers",'The men who provisioned the royal household month by month',of,[]),
('the-cushite-runner','The Cushite Messenger',"The runner who brought David news of Absalom's death",cu,[]),
('mount-of-beatitudes','The Mount of Beatitudes','The traditional site of the Sermon on the Mount',mb,[]),
('pliny-the-younger','Pliny the Younger','Roman governor who wrote about the early Christians',pl,[]),
('tacitus','Tacitus','Roman historian who recorded the execution of Christ',tc,[])])
