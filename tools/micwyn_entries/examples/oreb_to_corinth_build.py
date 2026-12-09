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
iEm=isb('E/emim','Emim','A. H. Sayce'); iZa=isb('Z/zamzummim','Zamzummim'); iEl=isb('E/eliezer','Eliezer','S. F. Hunter'); iCo=isb('C/corinth','Corinth','J. E. Harry')
jOr=ej('oreb-and-zeeb','Oreb and Zeeb','N. Shupak'); jZa=ej('zamzummim','Zamzummim','G. Bacon'); jEl=ej('eliezer','Eliezer'); jCoR=ej('corinth','Corinth','L. Roth'); jCoM=ej('corinth','Corinth','S. Marcus')
Jg7=P("Judges",7); D2=P("Deuteronomy",2); G15=P("Genesis",15); Ac18=P("Acts",18); C1=P("1 Corinthians",1)

ore=f"""**Oreb and Zeeb** were the two princes of Midian taken by the men of Ephraim in the time of Gideon.{Jg7}{jOr}

## In the book of Judges

"They captured the two princes of Midian, Oreb and Zeeb. They killed Oreb at the rock of Oreb, and they killed Zeeb at the winepress of Zeeb; they pursued Midian, and brought the heads of Oreb and Zeeb to Gideon, from beyond the Jordan."{Jg7} Afterward Gideon said to the men of Ephraim: "God has given into your hands the princes of Midian, Oreb and Zeeb; and what was I able to do compared with you?"«mt:Judges 8:3»

## The names and the places

N. Shupak says that Oreb means "raven" and Zeeb "wolf," that the places were called the Rock of Oreb and the Winepress of Zeeb to commemorate the capture, and that their exact location is uncertain. Shupak adds that the princes' heads were brought across the Jordan apparently as testimony to the valor and glory of the Ephraimites, and that their defeat became proverbial as a pattern for the annihilation of Israel's enemies, with references in Isaiah 10:26 and Psalm 83:11.{jOr}
"""

emi=f"""**Emim** is the name the Moabites gave to the earlier, tall inhabitants of their land, counted among the Rephaim.{D2}{iEm}

## In Deuteronomy and Genesis

"The Emim used to live there, a people great and many and tall as the Anakim."«mt:Deuteronomy 2:10» "They too are counted as Rephaim, like the Anakim, but the Moabites call them Emim."«mt:Deuteronomy 2:11» In Abram's time, Chedorlaomer and the kings with him struck "the Emim at Shaveh-kiriathaim."«mt:Genesis 14:5»

## The Emim in the reference works

A. H. Sayce says that, as the name was given them by the Moabites, it may not have been the one by which they called themselves, that a tall race known to the Israelites as Rephaim once existed in southern Palestine as well as east of the Jordan though its exact relationship is unknown, and that in the time of Abraham the Emim were living in the Moabite district of Shaveh-kiriathaim, identified with the modern Kureiyat.{iEm}
"""

zam=f"""**Zamzummim** is the name the Ammonites gave to the tall people who lived east of the Jordan before them, counted among the Rephaim.{D2}{iZa}{jZa}

## In Deuteronomy

"That too is counted a land of Rephaim. Rephaim used to live there, but the Ammonites call them Zamzummim —"«mt:Deuteronomy 2:20» "a people great and many and tall as the Anakim."«mt:Deuteronomy 2:21» The passage continues that Jehovah destroyed them before the Ammonites, "and they dispossessed them and lived in their place."«mt:Deuteronomy 2:21»

## Identifications

G. Bacon says the Zamzummim are often identified with the Zuzim, one of the peoples struck by Chedorlaomer and his allies in Genesis 14:5, since the same peoples are listed in Deuteronomy 2 and Genesis with Zuzim in place of Zamzummim, and Bacon cites Rashi on that verse. Bacon adds that some modern scholars explain the name as meaning to talk gibberish, and that in the midrashic literature it is interpreted as "great masters in war" and is one of seven names given to the offspring of the Canaanite women and the angels.{jZa} The International Standard Bible Encyclopedia says they may be the same as the Zuzim.{iZa}
"""

eli=f"""**Eliezer of Damascus** was Abram's steward, named in Genesis as the heir of his house before a son was born to him.{G15}{iEl}{jEl}

## In Genesis

Abram said: "O Lord Jehovah, what will you give me? I go on childless, and the heir of my house is Eliezer of Damascus."«mt:Genesis 15:2» He added: "Look — you have given me no offspring, and a member of my household will be my heir."«mt:Genesis 15:3» The word of Jehovah came: "This man shall not be your heir; no — one who comes from your own body shall be your heir."«mt:Genesis 15:4»

## The servant of Genesis 24

Later Abraham "said to his servant, the eldest of his house, who ruled over all he had," to put his hand under his thigh.«mt:Genesis 24:2» S. F. Hunter says Eliezer is probably that servant,{iEl} and the Encyclopaedia Judaica says the rabbis identify him with the anonymous servant, though the narrative nowhere names him.{jEl} In that chapter the servant prays, "Jehovah, God of my master Abraham, grant me success today," and when food was set before him says: "I will not eat until I have told my errand."«mt:Genesis 24:12»«mt:Genesis 24:33»

## The Hebrew text

Hunter says the Hebrew is peculiar and may be corrupt, and notes a possible but unlikely meaning, that Abram's property would become the possession of Damascus. Hunter says Abram describes Eliezer as a dependant born in his house, a member of the household, and so regards him as his heir.{iEl} The Encyclopaedia Judaica says "Damascus Eliezer" is foreign to Hebrew, and records H. L. Ginsberg's suggestion that the phrase is a phantom resulting from scribal corruption, and the alternative that it is the steward's two-word name. It adds that the Nuzi archives frequently mention a childless couple's adoption of a stranger, sometimes a slave, as heir.{jEl}

## In the aggadah

The Encyclopaedia Judaica reports that the rabbis make Eliezer the prototype of the loyal and selfless servant, interpret "Dammesek" as meaning that he drew from and provided others with his master's teachings, and say that for his loyal service he was emancipated, and that his greatest recompense was that God found him worthy of entering Paradise alive.{jEl}

## Others named Eliezer

Hunter lists others of the name, among them the second son of Moses and Zipporah, a priest who helped bring up the ark, a prophet who foretold the destruction of Jehoshaphat's ships, and an ancestor of Jesus in Luke's genealogy.{iEl}
"""

cor=f"""**Corinth** was a Greek commercial city on the isthmus joining the Peloponnese to the mainland, where Paul stayed a year and a half.{Ac18}{iCo}

## The city

J. E. Harry says the name means "ornament," that the city commanded the traffic of both the eastern and western seas through its harbors, that smaller vessels were hauled across the isthmus on a ship tramway, and that the Isthmian games were held every two years just outside it. Harry says Mummius destroyed it in 146 BC, that Julius Caesar restored it a century later, in 46 BC, and that it grew rapidly as a Roman colony and became the metropolis of the Peloponnesus, the city thoroughly Roman by Paul's time, as the many Latin names in the New Testament show.{iCo}

## Paul in Corinth

Paul came to Corinth from Athens and found a Jew named Aquila, lately come from Italy, and Priscilla his wife, since Claudius had ordered all the Jews to depart from Rome. Because he was of the same trade he stayed and worked with them, for they were tentmakers.«mt:Acts 18:1»«mt:Acts 18:2»«mt:Acts 18:3» "And he reasoned in the synagogue every sabbath, and was persuading both Jews and Greeks."«mt:Acts 18:4» When they set themselves against him he said: "From now on I will go to the nations,"«mt:Acts 18:6» and he went into the house of Titius Justus, next to the synagogue. "And Crispus, the ruler of the synagogue, believed the Lord with his whole household, and many of the Corinthians, hearing, were believing and being baptized."«mt:Acts 18:7»«mt:Acts 18:8»

The Lord said to Paul in the night: "Do not be afraid, but speak, and do not be silent,"«mt:Acts 18:9» "because I am with you, and no one will set upon you to harm you, because I have a numerous people in this city."«mt:Acts 18:10» "And he settled for a year and six months, teaching among them the word of God."«mt:Acts 18:11» While Gallio was proconsul of Achaia the Jews brought Paul to the judgment seat; Gallio said, "I do not wish to be a judge of these things," and drove them away, and "they all seized Sosthenes, the ruler of the synagogue, and were beating him in front of the judgment seat."«mt:Acts 18:12»«mt:Acts 18:15»«mt:Acts 18:16»«mt:Acts 18:17»

## The congregation

Paul wrote to "the congregation of God — sanctified in Christ Jesus — which is in Corinth,"{C1} and said he had baptized none of them except Crispus and Gaius and the household of Stephanas.{C1} He wrote: "For look at your calling, brothers — not many wise according to the flesh, not many powerful, not many well-born."{C1} Harry says the Corinthian church was composed mainly of the lower classes.{iCo}

## The Jewish community

L. Roth says the earliest evidence of Jews in Corinth is in Agrippa I's letter to Caligula, and that Corinthian Jewry apparently belonged to the lower classes. Roth notes that Josephus mentions Corinthian copper coating one of the Temple gates.{jCoR} S. Marcus says that Jews moved to Aegina when the Visigoths invaded in 395, that Roger II of Sicily brought Jewish dyers from Corinth in 1147, and that the community consisted of 400 persons in 1923 and ended during World War II.{jCoM}
"""
pub([("oreb-and-zeeb","Oreb and Zeeb","The two Midianite princes taken by the men of Ephraim",ore,[]),
("emim","Emim","The tall early inhabitants of Moab",emi,[]),
("zamzummim","Zamzummim","The tall early inhabitants of Ammon's land",zam,[]),
("eliezer","Eliezer of Damascus","Abram's steward and heir before Isaac's birth",eli,[]),
("corinth","Corinth (Greek city)","The commercial city of Paul's year and a half",cor,[])])
