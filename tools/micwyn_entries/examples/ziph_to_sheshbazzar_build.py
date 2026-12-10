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
iZi=isb('Z/ziph-%281%29','Ziph (1)','E. W. G. Masterman'); jZi=ej('ziph','Ziph','M. Avi-Yonah')
iJu=isb('J/judaea','Judaea','E. W. G. Masterman'); jJu=ej('judea','Judea')
iTa=isb('T/tadmor','Tadmor','T. H. Weir'); jTa=ej('tadmor','Tadmor','P. Artzi')
iMe=isb('M/methuselah','Methuselah'); jMe=ej('methuselah','Methuselah')
iSh=isb('S/sheshbazzar','Sheshbazzar','R. D. Wilson'); jSh=ej('sheshbazzar','Sheshbazzar','J. Liver')

zi=f"""**Ziph** was a town in the hill country of Judah, in the district of Maon and Carmel, and the edge of the wilderness where David hid from Saul and where the Ziphites twice told Saul where to find him.«mt:Joshua 15:55»«mt:1 Samuel 23:14»«mt:1 Samuel 26:2»{iZi}{jZi}

## In the Bible

Judah's list of hill-country cities includes "Maon, Carmel, and Ziph, and Juttah".«mt:Joshua 15:55» While Saul was seeking him, David "stayed in the hill country, in the wilderness of Ziph."«mt:1 Samuel 23:14» Later "Saul arose and went down to the wilderness of Ziph, and with him three thousand men, the chosen of Israel, to seek David in the wilderness of Ziph."«mt:1 Samuel 26:2» The reference works add that the name occurs in Chronicles, where Avi-Yonah associates it with the Calebites, and that Rehoboam fortified Ziph.{iZi}{jZi}

## Ziph in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, describes a town in the hill country of Judah mentioned with Maon, Carmel and Juttah, chiefly celebrated in David's early history, when the Ziphites sought to betray him to Saul. Masterman says Ziph was fortified by Rehoboam, that it is one of four names on Hebrew jar handles stamped with the words "to the king," and that the site is Tell Zif, 4 miles southeast of Hebron, a conspicuous hill 2,882 feet above sea level with cisterns and, to the east, some ruins. Masterman lists a second Ziph, a town in the Negeb of Judah (Joshua 15:24) whose site is unknown.{iZi}

M. Avi-Yonah, in the Encyclopaedia Judaica, places the city in the seventh district of the hill country of Judah together with Maon, Carmel and Juttah and associates it with the Calebites. Avi-Yonah says the Ziphites were noted for their loyalty to Saul, that Ziph apparently served as the terminus of Rehoboam's line of defense guarding southern Judah, that the wilderness east of the city was almost impassable for an enemy army, and that royal seal impressions from Judah attest its importance, along with Hebron, Socoh and a fourth name. Avi-Yonah reports that Eusebius mentions a village with the name in the territory of Eleutheropolis (Bet Guvrin), that it is last mentioned in the life of Euthemios in the fifth century, and that it is identified with Tell Zif, 4½ miles (7 km) southeast of Hebron.{jZi}

## Location

Both works identify Ziph with Tell Zif southeast of Hebron, giving the distance as 4 miles (Masterman) and 4½ miles (Avi-Yonah), and both point to the royal jar handles and seal impressions. Masterman adds a second, unidentified Ziph in the Negeb; Avi-Yonah adds the Byzantine record.{iZi}{jZi}
"""

ju=f"""**Judea** (Greek *Ioudaia*, Latin *Judaea*) is the Greco-Roman form of the name Judah, used for the southern province of the land of Israel under Roman rule; in the New Testament it is the region of John the Baptist's preaching and, in a wider sense, the land of the Jews.«mt:Matthew 3:1»«mt:Luke 3:1»{iJu}{jJu}

## In the Bible

John the Baptist "arrives, proclaiming in the wilderness of Judea".«mt:Matthew 3:1» Luke dates events by the rulers, among them "Pontius Pilate was governing Judea".«mt:Luke 3:1» The people of the region went to John: "all the region of Judea and all the people of Jerusalem were going out to him".{P("Mark",1)} Later Jesus "came into the Judean countryside",«mt:John 3:22» and "large crowds followed him from Galilee and Decapolis and Jerusalem and Judea and beyond the Jordan."«mt:Matthew 4:25» One passage says he "moved on from Galilee and came into the region of Judea beyond the Jordan."«mt:Matthew 19:1» The risen Jesus' charge is: "you will be my witnesses both in Jerusalem and in all Judea and Samaria and to the end of the earth."{P("Acts",1)}

## Judea in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, calls Judea the "land of the Jews," the Greco-Roman equivalent of Judah, and says the name came into use as most of the Israelites returning from the captivity belonged to the tribe of Judah. Masterman says that under Persia it was a district administered by a governor, that in the time of Jonathan, brother of Judas Maccabeus, three tetrarchies of Samaria were added to it, that Strabo extends the name to include practically all of Palestine, and that some New Testament passages contrast Judea with its capital Jerusalem. Masterman says the country along the Dead Sea was known as the wilderness of Judea, that Josephus gives the extent of Judea from a northern village near the frontier of Judah to a southern village near Arabia, and that after Herod's death Archelaus received Judea, Samaria and Idumea until his deposition, when Judea was absorbed into the Roman province of Syria with a procurator at Caesarea. Masterman adds later history: Palaestina Prima in the fifth century, the Latin kingdom of Jerusalem in the twelfth, and, in Masterman's day, the district of el Kuds, roughly the extent of the old kingdom of Judah.{iJu}

The Encyclopaedia Judaica entry (unsigned) calls Judea the Latin form of Judah and treats it as the southern province of the land of Israel in the period of Roman hegemony, while noting that the name is older: in the Persian period the territory was called Yehud, as coins and jar handles show, and the name Judea occurs from the Hellenistic period, first used by Clearchus, a disciple of Aristotle. The entry says that Roman direct rule dates from the banishment of Archelaus in 6 AD, when a procurator responsible to the governor of Syria was appointed, that his rule was extended over the whole of Palestine after the death of Agrippa I in 44, and that Josephus gives the borders as Ayanot (also called Barkai) on the north, the frontier with Arabia in the south, and from the Jordan to Jaffa, with 11 toparchies. It adds that Roman Palestine had three districts, Judea, Samaria and Galilee, and that Jewish law distinguishes in Judea the hill country, the Shephelah and the valley.{jJu}

## Extent

Both works rely on Josephus for the borders. They differ on the administration: Masterman says Judea was absorbed into the Roman province of Syria with a procurator at Caesarea, while the Judaica entry says a procurator over Judea was responsible to the governor of Syria. They also differ in emphasis: Masterman gives the history from the Persian period through the modern district and stresses the wider uses of the name, while the Judaica entry confines itself to the Roman province, with the Persian name Yehud and the Jewish-law divisions.{iJu}{jJu}
"""

ta=f"""**Tadmor** was an oasis city in the Syrian desert, the Palmyra of Greek and Roman writers, which the book of Kings says Solomon built in the wilderness.«mt:1 Kings 9:18»{iTa}{jTa}

## In the Bible

The list of Solomon's building works in Kings includes "Tadmor in the wilderness, in the land".«mt:1 Kings 9:18» Both reference works note that the written (Kethib) text there reads Tamar and the reading tradition (Kere) reads Tadmor, and that the account in Chronicles reads Tadmor.{jTa}

## Tadmor in the reference works

T. H. Weir, in the International Standard Bible Encyclopedia, calls Tadmor a city built by Solomon in the wilderness, the Roman Palmyra, and says Tadmor is the native name and is found on inscriptions, that it appears also in the Kere of the verse in Kings where the Kethib reads Tamar, that it is famous in Arabian as well as Hebrew literature, and that it enters Roman history in connection with Zenobia and Longinus. Weir says its inscriptions belong for the most part to the later period, AD 266 to 273, and lists the published collections.{iTa}

P. Artzi, in the Encyclopaedia Judaica, describes an oasis city at the intersection of the caravan roads in the central Syrian desert, halfway between the Euphrates and the Orontes, called Palmyra in classical sources, a direct translation of the Semitic name Tadmor, which is connected with the word for a palm tree. Artzi says its importance goes back to the Old Babylonian period and the trade of the Mari documents, that it was a protected central station for caravans and envoys, and that at the end of the second millennium BC it was one of the chief sites of clashes between Tiglath-pileser I of Assyria and the Aramean nomads, who are named in an Assyrian annal that lists Tadmor among the places where he defeated them. Artzi says the place of Tadmor in pre-exilic Israel's history continues from that: Solomon built Tadmor in the desert and the store-cities in Hamath, and, on this reading, held the commercial control of the west up to the Euphrates for a time. Artzi adds that, even if Tamar in the verse of Kings is one of Solomon's southern enterprises, on the Arabah route through the Judean Desert, it belongs to the same plan of defense and control.{jTa}

## Name and reading

Both works treat Tadmor as the Palmyra of classical writers and note the reading Tamar in Kings. Weir takes the verse in Kings to mean Palmyra, while Artzi allows that the Tamar of the verse may be one of Solomon's southern sites. Weir stresses its later Roman history and inscriptions, while Artzi, in the section of the Judaica entry on the ancient Near East, stresses the Old Babylonian and Assyrian periods and Solomon's purposes.{iTa}{jTa}
"""

me=f"""**Methuselah** is the son of Enoch and father of Lamech in the genealogy of the descendants of Seth, who lived 969 years, the longest life recorded in the Bible.«mt:Genesis 5:21»«mt:Genesis 5:27»{iMe}{jMe}

## In the Bible

"When Enoch had lived 65 years, he fathered Methuselah."«mt:Genesis 5:21» "When Methuselah had lived 187 years, he fathered Lamech."«mt:Genesis 5:25» After that, "Methuselah lived 782 years, and he fathered sons and daughters",«mt:Genesis 5:26» and "the days of Methuselah came to 969 years — and he died."«mt:Genesis 5:27»

## Methuselah in the reference works

The International Standard Bible Encyclopedia entry (unsigned) gives the Hebrew *methushelach* the meaning "man of the javelin" and describes a descendant of Seth, son of Enoch and father of Lamech, who lived 969 years and was therefore the oldest of the patriarchs and the oldest man. The entry says it is doubtful whether these long years do not include the duration of a family or clan.{iMe}

The Encyclopaedia Judaica entry (unsigned) calls him a patriarch of mankind, son of Enoch, father of Lamech and grandfather of Noah, and says the name has been explained as "man of the weapon" or "man [worshiper] of [the deity] Salah." The entry says that Methuselah in the genealogy of Seth is the counterpart of Methusael in the genealogy of Cain, an even closer parallel in the Septuagint, which writes the name alike in both. The entry says Babylonian tradition attributes enormous longevity to its heroes, so that by that comparison his years seem modest; it reports U. Cassuto's view that the Bible wishes to negate figures that make kings godlike, noting that not even Methuselah reached 1,000 years, a single day of the Almighty, and concludes that the Bible diminished the exaggerated ages of the ancient Near East but preserved the tradition of extraordinary longevity for great men.{jMe}

## Meaning of the name and the age

The two works give the name's meaning as "man of the javelin" and "man of the weapon," and the Judaica entry adds a second proposal. They differ on the age: the International Standard Bible Encyclopedia suggests the years may include the duration of a family or clan, while the Judaica entry reads the figure as the Bible's reduction of exaggerated ancient ages.{iMe}{jMe}
"""

sh=f"""**Sheshbazzar** was the prince of Judah to whom Cyrus king of Persia gave the Temple vessels at the beginning of the return from the Babylonian exile; his identity, and whether he is the same as Zerubbabel, has been debated.{P("Ezra",1)}{iSh}{jSh}

## In the Bible

In the list of the returning vessels, "Cyrus king of Persia brought them out by the hand of Mithredath the treasurer, and counted them out to Sheshbazzar the prince of Judah."{P("Ezra",1)} The reference works also cite a later passage in Ezra in which Sheshbazzar is called governor, and Wilson cites Haggai, which names Zerubbabel as governor of Judah.{P("Haggai",1)}{iSh}{jSh}

## Sheshbazzar in the reference works

R. D. Wilson, in the International Standard Bible Encyclopedia, says Sheshbazzar is the Hebrew or Aramaic form of a Babylonian name, Shamash-aba-ucur, "Oh Shamash, protect the father," and that if the full name was a longer form, there would be little doubt that Sheshbazzar was the same person as Zerubbabel, since both are called governor of Judah. Wilson judges it more probable that they were different persons, with Sheshbazzar governor of Judah in the time of Cyrus and Zerubbabel in the time of Darius, and says it is possible that Sheshbazzar laid the foundations of the Temple and Zerubbabel later completed it.{iSh}

J. Liver, in the Encyclopaedia Judaica, calls Sheshbazzar the prince of Judah at the beginning of the return to Zion in 538 BC and says opinions differ on his origin, rank and role: some assumed him a Persian or Babylonian governor, others a Jewish officer not of the house of David, and others that his role was only to restore the Temple vessels. Liver says the title "prince," by which Ezekiel designates the Davidic ruler, supports the supposition that he was of Davidic origin and appointed ruler of Judah by the Persian king; that the identification with Zerubbabel is unlikely, since both are Babylonian names; and that many scholars accept the view identifying him with Shenazzar, son of Jehoiachin, the uncle of Zerubbabel, who is named in Chronicles, so that he would have been about 60 years old at the return.{jSh}

## Identity

The two works agree that Sheshbazzar was probably a different person from Zerubbabel. They differ on the origin of the name, which Wilson builds on the god Shamash and Liver, reporting Albright, on a form built on the god Sin, and on his rank and descent: Wilson stresses the governor's role under Cyrus and a Temple foundation, while Liver reports several views and favors Davidic descent, with an identification with Shenazzar, Zerubbabel's uncle.{iSh}{jSh}
"""

pub([("ziph","Ziph","The Judahite town on the edge of David's wilderness",zi,[]),
("judea","Judea","The Persian, Hellenistic and Roman region around Jerusalem",ju,[]),
("tadmor","Tadmor","The oasis city of the Syrian desert",ta,[]),
("methuselah","Methuselah","The patriarch of 969 years",me,[]),
("sheshbazzar","Sheshbazzar","The prince of Judah at the return from exile",sh,[])])
