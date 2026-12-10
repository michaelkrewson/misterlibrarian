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
iMa=isb('M/madon','Madon','W. Ewing'); jMa=ej('madon','Madon','Y. Aharoni')
iPu=isb('P/punon','Punon'); jPu=ej('punon','Punon','M. Avi-Yonah')
iHe=isb('H/hepher','Hepher'); jHe=ej('hepher','Hepher','M. Avi-Yonah')
iGe=isb('G/geba','Geba','W. Ewing'); jGe=ej('geba','Geba','Y. Aharoni and M. Avi-Yonah')
iGa=isb('G/gadara','Gadara','W. Ewing'); jGa=ej('gadara','Gadara','M. Avi-Yonah and S. Gibson')

ma=f"""**Madon** was a Canaanite royal city in the north of the land, whose king joined the coalition of northern kings against Joshua; its site is uncertain, and one proposal holds that the name is a corruption of Merom or Maron.«mt:Joshua 11:1»«mt:Joshua 12:19»{iMa}{jMa}

## In the Bible

Jabin king of Hazor "sent to Jobab king of Madon", and to the kings of Shimron and Achshaph.«mt:Joshua 11:1» In the list of defeated kings, "the king of Madon, one" appears next to the king of Hazor.«mt:Joshua 12:19» The city is named in no other passage.

## Madon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, calls Madon a royal city of the Canaanites named along with Hazor of Galilee. Ewing notes that the Septuagint manuscripts give the name in varying forms (Marrhon, Madon, Marmoth, Maron), says that El-Medineh, on the heights west of the Sea of Galilee, probably dates only from Muslim times, and judges it likely that the Hebrew letters daleth and resh were confused, so that "Maron" should be read. On that reading Ewing identifies the place with Meiron, a village with ancient ruins and rock tombs at the foot of Jebel Jermuk, northwest of Safed.{iMa}

Y. Aharoni, in the Encyclopaedia Judaica, describes the usual identification with the tell at the Horns of Hittin, a peak about 4 miles (7 km) west of Tiberias, where walls, including one of massive stones, and pottery of the Canaanite and Israelite periods have been found. Aharoni says the identification rests on the resemblance between Madon and the name of a ruin just to the south, which Arabic tradition connects with Jethro, Moses' father-in-law, whose grave is venerated nearby. Aharoni adds that some scholars question the form of the name Madon, the only basis for the identification, that no town of that name is known from any other source, and that the Septuagint reads Marron and identifies the city with Merom, so that Madon may be a corrupt form of Merom, an important city in Upper Galilee.{jMa}

## Identification

Both reference works consider that the name may be a corrupted form, Ewing reading Maron and Aharoni suggesting Merom, which Aharoni says is the Septuagint's identification. Only Aharoni states that no town of the name is known from any other source. The two differ on the site: Ewing points to Meiron in Upper Galilee, and Aharoni reports the Horns of Hittin near Tiberias as the usual identification, while noting its weak basis.{iMa}{jMa}
"""

pu=f"""**Punon** was a stage in Israel's journey through Edom, the second camp after Mount Hor, and is identified with a copper-mining site in the Arabah known to the Greeks as Phainon.«mt:Numbers 33:42»«mt:Numbers 33:43»{iPu}{jPu}

## In the Bible

The itinerary of Numbers records that Israel "journeyed from Zalmonah, and camped in Punon."«mt:Numbers 33:42» The next stage follows: "journeyed from Punon, and camped in Oboth."«mt:Numbers 33:43» The place is named nowhere else in the narrative of the journey. The Judaica entry adds that the name of the Edomite prince Pinon may be connected with the locality.{jPu}

## Punon in the reference works

The International Standard Bible Encyclopedia entry (unsigned) calls Punon a desert camp of the Israelites, the second after leaving Mount Hor. It cites Eusebius's Onomasticon for an Idumean village north of Petra, in the desert, where convicts were mining copper, called Phinon or Phainon, and judges the two to be identical.{iPu}

M. Avi-Yonah, in the Encyclopaedia Judaica, places the encampment in Edom between Zalmonah and Oboth and identifies it with a ruin in the Arabah, the Greek Phainon, where remains of ancient copper mines abound, the richest being at Umm al-Amad. Avi-Yonah says the ore was worked from the Chalcolithic period onward, that there is evidence of extensive settlement at the end of the Early Bronze Age, that the mines were reopened in Nabatean times and worked through the Roman and Byzantine periods by condemned criminals as well as Christian martyrs and bishops, and that the site has the foundations of a basilica and an inscription naming a bishop Theodorus. According to Avi-Yonah, the Madaba mosaic map locates near Punon the place where the Israelites were saved by the copper serpent, and the site was included in the Roman frontier fortifications, with a military unit named Ala Prima miliaria Sebastena stationed there.{jPu}

## Identification

The International Standard Bible Encyclopedia reaches the identification through Eusebius's village of Phinon or Phainon; the Encyclopaedia Judaica gives the Greek name Phainon, a ruin in the Arabah, and adds the archaeological and later history.{iPu}{jPu}
"""

he=f"""**Hepher** is the name of a Canaanite royal city, of a district under one of Solomon's officers, and of a clan ancestor in the tribe of Manasseh; the reference works consider the city and the district unidentified or uncertain in location.«mt:Joshua 12:17»«mt:1 Kings 4:10»«mt:Numbers 26:33»{iHe}{jHe}

## In the Bible

Joshua's list of defeated kings includes "the king of Hepher," placed in the list between Tappuah and Aphek.«mt:Joshua 12:17» In Solomon's administrative districts, one officer was in charge of an area to which "belonged Socoh and all the land of Hepher".«mt:1 Kings 4:10» The same name belongs to a man of Manasseh: "Zelophehad son of Hepher had no sons, only daughters".«mt:Numbers 26:33» Hepher also appears among the sons of Manasseh in the allotment to the rest of Manasseh's families.«mt:Joshua 17:2»

## Hepher in the reference works

The International Standard Bible Encyclopedia entry (unsigned) distinguishes two usages: a Canaanite town of Joshua 12:17 that the Septuagint calls Hopher, mentioned between Tappuah and Aphek, and a district connected with Socoh in 1 Kings 4:10, placed by Solomon under Benhesed of Arubboth. The entry describes both as unidentified.{iHe}

M. Avi-Yonah, in the Encyclopaedia Judaica, writes of a royal Canaanite city that, on the topography of the two passages, most scholars place in the northern Sharon, in an area of swamps and woods that was sparsely populated in antiquity. Avi-Yonah says the Israelites were apparently unable to subdue the few Canaanite cities there until the time of David, and that the appearance of the name in the genealogies of Manasseh has led various scholars to assume that some of the former Canaanite population had become integrated into the Israelite clans. Since Zelophehad, son of Hepher, had no male descendants and the names of some of his daughters correspond to known localities near Samaria, Avi-Yonah adds, it has been suggested that these families were grafted onto the Israelite tribal system. For the exact site, Avi-Yonah reports Alt's proposal of a site south of Tulkarm, Mazar's proposal of Tell al-Ifshar in the western Sharon, and the view of others that Hepher lay in the northern hills of Samaria. A second Hepher, in the Talmud, is the home of a rabbinic teacher about 12 miles (19 km) from Sepphoris, which Avi-Yonah identifies with Gath-Hepher, the traditional home of the prophet Jonah, whose tomb is still venerated in the nearby village of Mashhad.{jHe}

## Identification

The International Standard Bible Encyclopedia calls both the city and the district unidentified; the Encyclopaedia Judaica calls the exact location of the city uncertain and reports the competing proposals, and adds the Talmudic Hepher.{iHe}{jHe}
"""

ge=f"""**Geba** (Hebrew *Geba*, "hill") was a town of Benjamin, a Levitical city, north of Jerusalem on the northern edge of the kingdom of Judah, and the scene of Jonathan's attack on the Philistine garrison; the name was also borne by several other places.«mt:Joshua 18:24»«mt:Joshua 21:17»«mt:1 Samuel 13:3»«mt:1 Kings 15:22»{iGe}{jGe}

## In the Bible

Benjamin's list of cities includes "Chephar-ammoni, and Ophni, and Geba: twelve cities and their villages."«mt:Joshua 18:24» Among the cities given to the Levites out of the tribe of Benjamin were "Gibeon with its pasture-land, Geba with its pasture-land".«mt:Joshua 21:17» The war with the Philistines turned on the town: "Jonathan struck the garrison of the Philistines that was at Geba".«mt:1 Samuel 13:3» The gorge of Jonathan's climb had one crag "on the north in front of Michmash," and the other "on the south in front of Geba."«mt:1 Samuel 14:5» Later, King Asa summoned all Judah, and they "carried away the stones of Ramah and its timber, with which Baasha had built"; "King Asa built with them Geba of Benjamin and Mizpah."«mt:1 Kings 15:22» The reference works also cite passages from the books of Kings, Isaiah, Ezra and Nehemiah in which Geba appears.

## Geba in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a town on the northeast boundary of Benjamin, given to the Levites, standing on the northern frontier of Judah, with Beersheba marking the southern limit. Ewing says that in some passages where the English reads "Gibeah" the Hebrew has "Geba," and that "Geba" in one verse of the account of David's Philistine battles should be altered to "Gibeon," as in the parallel passage in Chronicles. Ewing places Geba south of the great gorge of Wady Suweinit, commanding the pass at Michmash, and says the modern village of Jeba occupies the site, about 6 miles from Jerusalem. Ewing adds that Geba is named in Isaiah's description of the Assyrian march on Jerusalem and among the cities reoccupied after the Exile. Ewing also lists a second Geba, the Gaibai of the book of Judith, where Holofernes pitched his camp between a fortress of that name and Scythopolis; Ewing says the fortress may be identified with a village of the same Arabic name about 2 miles south of Sanur.{iGe}

Y. Aharoni, in the Encyclopaedia Judaica, calls Geba a common name of inhabited places in the land of Israel, and for the Benjaminite city gives a location about 5½ miles (9 km) north of Jerusalem and 2 miles (3 km) east of a neighboring village, on an ancient tell with remains. Aharoni says the similarity of Geba, Gibeah and other nearby names makes the passages hard to assign, and that Eusebius knew a Geba 5 Roman miles north of Gophnah, so that the Geba of the Benjaminite list is not certain. Aharoni identifies this Geba with the "hill of God" (Gibeath ha-Elohim) where a Philistine garrison stood before Saul's reign, which would imply a high place there in Saul's time, the place the verse calls "Gibeah of God".«mt:1 Samuel 10:5» Aharoni says excavation has established that Asa's building was at Geba and not Gibeah. Aharoni adds that the report of Josiah bringing the priests to Jerusalem from Geba to Beersheba suggests a sanctuary at Geba until then, and that the city was destroyed with the fall of the First Temple and rebuilt after the Exile.{jGe}

M. Avi-Yonah, in the same Judaica entry, lists two further places: Geba-Parashim (Greek Geba Hippeon, "Geba of the Horsemen"), a city in Lower Galilee founded by Herod for demobilized cavalrymen, which served as an administrative center, minted its own coins, and existed until the fourth century, when it was the seat of a Christian bishop; and a Geba of the Mishnah inhabited by Cutheans, identified with a village about 6 km north of Samaria that is also named in the Samaria ostraca of the eighth century BC.{jGe}

## Identification

The two works agree on the village of Jeba north of Jerusalem for the Benjaminite town, though Ewing says there can be no doubt of it while Aharoni is not certain that the Geba of the Benjaminite list in Joshua 18:24 is the same place. They differ in the extra places each lists: Ewing's Gaibai of Judith, and Avi-Yonah's Geba-Parashim and the Samaritan-region Geba.{iGe}{jGe}
"""

ga=f"""**Gadara** was a Hellenistic city of the Decapolis, southeast of the Sea of Galilee, whose territory gave its name to "the region of the Gadarenes" in the Gospel account of the demon-possessed men and the swine.«mt:Matthew 8:28»«mt:Mark 5:1»«mt:Luke 8:26»{iGa}{jGa}

## In the Bible

The name occurs only as the people of the region. In Matthew, he "had come to the other side, to the region of the Gadarenes".«mt:Matthew 8:28» The parallel accounts have a different name: "into the country of the Gerasenes",«mt:Mark 5:1» and "to the region of the Gerasenes".«mt:Luke 8:26» Ewing treats the difference as a question of which city's territory is meant, and the Judaica entry notes the variant readings.

## Gadara in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, observes that the city is not named in Scripture, only its territory, and that there is no good reason to question either the Gadarene or the Gerasene reading. Ewing identifies Gadara with the ruins of Umm Qeis on the heights south of the Yarmuk valley, about 6 miles southeast of the Sea of Galilee, and reasons that, as the chief city, Gadara held jurisdiction over the country east of the sea, including the lands of the subordinate town of Gerasa, so that the region could be called either name; the figure of a ship on its coins is cited as proof that its territory reached the sea. Ewing rejects the reading "Gergesenes." In the historical section Ewing says Antiochus the Great took the place in 218 BC, that Alexander Janneus reduced it after a ten months' siege, that Pompey is said to have restored it in 63 BC, giving it a free constitution, that Augustus gave it to Herod the Great in 30 BC, and that after Herod's death it was joined to Syria. Ewing adds that it was long the seat of a bishop and is now an utter ruin, and that a second Gadara, probably the modern Jedur near es-Salt, seems certain.{iGa}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, say the city is first mentioned as a Hellenistic settlement in Antiochus III's conquest, that the name is of Semitic origin although the settlers named the town after a Macedonian city, that Alexander Yannai captured it and Pompey took it from the Jews and included it in the Decapolis, and that it was part of Herod's domain and later autonomous with the right to mint coins. They name it as the birthplace of the poets Meleager and Menippus and the philosopher Philodemus, and report that Jews lived there during and after the Jewish War, with a rabbinic reference to "the head of Geder"; the philosopher Oenomaus of Gadara is called a friend of R. Meir. They mention bishops of Geder to the sixth century, the decline of the city under Arab rule, and a site that, with excavation especially since 1974, shows colonnaded streets, two temples, a fortified acropolis, baths, two theaters and a stadium, with blocks carved with a menorah that may come from a synagogue. They note hot springs on the Yarmuk bank and the textual variants Gerasa and others in the Gospel accounts.{jGa}

## Identification

Both works place the city at Umm Qeis, call the name Semitic, and tie the Gospel region to the city. Ewing adds the argument about Gadara's jurisdiction over Gerasa, the echo of the name in the Arabic Jedur at the rock tombs east of the ruins, and a second Gadara; Avi-Yonah and Gibson add the Macedonian naming, the cultural figures and the rabbinic and archaeological evidence.{iGa}{jGa}
"""

pub([("madon","Madon","The northern Canaanite royal city of Joshua's wars",ma,[]),
("punon","Punon","The Israelite camp near the mines of the Arabah",pu,[]),
("hepher","Hepher","The Canaanite city, district and clan name",he,[]),
("geba","Geba","The Benjaminite hill town above the Michmash gorge",ge,[]),
("gadara","Gadara","The Decapolis city of the Gadarene region",ga,[])])
