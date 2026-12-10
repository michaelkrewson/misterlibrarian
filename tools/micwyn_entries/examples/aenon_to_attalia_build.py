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
iAe=isb('A/aenon','Aenon','W. Ewing'); iAk=isb('A/akeldama','Akeldama','E. W. G. Masterman'); iAn=isb('A/aeneas','Aeneas'); iAc=isb('A/achaia','Achaia','J. E. Harry'); iAt=isb('A/attalia','Attalia','E. J. Banks')

ae=f"""**Aenon** (near Salim) was the place where John the Baptist was baptizing, "because there was much water there"; Eusebius's Onomasticon places it eight Roman miles south of Scythopolis.«mt:John 3:23»{iAe}

## In the Bible

The Gospel says that "John too was baptizing at Aenon near Salim, because there was much water there".«mt:John 3:23»

## Aenon in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, reasons that Aenon was on the west side of the Jordan, since the Baptist's first baptizing had been on the east (John 1:28; 3:26; 10:40), and that it was not in Samaritan territory. Ewing notes that Eusebius's Onomasticon locates it eight Roman miles south of Scythopolis (Beisan), then under Scythopolis and not Samaria, that its position is defined by nearness to Salim, and that of the identifications suggested the most probable is the springs near Umm el-Amdan, which exactly suit Eusebius's position.{iAe}
"""

ak=f"""**Akeldama** ("field of blood") was the field near Jerusalem associated with the death of Judas and the money paid for his betrayal, called the Field of Blood in Matthew and in Acts, though the two books differ on who bought it.«mt:Matthew 27:8»{P("Acts",1)}{iAk}

## In the Bible

Matthew says that the priests, taking counsel, used the money to buy a field as a burial place for strangers, and that "that field has been called the Field of Blood to this day."«mt:Matthew 27:7»«mt:Matthew 27:8» Acts says the matter became known to all who live in Jerusalem, so that the field was called in their own language Akeldama, that is, Field of Blood.{P("Acts",1)}

## Akeldama in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, describes the field as said in Acts 1:19 to have been bought by Judas with the thirty pieces of money, and sets beside it Matthew 27:6-7, where the priests bought the potter's field with the money Judas cast down in the sanctuary. Masterman suggests that a supposed connection with the potter's house of Jeremiah 18:2 and the Valley of Hinnom of Jeremiah 19:2 influenced the choice of the present site, which, like the Aramaic name, was in Masterman's time known as haqq-ed-dumm, "field of blood". Masterman says that tradition, which appears to go back to the fourth century, points to a platform on the southern slope of the Wady er Rababi (the valley of Hinnom) just before it joins the Kidron, with a ruin 78 by 57 feet that was long used as a charnel house, where the soil was reputed to consume bodies quickly and was said to have been shipped in 1215 AD to the Campo Santo at Pisa. In Masterman's time a recently built Greek monastery stood a little southeast, over cave tombs.{iAk}
"""

an=f"""**Aeneas** was a paralyzed man at Lydda, bedridden eight years, whom Peter healed with the words "Jesus Christ heals you".«mt:Acts 9:33»«mt:Acts 9:34»{iAn}

## In the Bible

At Lydda, Peter said to Aeneas, "Jesus Christ heals you; rise and make your own bed", and he rose at once.«mt:Acts 9:34»

## Aeneas in the reference work

The International Standard Bible Encyclopedia gives only a brief note: Aeneas was a paralytic at Lydda who "had kept his bed eight years" and was miraculously healed by Peter (Acts 9:33-34).{iAn}
"""

ac=f"""**Achaia** was a district of the Peloponnesus whose name came to be used for Roman Greece, named in Acts and the letters for the churches there and for the proconsul Gallio.«mt:Acts 18:12»{iAc}

## In the Bible

Luke writes that "while Gallio was proconsul of Achaia, the Jews rose up against Paul with one accord".«mt:Acts 18:12» Apollos, wishing "to cross over to Achaia," was sent on with a letter from the brothers urging the disciples to welcome him.«mt:Acts 18:27» Paul resolved, "after passing through Macedonia and Achaia," to journey to Jerusalem.«mt:Acts 19:21» He calls the household of Stephanas "the firstfruits of Achaia".{P("1 Corinthians",16)}

## Achaia in the reference work

J. E. Harry, in the International Standard Bible Encyclopedia, describes Achaia first as the smallest country in the Peloponnesus, on the southern shore of the Corinthian Gulf, north of Arcadia and east of Elis, with Ionian settlers later crowded out by Achaeans, and a league of cities, the Achaean League, that was renewed in 280 BC and broken up when Corinth was destroyed in 146 BC. In Roman times, Harry says, the term covered the whole of Greece apart from Thessaly, and after the destruction of the League the whole of Greece was made a Roman province under that name, divided in 27 BC into Macedonia and Achaia. Harry cites Acts 18:12 and 18:27, takes "Greece" in Acts 20:2 to mean Achaia, notes that "Macedonia and Achaia" generally means all of Greece, and says that Romans 16:5, where the King James Version has "Achaia", should read "Asia", as in the Revised Version. Harry cites Paul's commendation of the churches of Achaia for their liberality (2 Corinthians 9:13).{iAc}
"""

at=f"""**Attalia** was a port city on the southern coast of Asia Minor in Pamphylia, where Paul and Barnabas went down after preaching in Perga and from which they sailed to Antioch.«mt:Acts 14:25»«mt:Acts 14:26»{iAt}

## In the Bible

After "having spoken the word in Perga, they went down to Attalia," and "from there sailed away to Antioch,"«mt:Acts 14:25»«mt:Acts 14:26»

## Attalia in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, says that the city was founded by Attalus II Philadelphus (159-138 BC), whence its name, which was corrupted in the Middle Ages to Satalia; its modern name is Adalia. Banks places it on a limestone terrace about 120 feet high near the mouth of the Catarrhactes River, and says that it did not enjoy the ecclesiastical importance of the neighboring Perga until Perga declined in 1084, when Attalia became a metropolis. Banks adds that the Seljuks restored its walls in 1214, that it long remained the chief port for ships from Syria and Egypt, that the Hadrian arch and the aqueduct remain, and that its chief exports were grain, cotton, licorice root and valonia.{iAt}
"""
pub([("aenon","Aenon","Where John was baptizing",ae,[]),("akeldama","Akeldama","The Field of Blood",ak,[]),("achaia","Achaia","Roman province of Greece",ac,[]),("attalia","Attalia","Port of Pamphylia",at,[])])
