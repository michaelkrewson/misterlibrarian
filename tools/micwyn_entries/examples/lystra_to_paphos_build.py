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
iLy=isb('L/lystra','Lystra','W. M. Calder'); iTh=isb('T/thyatira','Thyatira','E. J. Banks'); iTr=isb('T/troas','Troas','E. J. Banks'); iPe=isb('P/perga','Perga','E. J. Banks'); iPa=isb('P/paphos','Paphos','Marcus N. Tod')

ly=f"""**Lystra** was a city of Lycaonia, a Roman colony in the south of the province of Galatia, where Paul healed a lame man and the crowds took Barnabas and Paul for Zeus and Hermes, and where Timothy lived.«mt:Acts 14:12»«mt:Acts 16:1»{iLy}

## In the Bible

Paul and Barnabas fled "to the cities of Lycaonia, Lystra and Derbe".«mt:Acts 14:6» At Lystra "a certain man in Lystra was sitting, powerless in his feet," who had never walked.«mt:Acts 14:8» The crowds cried out "saying in Lycaonian" that the gods had come down,«mt:Acts 14:11» and "they began calling Barnabas Zeus, and Paul Hermes".«mt:Acts 14:12» Jews from Antioch and Iconium then won over the crowds and stoned Paul.«mt:Acts 14:19» Later "a certain disciple was there, named Timothy, the son of a believing Jewish woman, but of a Greek father".«mt:Acts 16:1»

## Lystra in the reference work

W. M. Calder, in the International Standard Bible Encyclopedia, counts four visits of Paul to Lystra (Acts 14:6, 14:21, 16:1 and, on the South Galatian view, 18:23) and says that it is named in 2 Timothy 3:10-11 as one of the places where Paul suffered persecution. Calder says that Lystra owed its importance to its being made a Roman colony by Augustus, and that Leake placed it at a hill near Khatyn Serai, 18 miles south-southwest of Iconium, a placing proved correct by an inscription Sterrett found in 1885. Calder holds that the people who worshiped Paul and Barnabas were native Lycaonians, as the phrase for their own language in Acts 14:11 shows, and cites two inscriptions found near Lystra in 1909, one naming priests of Zeus and one a statue of Hermes dedicated along with a dial to Zeus, as showing a native cult under a thin Greek disguise, with Zeus and Hermes the Greek versions of a Father-god and Son-god of the Anatolian system.{iLy}
"""

th=f"""**Thyatira** was a wealthy town of Lydia in the Roman province of Asia, famous for its trade guilds, the home of Lydia the seller of purple and the seat of one of the seven congregations addressed in Revelation.«mt:Acts 16:14»«mt:Revelation 2:18»{iTh}

## In the Bible

Lydia was "a seller of purple from the city of Thyatira".«mt:Acts 16:14» Revelation addresses "the angel of the congregation in Thyatira".«mt:Revelation 2:18»

## Thyatira in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, describes a town in the northern part of the old Lydian country, on the river Lycus, which was small and insignificant until Seleucus Nicator refounded it (301-281 BC), standing on the lesser road between Pergamos and Sardis and growing to be a commercial center but never a metropolis. Banks reports that the name means "the castle of Thya", that before Nicator the place was regarded as holy for its temple of the ancient Lydian god Tyrimnos, and that another temple, of Sambethe, had a prophetess whom some suppose to be the woman of Revelation 2:20. Banks stresses its trade guilds, among them coppersmiths and dyers, suggests that Lydia was a member of the dyers' guild, and notes that the guilds' ties to pagan feasts made Christianity face the greatest opposition there. In Banks's time the town was Ak-Hissar, "white castle", with some of Caracalla's buildings still standing.{iTh}
"""

tr=f"""**Troas** was the chief city in the northwest of Asia Minor, on the coast of Mysia, where Paul sailed from, stayed seven days, and raised Eutychus.«mt:Acts 16:8»«mt:Acts 20:6»{iTr}

## In the Bible

After Mysia, Paul's company "went down to Troas."«mt:Acts 16:8» Later "we sailed away from Philippi after the days of Unleavened Bread, and came to them at Troas in five days, where we stayed seven days."«mt:Acts 20:6» Paul himself writes of coming "to Troas to preach the gospel of Christ".{P("2 Corinthians",2)}

## Troas in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, describes the city as called Antigona Troas by its founder Antigonus and after 300 BC Alexander Troas, a name given by Lysimachus, and says that it became Roman in 133 BC and a colonia independent of the governor of Asia under Augustus. Banks adds that the name also covers the surrounding district, the Troad, that it was a bishopric in Byzantine times, and that its ruins at Eski Stambul have long been a quarry, with the columns of its public buildings taken to Constantinople for a mosque, a theater, temple and gymnasium visible, and a large aqueduct built in the time of Trajan.{iTr}
"""

pe=f"""**Perga** was an important city of Pamphylia on the river Cestris, which Paul and Barnabas reached from Paphos, and where John Mark left them to return to Jerusalem.«mt:Acts 13:13»«mt:Acts 14:25»{iPe}

## In the Bible

"Paul and those with him, putting out to sea from Paphos, came to Perga in Pamphylia", where John returned to Jerusalem.«mt:Acts 13:13» On the return they preached there: "having spoken the word in Perga, they went down to Attalia,"«mt:Acts 14:25» which the reference work puts twelve miles from Perga.{iPe}

## Perga in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, places Perga twelve miles northeast of Attalia and says that Paul, Barnabas and John Mark visited it on the first journey and may have preached there two years later. Banks explains that its walls seem to date from the Seleucid period or the third century BC, that its coins mention it as a metropolis until 286 AD, that it was the bishopric of Western Pamphylia though never a stronghold of Christianity, and that Attalia took its place as metropolis in 1084. Banks adds that Perga was the seat of the local goddess, corresponding to Artemis, shown on coins as a huntress, and that its ruins, now called Murtana, include a theater seating 13,000 and an acropolis, with a platform that some think a temple of the goddess Leto and others an early church.{iPe}
"""

pa=f"""**Paphos** was a city at the southwestern end of Cyprus, the residence of the Roman proconsul Sergius Paulus, where the apostles met Bar-Jesus the magician.«mt:Acts 13:6»«mt:Acts 13:7»{iPa}

## In the Bible

Luke says they went "through the whole island as far as Paphos,"«mt:Acts 13:6» and found a Jew named Bar-Jesus, a magician and false prophet, who "was with the proconsul Sergius Paulus, a man of understanding."«mt:Acts 13:7» From Paphos Paul and those with him put out to sea for Perga.«mt:Acts 13:13»

## Paphos in the reference work

Marcus N. Tod, in the International Standard Bible Encyclopedia, distinguishes two towns, Old Paphos (modern Kouklia) and New Paphos (modern Baffa), a seaport about ten miles northwest, and says that Luke's Paphos is strictly New Paphos. Tod traces Old Paphos from its legendary founding by Cinyras to Egyptian rule from 310 BC and the Roman annexation of Cyprus in 58 BC, and says New Paphos was restored by Augustus in 15 BC and renamed Augusta, becoming the island's administrative capital. Tod describes the famous cult of a goddess of nature, identified with Aphrodite, represented by a white conical stone, and reports that excavation has found a Roman-period complex at Old Paphos. Tod says the proconsul sent for the apostles and professed faith after Elymas was struck blind, notes that Paul did not revisit Paphos, and mentions that Tychicus is said to have been martyred there.{iPa}
"""
pub([("lystra","Lystra","City where Paul was taken for Hermes",ly,[]),("thyatira","Thyatira","Town of guilds and of Lydia",th,[]),("troas","Troas","Port of Paul's sailing and of Eutychus",tr,[]),("perga","Perga","City of Pamphylia",pe,[]),("paphos","Paphos","Cyprus city of the proconsul",pa,[])])
