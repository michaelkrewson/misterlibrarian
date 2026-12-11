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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iAb=isb('A/abaddon','Abaddon','Willis J. Beecher'); jAb=ej('abaddon','Abaddon'); iAp=isb('A/apollyon','Apollyon','Louis Matthew Sweet'); iAn=isb('A/antioch-of-pisidia','Antioch, of Pisidia','W. M. Calder'); iEl=isb('E/elkoshite','Elkoshite','Walter R. Betteridge'); iIt=isb('I/italy','Italy','George H. Allen'); iSe=isb('S/seleucia','Seleucia','W. M. Christie')

ab=f"""**Abaddon** is a Hebrew name meaning "ruin" or "destruction", used in the Old Testament for the realm of the dead and in Revelation for the angel who is king over the Abyss.«mt:Revelation 9:11»{iAb}

## In the Bible

Proverbs says that "Sheol and Abaddon are before Jehovah".«mt:Proverbs 15:11» In Revelation the locusts "have over them as king the angel of the Abyss; his name in Hebrew is Abaddon, and in Greek he has the name Apollyon."«mt:Revelation 9:11»

## Abaddon in the reference work

The International Standard Bible Encyclopedia article by Beecher takes the stem idea of the Hebrew word to be intransitive: perishing or being in a ruined state, rather than being destroyed.{iAb} Beecher counts six occurrences in the Old Testament, always as a place name in the way Sheol is, and notes that it stands beside Sheol in three passages (Job 26:6, Proverbs 15:11, Proverbs 27:20), and beside death, the grave and a phrase about rooting out increase in the other three.{iAb} Beecher describes the place as the world of the dead in its dismal, destructive aspect, one that only God understands, where no declarations of God's lovingkindness are made (Psalm 88:11).{iAb}

In the New Testament the word occurs once, and Beecher says the personalization becomes sharp: Abaddon is there not the world of the dead but the angel who reigns over it, with Apollyon as the Greek equivalent of the name.{iAb} Beecher adds that Bunyan's Pilgrim's Progress made this figure familiar, and judges the efforts to connect Abaddon with the evil spirit Asmodeus of Tobit or with the destroyer of the Wisdom of Solomon to be groundless.{iAb}

## Where the works differ

The International Standard Bible Encyclopedia carries a second article, on Apollyon, in which Sweet lists five Old Testament passages (Job 26:6; 28:22; 31:12; Psalm 88:11; Proverbs 15:11) and reads the Hebrew word as the place or condition of utter ruin reserved for the wicked in the realm of the dead, with a moral emphasis.{iAp} Beecher's article, by contrast, counts six passages, including Proverbs 27:20, and describes the dismal world of the dead as a whole.{iAb} Sweet takes Apollyon as a personification rather than as Satan, part of an ideal picture of destructive forces pictured as locusts, and notes that the picture differs from the Talmud tradition in which Abaddon, together with Death, presides over six destroying angels.{iAp}

The Encyclopaedia Judaica (unsigned) renders the Hebrew word as meaning a place of destruction, lists five passages from the Wisdom literature (Job 26:6; 28:22; 31:12; Proverbs 15:11; Psalm 88:12), and gives its Jewish afterlife: the Talmud names Abaddon the second of the seven names of Gehenna, with Psalm 88:12 as the proof text, and the Midrash Konen makes it the second department of Gehenna.{jAb}
"""

an=f"""**Antioch of Pisidia** was a city of Asia Minor, founded by the Seleucid king Seleucus Nicator and later a Roman colony, where Paul and Barnabas went into the synagogue on the sabbath.«mt:Acts 13:14»{iAn}

## In the Bible

Paul and Barnabas, "passing through from Perga, arrived at Pisidian Antioch, and going into the synagogue on the sabbath day, sat down."«mt:Acts 13:14» Afterward "the word of the Lord was being carried through the whole region."«mt:Acts 13:49» The Jews "incited the worshiping women of good standing and the leading men of the city", and Paul and Barnabas were thrown out of the borders.«mt:Acts 13:50» At Lystra, Calder notes, "Jews came from Antioch and Iconium, and having persuaded the crowds and stoned Paul, they dragged him outside the city, supposing him to be dead."«mt:Acts 14:19»{iAn} On the return journey they went back to Antioch.«mt:Acts 14:21»

## Antioch of Pisidia in the reference work

The International Standard Bible Encyclopedia article by Calder says the city was named to distinguish it from the many other cities of the same name founded by Seleucus Nicator (301-280 BC) and called after his father Antiochus.{iAn} Calder places it on a plateau near the river Anthios, commanding a road from the East toward Ephesus, and reasons that the Phrygians must have held a fortress there earlier.{iAn} The settlers, Calder judges by the pattern of similar Seleucid foundations, were Greeks, Jews and Phrygians, and Acts 13:14 and 13:50 show that Jews lived there.{iAn}

Calder traces the city's later status: the Romans made it a free city in 189 BC; Antony gave it to Amyntas of Galatia in 39 BC; and not much before 6 BC it became a Roman colony titled Caesareia Antiocheia, the capital of southern Galatia and the chief of Augustus's military colonies meant to hold down the tribes of Pisidia, Isauria and Pamphylia.{iAn} Calder notes that Strabo calls it a city of Phrygia toward Pisidia and that it belonged to Pisidia after the province of that name was formed in AD 295, but concludes that in Paul's day it was in the Phrygian district of Galatia.{iAn} Latin remained its official language until the later part of the second century, and its principal pagan deities were Men and Cybele.{iAn} Calder takes Acts 13:49 to reflect the city's role as an administrative center from which couriers and officials went out over the region, and suggests that the leading men of Acts 13:50 were perhaps the Roman colonists.{iAn}
"""

el=f"""**Elkosh** is the place named in the title of the book of Nahum, where the prophet is called "the Elkoshite"; its location is not definitely known.{P("Nahum",1)}{iEl}

## In the Bible

The heading reads: "The burden of Nineveh. The book of the vision of Nahum the Elkoshite."{P("Nahum",1)}

## Elkosh in the reference work

The International Standard Bible Encyclopedia article by Betteridge takes "the Elkoshite" to be probably a gentilic adjective giving the prophet's home, and says it has not been definitely identified.{iEl} Betteridge lists three traditions.{iEl} The first is the one held by the Nestorians, who venerate a supposed tomb of the prophet at the village of Alqush, near the east bank of the Tigris, about two days' journey north of Mosul.{iEl} The second is Jerome's report that a village called Helkesei in Galilee was pointed out to Jerome as Elkosh, probably the modern El-Kauzeh.{iEl} The third is in the Pseudo-Epiphanius, whose Lives of the Prophets says that the prophet came from Elkesei beyond the Jordan toward Begabor, and was of the tribe of Simeon.{iEl}

Betteridge adds that Nestle has shown the words placing it beyond the Jordan in that third tradition to be probably a gloss, and that its Begabor should read Betogabra, the modern Beit Jibrin in southern Palestine.{iEl} Betteridge gives three arguments for the southern location: names like Eltekeh and Eltekon are found in the south; the name probably contains that of the Edomite god Qaush; and the internal evidence of the prophecy makes a Judean origin for the prophet almost certain.{iEl}
"""

it=f"""**Italy** is the name of the peninsula south of the Alps; the New Testament names it in connection with Aquila and Priscilla, with Paul's voyage as a prisoner (Acts 27:1, 27:6), and with the greeting that closes Hebrews.«mt:Acts 18:2»{iIt}

## In the Bible

Paul found "a certain Jew named Aquila, a man of Pontus by birth, lately come from Italy, and Priscilla his wife", because Claudius had ordered the Jews to leave Rome.«mt:Acts 18:2» Later, "when it was decided that we should sail away to Italy", Paul and other prisoners were handed to a centurion named Julius.«mt:Acts 27:1» Further on, the centurion found "a ship of Alexandria sailing to Italy".«mt:Acts 27:6» The letter to the Hebrews closes: "Those from Italy greet you."«mt:Hebrews 13:24» The adjective appears in the title of the Roman unit of Cornelius, "a centurion of the cohort called Italian".«mt:Acts 10:1»

## Italy in the reference work

The International Standard Bible Encyclopedia article by Allen traces how the name widened.{iIt} At first it was confined to the extreme southern part of the peninsula, in what is now Calabria, and in Greek usage of the fifth century BC it was applied to the coasts as far as Metapontum and Posidonia, as a synonym for Oenotria.{iIt} Allen says the extension of Roman authority gave it an ever-widening use, that by the time of Polybius it was sometimes used for all the country between the two seas from the foot of the Alps to the Sicilian Straits, and that from the time of Augustus it was used in practically its modern sense.{iIt} Allen notes that Cisalpine Gaul was not placed on a footing of complete equality with the peninsula in administration until shortly after the death of Julius Caesar.{iIt} Allen counts three New Testament uses of the name itself (Acts 18:2, Acts 27:1, Hebrews 13:24) and refers the history of ancient Italy to the article on Rome.{iIt}
"""

se=f"""**Seleucia Pieria** was the seaport of Syrian Antioch, from which Barnabas and Saul sailed for Cyprus at the start of the first journey.«mt:Acts 13:4»{iSe}

## In the Bible

Barnabas and Saul, "sent out by the Holy Spirit, went down to Seleucia, and from there sailed away to Cyprus".«mt:Acts 13:4»

## Seleucia in the reference work

The International Standard Bible Encyclopedia article by Christie describes Seleucia as the seaport of Antioch, 16 miles away, about 5 miles north of the mouth of the Orontes at the base of Mount Pieria (Rhosus), built by Seleucus Nicator, who died in 280 BC.{iSe} Christie lists it among the four cities of the Syrian Tetrapolis, and says that, being strongly fortified, it was considered invulnerable and the key to Syria.{iSe}

Christie reports its changes of hands: it was taken by Ptolemy and held in his family until 219 BC, when Antiochus the Great recovered it; the Egyptians captured it again in 146 BC; and Pompey made it a free city in 64 BC, after which the Romans improved it greatly.{iSe} Christie says the ruins cover the whole space inside the old walls, a circuit of four miles, and that the oval inner harbor, about 2,000 feet long and 1,200 broad, is still full of water, with the piers locally named after Barnabas and Paul.{iSe} The most remarkable remain, Christie says, is the canal cut through solid rock behind the city by the emperor Constantius in AD 338, about 3,074 feet long and in places 120 feet deep, meant to carry the mountain torrent to the sea and protect the city from flood.{iSe} Christie adds that Paul and Barnabas passed through the city on the first journey (Acts 13:4; 14:26), and that the city gradually decayed, having lost its significance long before the rise of Islam.{iSe}
"""

pub([("abaddon-apollyon","Abaddon","Hebrew 'ruin'; the realm of the dead and the angel of the Abyss",ab,[]),
("antioch-pisidia","Antioch of Pisidia","Seleucid city and Roman colony of Asia Minor where Paul spoke in the synagogue",an,[]),
("elkosh","Elkosh","The unidentified home of the prophet Nahum, 'the Elkoshite'",el,[]),
("italy","Italy (in the New Testament)","The peninsula named in Acts and Hebrews, and how the name widened",it,[]),
("seleucia-pieria","Seleucia Pieria","The seaport of Antioch where Barnabas and Saul sailed for Cyprus",se,[])])
