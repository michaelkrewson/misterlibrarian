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
iTi=isb('T/tibni','Tibni'); jTi=ej('tibni','Tibni','M. I. Gruber')
iAb=isb('A/abilene','Abilene','C. H. Thomson'); jAb=ej('abilene','Abilene','M. Avi-Yonah')
iGe=isb('G/gershom','Gershom','E. D. Isaacs'); jGe=ej('gershom','Gershom','N. M. Sarna')
iRh=isb('R/rhodes','Rhodes','J. E. Harry'); jRh=ej('rhodes','Rhodes','I. Gafni')
iZe=isb('Z/zephaniah-book-of','Zephaniah, Book of','F. C. Eiselen'); jZe=ej('zephaniah','Zephaniah','I. J. Ball Jr. and S. D. Sperling')

ti=f"""**Tibni** was a man of Israel, the son of Ginath, whom half the people followed as king against Omri after the death of Zimri, and who died when Omri's side prevailed.«mt:1 Kings 16:21»«mt:1 Kings 16:22»{iTi}{jTi}

## In the Bible

After Zimri's death, "the people Israel were divided in half: half of the people were after Tibni son of Ginath, to make him king, and the other half after Omri."«mt:1 Kings 16:21» The result: "the people who were after Omri prevailed over the people who were after Tibni son of Ginath; and Tibni died, and Omri reigned."«mt:1 Kings 16:22»

## Tibni in the reference works

The International Standard Bible Encyclopedia calls him a rival of Omri for the throne after Zimri's death and says that this is the only reference to Tibni that has come down to us; comparing 1 Kings 16:21 with the account of Zimri's death shows that the struggle lasted four years.{iTi}

M. I. Gruber, in the Encyclopaedia Judaica, glosses the name as "man of shredded straw" and says Tibni reigned over part of Israel for four years, from Zimri's suicide in the twenty-seventh year of King Asa of Judah until Omri's accession in the thirty-first year, about 873 BCE. Gruber says Omri's supporters eventually prevailed, Tibni died, and Omri's rule was unchallenged.{jTi}

## The length of the contest

Both works put the struggle at four years; the Judaica adds the years of Asa and the approximate date.{iTi}{jTi}
"""

ab=f"""**Abilene** was a district of Syria, centered on the town of Abila in the valley of the Barada northwest of Damascus, named in the Gospel of Luke as the tetrarchy of Lysanias when John the Baptist began his ministry.«mt:Luke 3:1»{iAb}{jAb}

## In the Bible

Luke dates the ministry of John the Baptist by rulers: "In the fifteenth year of the rule of Tiberius Caesar — while Pontius Pilate was governing Judea, and Herod was tetrarch of Galilee, and his brother Philip was tetrarch of the region of Ituraea and Trachonitis, and Lysanias was tetrarch of Abilene".«mt:Luke 3:1»

## Abilene in the reference works

C. H. Thomson, in the International Standard Bible Encyclopedia, says the district took its name from its chief town, Abila, 18 Roman miles from Damascus on the road to Heliopolis (Baalbec), in the neighborhood of the village of Suk Wady Barada, where there are ancient remains and inscriptions in Greek and Latin, one naming a "freedman of Lysanias the tetrarch" and another the Abilenians. Thomson says Josephus calls it the Abila of Lysanias and that Abilene was part of the Iturean kingdom, whose king Lysanias was put to death by Mark Antony about 35 BC; how it became a separate tetrarchy is obscure, and nothing further is known of the tetrarch. Thomson reports that it was granted to Agrippa I in 37 AD, administered by procurators from his death in 44 until 53, then given to Agrippa II, and incorporated into the province of Syria after his death.{iAb}

M. Avi-Yonah, in the Encyclopaedia Judaica, defines it as a district in Coele-Syria centered on Abila, modern Suq on the Barada River, 16½ miles northwest of Damascus, extending over the western slopes of Mount Hermon, originally part of the Iturean principality and held by the tetrarch Lysanias the Younger in the time of Tiberius. Avi-Yonah gives the same sequence under Agrippa I, the procurators of 44–53 CE and Agrippa II.{jAb}

## The Abel tradition

The works treat a local legend differently. Thomson says the memory of the ancient name probably survives in the Muslim legend that places the tomb of Abel on a neighboring height; Avi-Yonah calls the local legend connecting Abilene with Abel spurious.{iAb}{jAb}
"""

ge=f"""**Gershom** was the elder son of Moses and Zipporah, born in Midian, whose name was explained by his father's exile; a descendant of his served as priest at the carved image of the tribe of Dan.«mt:Exodus 2:22»«mt:Judges 18:30»{iGe}{jGe}

## In the Bible

Moses' wife "bore a son, and he called his name Gershom", explaining, "I have been a resident alien in a foreign land."«mt:Exodus 2:22» The book of Judges names a descendant: "Jonathan son of Gershom" was priest, with his sons, to the tribe of the Danites.«mt:Judges 18:30»

## Gershom in the reference works

E. D. Isaacs, in the International Standard Bible Encyclopedia, lists three men of the name and describes the first as firstborn son of Moses and Zipporah, with "to cast out" as the root and the explanation in Exodus 2:22 as from "sojourner". Isaacs notes that the only details of Gershom's life in the Pentateuch are the circumcision and his staying with Jethro while Moses was in Egypt, that his descendants were counted among the Levites, that one of them seems to have been Jonathan, priest of the idolatrous shrine of the tribe of Dan, and that the Masoretic text writes the name of Moses in that verse with a suspended letter, making it read Manasseh, to spare the Lawgiver. Isaacs adds that Shebuel, ruler of David's treasuries, is called a "son" and so a later descendant. The other two are a son of Levi, elsewhere called Gershon, and a descendant of Phinehas who journeyed with Ezra.{iGe}

N. M. Sarna, in the Encyclopaedia Judaica, says Gershom was born in Midian and that the meaning of the name is unknown but explained as "a stranger there," symbolizing Moses' flight. Sarna says Shebuel was very likely a more distant descendant, since he is called chief officer over the treasuries in David's time, and that Jonathan acted as priest at Micah's idol, the Masoretic text having the suspended letter. Sarna adds that the Gershomites had no function at the Tent of Meeting and no Levitical cities, and apparently served as priests to the tribe of Dan.{jGe}

## The name

The ISBE derives the name from a root meaning "to cast out" and notes the biblical explanation from "sojourner"; the Judaica says the meaning of the name is unknown but explained as "a stranger there."{iGe}{jGe}
"""

rh=f"""**Rhodes** is the large island in the southeastern Aegean, with a city of the same name at its northeastern end, where Paul's ship called between Cos and Patara.«mt:Acts 21:1»{iRh}{jRh}

## In the Bible

In the account of Paul's sea voyage, "we made a straight run and came to Cos, and the next day to Rhodes, and from there to Patara".«mt:Acts 21:1» The Judaica article adds a reference to the island in Genesis 10:4–5.{jRh}

## Rhodes in the reference works

J. E. Harry, in the International Standard Bible Encyclopedia, describes the island as west of Caria, rough and rocky in parts but well watered, whose ancient capital, Rhodes, stood at the northeastern end with a double harbor and a bronze statue of Helios, the colossus made by Chares about 290 BC and destroyed by an earthquake in 223 BC. Harry traces its history: Cretan and Carian settlers and then Dorians; the confederation of its three chief cities that founded the capital in 408 BC; a defense of the capital against Demetrius Poliorcetes in 304 BC, rule over part of the Carian coast and the establishment of an international maritime law; alliance with Rome after 189 BC; devastation by Cassius in 42 BC; and later rule by Saracens, Greeks, the Knights of John from 1310, and the Turks after 1522. Harry says Rhodes is named in the New Testament only at Acts 21:1, and that 1 Maccabees 15:23 lists it among the states to which the Romans sent letters in favor of the Jews.{iRh}

I. Gafni, in the Encyclopaedia Judaica, writes the section on the ancient period, noting the reference in Genesis 10:4–5 to Dodanim, whom the article treats as the figure after whom the island was named, the evidence that a Jewish community existed on the island at least toward the end of the Hellenistic period, including a Roman decree of 142 BCE, and Herod the Great's visits: his first in 40 BCE, when he helped the city devastated by Cassius, and one after Actium (31 BCE), when he declared his loyalty to Octavian and was reconfirmed king. Gafni quotes Josephus that Herod contributed again and again to shipbuilding at Rhodes and rebuilt its burnt Pythian temple at his own expense.{jRh}

## Jews on Rhodes

Harry says only that 1 Maccabees 15:23 lists Rhodes among the states to which the Romans sent letters in behalf of the Jews; Gafni infers from the Roman decree of 142 BCE and other evidence that a Jewish community existed on the island at least toward the end of the Hellenistic period.{iRh}{jRh}
"""

ze=f"""**Zephaniah** (Hebrew, "Jehovah has hidden" or "has treasured") was a prophet of Judah in the days of King Josiah, whose short book announces the day of Jehovah against Jerusalem, Judah and the nations and includes a hymn of Zion near its end.{P("Zephaniah",1)}{iZe}{jZe}

## In the Bible

The book opens: "The word of Jehovah that came to Zephaniah son of Cushi, son of Gedaliah, son of Amariah, son of Hezekiah, in the days of Josiah son of Amon, king of Judah."{P("Zephaniah",1)} It speaks of the day: "Hush before the Lord Jehovah! For the day of Jehovah is near".{P("Zephaniah",1)} It threatens the remnant of idol-worship in Jerusalem,{P("Zephaniah",1)} and promises: "From beyond the rivers of Cush my suppliants, the daughter of my dispersed, will bring my offering."«mt:Zephaniah 3:10» The hymn near the end begins: "Sing, daughter of Zion; shout, Israel; be glad and exult with all the heart, daughter of Jerusalem."«mt:Zephaniah 3:14»

## Zephaniah in the reference works

F. C. Eiselen, in the International Standard Bible Encyclopedia article on the book, explains the name as meaning "Yah hides," or that Yah has hidden or treasured, notes that the prophet's ancestry is traced four generations, to a Hezekiah who may be the king, and that an ancient tradition makes Zephaniah of the tribe of Simeon. Eiselen places the prophet's activity within Josiah's reign, 639–608 BC, argues for the earlier part, between 630 and 625, perhaps 626, with the Scythian advance as the occasion, and rejects Koenig's later dating. Eiselen sees Zephaniah condemning the prevailing idolatry, social injustice and luxury, and treats the book as two parts: denunciation, and a promise of salvation. Eiselen treats the doctrine of the day of Jehovah, universalism and messianic prophecy.{iZe}

I. J. Ball Jr. and S. D. Sperling, in the Encyclopaedia Judaica, trace the same ancestry, and note that "Cushi" has been plausibly taken as pointing to African origin, as the book's positive reference to Cush in 3:10 may support. They report that the superscription dates the prophet to Josiah's reign, that some scholars date it under Jehoiakim, others prefer postexilic dates or significant postexilic additions, and E. Ben Zvi opts for an exilic or postexilic dating, and they judge that the basic material fits the period of Josiah. Ball and Sperling describe the abuses attacked in chapter 1, astral worship and foreign customs, as those decried in Kings, which Josiah's reform of 621 BCE sought to eliminate, and the breakup of Assyria as the ominous background. They note that the Vulgate's rendering of a phrase in chapter 1 inspired the medieval hymn *Dies Irae*, discuss the oracles against the nations and Jerusalem, and treat the closing ingathering of exiles as presumably a late addition.{jZe}

## Date

Both works place the prophet in the reign of Josiah. Eiselen puts the activity at 630–625 BC, before the reform of 621; the Judaica says chapter 3 may have been written after the reform of 621 BCE and before Josiah's death, and dates the oracle against Nineveh about the time of its fall in 612.{iZe}{jZe}
"""

pub([("tibni","Tibni","Omri's rival for the throne of Israel",ti,[]),
("abilene","Abilene","District of Lysanias in Luke 3:1",ab,[]),
("gershom","Gershom","Elder son of Moses and Zipporah",ge,[]),
("rhodes","Rhodes","Aegean island on Paul's voyage",rh,[]),
("zephaniah","Zephaniah","Prophet in the days of Josiah",ze,[])])
