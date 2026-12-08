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

# Pilate
nceP=cite('New Catholic Encyclopedia, "Pilate, Pontius" (F. J. Buckley)',EJ+'pilate-pontius')
jeP=cite('The Jewish Encyclopedia (1906), "Pilate, Pontius" (I. Singer and I. Broydé)',JE+'12147-pilate-pontius')
pil=f"""**Pontius Pilate** was the Roman governor of Judea from 26 to 36 CE, and the man who condemned Jesus to be crucified.{nceP}{jeP}

[[picture 1]]

## The governor

He was a Roman of equestrian rank, appointed by the emperor Tiberius and subject to the legate of Syria. His first name is not known. Reference works have often called him procurator, but a Latin inscription found at Caesarea in 1961 gives his title as prefect of Judea.{nceP}

[[picture 2]]

## His conduct

Josephus and Philo describe a harsh and provocative rule. He brought military standards bearing the emperor's image into Jerusalem and gave way only when protesters showed they would die first; he paid for an aqueduct with money from the Temple treasury and had the resulting protest put down with bloodshed; and he set up shields dedicated to Tiberius in Herod's palace until the emperor ordered them removed.{jeP} The New Catholic Encyclopedia thinks both writers very likely prejudiced against him.{nceP} Luke mentions Galileans "whose blood Pilate had mixed with their sacrifices."«mt:Luke 13:1»

## The trial of Jesus

The chief priests and council handed Jesus to him.«mt:Mark 15:1» In the Gospels Pilate sees no real offence, yet yields: he offers to release a prisoner, hears the crowd choose Barabbas, and hands Jesus over to be crucified.«mt:Mark 15:14»«mt:Mark 15:15» Matthew adds his wife's warning from a dream«mt:Matthew 27:19» and his washing of his hands.«mt:Matthew 27:24» In John he asks "What is truth?"«mt:John 18:38» and writes the title for the cross, refusing to change it: "What I have written, I have written."«mt:John 19:19»«mt:John 19:22»

## His end

In 36, after he attacked a gathering of Samaritans at Mount Gerizim,{nceP} the legate Vitellius sent him to Rome to answer for it. What became of him is obscure.{jeP} Eusebius reports a tradition that he took his own life, which the New Catholic Encyclopedia calls uncertain.{nceP}{jeP}

## Later legend

Writings in his name, including supposed reports to the emperor, are spurious. Some traditions nevertheless came to honour him: the Ethiopian church venerated him as a saint, and the Greek church his wife.{nceP}
"""
# Barabbas
nceB=cite('New Catholic Encyclopedia, "Barabbas" (D. M. Crossan)',EJ+'barabbas')
jeB=cite('The Jewish Encyclopedia (1906), "Barabbas" (K. Kohler and J. Jacobs)',JE+'2477-barabbas')
bar=f"""**Barabbas** was the prisoner whom Pontius Pilate released in place of Jesus.«mt:Matthew 27:26»{jeB}

[[picture 1]]

## In the Gospels

All four Gospels tell of him. Matthew calls him a "notorious prisoner";«mt:Matthew 27:16» Mark says that he "was in prison with the rebels who had committed murder in the rebellion";«mt:Mark 15:7» Luke speaks of insurrection and murder;«mt:Luke 23:19» and John calls him a bandit.«mt:John 18:40» The Greek word John uses could mean a revolutionary as well as a robber.{nceB}

According to the Gospels, it was the custom at the festival to release one prisoner. Pilate offered Jesus, but the chief priests moved the crowd to ask for Barabbas.«mt:Mark 15:6»«mt:Mark 15:11»

## The name

The name is Aramaic for "son of Abba."{nceB} Some manuscripts of Matthew give his first name as Jesus, so that Pilate asks the crowd to choose between "Jesus Barabbas, or Jesus who is called Messiah."«mt:Matthew 27:17» Origen already knew such copies; the Jewish Encyclopedia supposed that the first name was later dropped out of reverence.{jeB}

[[picture 2]]

## The crowd

The scene has long been read as showing the people of Jerusalem turning against Jesus,, as in Matthew, where "all the people answered."«mt:Matthew 27:25» The New Catholic Encyclopedia argues from Mark that the crowd was more likely made up of Barabbas's own supporters, who had come up to ask for the amnesty.{nceB}
"""
# Assyria
nceA=cite('New Catholic Encyclopedia, "Assyria" (R. I. Caplice)',EJ+'assyria')
jeA=cite('The Jewish Encyclopedia (1906), "Assyria" (M. Jastrow Jr. and J. F. McCurdy)',JE+'2046-assyria')
ass=f"""**Assyria** was an ancient kingdom and later an empire in northern Mesopotamia, on the middle Tigris. It took its name from the city of Asshur, and its other great cities were Nineveh and Calah.«mt:Genesis 10:11»{nceA}{jeA}

[[picture 1]]

## Rise

Long dependent on Babylonia, Assyria became an independent rival about the sixteenth century BCE.{jeA} From the fourteenth century its kings campaigned year after year to control richer lands around them, with their greatest successes from the ninth to the seventh centuries.{nceA}

## Israel

About 854 BCE Ahab of Israel and the king of Damascus fought side by side against Shalmaneser; about 842 Jehu submitted to Assyrian rule.{jeA} Tiglath-pileser III reorganized the empire and swallowed northern Syria. In 734 Ahaz of Judah asked his help against Israel and Damascus and became his vassal; Galilee was annexed and Damascus fell in 732. After Israel rebelled, Sargon II took Samaria and deported 27,290 of its people.{jeA}

[[picture 2]]

## Judah

In 701 Sennacherib invaded and devastated Judah but did not take Jerusalem.{jeA} The Bible tells of the angel of Jehovah striking the Assyrian camp, after which Sennacherib went home to Nineveh and was later killed by two of his sons.«mt:2 Kings 19:35»«mt:2 Kings 19:36»«mt:2 Kings 19:37» The Jewish Encyclopedia explains the withdrawal by a plague in the army.{jeA}

## Fall

Esarhaddon conquered Egypt and Ashurbanipal reconquered it, but it was free again by about 645, and the empire then declined rapidly.{jeA} Medes and Chaldeans captured Nineveh in 612 BCE.{nceA}

## In the prophets

For the prophets of Israel, Assyria's advance was part of God's dealing with his people. The Jewish Encyclopedia goes so far as to say that in a sense Assyrian policy was the occasion of written prophecy.{jeA} In the Book of Jonah, Nineveh is "a city great to God."«mt:Jonah 3:3»
"""
# Zadok and Abiathar
ejZ=cite('Encyclopaedia Judaica (2007), "Zadok"',EJ+'zadok')
ejA=cite('Encyclopaedia Judaica (2007), "Abiathar"',EJ+'abiathar')
zad=f"""**Zadok** and **Abiathar** were the two chief priests of King David. Their paths parted in the struggle over his successor: Zadok founded a line of high priests that lasted for centuries, and Abiathar was dismissed.«mt:2 Samuel 20:25»{ejZ}

[[picture 1]]

## Abiathar's escape

Saul had the priests of Nob killed for helping David. Abiathar was the one son of Ahimelech who escaped; he fled to David, who promised him safety.«mt:1 Samuel 22:18»«mt:1 Samuel 22:20»«mt:1 Samuel 22:23» He brought with him an ephod, which David used to seek God's answer.«mt:1 Samuel 23:6»{ejA}

## Zadok's origin

Zadok appears without any clear background. One verse calls him a son of Ahitub, and names Ahimelech son of Abiathar as the other priest.«mt:2 Samuel 8:17» The Encyclopaedia Judaica regards the pedigree there as a textual corruption, and notes a proposal to reverse the second pair of names, as an ancient Syriac version does.{ejZ}{ejA} Chronicles traces Zadok to Aaron's son Eleazar, but the Encyclopaedia Judaica does not trust the genealogy and concludes that his origin is unknown. Among the theories it records are that he had served the sanctuary at Gibeon, or that he had been a priest of Jerusalem before David captured it.{ejZ}

## Absalom's revolt

When David fled from Absalom, the two priests set out with him carrying the ark. He sent them back to the city to pass him news, using their sons as messengers.«mt:2 Samuel 15:27»«mt:2 Samuel 15:29»«mt:2 Samuel 15:36» Afterwards he asked them to urge the elders of Judah to bring him back.«mt:2 Samuel 19:11»

[[picture 2]]

## The succession

When David was old, Abiathar supported Adonijah; Zadok did not.{P('1 Kings',1)} At David's order Zadok anointed Solomon.{P('1 Kings',1)} Solomon then banished Abiathar to his fields at Anathoth and put Zadok in his place, which the narrator saw as fulfilling the word spoken against the house of Eli.«mt:1 Kings 2:26»«mt:1 Kings 2:27»«mt:1 Kings 2:35»

## The sons of Zadok

Zadok's descendants headed the priesthood in Jerusalem until about 171 BCE.{ejZ} In the closing chapters of Ezekiel, which plan a new temple, it is the Zadokites alone who are to serve as priests:{ejZ} "the Levitical priests, the sons of Zadok."«mt:Ezekiel 44:15» The Dead Sea sect later maintained that only Zadok's line could hold the high priesthood.{ejZ}
"""
# Josiah
ejJ=cite('Encyclopaedia Judaica (2007), "Josiah" (M. Weinfeld and S. D. Sperling)',EJ+'josiah-1')
jos=f"""**Josiah** was king of Judah from about 640 to 609 BCE. He came to the throne as a child of eight and is remembered for a sweeping reform of worship.«mt:2 Kings 22:1»{ejJ}

[[picture 1]]

## The book in the temple

In his eighteenth year, when he sent orders about repairing the temple, the high priest Hilkiah reported that he had found "the book of the instruction."«mt:2 Kings 22:3»«mt:2 Kings 22:6»«mt:2 Kings 22:8» When the scribe Shaphan read it to him,«mt:2 Kings 22:10» Josiah tore his clothes.«mt:2 Kings 22:11» He sent to the prophetess Huldah, who announced disaster for the place but told the king that he would be gathered to his grave in peace before it came.«mt:2 Kings 22:14»«mt:2 Kings 22:16»«mt:2 Kings 22:20»

## The reform

The reform purged forbidden cults, in Judah and in the former northern kingdom, and confined legitimate worship to Jerusalem. The Encyclopaedia Judaica identifies the book with Deuteronomy.{ejJ} Kings and Chronicles disagree on the order of events: Kings makes the discovery the cause of the reform, while Chronicles has the purge under way before the book is found. The Encyclopaedia Judaica argues that each account serves its writer's purpose, and that there are good reasons to think the reform began before the book was found.{ejJ}

[[picture 2]]

## Expansion

As Assyria's hold weakened, Josiah acted as an independent king and pushed north into the old territory of Israel. Archaeology points to growth in Jerusalem and to settlements of his time toward the coast and at En-gedi.{ejJ}

## Death

In 609 BCE Pharaoh Neco marched north to help the remnant of Assyria against the Babylonians. Josiah went to meet him at Megiddo and was killed. Chronicles tells of a battle; the account in Kings says only that Neco put him to death.{ejJ}

## Reputation

The book of Jeremiah, addressing Josiah's son Jehoiakim, holds up his father as one who "judged the cause of the poor and needy."«mt:Jeremiah 22:18»«mt:Jeremiah 22:15»«mt:Jeremiah 22:16»
"""
pub([
("pil","Pontius Pilate","The Roman governor who condemned Jesus",pil,[("Antonio Ciseri Ecce Homo","Ecce Homo: Jesus is shown to the crowd."),("Pilate inscription Caesarea stone","The stone from Caesarea that names Pilate.")]),
("barab","Barabbas","The prisoner released instead of Jesus",bar,[("Barabbas Pilate crowd","The crowd calls for Barabbas."),("Tissot Barabbas","Barabbas.")]),
("assy","Assyria","The empire on the Tigris that destroyed the kingdom of Israel",ass,[("Lamassu Khorsabad","An Assyrian winged bull from Khorsabad."),("Lachish relief British Museum","An Assyrian stone relief.")]),
("zad","Zadok and Abiathar","David's two chief priests",zad,[("Zadok anoints Solomon","Zadok anoints Solomon."),("David and Abiathar ephod","David consults the priest.")]),
("josi","Josiah (king of Judah)","The reforming king and the book found in the temple",jos,[("King Josiah","Josiah hears the book that was found."),("Megiddo tel aerial","The mound of Megiddo.")]),
])
