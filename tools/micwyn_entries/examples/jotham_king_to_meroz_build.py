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
iJo=isb('J/jotham','Jotham','W. S. Caldecott'); jJo=ej('jotham','Jotham','Encyclopaedia Hebraica and S. D. Sperling'); jJo2=ej('jotham','Jotham')
iJa=isb('J/jannes-and-jambres','Jannes and Jambres','J. Rutherfurd'); jJa=ej('jannes-and-jambres','Jannes and Jambres','M. Stern')
iJe=isb('J/jeroboam','Jeroboam','W. S. Caldecott'); jJe=ej('jeroboam-ii','Jeroboam II')
iCh=isb('C/cherith-the-brook','Cherith, the Brook'); jCh=ej('cherith','Cherith','M. Avi-Yonah')
iMe=isb('M/meroz','Meroz','W. Ewing'); jMe=ej('meroz','Meroz','M. Avi-Yonah')

jo=f"""**Jotham** was a king of Judah, the son of Uzziah, who ruled as regent while his father was ill and then as king in the middle of the eighth century BCE, remembered as a builder in Jerusalem and a pious king.{P("Isaiah",1)}{P("Hosea",1)}{iJo}{jJo}

## In the Bible

The prophetic books date themselves by Jotham's reign: Isaiah's vision came "in the days of Uzziah, Jotham, Ahaz and Hezekiah, kings of Judah",{P("Isaiah",1)} and Hosea's word came "in the days of Uzziah, Jotham, Ahaz and Hezekiah, kings of Judah".{P("Hosea",1)} The main narrative is in 2 Kings 15 and 2 Chronicles 27, where the reference works draw their account.{iJo}{jJo}

## Jotham in the reference works

W. S. Caldecott, in the International Standard Bible Encyclopedia, calls Jotham the twelfth king of Judah and writes that Jotham was twenty-five when his father fell ill and at once took over the administration, judging the people and managing the royal household, and so was king in all but name. Caldecott gives a reign of sixteen years, 759–744 (others later). Caldecott credits Jotham with the Ammonite war, in which he compelled three years of tribute, 100 talents of silver and 10,000 cors each of wheat and barley, with building towers, castles and cities, with completing the Ophel wall, and with setting up the upper gate of the Temple court. Caldecott adds that during the regency a league of Israel and Syria began to threaten Judah, that Jehovah began to send Rezin and Pekah against Judah at the end of the reign, that Jotham is judged moderately favorably for not entering the Temple, and that Isaiah, Hosea and Micah prophesied in his days amid corruption and oppression.{iJo}

The Encyclopaedia Judaica article, based on the Encyclopaedia Hebraica and revised by S. D. Sperling, dates the reign about 758–743 BCE and notes the tension in the sources: 2 Kings 15:33 gives sixteen years, while 2 Kings 15:30 places Hoshea's conspiracy in Jotham's twentieth year, which the article attributes possibly to a late historian's failure to count the coregency (citing a commentary on 2 Kings). The article reports the Chronicler's picture of a builder and fortifier who subjugated the Ammonites and collected tribute for three years, fortified the Ophel wall, and repaired the Temple area, reports that the Chronicler contrasts Jotham's piety with the impiety of Uzziah, whose skin disease the Chronicler attributes to an attempt to take priestly functions, and notes that Josephus says Jotham built chambers in the Temple. The Aggadah section, unsigned, calls Jotham one of the most righteous kings of Judah, content to act as regent, giving rulings in his father's name, and reconciles the dating by saying he ruled twenty years during his father's illness.{jJo}{jJo2}

## The length of the reign

The works treat the dating differently. Caldecott gives sixteen years, 759–744; the Judaica says the sixteen years contradict a twentieth-year reference and may reflect the coregency.{iJo}{jJo}
"""

ja=f"""**Jannes and Jambres** are the two men named in the New Testament as having opposed Moses, identified in Jewish and other ancient tradition with the Egyptian sorcerers or wise men who matched Moses' signs before Pharaoh.«mt:2 Timothy 3:8»«mt:Exodus 7:11»{iJa}{jJa}

## In the Bible

The names occur once in the Bible, in Paul's letter to Timothy: "just as Jannes and Jambres opposed Moses, so these also oppose the truth, people corrupted in mind, disqualified concerning the faith."«mt:2 Timothy 3:8» The book of Exodus speaks of the sorcerers without naming them: "Pharaoh also called the wise men and the sorcerers; and they too, the magicians of Egypt, did the same with their secret arts."«mt:Exodus 7:11» After the plague of blood, "the magicians of Egypt did the same with their secret arts; and Pharaoh's heart was hardened".«mt:Exodus 7:22»

## Jannes and Jambres in the reference works

J. Rutherfurd, in the International Standard Bible Encyclopedia, says the names are those of two Egyptian magicians who withstood Moses, not mentioned in the Old Testament, and takes them to be among the wise men, sorcerers and magicians of Exodus and Genesis, perhaps a class of sacred scribes skilled in hieroglyphics. Rutherfurd cites Pliny and Apuleius, who speak of Moses and Jannes as famous magicians, and the philosopher Numenius, who calls them Egyptian sacred scribes. Rutherfurd summarizes the Jewish traditions, which Rutherfurd calls full of contradictions and anachronisms: they were sons of Balaam, interpreted Pharaoh's dream so as to foretell the birth of Moses, became proselytes, left Egypt in the mixed multitude, instigated the golden calf, and died by drowning or in the slaughter after the calf. Rutherfurd reports Origen's statement that an apocryphal Book of Jannes and Jambres was the source of Paul's reference, and gives the derivation of Jambres from an Aramaic root meaning "to oppose," with Jannes perhaps a corruption of Ioannes.{iJa}

M. Stern, in the Encyclopaedia Judaica, calls them two legendary Egyptian sorcerers who appear in various sources as adversaries of Moses, identified in Jewish tradition with the sorcerers of Exodus 7:11 and called sons of Balaam in the Targum Jonathan and the midrash, with a part in the golden calf incident after joining the mixed multitude. Stern traces the legends at least to the Second Temple period, notes that the Damascus Document names "Jannes and his brother," that the Church Fathers mention an apocryphal book about them, and that Pliny and Apuleius name only Jannes, while Numenius, quoted by Eusebius, names both as Egyptian priests who excelled in wizardry at the time of the expulsion of the Jews. Stern says Jannes is the commonest Greek form, that the Babylonian Talmud gives a different form of the name, and that there is therefore justification for retaining the reading Johannes in the best manuscript of Apuleius.{jJa}

## Origin of the names

Both works describe the traditions that make the two men sons of Balaam and participants in the golden calf. They treat the names separately: Rutherfurd derives Jambres from an Aramaic root meaning "to oppose" and takes Jannes as perhaps a corruption of Ioannes, while Stern says the Talmud's form of the name supports the reading Johannes in the best manuscript of Apuleius.{iJa}{jJa}
"""

je=f"""**Jeroboam II** was a king of Israel, the son of Joash, whose long reign in the eighth century BCE saw Israel regain its borders and reach a prosperity, and an inequality, that the prophet Amos protests; the prophet Hosea is also dated to his reign.{P("Amos",1)}{P("Hosea",1)}{iJe}{jJe}

## In the Bible

The prophetic books date their prophecies by his reign: Amos spoke "in the days of Uzziah king of Judah, and in the days of Jeroboam son of Joash king of Israel, two years before the earthquake",{P("Amos",1)} and Hosea's word came "in the days of Jeroboam son of Joash, king of Israel."{P("Hosea",1)} The account of his reign is in 2 Kings 14:23–29, which this entry describes through the reference works.{iJe}{jJe}

## Jeroboam II in the reference works

W. S. Caldecott, in the International Standard Bible Encyclopedia, calls him the thirteenth king of Israel and fourth of the dynasty of Jehu, reigning forty-one years from about 798 BC (some date lower). Caldecott describes a war of retaliation on Damascus that restored Israel's northern border at the entrance of Hamath, with Assyria busy elsewhere, and a time of wealth in which houses of hewn stone replaced hovels, the rich lived in luxury and the poor were sold into slavery, as reflected in Amos. Caldecott reports that ritual flourished at the sanctuaries of the golden calves, that Amos was sent to Bethel and that Amaziah the priest reported the prophet to the king, and that the territorial gains fulfilled a prophecy of Jonah son of Amittai.{iJe}

The Encyclopaedia Judaica article, unsigned, calls him the greatest ruler of the dynasty of Jehu and dates him 789–748 BCE as the son of Joash, who probably made him co-regent in the last two years of Joash's reign, and credits him with recovering the territory lost to Aram and with supremacy over non-Israelite territory. The article reads the border description of 2 Kings 14 as a restoration of the limits attributed to Solomon, adds that these wars took place in the early and middle years and that his expansion to Hamath would have needed Assyrian acquiescence, and says that relations with Judah are disputed: some argue for tension, others for cooperation, with the Chronicles census of Transjordan historically dubious. The Judaica concludes that he was a gifted commander and organizer who raised Israel to a last climax before its fall, that the Judahite redactors judge him as following the sins of Jeroboam son of Nebat, and that his loyalty to Jehovah can be inferred from his son's name, Zechariah, and from Jonah's encouragement. It reports a seal found at Megiddo reading "Property of Shema, servant of Jeroboam."{jJe}

## Dates and the prophecy of Amos

The works differ on dates: Caldecott gives a reign beginning about 798 BC, the Judaica 789–748 BCE. They also differ on one report: Caldecott says the messenger reported that Amos had declared Jeroboam would die by the sword, which Amos had not done, while the Judaica says Amos prophesied it, inaccurately, as it turned out.{iJe}{jJe}
"""

ch=f"""**Cherith** was the brook where Elijah hid at the start of the drought he had foretold, fed by ravens, "before the Jordan"; its site is not identified.«mt:1 Kings 17:3»«mt:1 Kings 17:5»«mt:1 Kings 17:6»{iCh}{jCh}

## In the Bible

The word of Jehovah to Elijah was: "Go from here and turn eastward, and hide at the brook Cherith, which is before the Jordan."«mt:1 Kings 17:3» Elijah "went and lived at the brook Cherith, which is before the Jordan."«mt:1 Kings 17:5» The text adds that "the ravens brought him bread and flesh in the morning, and bread and flesh in the evening, and he drank from the brook."«mt:1 Kings 17:6»

## Cherith in the reference works

The International Standard Bible Encyclopedia says the brook is described as "before," that is east of, the Jordan, and so cannot be Wady el-Kelt west of Jericho; it must be sought in some recess of the Gilead uplands, where Elijah would have been at home.{iCh}

M. Avi-Yonah, in the Encyclopaedia Judaica, places it in the vicinity of the Jordan, describes Elijah being fed by ravens morning and evening until the brook dried up, and says that various identifications have been suggested but none is convincing.{jCh}

## Location

Both works leave the site unsettled. The ISBE rules out Wady el-Kelt on the ground that the brook lay east of the Jordan; the Judaica says that none of the proposed sites is convincing.{iCh}{jCh}
"""

me=f"""**Meroz** was a town or locality cursed in the Song of Deborah for not coming to the help of Jehovah in the battle against Sisera, and known only from that one verse.{P("Judges",5)}{iMe}{jMe}

## In the Bible

In the song, the angel of Jehovah calls for a curse on the town and on its people: "curse bitterly its inhabitants, because they did not come to help Jehovah, to help Jehovah against the mighty."{P("Judges",5)} The song praises those who did join the battle: "Zebulun is a people who risked their lives to death; and Naphtali, on the heights of the field."{P("Judges",5)}

## Meroz in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, notes that the name occurs only once in Scripture and that the bitterness of the curse suggests a special seriousness of offense, perhaps because Meroz stood near the battlefield and within sight and hearing of the fighting, as the distant tribes Ewing names did not. Ewing suggests that Meroz may be el-Murussus, a mud-built village about 5 miles northwest of Beisan on the north slopes of the Vale of Jezreel, and that if its inhabitants could have stopped Sisera in flight and let him escape, the treachery would explain the prophetess's anger.{iMe}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it an unidentified locality cursed because the inhabitants refused to help the prophetess and Barak in their war against Sisera, and says that suggested sites are Mazar on Mount Gilboa or another site.{jMe}

## Identification

The works propose different sites. Ewing suggests el-Murussus, northwest of Beisan; Avi-Yonah lists Mazar on Mount Gilboa or another site and calls the place unidentified.{iMe}{jMe}
"""

pub([("jotham-king","Jotham king of Judah","Twelfth king of Judah, son of Uzziah",jo,[]),
("jannes-and-jambres","Jannes and Jambres","Opponents of Moses named in 2 Timothy",ja,[]),
("jeroboam-ii","Jeroboam II","King of Israel under whom Amos and Hosea preached",je,[]),
("cherith","Cherith","Brook where Elijah hid and was fed by ravens",ch,[]),
("meroz","Meroz","Place cursed in the Song of Deborah",me,[])])
