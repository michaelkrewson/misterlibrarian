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



iRv=isb('R/revelation-of-john','Revelation of John','James Orr'); iPa=isb('P/patmos','Patmos','J. E. Harry'); iIv=isb('J/john-the-apostle','John the Apostle','James Iverach'); nDi=na('05011a','Dionysius of Alexandria','John Chapman')
jn=f"""**John of Patmos** is the writer of the book of Revelation, who calls himself simply John and says that he came to be on the island of Patmos "because of the word of God and the testimony of Jesus".{P("Revelation",1)} Who this John was has been disputed since early times.{iRv}

## What the book says

The book presents itself as a revelation sent through an angel to God's slave John, who writes to seven congregations in Asia as their brother and companion in affliction.{P("Revelation",1)}

## Patmos

Patmos is a rocky island of the Aegean southwest of Samos, about 10 miles long.{iPa} The Romans used it, among many places, for exiles. According to a tradition preserved by Irenaeus, Eusebius, Jerome and others, John was banished there about 95 A.D., under Domitian, and returned to Ephesus under Nerva.{iPa}

## Which John?

Justin Martyr, about 140, calls the author "one of the apostles of Christ", and Irenaeus repeatedly says that John, a disciple of the Lord, wrote the book.{iRv} The obscure sect called the Alogi, with the Roman presbyter Caius, attributed it instead to Cerinthus.{iRv}

## Dionysius of Alexandria

About 250 Dionysius, bishop of Alexandria, argued from the differences of style and character that the Fourth Gospel and Revelation could not come from the same pen, though he granted that Revelation was the work of a holy and inspired man, another John.{iRv} John Chapman reports that Dionysius noted the saying that there were two tombs in Ephesus, both called John's, and contrasted the good Greek of the Gospel with the solecisms of Revelation.{nDi} Chapman calls it a very striking piece of criticism, though unfortunate in its effect, since it led many in the Greek-speaking churches to reject the Apocalypse.{nDi}

Whether there were two Johns at Ephesus or only one has been answered in every possible way; James Iverach, after noting the variety, leans to the conclusion that there was only one, the son of Zebedee.{iIv}
"""

iAl=isb('A/alexander','Alexander','John Rutherfurd')
ac=f"""**Alexander the coppersmith** was an opponent of the apostle Paul, of whom Paul warned Timothy.«mt:2 Timothy 4:14»

## In Paul's letter

"Alexander the coppersmith did me much harm; the Lord will repay him according to his works", Paul wrote, and told Timothy to be on guard against him, "for he strongly opposed our words".«mt:2 Timothy 4:14»«mt:2 Timothy 4:15»

## The trade

John Rutherfurd describes him as a smith, a worker in metal. The harm he did seems to have taken the form of personally opposing Paul's preaching, evidently during a recent visit of the apostle to Ephesus.{iAl}

## The other Alexanders

The New Testament speaks of an Alexander at Ephesus in two other places: one whom the Jews put forward to speak during the riot,«mt:Acts 19:33» and one whom Paul, together with Hymenaeus, "handed over to Satan".{P("1 Timothy",1)} Rutherfurd says it is quite uncertain whether the coppersmith is either of them. All three lived in Ephesus, and since little more than a year or two separated the two letters to Timothy, Rutherfurd thinks it quite possible that the last two are the same man.{iAl}
"""

asn=f"""**Alexander son of Simon of Cyrene** is one of two brothers by whom Mark identifies the man made to carry the cross of Jesus.«mt:Mark 15:21»

## In the Gospel

The soldiers pressed into service a passer-by coming in from the country, "Simon of Cyrene, coming in from the field, the father of Alexander and Rufus".«mt:Mark 15:21» Matthew, Mark and Luke all record that Simon happened to be passing, but Mark alone names the sons.{iAl}

## What the mention implies

John Rutherfurd draws the conclusion that when the Gospel was written Alexander and Rufus were Christians, well known to its first readers, since Mark takes it for granted that they will understand whom he means.{iAl} Alexander may then have been by birth a North African Jew.{iAl}

## Rufus in Rome

Alexander is not named again. His brother is usually identified with the Rufus whom Paul greets in the letter to the Romans, together with "his mother and mine".«mt:Romans 16:13»{iAl} Rutherfurd quotes Lightfoot's observation that, if Mark wrote especially for the Romans, it is worth noting that Mark alone calls Simon the father of Alexander and Rufus. If the identification holds, the whole household belonged to the church and was among Paul's close friends.{iAl}
"""

iMa=isb('M/mary','Mary','Louis Matthews Sweet')
mm=f"""**Mary, the mother of John Mark** was a Christian woman of Jerusalem whose house was a meeting place of the early church.«mt:Acts 12:12»{iMa}

## In the book of Acts

When Peter realized that he was free from prison, "he went to the house of Mary the mother of John, the one called Mark, where a considerable number were gathered together and praying".«mt:Acts 12:12» He knocked at the door of the gateway, and a servant girl named Rhoda came to answer.«mt:Acts 12:13»

## The house

Louis Matthews Sweet draws several inferences from this one mention. That Peter went there straight from prison suggests that the house was a well-known center of Christian life; that many were gathered in it, that it was of considerable size; and Rhoda seems to have been only one of the maids.{iMa} There is also a tradition, of doubtful authenticity, that it held the upper room of the night of the betrayal.{iMa}

## Who she was

Sweet concludes that she was a wealthy widow who, on becoming a disciple together with her son, made her large house a place of meeting for the Christians of the city.{iMa} Sweet adds that she was in all probability the aunt of Barnabas.{iMa}
"""

iSy=isb('S/symeon','Symeon'); iSm=isb('S/simeon-%282%29','Simeon (2)','S. F. Hunter')
sn=f"""**Simeon called Niger** was one of the prophets and teachers in the church at Antioch.«mt:Acts 13:1»{iSy}

## In the book of Acts

Luke names five: "Barnabas, and Simeon who was called Niger, and Lucius the Cyrenian, and Manaen, who had been brought up with Herod the tetrarch, and Saul".«mt:Acts 13:1» Simeon stands second in the list. S. F. Hunter counts him among those who set apart Paul and Barnabas for their missionary work.{iSm}

## The name

Hunter explains that *Symeon* is Hebrew and that *Niger* was a Gentile name he had taken.{iSm} The Revised Version spells the first name *Symeon* here, where the King James Version has *Simeon*, and gives the same spelling to an ancestor of Jesus in Luke's genealogy and to Simon Peter at Acts 15:14; these are different persons.{iSy}
"""
pub([('john-of-patmos','John of Patmos','The writer of the book of Revelation',jn,[]),
('alexander-coppersmith','Alexander the Coppersmith','An opponent of whom Paul warned Timothy',ac,[]),
('alexander-son-of-simon','Alexander son of Simon of Cyrene','One of two brothers Mark names to identify their father',asn,[]),
('mary-mother-of-john-mark','Mary, Mother of John Mark','The woman in whose house the church was praying',mm,[]),
('simeon-niger','Simeon Called Niger','A prophet and teacher at Antioch',sn,[])])
