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
iTy=isb('T/tyre','Tyre','H. Porter'); jTy=ej('tyre','Tyre')
iNa=isb('N/nazareth','Nazareth','W. Ewing'); jNa=ej('nazareth','Nazareth','M. Avi-Yonah and S. Phann')
iSh=isb('S/shechem','Shechem','W. Ewing'); jSh=cite('New Catholic Encyclopedia, "Shechem" (P. J. Kearney)',EJ+'shechem')
iSi=isb('S/sidon-%282%29','Sidon (2)','H. Porter'); jSi=ej('sidon','Sidon')
iEd=isb('E/edrei','Edrei','W. Ewing'); jEd=ej('edrei','Edrei','M. Avi-Yonah')

tyr=f"""**Tyre** was the great Phoenician port city, partly on an island off the coast, whose king Hiram supplied Solomon with cedar; Solomon also took a bronze-worker, another Hiram, from Tyre; Jesus visited its region, and Paul stopped there.«mt:Joshua 19:29»«mt:1 Kings 5:1»«mt:Matthew 15:21»{iTy}{jTy}

## In the Bible

Tyre is named on Asher's border as "the fortified city of Tyre."«mt:Joshua 19:29» "Hiram king of Tyre sent his servants to Solomon, for he had heard that they had anointed him king in place of his father; for Hiram had always loved David."«mt:1 Kings 5:1» "King Solomon sent and took Hiram from Tyre."«mt:1 Kings 7:13» This second Hiram, a worker in bronze, was the son of a widow of Naphtali and of a man of Tyre.«mt:1 Kings 7:14» Ezekiel is told to "say to Tyre, you who sit at the entrances of the sea, trader of the peoples to many islands."«mt:Ezekiel 27:3»

In the New Testament, "Jesus went out from there and withdrew to the region of Tyre and Sidon."«mt:Matthew 15:21» and warned that "it will be more bearable for Tyre and Sidon at the judgment"«mt:Luke 10:14» than for the towns that rejected him. The Tyrians and Sidonians sought peace with Herod Agrippa I because "their country was fed from the king's."«mt:Acts 12:20» Paul's ship "put in at Tyre, for there the ship was to unload its cargo."«mt:Acts 21:3» Paul and his party stayed there seven days with the disciples.«mt:Acts 21:4»

## Tyre in the reference works

H. Porter writes in the International Standard Bible Encyclopedia that Tyre was a double city, one part on a rocky island with two harbors joined by a canal and one on the mainland opposite, and that it was for centuries subordinate to Sidon until the Philistines subdued that city, probably in the twelfth century, and Tyre gained pre-eminence. Porter says Tyre had practical autonomy under Egypt, that Hiram's friendly connection with David and Solomon supplied timber and artisans in return for food, and that Ethbaal gave his daughter Jezebel in marriage to Ahab. Porter reports that Tyre resisted Nebuchadnezzar for 13 years (598–585 BC), that Alexander the Great took it after a siege of about seven months by building a causeway from the mainland, selling the survivors into slavery, and that it later received the status of a free city under the Romans and was made a "metropolis" by Hadrian.{iTy}

The Encyclopaedia Judaica entry calls Tyre an ancient competitor of Sidon and says it became the leading port of Phoenicia by 1200 BC, whereas its Sidon entry has Sidon the leading port in the eleventh century, with Tyre overtaking it only from the late tenth. It gives the same siege (332 BC, seven months, a mole joining the island to the mainland), reports that Tyre came under Roman rule in 63 BC, and says that excavations by P. Bikai in 1973–74 produced a sequence of architecture and pottery from 2700 to 1600 BC and that the visible remains are essentially Roman and Byzantine, including a colonnaded street, a monumental archway, a large Roman bath and a hippodrome. For the Middle Ages, E. Ashtor's section describes a large Jewish community which made its living from glass manufacture and export, and the move of the Palestinian academy to Tyre in 1071.{jTy}
"""

naz=f"""**Nazareth** is a town in Galilee, the home of Joseph and Mary and the town where Jesus was brought up.«mt:Matthew 2:23»«mt:Luke 4:16»{P("Luke",1)}{iNa}{jNa}

## In the Bible

Joseph "settled in a town called Nazareth, so that what was spoken through the prophets might be fulfilled, that he shall be called a Nazarene."«mt:Matthew 2:23» The angel Gabriel was sent "to a city of Galilee named Nazareth."{P("Luke",1)} In the Gospel's form of the name, Jesus "came to Nazara, where he had been brought up; and he went in, as was his custom, on the Sabbath day into the synagogue, and stood up to read."«mt:Luke 4:16» The people were "filled with rage"«mt:Luke 4:28» and "led him to the brow of the hill on which their town had been built, so as to throw him down headlong."«mt:Luke 4:29» "He, passing through the middle of them, went on his way."«mt:Luke 4:30» "He did not do many mighty works there, because of their unbelief."«mt:Matthew 13:58» Nathanael asked: "Can anything good come out of Nazareth?"{P("John",1)}

## Nazareth in the reference works

W. Ewing writes that the town is not named in the Old Testament and that the modern town lies on the western and northwestern slopes of a hollow among the lower hills of Galilee, with a good spring under the Greek Orthodox church. Ewing says the traditional Hill of Precipitation is too far from the town as it must have been in Jesus' day and that the scene may have been a cliff not far from the old synagogue. Ewing reports that Christians are said to have first settled in Nazareth in the time of Constantine, whose mother Helena built the Church of the Annunciation, that the Crusaders made it the seat of a bishop, that Sultan Baybars destroyed it in 1263, and that the Franciscans rebuilt the church in 1620.{iNa}

M. Avi-Yonah and S. Phann, in the Encyclopaedia Judaica, say the area was settled as early as the Middle Bronze Age, with tombs from the Israelite period to Hasmonean times, that the cliff of the tradition is identified as Jebel Qafza, and that Nazareth is not mentioned in non-Christian sources until the third or fourth century, when a list of priestly courses found at Caesarea places the family of Happizzez there. In contrast to Ewing's account of Christian settlement under Constantine, the entry says the town remained purely Jewish in the fourth century, that B. Bagatti's excavations of 1955–68 found, below a church of about AD 450, a Jewish town of the Roman period with silos, cisterns, ritual baths and olive presses, and that the first mention of a church is by Antoninus Placentinus in 570, who describes a converted synagogue. The excavators, the entry says, see some remains as a Judeo-Christian synagogue or a Constantinian church built for Jews.{jNa}
"""

she=f"""**Shechem** was an important city of ancient Canaan and Israel in the pass between Mount Ebal and Mount Gerizim, where Abraham built an altar, Jacob bought land, Joshua gathered the tribes and Israel assembled to make Rehoboam king.«mt:Genesis 12:6»«mt:Genesis 33:19»«mt:Joshua 24:1»«mt:1 Kings 12:1»{iSh}{jSh}

## In the Bible

"Abram passed through the land as far as the place of Shechem, to the great tree of Moreh. The Canaanites were then in the land."«mt:Genesis 12:6» Jacob "came in peace to the city of Shechem, which is in the land of Canaan,"«mt:Genesis 33:18» and "bought the parcel of the field where he had pitched his tent, from the hand of the sons of Hamor."«mt:Genesis 33:19» His household "gave to Jacob all the foreign gods that were in their hand,"«mt:Genesis 35:4» and he buried them under the terebinth by Shechem. Genesis 34 tells of the defilement of Jacob's daughter Dinah by Shechem son of Hamor and of her brothers' vengeance on the city.{iSh}

"Joshua gathered all the tribes of Israel to Shechem."«mt:Joshua 24:1» The bones of Joseph were buried "at Shechem, in the plot of ground that Jacob bought from the sons of Hamor."«mt:Joshua 24:32» Abimelech went to Shechem and "all the men of Shechem and all Beth-millo gathered and went and made Abimelech king, by the terebinth of the pillar that is in Shechem."«mt:Judges 9:6» "Rehoboam went to Shechem; for all Israel had come to Shechem to make him king."«mt:1 Kings 12:1» In Stephen's speech the patriarchs' bones "were carried over to Shechem."«mt:Acts 7:16»

## Shechem in the reference works

W. Ewing writes that there is no doubt of the situation of the ancient city, in the pass cutting through Mount Ephraim, with Ebal to the north and Gerizim to the south, on the great road from the east of the Jordan to the sea, though it may have lain somewhat farther east than modern Nablus. Ewing reports that Jeroboam fortified it, that the capital of the northern kingdom moved to Tirzah and then Samaria, that it became the central city of the Samaritans, whose shrine was on Mount Gerizim, and that John Hyrcanus captured it in 132 BC. In his Sychar article Ewing argues that the evidence is overwhelming that Sychar of John 4:5 was a distinct place east of Shechem.{iSh}

P. J. Kearney, in the New Catholic Encyclopedia, identifies it with Tell Balatah, east of Nablus, dug by German expeditions in 1913–34 and by American expeditions in 1956–64 under G. E. Wright, and says the first real building dates from about 1800 BC. Kearney describes a Hyksos-period temple-fortress and the Amarna letters' King Lab'ayu, and holds that the patriarchal traditions have historical value that is very difficult to assess and that much in them seems to reflect later history, including the building of sanctuaries as a later justification for Israelite worship at a Canaanite shrine. Kearney reads "sons of Hamor" (Hebrew for "ass") as possibly "sons of the Ass Covenant," and notes the city's god Baal-berith, "Lord of the Covenant." Kearney says John Hyrcanus devastated the city in 127 BC, where Ewing has him capture it in 132 BC, and says New Testament Sychar was most likely on this site, which Ewing denies.{jSh}
"""

sid=f"""**Sidon** was one of the oldest Phoenician cities, on the Mediterranean coast north of Tyre, called Great Sidon in Joshua and named as the firstborn of Canaan.«mt:Genesis 10:15»«mt:Joshua 11:8»{iSi}{jSi}

## In the Bible

"Canaan fathered Sidon his firstborn, and Heth."«mt:Genesis 10:15» Joshua's forces pursued their enemies "as far as great Sidon."«mt:Joshua 11:8» The men sent to spy out Laish "saw the people who were in it living in security, after the manner of the Sidonians."«mt:Judges 18:7» Jesus said that if the miracles done in Chorazin and Bethsaida "had taken place in Tyre and Sidon, they would have repented long ago, sitting in sackcloth and ashes."«mt:Luke 10:13» He "withdrew to the region of Tyre and Sidon."«mt:Matthew 15:21» The Tyrians and Sidonians sought peace with Herod Agrippa I.«mt:Acts 12:20»

## Sidon in the reference works

H. Porter writes that Sidon lay near the northern end of a fertile plain about 10 miles long, with two harbors, that its date of founding is unknown but it appears in the Tell el-Amarna Letters in the fourteenth century BC, and that it was early distinguished for its seamen and its metalwork, textiles and purple dye. Porter says that the Philistines took and plundered Sidon about the middle of the twelfth century BC and its people fled to Tyre, that Esarhaddon destroyed a large part of the city, renaming it for himself, that in 351 BC Sidon rebelled under Tabnit II and was betrayed to the Persian king Ochus (Artaxerxes III), with its people burning their fleet and houses, and that Alexander's arrival and Tyre's fall increased Sidon's importance.{iSi}

The Encyclopaedia Judaica entry derives the name from a root meaning "to hunt, fish" (Justin took it as "fish town"), notes W. R. Smith's argument that the root was part of a divine name, probably of a Baal of Lebanon, and says that Sidon was the leading port of Phoenicia by the eleventh century BC and was called "Great Sidon" and "the firstborn of Canaan," and that from the late tenth century Tyre gradually overtook it in hegemony. It says Esarhaddon destroyed it in 677 BC after it rebelled, beheading its king, and gave its territory to Tyre; that Ashtoreth was the supreme deity; that in 351 BC, with the king Tennes fleeing, the Persians set the city on fire and more than 40,000 perished (Porter instead has Tabnit betray the city to the Persians); and that Alexander restored Sidon's constitution after it assisted him at the siege of Tyre, with Sidon winning autonomy from the Seleucids in 111 BC.{jSi}
"""

edr=f"""**Edrei** is the name of two places in the Bible: a city of Og in Bashan east of the Jordan, where Og was defeated, and a town in the territory of Naphtali.«mt:Numbers 21:33»«mt:Joshua 19:37»{iEd}{jEd}

## In the Bible

"Og king of Bashan came out to meet them, he and all his people, to battle at Edrei."«mt:Numbers 21:33» Og's territory is described: "Og king of Bashan, one of the remnant of the Rephaim, who lived at Ashtaroth and at Edrei."«mt:Joshua 12:4» It was given to the sons of Machir of Manasseh: "half of Gilead, and Ashtaroth, and Edrei, cities of the kingdom of Og in Bashan."«mt:Joshua 13:31» A separate Edrei appears among Naphtali's cities: "and Kedesh, and Edrei, and En-hazor."«mt:Joshua 19:37»

## Edrei in the reference works

W. Ewing writes that the first Edrei, a city of Og not far from Ashtaroth, seems to mark the western limit of Bashan, that Eusebius places it 24 Roman miles from Bostra (the Judaica's Bozrah), and that the most probable identification is Derah, a town on the southern lip of Wady Zeideh, about 29 miles east of the Sea of Galilee, in an exceedingly fruitful district. Ewing notes an extraordinary subterranean city cut in the rock under the town, certainly very ancient, doubtless used as a refuge. The second Edrei, between Kedesh and En-hazor, is a place not identified.{iEd}

M. Avi-Yonah, in the Encyclopaedia Judaica, identifies the Bashan Edrei with the same modern town and writes that it may be recorded among the towns captured by Thutmose III in about 1469 BC, though that reference may be to the Galilean town, which Aharoni identified with the Edrei of Thutmose's list. Avi-Yonah says that in Roman times it was a well-known town, Adraene, on the highway from Bozrah to Capitolias, that it had a Jewish community up to the fourteenth century, and that potsherds from the Early Bronze Age to the Arab period were found on an adjacent tell.{jEd}
"""

pub([("tyre","Tyre","The Phoenician island port of Hiram",tyr,[]),
("nazareth","Nazareth","The Galilean town where Jesus grew up",naz,[]),
("shechem","Shechem","The city between Ebal and Gerizim",she,[]),
("sidon","Sidon","The oldest Phoenician port city",sid,[]),
("edrei","Edrei","The Bashan city where Og was defeated",edr,[])])
