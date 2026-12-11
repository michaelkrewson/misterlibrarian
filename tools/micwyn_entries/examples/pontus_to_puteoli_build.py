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
iPo=isb('P/pontus','Pontus','G. E. White'); iAr=isb('A/areopagus','Areopagus','J. E. Harry'); iBs=isb('B/beth-shemesh','Beth-shemesh','M. G. Kyle'); iSm=isb('S/smyrna','Smyrna','E. J. Banks'); iPu=isb('P/puteoli','Puteoli','George H. Allen')

po=f"""**Pontus** was a province in the northeast of Asia Minor along the south shore of the Black Sea, home of Jews at Jerusalem on the day of Pentecost and of Aquila, the husband of Priscilla.«mt:Acts 2:9»«mt:Acts 18:2»{iPo}

## In the Bible

Among those dwelling in Jerusalem at Pentecost were people from "Cappadocia, Pontus and Asia".«mt:Acts 2:9» Paul found "a certain Jew named Aquila, a man of Pontus by birth".«mt:Acts 18:2» Peter writes "to the chosen exiles of the Dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia".{P("1 Peter",1)}

## Pontus in the reference work

G. E. White, in the International Standard Bible Encyclopedia, says the name was geographical, first used for the part of Cappadocia bordering the "Pontus", or Black Sea, and that Pontus proper ran from the Halys River on the west to Colchis on the east, a narrow fertile coast backed by a mountain range, once heavily forested. White traces Hittite and Assyrian traces, the Greek colonies from Miletus and Sinope (Amisus, Trebizond), Persian satraps, and the rise of Mithradates VI, born at Sinope in 136 BC, who ordered the massacre of 80,000 Romans in 88 BC and was finally beaten by Pompey after wars under Sulla and Lucullus. White adds that the Romans joined most of Pontus to Bithynia, that the eastern part stayed a kingdom under Polemon and his house until 63 AD, that traditions link Andrew and Thaddeus to the region, and that Pliny found many Christians there in 111-113 AD. The article ends with the empire of Trebizond, founded in 1204 and taken by Mohammed the Conqueror in 1461.{iPo}
"""

ar=f"""**Areopagus** was the Hill of Ares in Athens, the seat of the ancient court of that name, where Paul addressed the Athenians.«mt:Acts 17:22»{iAr}

## In the Bible

In Athens they "led him to the Areopagus"«mt:Acts 17:19» to ask about his new teaching, and Paul, "standing in the middle of the Areopagus", said, "Men of Athens, in every respect I see you as very much given to the fear of divinities."«mt:Acts 17:22» Of those who believed, "some men joined him and believed, among whom were also Dionysius the Areopagite and a woman named Damaris, and others with them."«mt:Acts 17:34»

## Areopagus in the reference work

J. E. Harry, in the International Standard Bible Encyclopedia, describes the Areopagus as a spur jutting from the western end of the Acropolis, with old rock-cut steps, seats smoothed in the stone and grottoes beneath, above the old Athenian market-place. Harry sets Paul's speech in that surrounding, among Stoics and Epicureans, with the display of statues and offerings as the starting point of the apostle's address and the altar to an unknown god, and reads the argument as made from the Stoic rather than the Hebrew point of view and heard with disappointment when it came to the resurrection. Harry then gives the history of the court: of mythical origin, with power over capital cases, drawn from 594 BC from archons who had served well, losing nearly all jurisdiction under the law of Ephialtes in 460 and regaining its old rights in 403, existing under Claudius, and probably abolished by Vespasian. Harry refers readers to Conybeare and Howson and to Ramsay on whether Paul was formally tried.{iAr}
"""

bs=f"""**Beth-shemesh** is the name of several places; the best known is the town on the northern border of Judah, in the western lowland, to which the Philistines sent back the ark.«mt:1 Samuel 6:12»{iBs}

## In the Bible

Judah's border "went down to Beth-shemesh".«mt:Joshua 15:10» The Philistines said that if the cows took the ark by the road to Beth-shemesh it was Jehovah's doing,«mt:1 Samuel 6:9» and "the cows went straight on the road, on the road to Beth-shemesh".«mt:1 Samuel 6:12» The town was among the Levitical cities, "Beth-shemesh with its pasture-land",«mt:Joshua 21:16» and was in the district of the son of Deker.«mt:1 Kings 4:9» Issachar's border "reached to Tabor, and Shahazimah, and Beth-shemesh",«mt:Joshua 19:22» and a Beth-shemesh is among the cities of Naphtali.«mt:Joshua 19:38»

## Beth-shemesh in the reference work

M. G. Kyle, in the International Standard Bible Encyclopedia, takes the name to arise from a sanctuary of the solar deity and finds four places in the Bible. The first is Beth-shemesh of Judah, which Kyle fixes near the western lowland by the return of the ark, the commissariat list of Solomon, the Philistine raid in 2 Chronicles 28:18 and the battle of Amaziah and Jehoash there, and identifies with fair certainty with the modern Ain Shems. The second is on the border of Issachar, of unknown location, and the third a city of Naphtali, which Kyle thinks may have been near Beth-anath, and where the Canaanites were not driven out. The fourth is the Beth-shemesh in Egypt of Jeremiah 43:13, which the Septuagint identifies with Heliopolis; Kyle weighs the doubts, including Jeremiah's balance of it against the houses of the gods of Egypt, and decides to accept the Septuagint's identification until there is more light.{iBs}
"""

sm=f"""**Smyrna** was a large harbor city on the west coast of Asia Minor, the home of one of the seven congregations addressed in the book of Revelation.«mt:Revelation 2:8»{iSm}

## In the Bible

John is told to send his scroll to the seven congregations, "to Ephesus, and to Smyrna, and to Pergamum".{P("Revelation",1)} The message begins, "to the angel of the congregation in Smyrna write",«mt:Revelation 2:8» and speaks of "your affliction and your poverty — but you are rich".«mt:Revelation 2:9» It urges, "Be faithful until death, and I will give you the crown of life."«mt:Revelation 2:10»

## Smyrna in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, describes Smyrna at the head of a gulf reaching thirty miles inland: taken by Aeolian Greeks about 1100 BC, Ionian in 688 BC, taken by the Lydians in 627 BC, and rebuilt on a new site by Lysimachus between 301 and 281 BC. Banks calls it in Roman times the most brilliant city of Asia Minor, rivaling Pergamos and Ephesus, with wide paved streets, a theater seating 20,000, a temple to Tiberius built in 23 AD and a famed Golden Street, and a claimant to be the birthplace of Homer. Banks notes that Polycarp, bishop of Smyrna, was martyred there, with the Jews said to have brought wood for the fire, and that earthquakes struck it in 178-80 AD without destroying it. Banks adds that Smyrna fell to the Turks in 1424, and that in the early twentieth century it was the largest city in Asia Minor, with about 250,000 people.{iSm}
"""

pu=f"""**Puteoli** was a port of Campania on the Gulf of Naples where Paul's ship landed and he stayed seven days with a group of brothers before going on to Rome.«mt:Acts 28:13»«mt:Acts 28:14»{iPu}

## In the Bible

Luke writes: "after one day, a south wind springing up, we came on the second day to Puteoli,"«mt:Acts 28:13» "where we found brothers and were urged to stay with them seven days; and so we came to Rome."«mt:Acts 28:14» The ship had called first at Syracuse, where "we stayed three days".«mt:Acts 28:12»

## Puteoli in the reference work

George H. Allen, in the International Standard Bible Encyclopedia, places Puteoli, modern Pozzuoli, on the northern shore of a recess of the Gulf of Naples, a colony of Cumae. Allen dates its first definite event to 214 BC, when a Roman garrison repulsed Hannibal before its walls, and says it became a Roman colony in 194 BC, the first Roman port on the gulf. Allen says it was the chief seaport of Rome before Claudius built an artificial harbor, receiving Egyptian grain and oriental wares, with a mole at least 418 yards long and a population thought to approach 100,000 under Claudius and Nero. Allen adds that its volcanic dust gave the cement pozzolana, that Cicero's villa there was chosen for the burial of Hadrian, and that Paul found a Christian community and stopped seven days, the ordinary route to Rome then running about 142 miles along the Via Appia.{iPu}
"""
pub([("pontus","Pontus","Province on the Black Sea",po,[]),("areopagus","Areopagus","Hill of Ares at Athens",ar,[]),("beth-shemesh","Beth-shemesh","Town on Judah's border",bs,[]),("smyrna","Smyrna","Harbor city of Asia",sm,[]),("puteoli","Puteoli","Port on the Gulf of Naples",pu,[])])
