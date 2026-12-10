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
iLo=isb('L/lo-debar','Lo-debar','W. Ewing'); jLo=ej('lo-debar','Lo-Debar','M. Avi-Yonah')
iMi=isb('M/minnith','Minnith','W. Ewing'); jMi=ej('minnith','Minnith','M. Avi-Yonah')
iCh=isb('C/chebar','Chebar','W. Ewing'); jCh=ej('chebar','Chebar','S. M. Paul')
iSe=isb('S/sepharad','Sepharad','J. Orr'); jSe=ej('sepharad','Sepharad')
iAr=isb('A/arabah','Arabah','G. F. Wright'); jAr=ej('arabah','Arabah, The','M. Avi-Yonah and S. Gilboa')

lo=f"""**Lo-debar** was a town in Gilead, where Machir son of Ammiel kept Mephibosheth of Saul's house until David sent for him, and from which Machir later met David at Mahanaim.«mt:2 Samuel 9:4»«mt:2 Samuel 17:27»{iLo}{jLo}

## In the Bible

When David asks about Mephibosheth, Ziba answers that he is "in the house of Machir son of Ammiel, in Lo-debar".«mt:2 Samuel 9:4» Later, "when David came to Mahanaim,"«mt:2 Samuel 17:27» those who met him included "Machir son of Ammiel from Lo-debar".«mt:2 Samuel 17:27» A boundary list in Joshua reads "as far as the border of Debir",«mt:Joshua 13:26» which Ewing connects, possibly, with a Lidebir. The Encyclopaedia Judaica also connects the name with a passage in Amos.

## Lo-debar in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes a place in Gilead where Machir sheltered Mephibosheth, whom Ewing calls a son of Saul, until David sent for him, and says the same Machir later met David with supplies when David fled to Gilead from Absalom. Ewing says it is possibly the same as the Lidebir of the Revised Version margin of Joshua 13:26, that no certain identification is possible, and that Schumacher found a site named Ibdar about 6½ miles east of Umm Qeis, north of the great aqueduct, which may possibly represent the ancient city; the modern village, Ewing adds, stands on the southern shoulder of Wady Samar, with a good spring to the east and ancient remains nearby.{iLo}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Lo-debar a city on the border of Gad in the northern part of Gilead, where, Avi-Yonah says, Mephibosheth son of Jonathan lived when Saul's family fled to Gilead after the battle at Mount Gilboa. Avi-Yonah says it apparently fell to the Arameans in their wars with Israel and was recovered by Jeroboam, and that the name in Amos is translated as a phrase meaning "nothing". Avi-Yonah says the ancient name may be preserved in Umm al-Dabr in the eastern Jordan Valley, 10 miles (16 km) south of the Sea of Galilee.{jLo}

## Location

Ewing says it is possibly the Lidebir of Joshua 13:26, which seems to lie on the northern boundary of Gilead, and Avi-Yonah, giving the form Lidbir, places the city in the northern part of Gilead. They propose different sites: Ewing mentions Ibdar east of Umm Qeis, while Avi-Yonah gives Umm al-Dabr in the Jordan Valley.{iLo}{jLo}
"""

mi=f"""**Minnith** was a place that marks the limit of the slaughter that Jephthah inflicted on the Ammonites, and the source of wheat that Judah and Israel traded to Tyre; its location is uncertain.«mt:Judges 11:33»«mt:Ezekiel 27:17»{iMi}{jMi}

## In the Bible

After Jephthah's victory, the account says he struck the Ammonites "from Aroer as far as Minnith, twenty cities".«mt:Judges 11:33» In the lament over Tyre, "Judah and the land of Israel were your traders; with wheat of Minnith and pannag and honey and oil and balm they gave for your barter."«mt:Ezekiel 27:17»

## Minnith in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, notes that the Septuagint manuscripts read the name differently, and cites Eusebius's Onomasticon for a place called Maanith, 4 Roman miles from Heshbon on the road to Philadelphia ('Amman). Ewing adds that some travelers have spoken of a Menjah 7 miles east of Heshbon, of which Tristram could find no trace, that the same place appears to be mentioned in Ezekiel as supplying wheat in the trade between Judah and Tyre, and that there are really no reliable data for an identification and grave reasons to suspect the integrity of the text.{iMi}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Minnith one of the farthest limits of the area where Jephthah smote the Ammonites, and says its wheat was traded for goods from Tyre. Avi-Yonah gives Eusebius's location at the fourth Roman mile on the road from Heshbon to Philadelphia (Rabbath-Ammon) and says it has accordingly been placed at a ruin in the fertile Heshbon plain, about 6 miles (9½ km) north-northeast of Heshbon, while the earlier identification with another site has generally been abandoned.{jMi}

## Location

Both works cite Eusebius's place 4 Roman miles from Heshbon on the road to Philadelphia. Ewing makes no identification and calls the evidence insufficient, while Avi-Yonah reports that the place has accordingly been put at a ruin in the Heshbon plain.{iMi}{jMi}
"""

ch=f"""**Chebar** (Hebrew *kebhar*) is the river or canal in the land of the Chaldeans beside which the exiles lived and where the prophet Ezekiel saw his visions; it is identified with a Babylonian canal near Nippur.{P("Ezekiel",1)}«mt:Ezekiel 3:15»{iCh}{jCh}

## In the Bible

Ezekiel opens: "while I was among the exiles by the river Chebar, that the heavens were opened and I saw visions of God."{P("Ezekiel",1)} The word of Jehovah came to Ezekiel "in the land of the Chaldeans by the river Chebar".{P("Ezekiel",1)} Later Ezekiel says, "I came to the exiles at Tel-abib, who were dwelling by the river Chebar".«mt:Ezekiel 3:15» Going out to the valley, Ezekiel saw "the glory of Jehovah was standing, like the glory that I saw by the river Chebar",«mt:Ezekiel 3:23» and the cherubim are "the living creature that I saw by the river Chebar."«mt:Ezekiel 10:15»

## Chebar in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the river is described as in the land of the Chaldeans and is therefore not to be sought in northern Mesopotamia, which rules out the Habor, the modern Chabour, with which it is often identified; Ewing adds that the two names are radically distinct. Ewing says one of the great Babylonian canals is doubtless intended, that Hilprecht found mention of a canal called kabaru, large enough to be navigable, east of Nippur, and that this "great canal" is identified with the modern Shatt en-Nil, in which the ancient Chebar is probably to be recognized.{iCh}

S. M. Paul, in the Encyclopaedia Judaica, calls the Chebar a canal in Mesopotamia, in Akkadian *kabaru*, the "very thick" (wide, great) canal, perhaps identical with Purat Nippur, the Euphrates canal of Nippur. Paul says the prophet Ezekiel had his first vision on its banks near the village of Tel-abib, where a colony of exiles lived, that the canal is referred to in the Murashu documents found at Nippur, and that, since Nippur is almost bisected by Shatt el-Nil, a canal that leaves the Euphrates north of Babylon and reenters it south of Warka (biblical Erech), the Chebar is most likely the modern silted-up Shatt el-Nil.{jCh}

## Identification

The two works agree on a Babylonian canal near Nippur, the Akkadian kabaru and the modern Shatt en-Nil. They differ in emphasis: Ewing argues from the phrase "land of the Chaldeans" against the Habor, while Paul adds the Murashu documents and the position of the canal.{iCh}{jCh}
"""

se=f"""**Sepharad** is the place named in the book of Obadiah as the home of exiles from Jerusalem; its identity was long debated, and the name later became the Hebrew name of the Iberian Peninsula, whence the Sephardim.{P("Obadiah",1)}{iSe}{jSe}

## In the Bible

The prophecy says of the future that "the exiles of Jerusalem who are in Sepharad, will possess the cities of the Negev".{P("Obadiah",1)}

## Sepharad in the reference works

James Orr, in the International Standard Bible Encyclopedia, says Sepharad is mentioned in Obadiah as the place of captivity of certain captives of Jerusalem but that no clear indication is given of its locality. Orr says many conjectures have been made: the Targum of Jonathan identifies it with Spain, hence the name Sephardim for Spanish Jews; others, including Pusey, have connected it with the Tsparda of the Behistun Inscription; some have even identified it with Sardis; and the now generally accepted view connects it with the Saparda of the Assyrian inscriptions, though whether this lay east of Assyria or in northern Asia Minor is not clear.{iSe}

The Encyclopaedia Judaica entry (unsigned) calls Sepharad the site of a colony of exiles from Jerusalem and says it was identified as Sardis, the capital of Lydia in Asia Minor, after E. Littmann published a bilingual Aramaic-Greek inscription from the excavations of Sardis in which Sepharad is equated with Sardis, a view supported by a second bilingual inscription, in Lydian and Aramaic, in whose Aramaic part Sepharad appears in the date formula. The entry adds that the Targum of Jonathan renders Sepharad as Ispamia or Spamia, the Peshitta as Ispania (Spain), and that from the end of the eighth century AD Sepharad became the usual Hebrew name of the Iberian Peninsula.{jSe}

## Identification

The two works differ on the original place. Orr says the generally accepted view connects Sepharad with the Saparda of the Assyrian inscriptions, in an uncertain location, while the Encyclopaedia Judaica says the bilingual inscriptions identify it with Sardis. They agree that the Targum took it to mean Spain.{iSe}{jSe}
"""

ar=f"""**The Arabah** (Hebrew *ha-'arabhah*, "the Arabah") is the depression of the Jordan valley and the land south of the Dead Sea to the Gulf of Akabah; G. F. Wright takes the biblical word in its most extended sense, from Mount Hermon to the gulf, while the Encyclopaedia Judaica says the biblical word refers chiefly to the northern Arabah and that later usage confined it to the southern.«mt:Deuteronomy 3:17»«mt:Deuteronomy 2:8»{iAr}{jAr}

## In the Bible

Moses recalls the land taken east of the Jordan: "the Arabah also, with the Jordan as the border, from Chinnereth as far as the sea of the Arabah, the Salt Sea, under the slopes of Pisgah eastward."«mt:Deuteronomy 3:17» Another passage speaks of "all the Arabah beyond the Jordan, eastward, as far as the sea of the Arabah".«mt:Deuteronomy 4:49» Joshua "took all this land — the hill country, and all the Negev, and all the land of Goshen, and the Shephelah, and the Arabah".«mt:Joshua 11:16» Israel passed by the sons of Esau "away from the road of the Arabah, from Elath and from Ezion-geber".«mt:Deuteronomy 2:8» At the crossing of the Jordan, the waters "going down toward the sea of the Arabah, the Salt Sea, were finished, cut off".«mt:Joshua 3:16»

## The Arabah in the reference works

G. F. Wright, in the International Standard Bible Encyclopedia, says the word indicates a barren district in general but is applied, in whole or in part, to the depression of the Jordan valley from Mount Hermon to the Gulf of Akabah, and that the Revised Version everywhere transliterates what the King James Version usually renders "plain." Wright cites the survey of Kitchener and Armstrong in 1883 for a length of 112 miles from the head of the gulf to the Dead Sea, with the lowest point of the watershed 45 miles from Akabah and 660 feet above tide, an average width of about 6 miles narrowing and widening along the way, a main drainage by Wady el-Jeib, and an oasis at Ain Abu Werideh. Wright describes the geology as part of a great fault from Antioch to the gulf and a post-Tertiary lake that once filled the valley. Wright adds that the valley has long been a caravan route that supported Petra, and that the Israelites traversed its southern portion when the king of Edom refused passage.{iAr}

M. Avi-Yonah and S. Gilboa, in the Encyclopaedia Judaica, say the term names two stretches of depressed ground north and south of the Dead Sea; that the biblical Arabah, except in one instance, refers to the northern Arabah, the Jordan valley from the Sea of Galilee to the Dead Sea, while the term in later use applied only to the southern part, a rift 112 miles (180 km) long divided by a watershed 797 feet (243 m) high; that its center has alluvial soil, that it is mainly a sandy desert with annual rainfall of up to 1 inch (25 mm) and few oases, and that Nabateans irrigated large areas near Zoar. They add that the copper mines of the Arabah, especially in the Punon region, were worked from the Chalcolithic period and were perhaps one reason why the kings of Israel and Judah so often fought the kings of Edom for the area, the other being control of the Red Sea harbor of Elath; that mining resumed in the Roman and Byzantine periods; and that the Arabah is now divided between Israel and Jordan.{jAr}

## Extent and height

The two works agree on a length of 112 miles for the southern stretch. They differ on the extent of the biblical term and the watershed. Wright treats the name as applied in its most extended sense to the whole depression, while Avi-Yonah and Gilboa say the biblical term meant chiefly the northern Arabah, and give different figures for the watershed: Wright gives the lowest point of the watershed as 660 feet above tide, and the Judaica entry gives the watershed's height as 797 feet (243 m).{iAr}{jAr}
"""

pub([("lo-debar","Lo-debar","The Gilead town where Mephibosheth was kept",lo,[]),
("minnith","Minnith","The Ammonite limit of Jephthah's victory",mi,[]),
("chebar","Chebar","The Babylonian canal of Ezekiel's visions",ch,[]),
("sepharad","Sepharad","The place of the exiles in Obadiah",se,[]),
("arabah","Arabah","The rift valley from the Jordan to the Gulf of Akabah",ar,[])])
