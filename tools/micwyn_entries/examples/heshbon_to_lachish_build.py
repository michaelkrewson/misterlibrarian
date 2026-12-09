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
iHe=isb('H/heshbon','Heshbon','W. Ewing'); jHe=ej('heshbon','Heshbon','M. Avi-Yonah and S. Gibson')
iJa=isb('J/jabbok','Jabbok','W. Ewing'); jJa=ej('jabbok','Jabbok','M. Avi-Yonah')
iJo=isb('J/joppa','Joppa','W. Ewing'); jJo=ej('jaffa','Jaffa','J. Braslavi')
iKi=isb('K/kidron-the-brook','Kidron, the Brook','E. W. G. Masterman'); jKi=ej('kidron','Kidron','M. Avi-Yonah')
iLa=isb('L/lachish','Lachish','H. Porter'); jLa=ej('lachish','Lachish','S. Gibson')
Jon1=P("Jonah",1); Mi1=P("Micah",1)

hes=f"""**Heshbon** was the royal city of Sihon king of the Amorites on the plateau east of the Jordan, taken by Israel in the days of Moses and the subject of an ancient ballad.«mt:Numbers 21:26»{iHe}{jHe}

## In the Bible

"Israel took all these cities, and Israel settled in all the cities of the Amorite, in Heshbon and in all her daughter-towns."«mt:Numbers 21:25» The reason given: "Heshbon was the city of Sihon king of the Amorite."«mt:Numbers 21:26» The ballad-makers sing: "Come to Heshbon! Let the city of Sihon be built and established!"«mt:Numbers 21:27» and the song ends: "Heshbon has perished — as far as Dibon."«mt:Numbers 21:30» Of the tribes: "the children of Reuben built Heshbon, and Elealeh, and Kiriathaim,"«mt:Numbers 32:37» and the Levites received "Heshbon with its pasture-land."«mt:Joshua 21:39» Jephthah's reply to Ammon speaks of Israel living "in Heshbon and its villages."«mt:Judges 11:26» The Song of Solomon says: "your eyes are pools in Heshbon, by the gate of Bat-rabbim."«mt:Song of Solomon 7:4»

## Heshbon in the reference works

W. Ewing writes that Heshbon lay on the southern border of Gad, was fortified by Reuben, was given to the Levites, and is later spoken of as a Moabite city in Isaiah and Jeremiah; Ewing identifies it with the ruin Chesban, about sixteen miles east of the Jordan on the edge of Wady Chesban, a position of great strength, with Roman-period ruins over two hills, a temple and a castle, a reservoir and pools in the valley.{iHe}

M. Avi-Yonah and S. Gibson write that the identification with modern Chesban in the southern Belka is undisputed, that excavations (S. H. Horn, 1968–73; L. T. Geraty, 1974–76; J. Taylor and L. G. Herr, 1978) found no remains earlier than about 1200 BC, only a small unfortified village in the twelfth to eleventh centuries, and a settlement of the seventh to sixth. They say Mesha of Moab reconquered it after the death of Ahab, that it was important from the Hellenistic to the Roman periods, that Herod established a colony of veterans there, that in 106 AD it became part of the province of Arabia, and that in the third century it was renamed Aurelia Esbus. They add that it was a bishop's seat in the fourth and fifth centuries and the capital of the Belka district after the Arab conquest.{jHe}
"""

jab=f"""**Jabbok** is the river east of the Jordan, running through Gilead, where Jacob crossed the ford the night he wrestled with a man until dawn.«mt:Genesis 32:22»{iJa}{jJa}

## In the Bible

"He rose that night and took his two wives, his two maidservants, and his eleven children, and crossed the ford of the Jabbok."«mt:Genesis 32:22» "Jacob was left alone; and a man wrestled with him until the dawn rose."«mt:Genesis 32:24» The man said: "Your name shall no longer be called Jacob, but Israel; for you have striven with God and with men, and have prevailed,"«mt:Genesis 32:28» and Jacob "named the place Peniel."«mt:Genesis 32:30» Israel took Sihon's land "from the Arnon to the Jabbok, as far as the children of Ammon,"«mt:Numbers 21:24» and Moses gave the Reubenites and Gadites land "as far as the Jabbok, the brook that is the border of the sons of Ammon."«mt:Deuteronomy 3:16» The king of Ammon claimed the land "from the Arnon to the Jabbok and to the Jordan."«mt:Judges 11:13»

## The Jabbok in the reference works

W. Ewing says the stream, now called Nahr ez-Zerqa ("river of blue"), rises near Amman, flows in a wide circuit east then northwest and finally west to the Jordan, is about sixty miles long, taking no account of its innumerable windings, runs in a deep gorge lined with oleander, and cuts the land of Gilead in two; Ewing adds that the particular ford of Genesis 32 cannot now be identified.{iJa}

M. Avi-Yonah gives its length as about 43¾ miles (70 km) and its fall as about 3,611 feet in all, derives the name either from a root meaning "to empty itself" or from the sound of water over pebbles, and says that by dividing Gilead it formed a natural boundary through almost all historical periods. Avi-Yonah says the biblical references to Sihon's northern boundary apparently refer only to its lower reaches, because the upper reaches were within the border of the Ammonites, and that Eusebius describes it as the boundary between the cities of Gerasa and Philadelphia.{jJa}
"""

jop=f"""**Joppa** (modern Jaffa) is the ancient seaport on the Mediterranean coast from which Jonah sailed, and where Peter raised Tabitha (Dorcas) and received his vision on the rooftop of Simon the tanner.«mt:Acts 9:36»«mt:Acts 10:9»{Jon1}{iJo}{jJo}

## In the Bible

Jonah "went down to Joppa and found a ship going to Tarshish; he paid its fare and went down into it."{Jon1} In Acts: "in Joppa there was a certain woman disciple named Tabitha, which, translated, is called Dorcas,"«mt:Acts 9:36» and when she died the disciples sent to Peter at nearby Lydda.«mt:Acts 9:38» Peter said, "Tabitha, rise,"«mt:Acts 9:40» and "it became known throughout all Joppa, and many believed on the Lord."«mt:Acts 9:42» Peter "stayed in Joppa for considerable days with a certain Simon, a tanner,"«mt:Acts 9:43» "whose house is by the sea."«mt:Acts 10:6» On the housetop Peter "sees heaven opened and a certain vessel coming down, like a great linen sheet,"«mt:Acts 10:11» and a voice says: "What God has cleansed, you must not make common."«mt:Acts 10:15»

## Joppa in the reference works

W. Ewing says Joppa is named in Joshua 19:46 in connection with Dan's territory but that nothing shows it passed into Israelite hands in pre-exilic times, that it was perhaps held by the Phoenicians, and that cedars for the Jerusalem buildings were brought there (Ezra 3:7). Ewing summarizes its history from the Maccabean period: Judas Maccabeus burned its harbor after the drowning of some 200 Jews, Simon completed the harbor and fortifications so that the Jews had for the first time a seaport, and Pompey joined it to the province of Syria, Caesar restored it to the Jews, Antony gave it to Cleopatra, and Caesar added it to Herod's kingdom. Ewing says that Cestius Gallus's massacre left it desolate and that Vespasian captured and destroyed it.{iJo}

J. Braslavi writes that the name means "lovely," that the oldest remains are mud-brick walls of the sixteenth century BC and that Thutmose III's conquest in 1469 BC is named in a folktale in which soldiers enter the fort in baskets. Braslavi says it was held by the Egyptians, that the description of the border of Dan "over against" Jaffa is now dated by most scholars to the Davidic period and Jaffa remained outside the boundary of Israelite settlement, that Sennacherib conquered it on his way against Hezekiah, and that the Persian king gave it with Dor to Sidon. Braslavi writes that in the Hasmonean period it was annexed to the Jewish state under Simon, separated by Pompey, returned by Julius Caesar in 47 BC, taken by Herod in 38 BC, and returned to Herod by Augustus in 30 BC, and that Herod's harbor at Caesarea became a strong competitor.{jJo}
"""

kid=f"""**Kidron Valley** is the deep valley that runs between Jerusalem and the Mount of Olives, crossed by David in his flight from Absalom and by Jesus on the way to the garden.«mt:2 Samuel 15:23»«mt:John 18:1»{iKi}{jKi}

## In the Bible

When David fled: "the king was crossing the brook Kidron, and all the people were crossing over on the way to the wilderness."«mt:2 Samuel 15:23» Of Asa and his mother Maacah: Asa "cut down her horror and burned it at the brook Kidron."«mt:1 Kings 15:13» Jeremiah says that the valley of the corpses and the ashes and the terraced fields, "as far as the Kidron Valley,"«mt:Jeremiah 31:40» "will be holy to Jehovah."«mt:Jeremiah 31:40» John says: "Jesus went out with his disciples across the winter-stream of the Kidron, where there was a garden."«mt:John 18:1»

## The Kidron in the reference works

E. W. G. Masterman identifies the Nachal Qidhron with the valley known today by an Arabic name that lies between the eastern walls of Jerusalem and the Mount of Olives, a dry ravine except after heavy rain, about 2¾ miles from its head to Bir Eyyub. Masterman says that since the fourth century AD it has been called the Valley of Jehoshaphat, that it was a favored place for burials, that Jewish and Muslim tradition place the last judgment there, that Asa, Hezekiah and Josiah burned or cast out idolatrous objects at the brook, and that David's crossing seems to have been viewed as the solemn abandonment of Jerusalem territory.{iKi}

Masterman also reports Cheyne's suggestion that the name may be a variation of gidderon, "a spot for enclosures for cattle," rather than from a root meaning "to become black."{iKi}

M. Avi-Yonah says the valley's name, from a root meaning "dark" or "shady," refers to its depth, that it begins near the Sanhedria saddle and joins the Tyropoeon and Ben-Hinnom valleys before running to the Dead Sea, that it protected the City of David and Temple Mount on the east, that the Gihon spring issues from its west slope, and that it served from early times as a necropolis of Jerusalem with magnificent rock-cut monuments along the eastern slope.{jKi}
"""

lac=f"""**Lachish** was a fortified city of Judah in the Shephelah, a Canaanite city-state before Israel, and the city whose capture by Sennacherib in 701 BC is pictured on reliefs from his palace at Nineveh; its site is identified as Tell el-Hesy in one reference work and as Tell ed-Duweir in the other.«mt:Joshua 10:32»{iLa}{jLa}

## In the Bible

Adoni-zedek of Jerusalem sent to "Japhia king of Lachish."«mt:Joshua 10:3» "Jehovah gave Lachish into the hand of Israel, and he captured it on the second day."«mt:Joshua 10:32» Lachish is named among the cities of Judah: "Lachish, and Bozkath, and Eglon."«mt:Joshua 15:39» Micah says: "Harness the chariot to the steeds, inhabitant of Lachish! She was the beginning of sin for Daughter Zion."{Mi1}

## Lachish in the reference works

H. Porter identifies the site as Tell el-Hesy, first suggested by Conder in 1877 and, in Porter's account, confirmed by the Palestine Exploration Fund excavations of 1890–93, which found a cuneiform tablet naming Zimridi, known from the Amarna letters as an Egyptian governor of Lachish. Gibson, by contrast, says the tablet Bliss found at Tell el-Hesi was apparently sent there from Lachish. Porter says the earliest of the superimposed cities was Amorite, that Sennacherib's siege in 701 BC is pictured on the sculptures of his palace, that Nebuchadnezzar fought against it during the siege of Jerusalem, and that Isaiah's warnings against trusting Egypt fit its role as a frontier fortress.{iLa}

S. Gibson identifies Lachish instead with Tell ed-Duweir, southeast of Bet Guvrin, excavated 1932–38 under J. L. Starkey, in 1966 and 1968 by Y. Aharoni, and by David Ussishkin from 1973 to 1994. Gibson says the excavations found a Middle Bronze city-state with glacis ramparts, a Late Bronze acropolis temple and a fire about 1130 BC, perhaps by the Sea Peoples or by the Israelites, a later Israelite city destroyed violently by Sennacherib in 701 BC with a mass burial of 1,500 individuals and 403 royal lmlk-stamped handles, and a last city, destroyed by Nebuchadnezzar in 588/586 BC, in whose gate Starkey found the Lachish letters.{jLa}
"""

pub([("heshbon","Heshbon","Sihon's capital and its ballad",hes,[]),
("jabbok","Jabbok","The river where Jacob wrestled",jab,[]),
("joppa","Joppa","The port of Jonah, Tabitha and Simon the tanner",jop,[]),
("kidron-valley","Kidron Valley","The valley between Jerusalem and the Mount of Olives",kid,[]),
("lachish","Lachish","The Judean fortress taken by Sennacherib",lac,[])])
