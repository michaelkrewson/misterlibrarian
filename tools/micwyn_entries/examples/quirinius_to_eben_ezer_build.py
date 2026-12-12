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

iQ=isb('C/chronology-of-the-new-testament','Chronology of the New Testament','W. P. Armstrong'); jQ=ej('judah-galilean','Judah the Galilean','Abraham Schalit')
qu=f"""**Quirinius** (Sulpicius Quirinius; Cyrenius in the King James Version) was the Roman official whom the Gospel of Luke names as governing Syria when the registration took place that brought Joseph and Mary to Bethlehem.«mt:Luke 2:2»

## In the Bible

Luke writes that "a decree went out from Caesar Augustus that the whole inhabited world should be registered",«mt:Luke 2:1» and adds: "This was the first registration, made while Quirinius was governing Syria."«mt:Luke 2:2» Joseph went up from Nazareth to Bethlehem to be registered with Mary.«mt:Luke 2:4»«mt:Luke 2:5» Acts refers to "the days of the registration", when Judas the Galilean rose up.«mt:Acts 5:37»

## The census of AD 6

When Archelaus was deposed, Quirinius held a census, and it provoked the revolt of Judas; both Josephus and Luke mention it.{iQ} Abraham Schalit, in the Encyclopaedia Judaica, says that Quirinius, governor of Syria, came to Judea in AD 6 to take a census as the first step toward making the country a Roman province, and that Judah the Galilean, joined by a Pharisee, urged the people to resist it.{jQ}

## The difficulty of date

Matthew places the birth of Jesus in the days of Herod,«mt:Matthew 2:1» who died in 4 BC.{iQ} W. P. Armstrong, in the International Standard Bible Encyclopedia, points out that Varus was governor of Syria just before and after Herod's death, with Saturninus before him, so that there seems to be no place for Quirinius as governor in Herod's last years.{iQ}

Armstrong reviews several answers: that Quirinius completed a census begun by a predecessor, that he held a special commission from the emperor to conduct it, or that he was a procurator put in charge of it.{iQ} Theodor Zahn, followed by Spitta, denied that there was a later census at all and placed Luke's registration shortly after Herod's death, a view Armstrong judges improbable.{iQ} Armstrong holds that Luke deliberately distinguishes an earlier registration from the later one, and concludes that Jesus was born before Herod's death, when Quirinius was exercising an exceptional authority in Syria and Varus was its regular governor.{iQ}
"""

iJg=isb('J/judas-of-galilee','Judas of Galilee'); jJg=jQ
jg=f"""**Judas the Galilean** was the leader of a Jewish revolt against the Roman census in Judea, mentioned in the speech of Gamaliel in the book of Acts.«mt:Acts 5:37»{iJg}

## In the Bible

Gamaliel reminds the council that "Judas the Galilean rose up in the days of the registration and drew people away after him; that man also perished, and all who obeyed him were scattered."«mt:Acts 5:37» He draws the lesson that a work of merely human origin will be overthrown.«mt:Acts 5:38»

## Life

Abraham Schalit, in the Encyclopaedia Judaica, writes that many scholars identify Judas (Judah) with the son of a man whom Herod had put to death in Galilee.{jJg} He came from Gamala in the Golan.{jJg} In the disturbances after Herod's death he headed a band of rebels near Sepphoris and seized the armory in Herod's palace there; according to Josephus he even aspired to the throne.{jJg}

When Quirinius came to take a census in AD 6, Judas and a Pharisee who joined him called for resistance, holding that to submit was a sin because Jews were to acknowledge no master but God.{jJg} Schalit counts the two as founders of what Josephus called the *fourth philosophy*, which the article equates with the Sicarii.{jJg} The International Standard Bible Encyclopedia says that the party of Judas seems to have been identified with the Zealots, and notes that Josephus in one place calls him a Gaulonite of the city of Gamala.{iJg}

## His sons

His teaching took hold, especially among the young.{jJg} Two of his sons led rebels and were crucified under the governor Tiberius Alexander (AD 46–48), and another son was one of the Jewish leaders in the war against Rome.{jJg}
"""

iLy=isb('L/lydia-%282%29','Lydia (2)','S. F. Hunter')
ly=f"""**Lydia** was a dealer in purple from the city of Thyatira whom Paul met at Philippi, and the first person he is recorded as converting in Europe.«mt:Acts 16:14»{iLy}

## In the Bible

On the sabbath Paul's party went outside the gate to a river, where they supposed there was a place of prayer, and spoke to the women gathered there.«mt:Acts 16:13» Lydia, "a seller of purple from the city of Thyatira, one worshiping God", was listening, and the Lord opened her heart to pay attention.«mt:Acts 16:14» She was baptized with her household, and urged the visitors: "come into my house and stay."«mt:Acts 16:15» After their release from prison, Paul and Silas went to her house, saw the brothers and encouraged them.«mt:Acts 16:40»

## The name and the woman

S. F. Hunter, in the International Standard Bible Encyclopedia, explains that the name is the feminine of *Lydian*, a native of the country of Lydia in Asia Minor, where Thyatira lay.{iLy} It was a common woman's name, but William Ramsay thought that she was known in Philippi by the name of her homeland.{iLy} Her trade, in the purple-dyed goods of her native town, shows that she had some capital, and the description of her as a worshiper of God is the usual term for a proselyte.{iLy}

## Later

Hunter judges that her house probably became the center of the church at Philippi.{iLy} Paul's letter to the Philippians does not name her; if Ramsay was right, she may be the Euodia or the Syntyche mentioned there.{iLy}
"""

iJu=isb('J/jude-the-epistle-of','Jude, the Epistle of','William G. Moorehead')
ju=f"""**Jude** (Greek *Ioudas*, the same name as Judas) is the author named by the Letter of Jude, who calls himself "a slave of Jesus Christ and brother of James".{P("Jude",1)}{iJu}

## Who he was

William G. Moorehead, in the International Standard Bible Encyclopedia, says that the James in question is without doubt the one called the Lord's brother.{iJu}{P("Galatians",1)} The Gospels name among the brothers of Jesus "James and Joses and Judas and Simon".«mt:Mark 6:3»«mt:Matthew 13:55» Moorehead reasons that Jude was not one of the apostles: he does not call himself one, and he speaks of what "the apostles of our Lord Jesus Christ" had foretold as something from others.{iJu}{P("Jude",1)}

## The letter

Jude says that he had meant to write about the salvation he shared with his readers, but found it necessary instead to urge them "to contend for the faith once for all delivered to the holy ones", because certain people had crept in.{P("Jude",1)} Moorehead takes the readers to be chiefly Jewish Christians.{iJu}

## Acceptance

The letter was cited or commented on by Origen, Clement of Alexandria and Tertullian and appears in the Muratorian list, while Eusebius put it among the disputed books.{iJu} According to Jerome, the chief reason some rejected it was that it quotes the Book of Enoch.{iJu} Moorehead replies that quoting one prediction does not endorse the whole book.{iJu}

## Date and Second Peter

Jude and the second chapter of Second Peter run closely parallel. Perhaps most interpreters hold that Peter drew on Jude, but Moorehead, following Zahn, argues that Peter's letter is the earlier.{iJu} There is little agreement on the year of Jude, though most writers place it in the second half of the first century.{iJu}
"""

iEb=isb('E/eben-ezer','Eben-ezer','W. Ewing'); jEb=ej('eben-ezer','Eben-Ezer','Michael Avi-Yonah')
eb=f"""**Eben-ezer** (*stone of help*) is the name in the First Book of Samuel both of the place where Israel camped before losing the ark, and of a stone that Samuel set up after a later victory over the Philistines.{jEb}{iEb}

## In the Bible

Israel camped beside Eben-ezer and the Philistines at Aphek.«mt:1 Samuel 4:1» Some four thousand Israelites fell in the first clash,«mt:1 Samuel 4:2» and in the second the ark of God was taken and Eli's two sons died.«mt:1 Samuel 4:11» The Philistines carried the ark from Eben-ezer to Ashdod.«mt:1 Samuel 5:1»

Later, when Samuel had prayed and offered a lamb at Mizpah, Jehovah threw the attacking Philistines into confusion.«mt:1 Samuel 7:9»«mt:1 Samuel 7:10» "And Samuel took one stone and set it between Mizpah and Shen, and called its name Eben-ezer, and said: ‘Thus far Jehovah has helped us.’"«mt:1 Samuel 7:12»

## Location

W. Ewing, in the International Standard Bible Encyclopedia, notes that the site of the camp is not identified, that Eusebius placed it between Jerusalem and Ascalon near Beth-shemesh, and that Conder proposed Deir Aban.{iEb} Of the stone, Ewing says that no identification is yet possible, though its position between Mizpah and Shen defines the district.{iEb}

## Where the works differ

Ewing treats the camp and the stone under separate heads.{iEb} Michael Avi-Yonah, in the Encyclopaedia Judaica, says that most scholars consider the two Eben-ezers identical and place it on the border between Israel and the Philistines.{jEb} The article also mentions an identification with Majdal Yaba, which was still known in the first century as Migdal Aphek.{jEb}
"""

E=[("quirinius","Quirinius","The Roman governor of Syria whom Luke names at the registration when Jesus was born, and the census of AD 6.",qu,[]),
("judas-the-galilean","Judas the Galilean","The leader of the revolt against the Roman census, named in Gamaliel's speech in Acts.",jg,[]),
("lydia-of-thyatira","Lydia (of Thyatira)","The dealer in purple whom Paul baptized at Philippi.",ly,[]),
("jude","Jude (brother of James)","The author named by the Letter of Jude.",ju,[]),
("eben-ezer","Eben-ezer","The camp where Israel lost the ark, and the stone Samuel set up after a victory.",eb,[])]
pub(E)
