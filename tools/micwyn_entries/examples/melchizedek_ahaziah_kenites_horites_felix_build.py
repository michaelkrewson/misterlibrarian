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

ejM=cite('Encyclopaedia Judaica (2007), "Melchizedek"',EJ+'melchizedek')
mel=f"""**Melchizedek** was the king of Salem and "priest of God Most High" who greeted Abram after his victory over a coalition of kings.«mt:Genesis 14:17»«mt:Genesis 14:18» Salem is often taken to be Jerusalem.{ejM}

[[picture 1]]

## The meeting

He brought out bread and wine and blessed Abram by God Most High, and a tenth of everything changed hands.«mt:Genesis 14:18»«mt:Genesis 14:19»«mt:Genesis 14:20» Who gave the tithe to whom was later much argued over.{ejM} Hebrews says that Abraham apportioned it to Melchizedek,«mt:Hebrews 7:2» and a retelling of the story found at Qumran likewise has Abraham giving it.{ejM}

## The psalm

Psalm 110, as Hebrews quotes it, declares someone "a priest forever, according to the order of Melchizedek."«mt:Hebrews 5:6» Most take this to be the same figure, though some read the words as a title, "my righteous king."{ejM}

## In Hebrews

The letter to the Hebrews applies the psalm to Jesus.«mt:Hebrews 5:6»«mt:Hebrews 7:17» It explains the name as "king of righteousness" and the title as "king of peace," calls him "without father, without mother, without genealogy," made like the Son of God, and says that he remains a priest for all time.«mt:Hebrews 7:2»«mt:Hebrews 7:3»

[[picture 2]]

## Other traditions

A scroll from Qumran makes Melchizedek a heavenly judge. Several rabbinic sources identify him with Noah's son Shem, and say that the priesthood passed from him to Abraham because he blessed Abraham before he blessed God. A Gnostic sect took his name.{ejM}
"""
ejA=cite('Encyclopaedia Judaica (2007), "Ahaziah"',EJ+'ahaziah')
aha=f"""**Ahaziah** son of Ahab was king of Israel for two years, about 853–852 BCE.«mt:1 Kings 22:51»{ejA}

[[picture 1]]

## Reign

The book of Kings judges that he walked in the way of his father and mother and served Baal.«mt:1 Kings 22:52»«mt:1 Kings 22:53» After Israel's defeat and Ahab's death, Mesha of Moab threw off Israel's rule.{ejA}

## The fall

Ahaziah fell through a lattice in his upper room in Samaria and sent messengers to ask Baal-zebub, god of Ekron, whether he would recover.{P('2 Kings',1)} Elijah met them with a question, whether there was no God in Israel, and a sentence: the king would not leave his bed.{P('2 Kings',1)}

## The companies of fifty

The king sent a captain with fifty men to bring the prophet down, and then another. Fire from heaven consumed both companies. The third captain knelt and pleaded for his life, and Elijah went down with him.{P('2 Kings',1)} The Encyclopaedia Judaica, noting such marvels, suggests that the story serves to explain why the reign was so short.{ejA}

[[picture 2]]

## Death

He died as Elijah had said, and having no son was succeeded by Jehoram,{P('2 Kings',1)} his brother.{ejA}

## Another Ahaziah

A later king of Judah, grandson of Jehoshaphat through his son Jehoram and a kinsman of Ahab's house through his mother Athaliah, bore the same name. He was killed in Jehu's revolt.{ejA}
"""
ejK=cite('Encyclopaedia Judaica (2007), "Kenite" (Y. Aharoni and S. D. Sperling)',EJ+'kenite')
ken=f"""The **Kenites** were a people of clans in the south of Canaan and the neighbouring deserts, on friendly terms with Israel. The Encyclopaedia Judaica describes them as nomads who lived chiefly by metalworking.{ejK}

[[picture 1]]

## Name

The root of the name means "smith" in related languages.{ejK}

## Moses' family

Judges calls Moses' father-in-law a Kenite, and says that his descendants went up with Judah to the wilderness near Arad.{P('Judges',1)} Elsewhere Hobab, Moses' father-in-law, is the son of Reuel the Midianite.«mt:Numbers 10:29»

## Jael

Heber the Kenite had moved apart from the rest and camped in the north.{ejK} His wife Jael took the fleeing Sisera into her tent and killed him with a tent peg.{P('Judges',4)} The song of Deborah blesses her above other women.{P('Judges',5)}

[[picture 2]]

## Saul and David

Before attacking Amalek, Saul warned the Kenites to get away, because they had shown kindness to Israel on the way from Egypt.«mt:1 Samuel 15:6» David sent some of his spoil to the Kenite towns.«mt:1 Samuel 30:26»«mt:1 Samuel 30:29» Balaam spoke of their secure nest "set in the crag."«mt:Numbers 24:21»{ejK}

## The Kenite hypothesis

Some scholars have proposed that Jehovah was first a god of the Kenites, made known to Moses through his father-in-law. It would explain several features of the texts, but runs into the view now common among scholars that most Israelites originated in Canaan and did not wander the desert.{ejK}
"""
jeH=cite('The Jewish Encyclopedia (1906), "Hori" (E. G. Hirsch and M. Seligsohn)',JE+'7865-hori')
ejS=cite('Encyclopaedia Judaica (2007), "Seir, Mount" (M. Avi-Yonah)',EJ+'seir-mount')
hor=f"""The **Horites** were the people who lived in the hill country of Seir before the descendants of Esau took it and it became Edom.«mt:Deuteronomy 2:12»{ejS}

## In Genesis

They appear first among the peoples struck by Chedorlaomer and his allies in Abraham's time.«mt:Genesis 14:6»{jeH} Genesis later lists "the sons of Seir the Horite" and their chiefs by clan.«mt:Genesis 36:20»«mt:Genesis 36:29»«mt:Genesis 36:30»

## Displacement

Deuteronomy says that the sons of Esau dispossessed and destroyed them, and compares this with Israel's taking of its own land.«mt:Deuteronomy 2:12»«mt:Deuteronomy 2:22»

[[picture 1]]

## The name

The Jewish Encyclopedia of 1906 explains it as "cave-dwellers," a reference to their kind of dwelling, and points to the rock-cut homes in the mountains of Edom.{jeH}

## The land

The name Seir means "hairy," that is, wooded. The region lies south of the Zered River; it is mountainous, well watered and wooded in places.{ejS}
"""
ejF=cite('Encyclopaedia Judaica (2007), "Felix, Antonius" (L. Roth)',EJ+'felix-antoniusdeg')
jeF=cite('The Jewish Encyclopedia (1906), "Felix (Antonius Felix)" (R. Gottheil and S. Krauss)',JE+'6067-felix-antonius-felix')
fel=f"""**Antonius Felix** was the Roman procurator of Judea from 52 to about 60 CE, the governor before whom Paul was tried at Caesarea.{ejF}«mt:Acts 24:22»

[[picture 1]]

## Career

A former slave, he was the brother of Pallas, a freedman with great influence in Rome. Claudius gave him the province.{ejF}{jeF} He married Drusilla, daughter of Agrippa I.{ejF}

## His rule

The Roman historian Tacitus wrote that he exercised a king's power with the spirit of a slave. His years were full of unrest. He crucified many rebels, yet used the assassins called Sicarii to have the high priest Jonathan killed, and put down prophetic movements with bloodshed.{ejF}{jeF}

## Paul

Felix adjourned the case and kept Paul in custody with some freedom.«mt:Acts 24:22»«mt:Acts 24:23» With Drusilla he heard him speak, and when Paul reasoned about righteousness, self-control and judgment, he grew terrified and sent him away.«mt:Acts 24:24»«mt:Acts 24:25» He hoped for a bribe, and after two years left Paul bound to please the Jews.«mt:Acts 24:26»«mt:Acts 24:27»

[[picture 2]]

## Recall

Fighting between Jews and Syrians in Caesarea marked the end of his term, and he was recalled; Porcius Festus succeeded him.{ejF}{jeF}«mt:Acts 24:27»
"""
pub([
("mel","Melchizedek","King of Salem and priest of God Most High",mel,[("Meeting of Abraham and Melchizedek painting","Melchizedek meets Abram."),("Melchizedek mosaic Ravenna","Abel and Melchizedek bring offerings to the altar, in a mosaic at Ravenna.")]),
("aha","Ahaziah (king of Israel)","The son of Ahab",aha,[("Elijah calls down fire on the soldiers of Ahaziah","Elijah calls down fire on the king's soldiers."),("Elijah and the messengers of Ahaziah","Fire falls on the soldiers sent for Elijah.")]),
("ken","Kenites","A southern people friendly with Israel",ken,[("Timna copper mines","An ancient mine passage at Timna."),("Jael and Sisera painting","Jael and Sisera.")]),
("hor","Horites","The people of Seir before Edom",hor,[("Edom map ancient","A modern map of the region, with Edom in the south.")]),
("fel","Antonius Felix","Roman governor of Judea who heard Paul",fel,[("Paul before Felix","Paul before Felix."),("Caesarea Maritima ruins","Ruins at Caesarea.")]),
])
