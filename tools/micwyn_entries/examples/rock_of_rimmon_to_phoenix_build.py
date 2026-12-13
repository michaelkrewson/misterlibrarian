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

iRr=isb('R/rimmon-%281%29','Rimmon (1)','E. W. G. Masterman')
rr=f"""**The Rock of Rimmon** was the refuge to which six hundred men of Benjamin fled when their tribe was defeated at Gibeah.«mt:Judges 20:45»«mt:Judges 20:47»{iRr}

## In the Bible

After the battle the men of Benjamin turned toward the wilderness; thousands were cut down on the way,«mt:Judges 20:45» but six hundred reached the rock "and they stayed at the rock of Rimmon four months".«mt:Judges 20:47» At length the congregation sent to them there and proclaimed peace,«mt:Judges 21:13» and they returned and were given wives.«mt:Judges 21:14»

## Location

Masterman reports that the identification made by Robinson has been very generally accepted: a prominent conical hill some six miles north-northeast of Jeba, crowned by the village of Rummon, a site already known to Eusebius and Jerome.{iRr} Others would place the refuge in a large cavern on the south side of the Wadi Suweinit, near Jeba.{iRr}
"""

iAf=isb('A/appii-forum','Appii Forum','George H. Allen')
fa=f"""**The Forum of Appius** (the *Market of Appius*) was a town on the Appian Road south of Rome, where Christians from the city came to meet the apostle Paul on his way there as a prisoner.«mt:Acts 28:15»{iAf}

## In Acts

Paul landed at Puteoli and stayed seven days with believers there.«mt:Acts 28:13»«mt:Acts 28:14» Hearing of his arrival, brothers from Rome came out "as far as the Forum of Appius and Three Taverns; and Paul, seeing them and giving thanks to God, took courage".«mt:Acts 28:15»

## The town

The town stood at the forty-third milestone from Rome, a day's journey for an energetic traveler.{iAf} It probably dates from the time of Appius Claudius Caecus, who laid out the road from Rome to Capua in 312 BC, and in the first century it had the rank of a municipality.{iAf} Its importance came chiefly from a canal beside the road through the Pontine Marshes, on which travelers often made that stage by night in boats drawn by mules.{iAf} The poet Horace left a lively account of the journey, with its pushing innkeepers, bad water, gnats, frogs and slow muleteers.{iAf}
"""

iTt=isb('T/taverns-three','Taverns, Three','George H. Allen')
tt=f"""**The Three Taverns** (Latin *Tres Tabernae*) was a station on the Appian Road, where one party of Christians from Rome waited to greet the apostle Paul.«mt:Acts 28:15»{iTt}

## In Acts

When news came that Paul had arrived at Puteoli, believers in Rome went out to meet him "as far as the Forum of Appius and Three Taverns", and the sight of them gave Paul courage.«mt:Acts 28:15» Allen understands that one group went on as far as the Forum of Appius while another waited at Three Taverns.{iTt}

## The station

According to the Roman road itineraries it stood at the thirty-third milestone, about thirty English miles from Rome.{iTt} A road from Antium to Norba crossed there, which made it a meeting point of traffic.{iTt} Farther down the Appian Road, toward the Forum of Appius, the highway entered the region of the Pontine Marshes.{iTt} Cicero mentions the place in his letters to Atticus.{iTt}
"""

iPh=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), article on the Cretan harbor (W. M. Calder)','https://www.internationalstandardbible.com/P/phoenix.html')
sm=f"""**Salmone** was a headland of Crete, mentioned in the account of the apostle Paul's voyage to Rome.«mt:Acts 27:7»{iPh}

## In Acts

The ship carrying Paul made slow headway along the coast of Asia Minor, and off Cnidus the wind would not let it go farther. "We sailed under Crete, off Salmone",«mt:Acts 27:7» and then coasted with difficulty to a place called Fair Havens, near the city of Lasea.«mt:Acts 27:8»

## The cape

Calder identifies Salmone with the headland now called Cape Sidero, at the northeast corner of the island.{iPh} From there a sailing ship could follow the south coast, sheltered by the mountains from the violent northwest wind, as far as Cape Matala, where the coast turns and the shelter ends.{iPh}
"""

ph=f"""**Phoenix** was a harbor on the coast of Crete where the pilot and most of those aboard Paul's ship hoped to spend the winter.«mt:Acts 27:11»«mt:Acts 27:12»{iPh}

## In Acts

Fair Havens was unsuitable for wintering, and the majority advised sailing on, "if somehow they could reach Phoenix and winter there, a harbor of Crete looking down the southwest wind and down the northwest wind".«mt:Acts 27:12» Paul had warned against the voyage.«mt:Acts 27:10» The ship set out with a gentle south wind, but a violent wind called Euraquilo soon struck it.«mt:Acts 27:13»«mt:Acts 27:14»

## Location

Calder holds that the only safe harbor on the south coast able to take so large a grain ship is the one beside the village of Loutro, and that the ancient authorities all put Phoenix in that neighborhood.{iPh} An inscription of the reign of Trajan found at Loutro shows that Egyptian grain ships used to lie up there for the winter.{iPh}

There is one serious difficulty: the words of Acts would ordinarily mean *looking toward the southwest and northwest*, while the Loutro harbor faces east.{iPh} This led Bishop Wordsworth to identify the harbor with an open roadstead on the western side of the isthmus on which Loutro stands, but that is not a suitable place for wintering. Calder prefers either to take the phrase as sailors' language for the direction in which those winds blow, which fits Loutro exactly, or to suppose that the writer, who never saw the harbor, described it mistakenly.{iPh}
"""

pub([("rock-of-rimmon","The Rock of Rimmon","The refuge of six hundred Benjaminites",rr,[]),
("forum-of-appius","The Forum of Appius","A town on the Appian Road where Paul was met",fa,[]),
("three-taverns","The Three Taverns","A station on the road to Rome",tt,[]),
("salmone","Salmone","A headland of Crete on Paul's voyage",sm,[]),
("phoenix-crete","Phoenix (harbor of Crete)","The winter harbor Paul's ship never reached",ph,[])])
