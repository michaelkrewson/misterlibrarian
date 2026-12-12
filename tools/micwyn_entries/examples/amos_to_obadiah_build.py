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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iAm=isb('A/amos-%281%29','Amos (1)','James Robertson'); jAm=ej('amos','Amos','Menahem Haran')
iJo=isb('J/joel-%282%29','Joel (2)','James Robertson'); jJo=ej('joel','Joel')
iNa=isb('N/nahum-the-book-of','Nahum, the Book of','F. C. Eiselen'); jNa=ej('nahum','Nahum','Edward Lipinski and S. David Sperling')
iMa=isb('M/malachi','Malachi','George L. Robinson'); jMa=ej('malachi-book','Malachi, Book of','Edward Lipinski and S. David Sperling')
iOb=isb('O/obadiah-book-of','Obadiah, Book of','John Richard Sampey'); jOb=ej('obadiah-book','Obadiah, Book of','Edward Lipinski and S. David Sperling')

am=f"""**Amos** was a herdsman of Tekoa who prophesied against the northern kingdom of Israel in the days of Uzziah of Judah and Jeroboam II of Israel, and whose words fill the third book of the Twelve Prophets.{P("Amos",1)}{jAm}

## In the Bible

The book opens with "The words of Amos, who was among the sheep-breeders of Tekoa", and dates them "two years before the earthquake".{P("Amos",1)} Its message includes the call "Seek me, and live",«mt:Amos 5:4» a warning to those who long for the day of Jehovah,«mt:Amos 5:18» and the rejection of festivals and offerings in favor of justice: "And let justice roll like water, and righteousness like a perennial stream."«mt:Amos 5:24» Amos denied being a professional prophet, and the priest Amaziah told Amos to go to Judah and earn a living there.{jAm}{iAm}

## The prophet in the reference works

James Robertson, in the International Standard Bible Encyclopedia, places Tekoa five miles south of Bethlehem, on a hill overlooking the wilderness of Judah.{iAm} From that bare country Amos went to Bethel, at a time when the northern kingdom had come victorious out of war and stood at the height of its wealth and luxury.{iAm} Robertson dates the ministry to about 760 BC.{iAm}

Menahem Haran, in the Encyclopaedia Judaica, calls Amos the earliest of the latter prophets.{jAm} The earliest of the oracles, in Haran's view, are the prophecy against the nations and the visions, both of which came before the earthquake.{jAm} Haran also cautions against reading Amos as condemning worship as such: the attack on the cult is a forceful way of demanding that people seek Jehovah and live.{jAm}

## Where the works differ

Robertson takes Tekoa to be the town of Judah.{iAm} Haran allows that there may be truth in an old explanation, first offered by David Kimhi, that the Tekoa of Amos was a northern town, since sycamores did not grow at the Judean Tekoa and Amos never attacks the calf worship of the north.{jAm}
"""

jo=f"""**Joel** son of Pethuel is the prophet named at the head of the second book of the Twelve, a book that moves from a plague of locusts to the day of Jehovah.{P("Joel",1)}{jJo}

## In the Bible

The book calls for repentance: "And tear your heart and not your garments, and return to Jehovah your God".«mt:Joel 2:13» It promises "I will pour out my spirit on all flesh",«mt:Joel 2:28» and it gathers the nations for judgment in the valley of Jehoshaphat.«mt:Joel 3:2» At Pentecost, Peter said that what was happening had been spoken through the prophet Joel,«mt:Acts 2:16» and Paul quoted the line that everyone who calls on the name of Jehovah will be saved.«mt:Romans 10:13»

## The prophet in the reference works

James Robertson, in the International Standard Bible Encyclopedia, observes that the book gives no native place, date or personal history, and that Joel is mentioned nowhere else in the Old Testament, so that anything on these points must be inferred from the contents.{iJo} The book is mostly direct address, and Robertson quotes earlier critics who admired its bright, flowing style.{iJo} In the Hebrew it has four chapters, which English versions count as three.{iJo}

The Encyclopaedia Judaica describes two parts: a vivid account of a locust plague that strips fields and vineyards and cuts off the temple's offerings, and a prophecy of the end of days.{jJo} Scholars disagree about how the two are joined. Some assign the second part to a later writer; others, Yehezkel Kaufmann among them, read the whole as one, with the locusts heralding the day of judgment; Wellhausen and Marti thought that a real plague was taken as the first sign of the end.{jJo} The Judaica article finds the shared imagery of the two parts strong evidence for unity.{jJo}

## The question of date

Because no king is named, the date has been argued from the language, the place of the book among the Twelve, its quotations and the situation it assumes.{iJo} Robertson sets out the case for an early date and for one after the exile, and shows that each has difficulties.{iJo}
"""

na=f"""**Nahum** the Elkoshite is the prophet of the seventh book of the Twelve, a sustained oracle on the fall of Nineveh, the capital of Assyria.{P("Nahum",1)}{iNa}

## In the Bible

The heading calls the work "The burden of Nineveh. The book of the vision of Nahum the Elkoshite."{P("Nahum",1)} It pictures the city as an emptied den of lions,«mt:Nahum 2:11» cries "Woe to the city of blood!"«mt:Nahum 3:1» and asks whether Nineveh is any better than No of Amon, the Egyptian Thebes, which had already fallen.«mt:Nahum 3:8» It closes by saying that all who hear of the king of Assyria's ruin will clap their hands.«mt:Nahum 3:19»

## The prophet in the reference works

F. C. Eiselen, in the International Standard Bible Encyclopedia, says that the name means consolation and suits a book meant to comfort an oppressed Judah, and that practically nothing is known of the prophet.{iNa} Four places have been proposed for Elkosh: a village near the ruins of Nineveh, a place in Galilee named by Jerome, Capernaum, and a site in southern Judah; Eiselen finds much in favor of the last, though certainty is not attainable.{iNa} Thebes fell about 663 BC, which gives the earliest possible date.{iNa} Students of the book, Eiselen notes, agree in giving Nahum an exalted place among the Hebrew prophet-poets.{iNa}

The Encyclopaedia Judaica article by Lipinski and Sperling likewise holds that Elkosh cannot be identified.{jNa} It treats the first chapter as a hymn partly arranged by the letters of the alphabet, and notes the vividness of the poetry that follows.{jNa}

## Where the works differ

Eiselen places the prophecy in the years just before the city was destroyed, which the article puts at 607 to 606 BC.{iNa} Lipinski and Sperling date the fall to August 612, and infer that the book was composed in that very year, shortly before the end.{jNa}
"""

ma=f"""**Malachi** is the name at the head of the last book of the Old Testament in the Christian order, a prophecy from the Persian period addressed to the priests and people of Judah.{P("Malachi",1)}{iMa}

## In the Bible

The book is "A burden — the word of Jehovah to Israel by the hand of Malachi."{P("Malachi",1)} It reproaches priests who should be messengers of Jehovah,«mt:Malachi 2:7» and people who withhold the tithe.«mt:Malachi 3:8» It announces "I am sending my messenger",«mt:Malachi 3:1» and near its end it promises "I am sending you Elijah the prophet" before the day of Jehovah.«mt:Malachi 4:5» Jesus applied the words about the messenger to John the Baptist and said of John, "he himself is Elijah, the one who is to come."«mt:Matthew 11:10»«mt:Matthew 11:14»

## The name

George L. Robinson, in the International Standard Bible Encyclopedia, reports that the word means *my messenger*, and that because it occurs nowhere else as a name some scholars doubt that it is one.{iMa} The Septuagint translates it as *his messenger*, and the Aramaic Targum identifies the messenger as Ezra the scribe.{iMa} Robinson rejects the idea that the book is anonymous as rash, since no other prophetic book is.{iMa}

## Date and message

The book speaks of a governor, assumes the rebuilt temple of 516 BC, and attacks abuses like those that Nehemiah met: lax priests, defective sacrifices, neglected tithes and divorce.{iMa} Robinson judges it reasonably certain that the prophet spoke shortly before Nehemiah's second visit to Jerusalem, between 445 and 432 BC.{iMa} The book is largely two long polemics, one against the priests and one against the people, written in clear and forceful prose.{iMa} In Robinson's reading it teaches that ritual matters, but only as the expression of sincere moral and spiritual life.{iMa}

## Where the works differ

The Encyclopaedia Judaica article by Lipinski and Sperling holds that the Septuagint is probably right in not treating the word as a personal name, and that the book should be regarded as anonymous, its title drawn from its own announcement of a messenger.{jMa} It also suggests a date before the work of Ezra, since the attack on those who divorced Jewish wives to marry foreigners is independent of Ezra's measures.{jMa}
"""

ob=f"""**Obadiah** is the prophet of the shortest book in the Old Testament, a single chapter on the downfall of Edom.{P("Obadiah",1)}{iOb}

## In the Bible

The book is headed "The vision of Obadiah".{P("Obadiah",1)} It charges Edom with violence against "your brother Jacob" and with standing aside on the day that strangers entered Jerusalem's gates,{P("Obadiah",1)} and it ends with the words "and the kingdom will belong to Jehovah."{P("Obadiah",1)}

## The book in the reference work

John Richard Sampey's article in the International Standard Bible Encyclopedia divides the book into three movements: the nations are summoned against proud Edom; the overthrow is explained by Edom's cruelty to its brother; and a day of judgment on the nations restores Israel.{iOb} The unity of the book has been challenged since Eichhorn in 1824, and much of it overlaps with the oracle on Edom in Jeremiah 49, so that critics have argued over which borrowed from the other or whether both used an older prophecy.{iOb}

## The question of date

Two settings have been proposed. One is the reign of Jehoram, about 845 BC, when Edom revolted and Philistines and Arabians broke into Judah; this would make Obadiah the first of the writing prophets.{iOb} The other is shortly after the fall of Jerusalem in 587 BC, when Edom rejoiced over the city's destruction.{iOb} Sampey concludes that the problem has not been solved and that the two dates are almost evenly balanced.{iOb}

## The Encyclopaedia Judaica

Lipinski and Sperling judge that the material shared with Jeremiah 49 seems to come from an older source that both used.{jOb} They treat the book as a series of oracles rather than one speech, tie the violence done to Jerusalem to the calamity of 587 BC, and leave the date of the closing verses open; many scholars, they note, regard those as a later appendix.{jOb}
"""
pub([("amos","Amos (the prophet)","The herdsman of Tekoa",am,[]),("joel","Joel (the prophet)","Locusts and the day of Jehovah",jo,[]),("nahum","Nahum (the prophet)","The oracle on the fall of Nineveh",na,[]),("malachi","Malachi (the prophet)","The last book of the Old Testament",ma,[]),("obadiah","Obadiah (the prophet)","The vision concerning Edom",ob,[])])
