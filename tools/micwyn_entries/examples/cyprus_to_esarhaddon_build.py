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
iCy=isb('C/cyprus','Cyprus','M. N. Tod'); jCy=ej('cyprus','Cyprus','B. Oded and L. Roth')
iCr=isb('C/cyrene','Cyrene','M. G. Kyle'); jCr=ej('cyrene','Cyrene','I. Gafni')
Ep1=P("Ephesians",1)
iEp=isb('E/ephesus','Ephesus','E. J. Banks'); jEp=ej('ephesus','Ephesus','A. Schalit and S. Gibson')
jEl=ej('elam','Elam','H. Tadmor and D. C. Snell')
iEs=isb('E/esarhaddon','Esarhaddon','A. T. Clay'); jEs=ej('esarhaddon','Esarhaddon','A. Shaffer')

cyp=f"""**Cyprus** is the large island in the eastern Mediterranean, off the coasts of Cilicia and Syria, called Kittim in the Old Testament; in the New Testament it is the home of Barnabas and the first stop of the first missionary journey of Barnabas and Saul.«mt:Acts 4:36»«mt:Acts 13:4»{iCy}{jCy}

## In the Bible

Of Barnabas: "Joseph, who was surnamed Barnabas by the apostles"«mt:Acts 4:36» is "a Levite, a Cypriot by birth."«mt:Acts 4:36» After the distress that came over Stephen, those scattered "went through as far as Phoenicia and Cyprus and Antioch, speaking the word to no one except Jews only,"«mt:Acts 11:19» but "some of them, Cypriot and Cyrenian men," also spoke at Antioch "to the Hellenists."«mt:Acts 11:20» Of the first journey: "sent out by the Holy Spirit," Barnabas and Saul "went down to Seleucia, and from there sailed away to Cyprus,"«mt:Acts 13:4» and "being in Salamis, they were proclaiming the word of God in the synagogues of the Jews."«mt:Acts 13:5» They went "through the whole island as far as Paphos,"«mt:Acts 13:6» where the proconsul Sergius Paulus sought to hear the word of God.«mt:Acts 13:7» After the later disagreement, "Barnabas took Mark along and sailed away to Cyprus."«mt:Acts 15:39» A Cypriot, Mnason, is "an early disciple."«mt:Acts 21:16» On the voyage to Rome, "we sailed under Cyprus, because the winds were contrary."«mt:Acts 27:4»

## Cyprus in the reference works

M. N. Tod describes Cyprus as the largest island in the Mediterranean except Sardinia and Sicily, about 3,584 square miles, lying 46 miles from the Cilician coast and 60 from the Syrian, with a southwestern mountain mass, the central Mesorea plain and a northern range ending in the Karpass promontory. Tod calls it richly endowed, with its mines and forests the chief source of its wealth, and says it was known to Egypt and Babylonia and later ruled in turn by Assyria (Sargon II made himself master of it in 709 BC, and its seven princes paid tribute to him and to his grandson Esarhaddon), Egypt, Persia, Alexander and the Ptolemies, until the Romans annexed it in 58 BC. Tod notes that Sergius Paulus was proconsul when Paul visited Paphos in AD 46 or 47 and that the title Acts gives him is strictly accurate. Tod lists Cyprus's part in the early church, says the Council of Cyprus met in AD 401, and says the island was declared autonomous in the fifth century after the alleged discovery of Matthew's Gospel in the tomb of Barnabas at Salamis.{iCy}

B. Oded writes that many scholars take the name Alashiya (Elishah in Genesis 10:4) to refer to Cyprus or a part of it, a source of copper in second-millennium records, that a stele of Sargon II was found at Citium, and that Sargon and Esarhaddon mention ten kings of Cyprus who paid them tribute. L. Roth writes that a Jewish settlement apparently grew on a large scale under Ptolemaic rule, that Herod received from Augustus part of the revenue of the island's copper mines and the management of some of them, and that Acts attests a large Jewish population, with Paul, Barnabas and John preaching in the synagogues at Salamis.{jCy}

On the Jewish revolt of about 116, the two reference works differ in detail. Tod says the Jews of Cyprus rose in 116 and massacred 240,000 Gentiles, that Hadrian crushed the rising with great severity and drove all Jews from the island, on pain of death for any who landed. Roth dates the revolt "probably" 116/7, says it was led by Artemion and joined Jewish risings in Cyrene, Egypt and Mesopotamia, and gives the same figure of 240,000 killed and the destruction of Salamis; Roth says the revolt was suppressed by Lusius and other generals sent by Trajan, that Jews were then forbidden to set foot on the island but that the ban was apparently not long in force, and that inscriptions and a third-century candelabrum show Jews had resettled by that time.{iCy}{jCy}
"""

cyr=f"""**Cyrene** was the Greek city on a plateau in what is now eastern Libya, from which came Simon, who carried Jesus' cross, and many of the Jews of the Dispersion who appear in Acts.«mt:Matthew 27:32»«mt:Acts 2:10»{iCr}{jCr}

## In the Bible

Matthew: "And going out they found a man of Cyrene named Simon; this man they pressed into service to carry his cross."«mt:Matthew 27:32» At Pentecost the listeners included people from "the parts of Libya around Cyrene."«mt:Acts 2:10» In Jerusalem some "from the synagogue called that of the Freedmen and Cyrenians and Alexandrians" rose up "disputing with Stephen."«mt:Acts 6:9» At Antioch, "Cypriot and Cyrenian men" spoke to the Hellenists,«mt:Acts 11:20» and the congregation there included "Lucius the Cyrenian."«mt:Acts 13:1»

## Cyrene in the reference works

M. G. Kyle describes Cyrene as a city of Libya on a plateau about 2,000 feet above the sea and some ten miles from it, founded as a Greek colony by Battus in 630 BC, which rose to wealth and importance and was the home of the poet Callimachus and the mathematician Eratosthenes. Kyle says Ptolemy III incorporated it with Egypt in 231 BC, that Apion, the last of the Ptolemies, willed it to Rome, and that the Saracens took it in the seventh century. Kyle says that Ptolemy I transported Jews to Cyrene and other cities of Libya, that Cyrenians therefore held a conspicuous place in the New Testament through the Dispersion, and that Jews of Cyrene who were converted at Jerusalem were scattered by the persecution over Stephen and came to Antioch. The tombs, some built and the finest cut in the rock of the cliff, are in Kyle's account the most interesting remains.{iCr}

I. Gafni writes that Cyrene came under Ptolemaic rule in 321 BC and fell to the Romans in 96 BC, and quotes Strabo, in a passage preserved by Josephus, describing four classes of citizens in 85 BC: citizens, farmers, resident aliens and Jews. Gafni says the Jews of Cyrene were at odds with the Greek population and were persecuted and prevented from sending their gifts to the Temple, until Augustus and Marcus Agrippa intervened in 14 BC; that Jason of Cyrene chronicled the Hasmonean uprising (2 Maccabees 2:23); that after the fall of Jerusalem a certain Jonathan tried to rouse the Jews of Cyrene to rebellion and was put down by the Roman governor Catullus; and that in the revolt of 115–7 under Trajan, led by a "king" called Lukuas or Andraeas, the Jews of Cyrene played a leading role and left the city in ruins.{jCr}
"""

eph=f"""**Ephesus** was the great Greek and Roman city near the mouth of the Cayster river on the western coast of Asia Minor, the seat of the temple of Artemis (called Diana in the Latin form), and the city in which Paul taught for about two years.«mt:Acts 19:10»{iEp}{jEp}

## In the Bible

Acts has Paul reach Ephesus: "And they reached Ephesus, and he left them there; but he himself, going into the synagogue, reasoned with the Jews."«mt:Acts 18:19» Later, "entering the synagogue, he spoke boldly for three months,"«mt:Acts 19:8» and when some resisted, "he withdrew from them and separated the disciples, reasoning daily in the lecture hall of Tyrannus."«mt:Acts 19:9» The record says: "this went on for two years, so that all those living in Asia heard the word of the Lord, both Jews and Greeks."«mt:Acts 19:10» Demetrius the silversmith, who made silver temples of Artemis,«mt:Acts 19:24» complains that Paul has persuaded "a considerable crowd, saying that the ones made through hands are not gods,"«mt:Acts 19:26» and that "the temple of the great goddess Artemis" is in danger,«mt:Acts 19:27» and the crowd cries: "Great is Artemis of the Ephesians!"«mt:Acts 19:28» Paul later recalls "for three years, night and day, I did not cease admonishing each one with tears."«mt:Acts 20:31» The letter known as Ephesians opens: "Paul, an apostle of Christ Jesus through God's will, to the holy ones"{Ep1} and the first of the seven letters in Revelation is to "the angel of the congregation in Ephesus."«mt:Revelation 2:1»

## Ephesus in the reference works

E. J. Banks describes the city as the most accessible in Asia by land and sea, with an artificial harbor, and says it was in turn held by Carians, Leleges and Ionians, then by Lydians in 560 BC, Persians, Alexander and Lysimachus, and was bequeathed to Rome, joining the province of Asia when it was formed. Banks says the temple of Diana was seven times destroyed by fire and rebuilt, that it served as a treasury, museum and place of asylum, and that its wealth and the trade in images and shrines brought vast numbers of pilgrims. Banks holds that Paul was the first to make progress against the worship of Diana and that by AD 262, when the temple burned again, it was never rebuilt. Banks reports the excavations of J. T. Wood for the British Museum, which found the temple site on January 1, 1870, after six years, and from the foundation reconstructed a building 425 feet long and 220 feet wide with 127 columns.{iEp}

A. Schalit and S. Gibson write that Ephesus had an important Jewish community in the first century, that its beginnings apparently go back to the early Hellenistic period, that Josephus mentions a decree of the consul Lentulus concerning the Jews in 49 BC, and that Paul founded the first Christian community there against the vehement opposition of local Jews and of worshippers of Artemis. They say the third Ecumenical Council met at Ephesus in AD 431, that the city ceased to exist with the changes of the sixth and seventh centuries, and that the hall of Tyrannus has not been located in the excavations.{jEp}
"""

ela=f"""**Elam** is the ancient region and kingdom east of Mesopotamia in what is now southwestern Iran, with Susa as its capital; the Bible lists it among the sons of Shem and names a king of Elam in Genesis 14.«mt:Genesis 10:22»«mt:Genesis 14:1»{jEl}

## In the Bible

The table of nations: "The sons of Shem: Elam, Asshur, Arpachshad, Lud, and Aram."«mt:Genesis 10:22» Genesis 14 names "Chedorlaomer king of Elam" among the kings of the alliance.«mt:Genesis 14:1» Isaiah says the Lord will acquire the remnant of his people "from Elam and from Shinar and from Hamath."«mt:Isaiah 11:11» Daniel says of a vision: "I was in Susa the citadel, which is in the province of Elam."«mt:Daniel 8:2» Ezekiel says: "Elam is there and all her multitude round about her burial, all of them slain, fallen by the sword."«mt:Ezekiel 32:24» Among the people at Pentecost are "Parthians and Medes and Elamites."«mt:Acts 2:9»

## Elam in the reference works

H. Tadmor and D. C. Snell describe Elam as the region of modern Khuzistan, including the valley around Susa and the highlands beyond, closely connected with Mesopotamia as a source of wood, stone and metals and as the route for lapis lazuli. They say the Elamite language fits no known linguistic group, that succession to its throne was matrilineal, and that its kings included Untash-napirisha, who built a capital at modern Tchoga Zambil with a ziggurat still 82 feet tall. They say Elamites seized Babylon in 1159 BC and carried off the statue of Marduk, and that Nebuchadnezzar I (1125–1104 BC) defeated them and brought it back; that Assurbanipal devastated Elam in 647–646 BC, razing most of its cities, especially Susa; and that under Persian rule Susa was rebuilt with magnificent palaces and became a capital second only to Persepolis.{jEl}

On the Bible, they write that Elam is mentioned only a few times; that "Chedorlaomer" is sometimes identified with Kutir-Nahhunte; that Isaiah and Jeremiah mention Elam together with Media among the peoples of the north who would destroy Babylon (Isaiah 21:2; Jeremiah 25:25); that the only prophecy perhaps tied to a specific event is Jeremiah 49:34–39, perhaps about Nebuchadnezzar's encounter with Elam in 596/5 BC; and that according to Ezra 4:9–10 Elamites were deported to Samaria after Assurbanipal's victory in the 640s. They add that Elam is also a personal name, among the returnees from exile and as a clan of Benjamin (1 Chronicles 8:24).{jEl}
"""

esa=f"""**Esarhaddon** was king of Assyria, the son of Sennacherib, who "reigned in his place" after his father was struck down by two of his sons.«mt:2 Kings 19:37»{iEs}{jEs}

## In the Bible

The account of Sennacherib's death: "And as he was bowing down in the house of Nisroch his god, Adrammelech and Sharezer his sons struck him with the sword; and they escaped to the land of Ararat. And Esarhaddon his son reigned in his place."«mt:2 Kings 19:37» The reference works also connect him with Manasseh's captivity in 2 Chronicles 33:11 and with the settlement of foreigners in Samaria in Ezra 4:2.

## Esarhaddon in the reference works

A. T. Clay gives his reign as 680–668 BC and says that Sennacherib made him, though not the eldest son, viceroy of Babylon and legal heir. Clay says that after Sennacherib was slain in 681 the rebellion collapsed in about a month and a half, that the murderers fled to Armenia, and that Esarhaddon rebuilt Babylon, which his father had tried to destroy. Clay lists his campaigns against the Gimirra, the Medes and the Chaldeans, the three-year siege and destruction of Sidon, an unsuccessful siege of Tyre, and the conquest of Egypt after a victory at Iskhupri and the siege of Memphis; Clay says Esarhaddon died in 668 on the way to put down an Egyptian revolt, having arranged that Ashurbanipal should rule Assyria and Shamash-shum-ukin Babylonia. Clay also says the western kings, including Manasseh of Judah, who were his vassals had to furnish building materials for his Babylonian works, which explains why Manasseh was held at Babylon (2 Chronicles 33:11) rather than Assyria, and that Esarhaddon repopulated Samaria with captives from Elam and Babylonia (Ezra 4:2).{iEs}

A. Shaffer gives the reign as 680 to 669 BC, the third ruler of the Sargonid dynasty, preferred as a younger son through his mother's influence. Shaffer names three policies: reconciling Babylonia by rebuilding Babylon, which Sennacherib had destroyed in 689 BC; holding the northern and eastern marches against the Scythian invasion of 679 and the Medes; and answering Egyptian intrigue in Syria, Phoenicia and Palestine, ending in the conquest of Egypt in 671. Shaffer says that vassal treaties concluded in 672 BC to secure Ashurbanipal's succession compare in structure with parts of Deuteronomy, especially the curses of Deuteronomy 28:15 and following. Shaffer reports Esarhaddon's own statement that 22 western vassals, including Manasseh of Judah, dragged beams and timber for his palace at Nineveh, and says this "may be the historical nucleus" of 2 Chronicles 33:11–12, though the political orientation of Judah in those years is obscure.{jEs}
"""

pub([("cyprus","Cyprus","The island of Barnabas and the first missionary journey",cyp,[]),
("cyrene","Cyrene","The Libyan city of Simon and of many Dispersion Jews",cyr,[]),
("ephesus","Ephesus","The city of the temple of Artemis and Paul's two years",eph,[]),
("elam","Elam","The kingdom east of Babylon",ela,[]),
("esarhaddon","Esarhaddon","The Assyrian king who succeeded Sennacherib",esa,[])])
