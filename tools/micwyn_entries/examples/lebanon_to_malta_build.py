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
iLe=isb('L/lebanon','Lebanon','G. F. Wright'); jLe=ej('lebanon','Lebanon','M. Avi-Yonah')
iMe=isb('M/megiddo-megiddon','Megiddo; Megiddon','W. Ewing'); jMe=ej('megiddo','Megiddo','M. Avi-Yonah, I. Finkelstein and D. Ussishkin')
iMo=isb('M/moriah-land-of','Moriah, Land of','W. Ewing'); jMo=ej('moriah','Moriah','M. Avi-Yonah')
iNa=isb('N/nain','Nain','W. Ewing'); jNa=ej('nain','Nain','M. Avi-Yonah and S. Gibson')
iMt=isb('M/melita','Melita','G. H. Allen'); jMt=ej('malta','Malta','C. Roth')

leb=f"""**Lebanon** is the mountain range along the eastern Mediterranean coast, north of Israel, known in the Bible for its snow, its streams and above all its cedars.«mt:Jeremiah 18:14»«mt:Judges 9:15»«mt:1 Kings 5:6»{iLe}{jLe}

## In the Bible

Moses asked to "see the good land that is beyond the Jordan, this good hill country, and Lebanon."«mt:Deuteronomy 3:25» In Jotham's parable the bramble threatens that "let fire come out of the bramble and devour the cedars of Lebanon."«mt:Judges 9:15» Solomon asked Hiram of Tyre, "command, and let them fell cedars for me from Lebanon"«mt:1 Kings 5:6» and Hiram answered: "My servants shall bring them down from Lebanon to the sea."«mt:1 Kings 5:9» "Hiram was giving Solomon timbers of cedar and timbers of cypress, all his desire."«mt:1 Kings 5:10»

The Assyrian boast: "I have gone up the height of the mountains, to the far recesses of Lebanon, and I have cut down its tallest cedars, its choicest cypresses."«mt:2 Kings 19:23» Of a fallen tyrant: "Even the cypresses rejoice over you, the cedars of Lebanon: Since you lay down, no cutter comes up against us."«mt:Isaiah 14:8» The snow of the range appears in a question: "Does the snow of Lebanon leave the rock of the field?"«mt:Jeremiah 18:14» and its water in the Song of Solomon: "flowing streams from Lebanon."«mt:Song of Solomon 4:15»

## Lebanon in the reference works

G. F. Wright writes that the name comes from the root for "white," probably from the snow on the summits, though the light color of the limestone may suffice. Wright describes the range as running about 100 miles along the coast from the Litany river to the Nahr el-Kebir, with summits averaging 4,000 to 6,000 feet north of the Litany and rising to 10,225 feet at Jebel Mukhmal, above a grove of cedars at the head of the Qadisha valley; Wright says that of the cedars only that grove and two or three others remained when the article was written, the forests having been largely cleared. Wright adds that the Anti-Lebanon range lies to the east across Coele-Syria, that the original inhabitants were Hivites and Gebalites, and that the range was assigned to Israel but never conquered by it, Wright says, and generally subject to the Phoenicians.{iLe}

M. Avi-Yonah, in the Encyclopaedia Judaica, gives the Hebrew, Phoenician, Assyrian and Hittite forms of the name and says the mountain was imagined to be the abode of a god, sometimes identified with Hadad. Avi-Yonah writes that the forests supplied Egypt with wood for about 1,500 years, from the fourth dynasty onward, and that from the twelfth century BC the Assyrians competed for it, and Tiglath-pileser I advancing to obtain wood for temples of Anu and Adad. Avi-Yonah notes that the Bible treats the Lebanon as the northern boundary of the Promised Land (Deuteronomy 1:7; Joshua 1:4), that Hiram supplied cedars for Solomon's Temple and sent the logs in floats to a harbor near Jaffa (2 Chronicles 2:15), and that the same was repeated for the Second Temple, when the forests belonged to the king of Persia (Ezra 3:7). Avi-Yonah reports that in Hellenistic and Roman times the range was divided among the Phoenician cities, from the third century formed part of a separate province, Phoenicia (Augusta Libanensis), and that in the seventh century the mountaineers adopted the views of the emperor Heraclius and, as followers of the patriarch John Maron, became known as Maronites.{jLe}
"""

meg=f"""**Megiddo** was a Canaanite and Israelite city on the southern edge of the Jezreel (Esdraelon) plain, a royal city of the Canaanites, a fortified city of Solomon, and the place where King Josiah died.«mt:Joshua 12:21»«mt:1 Kings 9:15»{iMe}{jMe}

## In the Bible

Megiddo is listed among the Canaanite kings defeated: "the king of Taanach, one; the king of Megiddo, one."«mt:Joshua 12:21» In the song of Deborah: "the kings of Canaan fought, at Taanach by the waters of Megiddo; they took no silver as spoil."{P("Judges",5)} It lay in a district of Solomon: "Baana son of Ahilud, in Taanach and Megiddo,"«mt:1 Kings 4:12» and was among his works: "the account of the forced labor that King Solomon raised to build the house of Jehovah and his own house, and the Millo and the wall of Jerusalem, and Hazor and Megiddo and Gezer."«mt:1 Kings 9:15»

Ahaziah of Judah, wounded near Ibleam, "fled to Megiddo, and died there."«mt:2 Kings 9:27» A later grief is compared to it: "the mourning of Hadad-rimmon in the valley of Megiddo."«mt:Zechariah 12:11» Josiah, king of Judah, was killed at Megiddo by Pharaoh Necho (2 Kings 23:29–30).{iMe} In Revelation the kings are gathered "to the place called in Hebrew Harmagedon."«mt:Revelation 16:16»

## Megiddo in the reference works

W. Ewing writes in the International Standard Bible Encyclopedia that the constant association of Megiddo with Taanach points to the south edge of the plain of Esdraelon, that Thutmose III's account suggests the city lay where a pass opens onto the plain, and that the site is Khan el-Lejjun, with ruins beside a stream Ewing identifies with "the waters of Megiddo," Tell el-Mutasellim, a mound close by, possibly being the acropolis. Ewing rejects Conder's proposal of a site near Beisan, because it suits none of the biblical data.{iMe}

The Encyclopaedia Judaica entry, by M. Avi-Yonah with I. Finkelstein and D. Ussishkin, identifies the city with the mound Ewing treats as a possible acropolis, Tell al-Mutasallim, about 22 miles (35 km) southeast of Haifa. It reports excavations in 1903–05 by G. Schumacher, in 1925–39 by the Oriental Institute of Chicago, with soundings by Y. Yadin, and from 1992 by a Tel Aviv University expedition under Finkelstein and Ussishkin, and says they revealed over 20 levels beginning with the Neolithic and Chalcolithic periods. According to the entry, the Early Bronze Age brought the first temples; in about 1469 BC Thutmose III captured the city after a siege of seven months; a hoard of ivories was found in the Late Bronze palace; and the Late Bronze city was destroyed by fire in the second half of the twelfth century BC.{jMe}

The entry reports that Yadin assigned a gate with three guardrooms and two palaces to Solomon (compare 1 Kings 9:15), on the strength of gates of the same plan at Hazor and Gezer, while other scholars date the gate to the ninth or eighth century and the palaces to the ninth, and so to the northern kingdom. Likewise, it says Yadin attributed the stables, of a supposed capacity of 450 horses, to the time of Ahab, while others date them to Jeroboam II. It describes a rock-cut water system with a shaft 81 feet (25 m) deep and a tunnel 224 feet (70 m) long to a spring, says the Israelite city perished in 732 BC to Tiglath-pileser III, who made Megiddo the capital of an Assyrian province, and attributes to Josiah's death at Megiddo the association of the valley with war in Zechariah 12:11 and in Revelation 16:16. It adds that Megiddo was registered as a World Heritage Site in 2005.{jMe}
"""

mor=f"""**Moriah** is the name of the land to which Abraham was sent to offer Isaac, and, in a later passage, of the mount of the Temple in Jerusalem; its location in Genesis is unidentified.«mt:Genesis 22:2»{iMo}{jMo}

## In the Bible

God said to Abraham: "Take now your son, your only one, whom you love — Isaac — and go, you yourself, to the land of Moriah; and bring him up there as a burnt offering, on one of the mountains that I will tell you of."«mt:Genesis 22:2» "On the third day Abraham lifted up his eyes, and saw the place from afar."«mt:Genesis 22:4» The Second Book of Chronicles (3:1) applies the name Moriah to the mount on which Solomon built the Temple.{iMo}

## Moriah in the reference works

W. Ewing writes that the land is mentioned only in Genesis 22 and that there is little to guide its identification; that the Chronicles passage is by a late writer, possibly associating the Temple mount with the sacrifice of Isaac, as the writer of Genesis 22 may have also intended (citing Driver); and that in Genesis 22:2 no special mountain is indicated. Ewing argues that the sighting "afar off" on the third day suggests a prominent mountain farther north than Jerusalem, that Jerusalem could hardly be seen afar by one approaching from the south or west, that the Samaritans place the scene on Mount Gerizim, and that the Peshitta reads "Amorites" in place of "Moriah," which may suggest an emendation. Ewing concludes that the question must be left open.{iMo}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Moriah an unidentified locality, three days' distance from Beersheba, and says early tradition identifies the mount with the Temple site. Avi-Yonah reports that the Talmudic scholars explain the name as "mountain of myrrh" (from Song of Songs 4:6) and that the Septuagint's "Amoria" offers another explanation. Avi-Yonah calls the assumption that the sacrifice took place on the threshing floor of Jebus "farfetched," observes that the Temple Mount is not visible from afar because higher mountains surround it, and considers it more probable that the story left the location deliberately vague, the place later being identified with the Temple, just as the Samaritans moved it to Mount Gerizim.{jMo}
"""

nai=f"""**Nain** was a village in the Jezreel Valley, near Mount Tabor, where Jesus raised the only son of a widow.«mt:Luke 7:11»«mt:Luke 7:12»«mt:Luke 7:15»{iNa}{jNa}

## In the Bible

Jesus "went to a town called Nain,"«mt:Luke 7:11» with his disciples and a crowd. "As he drew near to the gate of the town, look — a dead man was being carried out, the only son of his mother, and she was a widow."«mt:Luke 7:12» When the Lord saw her, "he was moved with compassion for her."«mt:Luke 7:13» Touching the bier, he said, "Young man, I say to you, rise!"«mt:Luke 7:14» "The dead man sat up and began to speak, and he gave him to his mother."«mt:Luke 7:15»

## Nain in the reference works

W. Ewing writes that the name persists as Nein on the northwestern slope of Jebel ed-Duchy, the "Hill of Moreh," that many ancient remains show the place was once of considerable size, and that it was never enclosed by a wall, the "gate" of Luke probably being the opening between houses where the road entered. Ewing says Tristram thought he had found traces of a wall, but this proved incorrect, and that tombs are cut in the rocks to the east.{iNa}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, place Nain two miles south of Mount Tabor on the slopes of the hill of Moreh, and report that the Midrash locates it in the territory of Issachar and that for many centuries it was a village of the district of Sepphoris. They take it to have been a large village, since it had a gate and presumably a wall, "if one accepts the testimony of Luke," a point on which Ewing differs, holding it never walled. They report that it was made independent in the fourth century within Palaestina Secunda; that it appears as Naym in 1101 among the possessions of the abbey of Mount Tabor; and that the village today, on a slope about 5 miles (8 km) south-southwest of Nazareth, has a spring irrigating olives and figs, rock-cut graves, and remains of a church or chapel later made a mosque.{jNa}
"""

mal=f"""**Malta** is the largest of a group of Mediterranean islands south of Sicily; it is the island of Paul's shipwreck, where Paul was shipwrecked and received by Publius.«mt:Acts 28:1»«mt:Acts 28:7»{iMt}{jMt}

## In the Bible

After the shipwreck: "we then recognized that the island is called Malta."«mt:Acts 28:1» "The barbarians showed us extraordinary kindness, for having kindled a fire, they took us all in because of the rain that had set in and because of the cold."«mt:Acts 28:2» The leading man of the island was Publius, who "received us and hosted us in a friendly way for three days."«mt:Acts 28:7» Paul healed his father, who was "gripped by fevers and dysentery,"«mt:Acts 28:8» and "the rest also on the island who had sicknesses kept coming and were being healed."«mt:Acts 28:9» The ship had earlier run aground "falling into a place between two seas."«mt:Acts 27:41»

## Malta in the reference works

G. H. Allen writes in the International Standard Bible Encyclopedia that Melita is now generally identified with Malta, and that the former error of identifying it with the island of Meleda in the Adriatic arose because the ancients used "Adria" to include the Ionian and Sicilian seas. Allen describes the island as 17½ miles long and 9¼ broad, about 56 miles from Sicily, probably first a Phoenician colony, captured by the Romans from the Carthaginians in 218 BC, whose people were famed for textiles. Allen says the administration in Paul's time seems to have been entrusted to a deputy of the governor of Sicily called called "protos Melitaion," as inscriptions show (compare Acts 28:7), and that tradition places the wreck in a bay about 2½ miles northwest of Valetta, now called the Bay of Paul, whose depths and breakers fit the "place between two seas" of Acts 27:41; Allen cites Ramsay's treatment of the question.{iMt}

C. Roth, in the Encyclopaedia Judaica, says that Jews were present in Roman times, attested by a catacomb with the symbol of the menorah, that in 1240 there were 25 Jewish families on Malta and eight on Gozo, and that the communities ended with the expulsion of the Jews from Sicily in 1492. Roth reports that from 1530 to 1798 the Knights of St. John ruled the islands and held many Jewish prisoners, for whose ransom societies in Venice and elsewhere raised funds, and that the prisoners maintained a synagogue and cemetery. A regular community, mainly from North Africa, developed under British rule from 1800.{jMt}
"""

pub([("lebanon","Lebanon","The cedar mountains north of Israel",leb,[]),
("megiddo","Megiddo","The fortress city on the edge of the Jezreel plain",meg,[]),
("moriah","Moriah","The land where Abraham was sent with Isaac",mor,[]),
("nain","Nain","The village where Jesus raised a widow's son",nai,[]),
("malta","Malta","The island where Paul was shipwrecked",mal,[])])
