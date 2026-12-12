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
iNi=isb('N/nicolaus-nicolas','Nicolaus; Nicolas','S. F. Hunter'); iUp=isb('U/upper-chamber-upper-room','Upper Chamber; Upper Room','James Orr'); iMi=isb('M/mizpah-mizpeh','Mizpah; Mizpeh','W. Ewing'); iTa=isb('T/tarsus','Tarsus','M. N. Tod'); iEp=isb('E/epicureans','Epicureans','T. Rees')

ni=f"""**Nicolaus of Antioch** was one of the seven men chosen in the Jerusalem church to oversee the daily distribution, and the only one of them described as a proselyte.«mt:Acts 6:5»{iNi}

## In the Bible

The brothers are told to look out from among themselves for "seven men of good testimony, full of Spirit and wisdom".«mt:Acts 6:3» The list of the seven ends with "Nicolaus, a proselyte of Antioch".«mt:Acts 6:5» Revelation's letters mention the Nicolaitans: "you too have some who hold the teaching of the Nicolaitans".«mt:Revelation 2:15»

## Nicolaus in the reference work

The International Standard Bible Encyclopedia article by Hunter says Nicolaus was one of the seven chosen to oversee the daily ministration to the poor of the church in Jerusalem, and that, since he is called a proselyte of Antioch, the other six were probably Jews by birth.{iNi} Hunter calls this the first recorded case of a proselyte being admitted to office in the church.{iNi}

Hunter reports that some of the church Fathers (Irenaeus, Hippolytus and Pseudo-Tertullian) state that Nicolaus founded the sect of the Nicolaitans, while other Fathers seem to suggest that this was a vain claim made by the sect to gain apostolic authority.{iNi} Hunter offers the possibility that the sect's opinions were an antinomian exaggeration of the preaching of Nicolaus.{iNi}
"""

up=f"""**The upper room** is a room on an upper floor of a house; the New Testament uses the term for the large room where Jesus ate the last supper and for the room where the disciples stayed in Jerusalem.«mt:Mark 14:15»{iUp}

## In the Bible

Jesus tells two disciples that the householder "will show you a large upper room, furnished and ready."«mt:Mark 14:15» Luke has "a large upper room, furnished".«mt:Luke 22:12» After the ascension the eleven "went up into the upper room where they were staying".{P("Acts",1)} In a later scene in Acts, "there were many lamps in the upper room where we were gathered".«mt:Acts 20:8»

The Old Testament has the same kind of room. Ehud found the king of Moab "sitting alone in his cool upper room",{P("Judges",3)} and Ahaziah "fell through the lattice in his upper chamber that was in Samaria".{P("2 Kings",1)}

## The upper room in the reference work

The International Standard Bible Encyclopedia article by Orr lists the Hebrew word for the upper chamber (in 2 Kings 1:2) and two Greek words, one used in Mark 14:15 and Luke 22:12 and the other in Acts 1:13, 9:37, 9:39 and 20:8.{iUp} Orr says the room in Judges 3:20, rendered a summer parlor in the English Revised Version with the margin upper chamber of cooling, was probably a roof-chamber, and that Ahaziah's upper chamber was evidently on the second story of the building.{iUp} Orr treats the large upper room of the last supper, with that of Acts 1:13, as plainly an upper-story chamber, and places the room of Acts 20:8 on the third story; the upper chambers of the temple (1 Chronicles 28:11; 2 Chronicles 3:9) are referred to the article on the temple.{iUp}
"""

mi=f"""**Mizpah** (also Mizpeh) is a Hebrew name meaning "outlook" or "watchtower", borne by several places on high ground, among them a town of Benjamin where Israel gathered under Samuel and where Gedaliah was governor.«mt:1 Samuel 7:5»{iMi}

## In the Bible

In Gilead, Jephthah "passed through Mizpeh of Gilead",«mt:Judges 11:29» and the children of Israel "gathered and camped at Mizpah" against Ammon.«mt:Judges 10:17» In the north, the Hivite lived "under Hermon in the land of Mizpah",«mt:Joshua 11:3» and the fleeing coalition was pursued "as far as the valley of Mizpeh eastward".«mt:Joshua 11:8» In Benjamin, "all the sons of Israel went out" and the congregation assembled "to Jehovah at Mizpah",«mt:Judges 20:1» and Samuel said, "Gather all Israel to Mizpah".«mt:1 Samuel 7:5» Asa "built with them Geba of Benjamin and Mizpah" from the stones of Ramah.«mt:1 Kings 15:22» After the fall of Jerusalem the Babylonians made Gedaliah governor of the remnant at Mizpah (2 Kings 25:23; Jeremiah 40-41).{iMi}

## Mizpah in the reference work

The International Standard Bible Encyclopedia article by Ewing notes that the name is pointed both ways in Hebrew, usually with the article, and distinguishes six.{iMi} The first is Mizpah of Gilead, where Jacob and Laban parted and Jephthah had his home, taken by Judas Maccabeus; Ewing says its site is uncertain, mentioning a ruin called Macfa northwest of Jerash found by Schumacher.{iMi} The second is the "land" and "valley" of Mizpah on the southwest slopes of Hermon, northeast of the Waters of Merom; Robinson suggested Mutallah, but Ewing agrees with Buhl in preferring the ancient castle above Banias.{iMi} The third is a town in the Shephelah of Judah named with Lachish, which Van de Velde and Guerin place at Tell ec-Cafiyeh.{iMi}

The fourth is Mizpah of Benjamin, and Ewing gives it the most space: the assembly of Israel after the affair of the Levite's concubine, Samuel's assembly and victory over the Philistines, the choosing of Saul, Asa's fortification, and Gedaliah's governorship, ending with Ishmael's murder of Gedaliah and the pilgrims, whose bodies he threw into the cistern Asa had made.{iMi} Ewing records two proposed sites: Tell Nasbeh, which Ewing considers ruled out by Jeremiah 41:10, since Ishmael's eastward flight would never have brought him from there to the great waters in Gibeon, and Neby Samwil, which Ewing finds more probable.{iMi} Ewing cites the Maccabean statement that Mizpah had been a place of prayer for Israel and calls it an ancient sanctuary.{iMi} The fifth is Mizpeh of Moab, to which David took his parents (1 Samuel 22:3), possibly the modern Kerak; and the sixth is a Mizpeh of the wilderness near Tekoa that Ewing suggests should be read in 2 Chronicles 20:24.{iMi}
"""

ta=f"""**Tarsus** was the chief city of Cilicia, in the southeast of Asia Minor, and the city where Paul was born.«mt:Acts 22:3»{iTa}

## In the Bible

The Lord tells Ananias to seek "a man named Saul, a Tarsian".«mt:Acts 9:11» Paul tells the tribune he is "a Tarsian of Cilicia, a citizen of a city not without distinction",«mt:Acts 21:39» and later, "born in Tarsus of Cilicia".«mt:Acts 22:3» After the plot against his life in Jerusalem, the brothers "brought him down to Caesarea and sent him off to Tarsus."«mt:Acts 9:30» Later Barnabas "went out to Tarsus to search for Saul".«mt:Acts 11:25» When the tribune says he paid a large sum for his citizenship, Paul answers, "But I was born so".«mt:Acts 22:28»

## Tarsus in the reference work

The International Standard Bible Encyclopedia article on Tarsus places it on both banks of the Cydnus in a fertile plain about 10 miles from the coast, with a lake harbor about 6 miles below the city, and notes that the Cilician Gates, a gorge widened into a wagon road, was the chief highway between Cilicia and the interior.{iTa} The article says that the foundation legends are unreliable, and that the earliest historical record is the Black Obelisk of Shalmaneser, about 850 BC, which lists it among the places the Assyrian king captured; later it was the seat of a Persian satrapy and then under the Seleucids, and was reorganized as an autonomous Greek city probably in 171 BC under Antiochus IV.{iTa} It became the capital of a Roman province under Pompey, received Julius Caesar enthusiastically when he passed through in 47 BC, was favored by Antony and had its free status confirmed by Augustus.{iTa}

The article draws on Strabo for Tarsus as a center of learning, which in his judgment surpassed Athens and Alexandria, and for the reform of its constitution under Augustus by the Stoic Athenodorus.{iTa} It weighs this against the more critical account of Philostratus and holds that Strabo, a contemporary and accurate historian, must outweigh it.{iTa}

On Paul, the article takes the pride of Acts 21:39 to be justified by the city's greatness, thinks it probable that Paul's forefathers were among the Jews settled there by Antiochus Epiphanes, and notes that Paul's father already held Roman citizenship.{iTa} It calls the search for Tarsian influence on Paul's life and writings fascinating but elusive, concluding that, apart from the trade Paul learned, the effects of his surroundings cannot be gauged with precision, and, following Ramsay's chronology, puts about eight years at Tarsus after Acts 9:30.{iTa}
"""

ep=f"""**The Epicureans** were followers of the philosopher Epicurus, one of the two schools of philosophers who engaged Paul at Athens.«mt:Acts 17:18»{iEp}

## In the Bible

In Athens, "some of the Epicurean and Stoic philosophers engaged him".«mt:Acts 17:18»

## The Epicureans in the reference work

The International Standard Bible Encyclopedia article by Rees says Epicurus was born in Samos in 341 BC, taught first in Asia Minor and then in Athens until his death in 270 BC, and that the school kept its original form with little development or dissent.{iEp} Rees holds that political and social conditions, after the breakup of the Greek city-states, produced a demand for philosophy as a theory of conduct and an art of living.{iEp}

Rees classes the ethics as egoistic hedonism: happiness is the aim of life, and happiness is defined as pleasure, though Rees stresses that Epicurus meant freedom from pain in the body and trouble in the soul, not the pleasures of the prodigal, and notes that the philosopher's own life was simple.{iEp} Rees says the goal was imperturbability of mind, which the Stoics also sought.{iEp} Rees finds the system's defect in its extreme individualism: justice rests on a social compact, and friendship is cultivated for the happiness it brings.{iEp}

For its view of the world Epicurus fell back, Rees says, on the atomic theory of Democritus, with atoms moving through the void; the soul too is made of atoms and dissolves at death, and the gods, though retained, dwell outside the worlds in untroubled repose and take no concern in human affairs.{iEp} Rees explains the school's success by the charm of Epicurus, the clarity of the system, and its relief from fear of the gods and of punishment after death.{iEp} In Rees's judgment the teaching Paul brought to Athens, of a God who became man, died, rose, and would judge all, was the complete antithesis of this, and appeared to an Epicurean as the revival of old and hated superstitions.{iEp}
"""

pub([("nicolaus","Nicolaus of Antioch","One of the seven of Acts 6, a proselyte of Antioch",ni,[]),
("upper-room","Upper room","A room on an upper floor, in the Old and New Testaments",up,[]),
("mizpah-benjamin","Mizpah (places in the Bible)","'Outlook' or 'watchtower': several places, chiefly Mizpah of Benjamin",mi,[]),
("tarsus","Tarsus","The chief city of Cilicia and Paul's birthplace",ta,[]),
("epicureans","Epicureans","The school of Epicurus, met by Paul at Athens",ep,[])])
