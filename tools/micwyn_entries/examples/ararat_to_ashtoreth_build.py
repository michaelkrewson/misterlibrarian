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
iAr=isb('A/ararat','Ararat','G. F. Wright'); jAr=ej('ararat','Ararat','T. S. Frymer and S. D. Sperling')
iAd=isb('A/arad','Arad','W. J. Beecher'); jAd=ej('arad','Arad','Y. Aharoni'); jAdG=ej('arad','Arad','S. Gibson')
jBa=ej('babylon','Babylon','D. C. Snell'); iBc=isb('B/babel-babylon-%281%29','Babel, Babylon (1)','A. T. Clay'); iBf=isb('B/babylon-in-the-new-testament','Babylon in the New Testament','A. W. Fortune')
iAl=isb('A/alexandria','Alexandria','C. M. Cobern'); jAl=ej('alexandria','Alexandria','V. Tcherikover'); jAlC=ej('alexandria','Alexandria'); jAlG=ej('alexandria','Alexandria','I. Gafni')
iAs=isb('A/ashtoreth','Ashtoreth','A. H. Sayce'); jAs=ej('ashtoreth','Ashtoreth','T. S. Frymer')
Ju1=P("Judges",1); Ju2=P("Judges",2)

ara=f"""**Ararat** is the land, in the highlands around Lake Van in Armenia, whose mountains are named in Genesis as the place where Noah's ark came to rest.«mt:Genesis 8:4»«mt:2 Kings 19:37»{iAr}{jAr}

## In the Bible

The flood account says that "in the seventh month, on the seventeenth day of the month, the ark came to rest on the mountains of Ararat."«mt:Genesis 8:4» Of the death of the Assyrian king Sennacherib in the house of his god, the text says: "Adrammelech and Sharezer his sons struck him with the sword; and they escaped to the land of Ararat."«mt:2 Kings 19:37»

## Ararat in the reference works

G. F. Wright describes a mountainous plateau of western Asia from which flow the Euphrates, the Tigris, the Aras and the Choruk, with Lake Van near its center, and says the Babylonian name was Urartu. Wright says the King James Version renders the name Armenia in 2 Kings 19:37 and Isaiah 37:38, that Jeremiah 51:27 associates Ararat with Minni and Ashkenaz, and that Genesis 8:4 has the plural "mountains of Ararat," showing that the peak now called Ararat, rising to 17,000 feet from the lowlands of the Araxes, was not what the text meant. Wright says the "mountains of Ararat" were probably those of the Kurdish range which separates Armenia from Mesopotamia and Kurdistan, that the Armenians call that peak Massis, that the Kurds regard Jebel Judi on the boundary of Armenia and Kurdistan as the place where the ark rested, that Berosus places it in the mountain of the Kordyaeans, and that the Babylonian account calls the place the mountain of Nizir, east of Assyria. Wright argues that the elevated plateau is "eminently suited to have been the center from which the human race spread."{iAr}

T. S. Frymer and S. D. Sperling say the Bible gives scarcely any sense of the importance of the nation centered on Lake Van, known to the Assyrians as Urartu and to its own people as Biainili, which rose to prominence in the ninth century BC as a confederation of small kingdoms and became Assyria's major rival. They say it reached its height under Sardur III, was defeated by Tiglath-Pileser III at the battle of Arpad about 743 BC, and was invaded by Sargon II in 714 BC, and that the last certain reference to an Urartian state is from 643 BC, with the Medes occupying the territory by 585 BC. They say the Bible mentions no specific mountain, that Luther understood Ararat as the name of the range, that one tradition identifies Mount Massis, at nearly 17,000 feet, which is therefore often called Mount Ararat, and that the Aramaic and Syriac translations of Genesis 8:4 read the mountains of Kurdistan, Jubilees speaks of Mount Lubar, and the Babylonian flood tradition names Mount Nimush, east of Assyria.{jAr}
"""

arad=f"""**Arad** is a city of the eastern Negev, whose Canaanite king fought Israel in the wilderness, and the name of the site, Tel Arad, where excavations found an Israelite fortress and temple.«mt:Numbers 21:1»«mt:Numbers 21:3»{iAd}{jAd}

## In the Bible

The book of Numbers says that "the Canaanite, the king of Arad, who lived in the Negev, heard that Israel was coming by the way of Atharim; and he fought against Israel and took some of them captive."«mt:Numbers 21:1» The account continues that "Jehovah listened to Israel's voice and gave over the Canaanite, and they devoted them and their cities to destruction; and the name of the place was called Hormah."«mt:Numbers 21:3» The list of defeated kings includes "the king of Hormah, one; the king of Arad, one."«mt:Joshua 12:14» In Judges, "the sons of the Kenite, Moses' father-in-law, went up from the City of Palms with the sons of Judah to the wilderness of Judah, which is in the Negev of Arad; and they went and dwelt with the people."{Ju1}

## Arad in the reference works

W. J. Beecher says the city is mentioned four times in the Old Testament, that the King James Version twice mistakenly renders it as the name of a king (Numbers 21:1; 33:40), and that it stood near the frontier of Judah and Simeon, grouped with Debir, Hormah and Makkedah. Beecher says it appears in the form *a-ru-da* in the list of places conquered by Shishak of Egypt, and that its identification with Tel Arad, about 17 miles south of Hebron, seems to be generally accepted. Beecher also lists a second Arad, a descendant of Benjamin (1 Chronicles 8:15).{iAd}

Y. Aharoni, one of the excavators, says Tel Arad was excavated by Aharoni and R. Amiran from 1962 to 1967, uncovering a large walled city from about 2900–2700 BC, with imported Egyptian pottery showing commercial ties with Egypt, destroyed not later than 2700 BC, and then deserted until a small settlement rose in the 11th century BC, with a sacred precinct that Aharoni takes to be the Kenite sanctuary of Judges 1:16. Aharoni says a strong citadel was built there in the tenth century BC, probably under Solomon, and that its temple, the first Israelite sanctuary uncovered in excavations, recalls Solomon's temple in Jerusalem and resembles even more the biblical description of the Tabernacle. Aharoni says the temple was destroyed when the last Israelite citadel was built in the days of Josiah, a destruction "certainly connected with" Josiah's concentration of worship in Jerusalem, and that ostraca at the site name two priestly families known from the Bible, Pashhur and Meremoth, and include orders to send reinforcements against a threatened Edomite attack.{jAd}

Aharoni notes a problem: since no trace of Middle or Late Bronze settlement was found at Tel Arad, it cannot be the Arad of the Canaanite period. Aharoni offers two solutions, that in the Canaanite period Arad was the name of a region, or that the Canaanite city was another site, with strong Middle Bronze fortifications, about 7½ miles southwest. Aharoni says Shishak's list names two places called Arad, one of them "Arad the Great."{jAd}

S. Gibson, revising the article for the second edition, reports later research. Gibson says the Bronze Age settlement had five strata, with the oldest urban level destroyed about 2800 BC, and that the later site had twelve strata, the first fortified fortress being of the tenth century BC. Gibson says the discovery of a potsherd inscribed four times with the name Arad strengthens the identification with biblical Arad and with "Greater Arad" in the list of the Egyptian Sheshonq (925 BC). Gibson says the original excavator's identification of a cultic precinct with a high place has been reassessed and appears to have been ordinary domestic installations, and that the abolition of the temple is attributed to the cultic reforms of King Hezekiah in 715 BC (2 Kings 18:22), where Aharoni connected it with Josiah.{jAdG}
"""

bab=f"""**Babylon** is the ancient city on the Euphrates River, the capital of the Neo-Babylonian empire under Nebuchadnezzar II, to which Judah was annexed in 586 BC, and a name that the New Testament also uses symbolically.«mt:Genesis 10:10»«mt:Daniel 4:30»{jBa}{iBc}{iBf}

## In the Bible

Of Nimrod, the son of Cush, the text says: "He was a mighty hunter before Jehovah."«mt:Genesis 10:9» "The start of his kingdom was Babel, Erech, Accad, and Calneh, in the land of Shinar."«mt:Genesis 10:10» In the account of the tower: "Jehovah came down to see the city and the tower that the children of humankind had built."«mt:Genesis 11:5» The name is explained: "That is why it is named Babel — because there Jehovah confused the language."«mt:Genesis 11:9» In the book of Daniel the king says: "Is not this Babylon the great, which I myself have built as a royal house, by the might of my power and for the glory of my majesty?"«mt:Daniel 4:30» The first letter of Peter says: "She who is in Babylon, chosen together with you, greets you."«mt:1 Peter 5:13» In Revelation, the writer says: "I saw a woman seated on a scarlet beast,"«mt:Revelation 17:3» and a name written on her forehead: "Babylon the great, the mother of prostitutes."«mt:Revelation 17:5»

## Babylon in the reference works

D. C. Snell says the city lay on the eastern bank of the Euphrates in what is now Iraq, within the suburbs of modern Baghdad, and that no satisfactory etymology for the name has been proposed. Snell says Akkadian scribes derived it from *bab-ili*, "gate of god," while Genesis 11:9 explains it derogatorily from the root *bll*, "to confuse." A. T. Clay gives the same two derivations, from *bab-ili*, "the gate of god," and from the Hebrew root *balal*, "to confound." Snell says that before 2050 BC the city was only a small provincial town, that it gained fame in the time of Hammurapi (1792–1750 BC), and that Tiglath-Pileser III, who took the city, reigned there under another name, Pulu, found in 2 Kings 15:19. Snell says Merodach-baladan's correspondence with Hezekiah (2 Kings 20:12–19) may date from his return after Sargon's death, that Sennacherib destroyed the city in 689 BC, an act widely viewed as sacrilegious, and that Esarhaddon rebuilt it.{jBa}{iBc}

Snell says Nabopolassar made himself king at Babylon in 626 BC, that he and Nebuchadnezzar II built the Neo-Babylonian empire, to which Judah was forcibly annexed in 586 BC, and that the city then underwent a vast program of public building and fortification. Snell says R. Koldewey's excavations from 1899 to 1917 uncovered two palaces of Nebuchadnezzar, the Ishtar Gate, and the processional road, that the temple of Marduk called Esagila stood south of the palace, and that the hanging gardens described by Greek authors have never been identified archaeologically. Snell says clay tablets found in the palace list food allocations for those who ate at the king's table, including Jehoiachin, the last legitimate king of Judah. Clay says systematic excavation began in 1899 under Koldewey, and says Nebuchadnezzar's works, including the procession street, serve as a commentary on Daniel 4:30. Clay says Marduk, called Merodach in the Old Testament, is the Bel of the Old Testament.{jBa}{iBc}

Snell cites Isaiah 13:19, which Snell says calls Babylon "the glory of kingdoms, the splendor and pride of the Chaldeans," and says Jeremiah has more than half of the references to the city in the Bible. Snell says Babylon became synonymous in apocalyptic thought with decadence and evil and was sometimes equated with Rome, while for most Jews it remained a real place where a thriving Jewish community made their homes.{jBa}

A. W. Fortune says the New Testament uses the name in at least two senses: the old Mesopotamian city in Matthew 1 and Acts 7:43, which refer to the captivity, and a symbolic sense in Revelation, where Babylon is called a mystery. Fortune says that a few interpreters took the city so designated to be Jerusalem, but most scholars hold it to be Rome, an interpretation that goes back at least to Tertullian. For 1 Peter 5:13 Fortune notes three theories, the Egyptian Babylon (Old Cairo), the Mesopotamian Babylon, and Rome, and concludes that Rome is probably meant, observing that until the Reformation the place was generally understood to be Rome.{iBf}
"""

ale=f"""**Alexandria** is the city on the Egyptian coast founded by Alexander the Great, the seat of the Ptolemies, and the home of a large Jewish community where the Septuagint was translated.«mt:Acts 18:24»«mt:Acts 27:6»{iAl}{jAl}

## In the New Testament

Some of those "from the synagogue called that of the Freedmen and Cyrenians and Alexandrians, and of those from Cilicia and Asia, rose up, disputing with Stephen."«mt:Acts 6:9» "Now a Jew named Apollos, an Alexandrian by birth, an eloquent man, came to Ephesus, powerful in the Scriptures."«mt:Acts 18:24» The centurion, "finding a ship of Alexandria sailing to Italy, put us on board it."«mt:Acts 27:6» Later, "after three months we set sail in an Alexandrian ship that had wintered at the island, with the Dioscuri as its emblem."«mt:Acts 28:11»

## Alexandria in the reference works

C. M. Cobern says Alexander the Great stopped in 331 BC at the west end of the Delta, noticed the little Egyptian village of Rhacotis, and decided to build a city there bearing his name, designed by the architect Deinocrates with straight, parallel streets, and that a colossal mole joined the island of Pharos to the mainland and made a double harbor. Cobern says the city reached its highest prosperity under the first Ptolemies, that its famous library was reported at different eras as holding from 400,000 to 900,000 books and rolls, joined by colonnades to the Museum, the "Temple of the Muses," where scholars received stipends from the government, and that Euclid, Archimedes, Eratosthenes and Ptolemy are named among those who worked there, that its population in its most flourishing period numbered from 600,000 to 800,000, perhaps half of them slaves, and that it declined after the Arab conquest in 641 and again when Cairo became the capital.{iAl}

Cobern says that under the Ptolemies the Jews were given special privileges, a separate district, many synagogues and their own government, first a Hebrew ethnarch and by the days of Augustus a council of elders, and that Jewish wealth, education and social position led to high public office. Cobern lists the city's influence on the Bible: Apollos was born there, Luke twice speaks of a ship of Alexandria, Stephen disputed in the synagogue of the Alexandrians, and the Septuagint was translated in Alexandria in the third to second centuries BC. Cobern says tradition holds that Mark the evangelist carried the gospel to Alexandria, and that the first theological school of Christendom was founded there, with Pantaenus, Clement and Origen among its heads. Cobern adds that the Codex Alexandrinus was obtained in Alexandria and sent to the king of England in 1628 by Cyrillus Lucaris, the Patriarch of Constantinople.{iAl}

V. Tcherikover says Jews settled in Alexandria at the beginning of the third century BC (according to Josephus, already in the time of Alexander the Great), that two of the city's five quarters were inhabited by Jews in the Roman era, and that the community was autonomous, led first by respected leaders, then by ethnarchs, and from the days of Augustus by a council of 71 elders. Tcherikover says relations with the Ptolemaic government were in general good, that the position of the Jews deteriorated at the beginning of the Roman era as they sought citizenship, that serious riots broke out against the Jews in 38 AD under Caligula, that the emperor Claudius restored their religious and national rights but forbade any extension of their citizenship rights, that the revolt of 66 AD was crushed, and that in 115–117 AD the Jews of Alexandria again suffered, the great synagogue going up in flames.{jAl} The unsigned section of the Encyclopaedia Judaica on Jewish culture says the Septuagint was the basis of Jewish-Hellenistic literature and that Philo of Alexandria was the greatest of the Alexandrian Jewish philosophers.{jAlC}

I. Gafni says that during the Second Temple period the Jews of Alexandria were represented in Jerusalem by a sizable community, with a congregation named in Acts 6:9 and in talmudic sources, and says the Nicanor whose name the Temple gate bore was an Alexandrian Jew, whose family tomb was discovered in 1902 with an inscription reading "The bones of the sons of Nicanor the Alexandrian who built the gates."{jAlG}
"""

ash=f"""**Ashtoreth** (Greek Astarte) is the Canaanite goddess whom the Sidonians worshipped, and whose plural name Ashtaroth stands in the Bible with Baal for the worship Israel was warned against.«mt:1 Kings 11:5»«mt:1 Samuel 7:3»{iAs}{jAs}

## In the Bible

"They forsook Jehovah and served Baal and the Ashtaroth."{Ju2} Samuel told Israel: "put away the foreign gods from among you, and the Ashtaroth, and fix your heart on Jehovah and serve him alone."«mt:1 Samuel 7:3» When the Philistines found Saul fallen on Mount Gilboa,«mt:1 Samuel 31:8» "they put his armour in the house of the Ashtaroth."«mt:1 Samuel 31:10» Of Solomon: "Solomon went after Ashtoreth, the god of the Sidonians, and after Milcom, the detestable thing of the Ammonites."«mt:1 Kings 11:5» In a message to Jeroboam introduced with "thus says Jehovah the God of Israel,"«mt:1 Kings 11:31» the reason given is: "they have forsaken me, and have bowed down to Ashtoreth the god of the Sidonians."«mt:1 Kings 11:33» Josiah's removal of the cult places Solomon built for her is told in 2 Kings 23:13.

## Ashtoreth in the reference works

T. Frymer says Ashtoreth is the preeminent goddess in the Bible, that the plural Ashtaroth is a generic term for goddesses used together with Baal as a collective term for illicit worship, and that the Hebrew form may be a deliberate alteration of the name to match the vowels of the word *boshet*, "shame." Frymer says Ashtoreth, a fierce warrior goddess and goddess of sexual love and fertility, associated with the evening star, is known from the Ugaritic texts, where her role is overshadowed by that of the goddess Anath, that both are sisters and consorts of Baal, goddesses of love and war, and that the Aramaic goddess Atargatis results from a conflation of the names Astarte and Anath. Frymer says the masculine form Ashtar appears in the inscription of King Mesha of Moab, where Ashtar-Chemosh is a variant of Chemosh, and that Ashtoreth is most probably the Queen of Heaven of Jeremiah 44:17–19.{jAs}

A. H. Sayce says the name of the supreme goddess of Canaan, the female counterpart of Baal, was derived with her cult from Babylonia, where Ishtar was the goddess of love and war. Sayce says that in Canaan Ashtoreth dropped her warlike attributes and became the consort of Baal and a moon-goddess, and that there were as many Ashtaroth as Baals, representing the forms under which she was worshipped in different localities, that the Philistines seem to have adopted her in her warlike form, that at Ashkelon, where Herodotus places her most ancient temple, she was worshipped as Atargatis, a woman with the tail of a fish, and that the immoral rites with which her worship was accompanied in Babylonia were, Sayce says, transferred to Canaan.{iAs}
"""

pub([("ararat","Ararat","The land and mountains of the ark",ara,[]),
("arad","Arad","The Negev city and Tel Arad",arad,[]),
("babylon","Babylon","The city on the Euphrates",bab,[]),
("alexandria","Alexandria (Egypt)","The city of the Ptolemies and the Septuagint",ale,[]),
("ashtoreth","Ashtoreth (goddess)","The Canaanite goddess of the Sidonians",ash,[])])
