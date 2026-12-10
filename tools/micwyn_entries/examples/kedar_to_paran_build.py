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
iKe=isb('K/kedar','Kedar','A. S. Fulton'); jKe=ej('kedar','Kedar',"I. Eph'al")
iKi=isb('K/kittim','Kittim','T. G. Pinches'); jKi=ej('kittim','Kittim','A. Hakham and F. F. Bruce')
iEt=isb('E/ethbaal','Ethbaal'); jEt=ej('ethbaal','Ethbaal','J. H. Tigay and S. D. Sperling')
iKr=isb('K/kir-of-moab','Kir of Moab','W. Ewing'); jKr=ej('kir-hareseth','Kir-hareseth','M. Avi-Yonah')
iPa=isb('P/paran-el-paran','Paran, El-paran','W. Ewing'); jPa=ej('paran','Paran','M. Avi-Yonah')

ke=f"""**Kedar** was a nomadic tribe, or league of tribes, of the Arabian desert, counted in Genesis as the second son of Ishmael, famous for flocks and tents, and known from Assyrian records as a power on the desert frontier of Palestine and Syria.«mt:Genesis 25:13»«mt:Isaiah 60:7»{iKe}{jKe}

## In the Bible

Genesis lists the sons of Ishmael: "Ishmael's firstborn Nebaioth, then Kedar, Adbeel, Mibsam".«mt:Genesis 25:13» Isaiah's promise to Jerusalem says, "All the flocks of Kedar will be gathered to you, the rams of Nebaioth will serve you".«mt:Isaiah 60:7» Jeremiah uses the name for the far east, against the west: "cross over to the coasts of the Kittites, and look; send to Kedar and consider well".«mt:Jeremiah 2:10» Ezekiel's account of Tyre's trade says "Arabia and all the princes of Kedar were the merchants of your hand; in lambs and rams and he-goats".«mt:Ezekiel 27:21» The tents of Kedar and the villages of Kedar appear in Psalm 120, the Song of Songs, Isaiah 42 and Jeremiah 49, according to the reference works.{iKe}{jKe}

## Kedar in the reference works

A. S. Fulton, in the International Standard Bible Encyclopedia, describes the tribe as second among the sons of Ishmael, typical of a distant eastern country, and a herding people, with tents, camels and flocks; Fulton notes that Isaiah 42:11 speaks of their dwelling in villages, which suggests a somewhat settled tribe, and that the tents in the Song of Songs are symbols of dark beauty. Fulton places the settlements probably in the northwest of Arabia, not far from the borders of Palestine, reports that Assyrian inscriptions describe conflicts between Kedar and Ashurbanipal, and adds that in later times the name was applied to all the wild tribes of the desert, and that Muslim genealogists trace Muhammad's descent from Ishmael through Kedar.{iKe}

I. Eph'al, in the Encyclopaedia Judaica, calls Kedar a tribe or league of tribes known from the eighth century BCE and traces it through Assyrian records: Kedar rulers paid tribute to Tiglath-pileser III in 738 BCE; Hazail, king of the Arabs, is identified as a king of Kedar who fought Sennacherib's army between 691 and 689 BCE and surrendered to Esarhaddon; his son Uate' raided the Assyrian western frontier about 652 BCE and was defeated; and the Kedarites later helped the king of Babylonia in his war against Ashurbanipal. Eph'al combines Jeremiah 49:28 with the Babylonian Chronicle to show that in 599 BCE Nebuchadnezzar's army raided Kedar's camps, and reports a votive inscription on a silver bowl from an Arab temple in the eastern Nile Delta, dated to the fifth century BCE, naming Geshem king of Kedar. Eph'al says some identify him with Nehemiah's opponent Geshem the Arab but calls the evidence inconclusive. Eph'al notes that Pliny lists the Kedarites among the peoples of northern Arabia beside the Nabateans and concludes that their wide dispersion makes it probable that they were a union of sub-units.{jKe}

## The tribe's character

The two works agree that Kedar was pastoral and tented and that Assyrian records describe it. Fulton calls the tribe somewhat settled, citing Isaiah 42:11 on villages; Eph'al also lists unfortified villages and camps among their dwelling places.{iKe}{jKe}
"""

ki=f"""**Kittim** is a name in the table of nations for a people and place of the Mediterranean, most often identified with Cyprus and its city Kition, and later applied in Jewish writings to the coastlands and then to a western world power, understood in the Dead Sea Scrolls as probably the Romans.«mt:Genesis 10:4»«mt:Numbers 24:24»«mt:Daniel 11:30»{iKi}{jKi}

## In the Bible

The table of nations lists "The sons of Javan: Elishah, Tarshish, Kittim, and Dodanim."«mt:Genesis 10:4» Balaam's obscure oracle says "ships from the coast of Kittim, and they shall afflict Asshur, and afflict Eber".«mt:Numbers 24:24» Jeremiah sends his hearers west to "the coasts of the Kittites"«mt:Jeremiah 2:10» and Ezekiel says Tyre's boards were made "from the islands of Kittim."«mt:Ezekiel 27:6» Daniel's prediction runs "ships of Kittim shall come against him, and he shall lose heart".«mt:Daniel 11:30»

## Kittim in the reference works

T. G. Pinches, in the International Standard Bible Encyclopedia, distinguishes a wide and a narrow use of the name. In the wide sense, the descendants of Javan stand for the Greek and Latin peoples of the Mediterranean coasts and islands; in the narrow sense Kittim is Cyprus, as in Ezekiel 27:6–7 and Isaiah 23. Pinches gives Josephus's link with Kition as the oldest etymology and quotes Josephus's statement that all islands and most seacoasts were called Kittim by the Hebrews, which Pinches says explains the Vulgate's application of Daniel 11:30 to the Roman fleet and the use for the Macedonians in 1 Maccabees. Pinches also surveys Cyprus under its successive masters, Assyrians, Egyptians and Persians, and the Phoenician and Greek settlements.{iKi}

A. Hakham, in the Encyclopaedia Judaica, reports the identification with Kition, near Larnaca, accepted by most scholars, and with Elishah usually taken as Cyprus, and notes that in Isaiah 23 and Ezekiel 27 the name refers to a city, a land and islands. Hakham rejects the view that Kittim lay in Asia Minor, observes that several passages connect Kittim with Assyria, and proposes that the Hebrew behind a phrase in Ezekiel 27:6 originally meant cypress wood. Hakham explains Daniel 11:30 as resting on a midrash on Balaam's words that identifies Kittim with the Romans and Assyria with the Seleucid dynasty, an identification the Targum Onkelos follows ("Romans") and that shaped later eschatology.{jKi}

F. F. Bruce, in the same Judaica article, describes the Kittim in the Qumran texts as the last gentile world power to oppress God's people. In the Habakkuk Commentary the Chaldeans are understood to be the Kittim, a world power advancing from the west with insatiable conquest and tribute; in the War Scroll "the sons of light" fight "the Kittim of Asshur" and then the king of the Kittim. Bruce notes that if the arms and tactics in the War Scroll are of Roman type, as Y. Yadin argues, the Kittim are the Romans, and concludes that the Habakkuk Commentary's picture of the Kittim is most appropriate to the Romans.{jKi}

## Identification

Both works connect the name with Cyprus and with Kition, and both note the extension of the name to other peoples, including the Macedonians of 1 Maccabees and the Romans.{iKi}{jKi}
"""

et=f"""**Ethbaal** (Hebrew, "with Baal" in the ISBE's rendering and "Baal is with him" in the Judaica's) was a king of the Sidonians and the father of Jezebel, who became Ahab's wife; the same name was borne by several other kings of Phoenician city-states.«mt:1 Kings 16:31»{iEt}{jEt}

## In the Bible

The book of Kings says of Ahab, as if it were a light thing for him to walk in the sins of Jeroboam, "he took as wife Jezebel daughter of Ethbaal king of the Sidonians, and he went and served Baal and bowed down to him."«mt:1 Kings 16:31»

## Ethbaal in the reference works

The International Standard Bible Encyclopedia gives only a brief entry: Ethbaal, "with Baal," is "King of the Sidonians," and father of Jezebel, whom Ahab took as his wife.{iEt}

J. H. Tigay and S. D. Sperling, in the Encyclopaedia Judaica, say the name was borne by several kings of Phoenician city-states and list five. The first, king of Tyre and Sidon about 887–856 BCE and father of Jezebel, is known from Menander of Ephesus as quoted by Josephus: he was a priest of Astarte who became king by murdering his predecessor and ruled thirty-two years, and a year-long drought in his reign, identified by Josephus with the drought of Ahab's time, ended after he made supplications to the gods and a thunderstorm broke. He founded the Phoenician city Botrys and the Libyan city Auza. The others are a son of Ahiram, a tenth-century king of Byblos; an eighth-century king of Tyre who paid tribute to Tiglath-pileser III about 740 BCE, whose existence was unknown before 1972; a king of Sidon installed by Sennacherib in 701; and a sixth-century king of Tyre.{jEt}

## The bearers of the name

Both works name the father of Jezebel, but only the Judaica gives his dates, his accession by murder, the drought and his founding of cities, and the other kings who bore the name.{iEt}{jEt}
"""

kr=f"""**Kir-hareseth** was a fortified city of Moab, on the plateau east of the Dead Sea, besieged by Israel and Judah in the campaign against Mesha, and is identified with modern Karak, later the site of a Crusader fortress.«mt:2 Kings 3:25»{iKr}{jKr}

## In the Bible

In the campaign against Moab, Israel's forces laid waste the land: "the cities they tore down, and on every good plot each man threw his stone and filled it, and every spring of water they stopped up, and every good tree they felled, until they left its stones in Kir-hareseth; and the slingers went around and struck it."«mt:2 Kings 3:25» The city is also named as a Moabite town in the oracles against Moab in Isaiah 15–16 and Jeremiah 48, according to Avi-Yonah.{jKr}

## Kir-hareseth in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, writes under the heading Kir of Moab and notes that the name appears in this form only in Isaiah 15:1; the article never uses the name Kir-hareseth, and it is the Judaica heading that equates the two. Ewing accepts the near-universal identification of Kir of Moab with Karak, which the Targum reads, and points to its position on the caravan road connecting Syria with Egypt and Arabia. Ewing describes Karak on a lofty spur about 10 miles from the Dead Sea, 3,370 feet above sea level, joined to the uplands only by a narrow neck, with a wall of five towers, a large castle with a moat and reservoir, cisterns, and entry by two rock-cut tunnels, so that it must have been nearly impregnable. Ewing adds that the Crusaders held it from 1167 until Saladin took it in 1188.{iKr}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Kir-hareseth the ancient capital of Moab, south of the Arnon, besieged in the time of Mesha by Jehoram of Israel and Jehoshaphat of Judah, whose failure to take it ended in a disastrous retreat. Avi-Yonah says the later name was Charachmoba, that it struck coins under Heliogabalus and was a bishop's seat in Byzantine times, and that the Madaba Map shows it as a walled fortress with colonnaded streets and two churches. Avi-Yonah traces the name Karak in Arab geographers about 1225 and the Crusader lordship from 1140 (Payen le Bouteiller), with Renauld de Chatillon holding it from 1177 to 1187; Saladin failed to take it in 1183, and it fell in 1188 after a year-long siege.{jKr}

## Dates in the Crusader period

The works agree that Saladin took Karak in 1188 but give different starts for the Crusader hold: Ewing says 1167; Avi-Yonah says the lord Payen le Bouteiller moved there in 1140.{iKr}{jKr}
"""

pa=f"""**Paran** is the biblical name of the desert in the eastern Sinai peninsula, between Sinai and Kadesh, where Ishmael lived, where Israel camped on the way to Canaan, and where David went after Samuel's death; the name is also given to a mountain and, as El-paran, to a place at the desert's edge.«mt:Genesis 21:21»«mt:Numbers 10:12»«mt:1 Samuel 25:1»{iPa}{jPa}

## In the Bible

Of Ishmael, Genesis says "he lived in the wilderness of Paran".«mt:Genesis 21:21» The campaign of the eastern kings reached "El-paran, which is by the wilderness."«mt:Genesis 14:6» In the wanderings, "the cloud settled in the wilderness of Paran",«mt:Numbers 10:12» and Moses sent the spies "from the wilderness of Paran at the command of Jehovah".«mt:Numbers 13:3» After Samuel's death "David arose and went down to the wilderness of Paran."«mt:1 Samuel 25:1» Moses's blessing says that Jehovah "shone forth from Mount Paran",«mt:Deuteronomy 33:2» and Habakkuk has "God comes from Teman, and the Holy One from Mount Paran."{P("Habakkuk",3)} The pretender Hadad fled Midian by way of Paran,«mt:1 Kings 11:18» and Deuteronomy places Moses's speech "between Paran and Tophel".{P("Deuteronomy",1)}

## Paran in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, distinguishes four uses of the name. El-paran is the southernmost point reached by the invading kings, perhaps the same place as Elath on the Gulf of Aqaba; the wilderness of Paran is identified with the high limestone plateau of Ettih, stretching from the southwest of the Dead Sea to Sinai along the west side of the Arabah; Mount Paran is either Jebel Maqrah, 29 miles south of Ain Kadis (Kadesh-barnea), or the higher range west of the Gulf of Aqaba; and a place called Paran in Deuteronomy 1:1 has left no trace.{iPa}

M. Avi-Yonah, in the Encyclopaedia Judaica, defines Paran as the main desert in the eastern Sinai peninsula, whose southern edge was probably the Red Sea at Elath and which reached north to Kadesh and the edge of Beer-sheba, and northeast to David's meeting with Nabal at Maon. Avi-Yonah says that if one proposed site for Hazeroth is correct, Paran is limited to the Tih Desert, which agrees roughly with Hadad's flight, and defines it as the eastern part of the Tih between the deserts of Shur and Zin, crossed by the eastern tributaries of the Brook of Egypt. Avi-Yonah notes that Mount Paran, set beside Sinai and Seir in Deuteronomy and Habakkuk, is regarded by some interpreters as the same as Mount Sinai and by others as a separate mountain reported by some travelers but not located by others. In later times the name was that of a tribe and a Byzantine-period region.{jPa}

## Mount Paran

Both works treat Mount Paran as uncertain: Ewing offers two sites, Jebel Maqrah or the range west of the Gulf of Aqaba; Avi-Yonah reports that it may be Sinai itself or a separate mountain that some travelers report and others have not located.{iPa}{jPa}
"""

pub([("kedar","Kedar","Ishmaelite tribe of the Arabian desert",ke,[]),
("kittim","Kittim","Cyprus and the Mediterranean coastlands",ki,[]),
("ethbaal","Ethbaal","King of the Sidonians and father of Jezebel",et,[]),
("kir-hareseth","Kir-hareseth","Fortified city of Moab",kr,[]),
("paran","Paran","Desert of the eastern Sinai peninsula",pa,[])])
