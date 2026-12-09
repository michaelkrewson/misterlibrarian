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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iCh=isb('C/chorazin','Chorazin','W. Ewing'); jCh=ej('chorazin','Chorazin','M. Avi-Yonah and S. Gibson')
iCi=isb('C/cilicia','Cilicia','G. E. White'); jCi=ej('cilicia','Cilicia','I. Gafni')
iCo=isb('C/colossae','Colossae','E. J. Banks'); jCo=cite('New Catholic Encyclopedia, "Colossae" (E. H. Maly)',EJ+'colossae')
iDe=isb('D/decapolis','Decapolis','W. Ewing'); jDe=ej('decapolis','Decapolis','S. Applebaum and S. Gibson')
iEl=isb('E/elath-eloth','Elath; Eloth','W. Ewing'); jEl=ej('elath','Elath','M. Avi-Yonah')

ch=f"""**Chorazin** was a town in Galilee, near Capernaum, named in the Gospels only in Jesus' woe against the cities where he had done most of his mighty works; its ruins lie about two miles north of Capernaum.«mt:Matthew 11:21»«mt:Luke 10:13»{iCh}{jCh}

## In the Bible

"Then he began to reproach the cities in which most of his mighty works had been done, because they did not repent."«mt:Matthew 11:20» The reproach follows: "Woe to you, Chorazin! Woe to you, Bethsaida! For if the mighty works that were done in you had been done in Tyre and Sidon, they would have repented long ago in sackcloth and ashes."«mt:Matthew 11:21» Jesus adds that "it will be more bearable for Tyre and Sidon on the day of judgment than for you."«mt:Matthew 11:22» Luke has the same saying: "Woe to you, Chorazin! Woe to you, Bethsaida!"«mt:Luke 10:13» "But it will be more bearable for Tyre and Sidon at the judgment than for you."«mt:Luke 10:14»

## Chorazin in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the name appears only in the woe, which shows that the city must have been a place of some importance and highly privileged by the ministry of Jesus. Ewing writes that it was already deserted in the time of Eusebius, who places it 2 miles from Capernaum, and that it can hardly be doubted to be represented by the extensive ruins of Kerazeh on the heights north of Tell Chum, an utterly desolate site with a few carved stones among the heaps and traces of a Roman road to the main north-south highway at Khan Minyeh.{iCh}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, add that the Talmud says wheat was produced at Chorazin (Menahot 85a), that Eusebius reported it in ruins in the fourth century, and that Petrus Diaconus mentioned repeated Jewish attempts to rebuild it. They identify it with Khirbet Karazeh, 2 miles (3 km) north of Capernaum, first discussed by Robinson after the 1852 journey. The synagogue there was first excavated by H. Kohl and C. Watzinger between 1906 and 1909 and again by J. Ory in 1926, and Z. Yeivin excavated in 1962-64 and 1980-87, after which the layout of the town and the setting of the synagogue became clear. They describe a basalt basilica, 79 by 56 feet (24 by 17 m), with an ornate facade turned south toward Jerusalem, decorated with human figures and mythological ones such as Hercules, a Medusa and a centaur, and with scenes of a soldier and a vintage. A stone chair found inside may be a seat of Moses of the kind alluded to in Matthew 23:2,«mt:Matthew 23:2» though the entry says there are dissenting views; it carries an Aramaic inscription commemorating a benefactor, Judah son of Ishmael, who made the colonnade and its stairs. The entry says the date of the synagogue is still debated: the conventional date for Galilean-type synagogues is the second to third centuries, but recent research suggests the fourth or fifth. Beside it were a ritual bath and blocks of houses, one with a large oil press.{jCh}
"""

ci=f"""**Cilicia** was a district on the southeastern coast of Asia Minor between Pamphylia and Syria, home of Paul's native city Tarsus and a Roman province from the first century BC.«mt:Acts 21:39»«mt:Acts 22:3»{iCi}{jCi}

## In the Bible

Among those who disputed with Stephen were "some of those from the synagogue called that of the Freedmen and Cyrenians and Alexandrians, and of those from Cilicia and Asia."«mt:Acts 6:9» The letter of the Jerusalem council is addressed "to the brothers of the nations throughout Antioch and Syria and Cilicia,"«mt:Acts 15:23» and afterward Paul "passed through Syria and Cilicia, strengthening the congregations."«mt:Acts 15:41» Paul himself writes, "Then I went into the regions of Syria and Cilicia."{P("Galatians",1)}

Paul told the commander in Jerusalem, "I am a Jewish man, a Tarsian of Cilicia, a citizen of a city not without distinction,"«mt:Acts 21:39» and later, "born in Tarsus of Cilicia, but brought up in this city at the feet of Gamaliel."«mt:Acts 22:3» The Roman governor asked "what province he was from" and learned "that he was from Cilicia."«mt:Acts 23:34» On the voyage to Rome the party sailed "across the open sea along Cilicia and Pamphylia"«mt:Acts 27:5» to Myra of Lycia.

## Cilicia in the reference works

G. E. White, in the International Standard Bible Encyclopedia, describes a province in the southeast angle of Asia Minor, corresponding nearly with the modern vilayet of Adana, enclosed by the Taurus mountains, the Mediterranean and the Amanus range, divided into a mountainous western part (Tracheia) and a fertile eastern plain (Campestris or Pedias), and linked to the outside by two famous passes, the "Syrian Gates" toward Antioch and the "Cilician Gates" toward central and western Asia Minor. White says its earliest peoples must have been Hittites, that it appears as independent under Syennesis about 610 BC, that it passed under Persian rule while keeping its own kings, was ruled by the Seleucids from Antioch after Alexander, had pirates who made Cilicia Tracheia their home base and became the scourge of the Mediterranean until Pompey broke their power in 67-66 BC, and was governed by Cicero in 51-50 BC. White calls Saul of Tarsus its foremost citizen, and says Armenian settlers founded a kingdom there that the Turks ended in 1393.{iCi}

I. Gafni, in the Encyclopaedia Judaica, says Cilicia became part of the Seleucid empire after Alexander's death and a Roman province under Pompey in 65 BC, and that Tarsus has been identified by various authors with the biblical Tarshish, so that Josephus relates that Jonah embarked at Jaffa "to sail to Tarsus in Cilicia." Gafni notes that Alexander Yannai drew much of his mercenary force from Cilicia, that Herod visited it with his sons, and that Herod's great-granddaughter Berenice married Polemo, king of Cilicia; that Cilician Jews are named in Acts 6:9; that after the destruction of the Second Temple the rabbis Akiva and Nahum ben Simai are recorded there; that in the fourth century the patriarchs sent messengers to Cilicia to collect funds for Palestinian Jewry; and that rabbinic law used the "Cilician split bean" as a measure for the size of a leprous spot.{jCi}
"""

co=f"""**Colossae** was a city of Phrygia on the Lycus River, near Laodicea and Hierapolis, to whose church Paul wrote the letter to the Colossians.{P("Colossians",1)}«mt:Colossians 4:12»{iCo}{jCo}

## In the Bible

The letter is addressed "to the holy ones in Colossae, faithful brothers in Christ."{P("Colossians",1)} Its readers had learned the message "from Epaphras, our beloved fellow slave,"{P("Colossians",1)} who is later described as "one of you, a slave of Christ."«mt:Colossians 4:12» Paul says, "I bear him witness that he takes great pains for you and for those in Laodicea and those in Hierapolis."«mt:Colossians 4:13» He speaks of "how great a struggle I have for you, and for those in Laodicea, and for all who have not seen my face in the flesh,"«mt:Colossians 2:1» and directs that the letter be read "also in the congregation of the Laodiceans," and that the Colossians "read the one from Laodicea."«mt:Colossians 4:16» The letter warns against those "delighting in humility and the worship of the angels."«mt:Colossians 2:18»

## Colossae in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, places the city on the Lycus, 3 miles from Mount Cadmus, at the head of a gorge on the great highway from Ephesus to the Euphrates valley, 13 miles from Hierapolis and 10 from Laodicea. Banks says Herodotus and Xenophon both treat it as an important place early (Xerxes stopped there in 481 BC and Cyrus the Younger marched through in 401 BC), that it declined as Hierapolis and Laodicea grew, that it was known for a wool called collossinus, and that many Jews lived there. Banks takes Colossians 2:1 to mean Paul probably never visited, and credits Epaphras and Timothy with its Christianization; says the people worshipped angels, with Michael as chief and protecting saint; and writes that the Saracens overran the place in the seventh and eighth centuries, that the Turks destroyed the church in the twelfth century and the city disappeared, and that it was called Chonae in the Middle Ages and is now called Chonas. Banks lists the surviving ruins as a church, the foundation of a large theater and a necropolis.{iCo}

E. H. Maly, in the New Catholic Encyclopedia, calls Colossae the oldest of the three major cities of the Lycus Valley in southwestern Phrygia, on a route from Antioch in Pisidia to Ephesus, and says the population mixed Jewish, Greek and ancient Phrygian elements, with a Christian community mainly of Gentile origin, evangelized by the Colossian Epaphras. Maly says Paul does not seem to have visited it, that the city was abandoned in the eighth century, and that the site has not yet been excavated.{jCo}
"""

de=f"""**The Decapolis** (Greek *Dekapolis*, "ten cities") was a league or administrative grouping of Greek-style cities in southern Syria, the northern Jordan Valley and Transjordan in Roman times, a region named in the Gospels as one from which crowds followed Jesus, through which he passed, and where a healed man proclaimed what Jesus had done for him.«mt:Matthew 4:25»«mt:Mark 5:20»«mt:Mark 7:31»{iDe}{jDe}

## In the Bible

Matthew says that "large crowds followed him from Galilee and Decapolis and Jerusalem and Judea and beyond the Jordan."«mt:Matthew 4:25» In the account of a healing in Mark 5, the scene includes "a great herd of pigs feeding there on the mountainside,"«mt:Mark 5:11» and the healed man "went away and began to proclaim in the Decapolis how much Jesus had done for him, and everyone marveled."«mt:Mark 5:20» Later Jesus "went out from the region of Tyre and came through Sidon to the Sea of Galilee, through the middle of the region of the Decapolis."«mt:Mark 7:31»

## The Decapolis in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says Eusebius places the Decapolis "in the Peraea, round Hippos, Pella and Gadara," and that the league seems to have been constituted about the time of Pompey's campaign in Syria in 65 BC, with cities independent of the local tetrarchy, answerable to the governor of Syria, and entitled to coin their own money. Ewing gives Pliny's list of ten as Scythopolis (Beisan), Hippos (Susiyeh), Gadara (Umm Qeis), Pella (Fahil), Philadelphia ('Amman), Gerasa (Jerash), Dion, Canatha (Qanawat), Damascus and Raphana, notes that Scythopolis, the ancient Beth-shean and capital of the league, alone lay west of the Jordan, and that Ptolemy gives eighteen. Ewing writes that the Greek inhabitants were never on good terms with the Jews, and reads the herd of swine in Mark 5 as indicating contempt for what was probably regarded as Jewish prejudice.{iDe}

S. Applebaum and S. Gibson, in the Encyclopaedia Judaica, note that Josephus calls Scythopolis the largest of the cities, that Pliny names the same ten while admitting that other opinions existed, and that Hadrian's time adds Abila to the league. They write that most of the cities dated their civic eras from Pompey's conquest (63 BC), that some scholars therefore think Pompey founded the league by freeing the Greek cities Alexander Yannai had conquered, and that Pompey attached the cities to the province of Syria with autonomy and the right to mint coins; only one inscription mentioning the Decapolis has been found, and nothing is known of the legal bonds of the league. They add that, apart from Damascus and Kanatha, the cities formed a continuous bloc south and southeast of the Sea of Galilee along trade routes between northern Arabia and Syria; that Trajan transferred the southern cities to the new province of Arabia in AD 105-106; and that Jews lived in many of them, with violence between Jews and their neighbors in AD 44 and at the outbreak of the Jewish War in 66, when, according to Josephus, Gerasa alone protected its Jewish inhabitants. The entry also records Eusebius's report that a group of Jews who believed in Jesus fled from Jerusalem to Pella before AD 70.{jDe}
"""

el=f"""**Elath** (also Eloth; Greek *Ailath*, later Aila) was a Red Sea port in the land of Edom, named in the Bible beside Ezion-geber, the port where Solomon built his fleet.«mt:Deuteronomy 2:8»«mt:1 Kings 9:26»{iEl}{jEl}

## In the Bible

Moses recalls that Israel passed Edom "away from the road of the Arabah, from Elath and from Ezion-geber."«mt:Deuteronomy 2:8» "King Solomon made a fleet of ships at Ezion-geber, which is beside Eloth, on the shore of the Sea of Reeds, in the land of Edom."«mt:1 Kings 9:26» Of David's conquest of Edom, whose territory held the port: "He set garrisons in Edom; in all Edom he set garrisons, and all Edom became servants to David."«mt:2 Samuel 8:14» Of Jehoshaphat's ships: "Jehoshaphat made ships of Tarshish to go to Ophir for gold, and they did not go, for the ships were broken at Ezion-geber."«mt:1 Kings 22:48» Of Jehoram of Judah's reign: "Edom rebelled from under the hand of Judah and made a king over themselves."«mt:2 Kings 8:20» The International Standard Bible Encyclopedia and the Encyclopaedia Judaica connect Elath with Ezion-geber and with these Edomite events, and with two later passages: its rebuilding for Judah (2 Kings 14:22) and its loss under Ahaz (2 Kings 16:6).{iEl}{jEl}

## Elath in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, gives the Septuagint forms Ailath, Josephus's Ilanis and Eusebius's Aila, and infers that the Aramaic Ilan or Ilana was used as well as the Hebrew. Ewing says the name, "grove," was doubtless derived from sacred trees, and that Elath may be identical with El-paran of Genesis 14:6 and Elah of Genesis 36:41. Ewing holds that it passed to Israel when David conquered Edom and was important for the trade with South Arabia, that Edom shook off Judah under Jehoram but was again subdued under Amaziah and Uzziah, and that Rezin of Syria took it from Ahaz, after which the Jews were driven out and the Syrians (Edomites?) took permanent possession. Ewing identifies it with the modern 'Aqaba, at the head of the gulf.{iEl}

M. Avi-Yonah, in the Encyclopaedia Judaica, places the ancient harbor town in Transjordan at the northern end of the Red Sea near Ezion-geber. Avi-Yonah says that after Uzziah rebuilt it as Judah's Red Sea port Judahite control of the Negev ceased; that in the Hellenistic period it was a Ptolemaic port called Berenice and later a Nabatean port renamed Aila, from which an important commercial highway led to Gaza; that Aila remained a major port in Roman and Byzantine times, with the Tenth Legion and its headquarters moved there from Jerusalem in the third century; that Muslims gained control in the time of Muhammad and called the town Akaba; that Baldwin I of Jerusalem captured the port in 1116 and Saladin built a fortress there; and that by the fourteenth century it was almost deserted. Avi-Yonah locates the ancient site, with Nabatean, Roman, Byzantine and medieval remains, north of Akaba, in contrast to Ewing's identification with 'Aqaba.{jEl}

I. Noam and S. Gilboa, in the same entry, write that modern Eilat lies 3 miles (5 km) west of Akaba on a site then called Umm Rashrash, which Israeli forces occupied in March 1949, and that its population reached 42,100 by the end of 2002.{ej('elath','Elath','I. Noam and S. Gilboa')}
"""

pub([("chorazin","Chorazin","The Galilean town under Jesus' woe",ch,[]),
("cilicia","Cilicia","The home province of Paul's Tarsus",ci,[]),
("colossae","Colossae","The Phrygian city of Paul's letter",co,[]),
("decapolis","Decapolis","The league of ten Greek cities east of the Jordan",de,[]),
("elath","Elath","The Red Sea port of Edom",el,[])])
