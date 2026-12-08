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

ejDr=cite('Encyclopaedia Judaica (2007), "Drusilla" (Isaiah Gafni)',EJ+'drusilla')
jeDr=cite('The Jewish Encyclopedia (1906), "Drusilla" (Richard Gottheil and Samuel Krauss)',JE+'5338-drusilla')
ejBe=cite('Encyclopaedia Judaica (2007), "Berenice" (Abraham Schalit)',EJ+'berenice')
jeBe=cite('The Jewish Encyclopedia (1906), "Berenice" (Richard Gottheil and Heinrich Bloch)',JE+'3050-berenice')
jeAu=cite('The Jewish Encyclopedia (1906), "Augustus" (Richard Gottheil and H. G. Enelow)',JE+'2139-augustus')
ejC=cite('Encyclopaedia Judaica (2007), "Cain" (Nahum M. Sarna)',EJ+'cain')
ejCa=cite('Encyclopaedia Judaica (2007), "Cain," section "In the Aggadah" (Elimelech Epstein Halevy)',EJ+'cain')
jeAh=cite('The Jewish Encyclopedia (1906), "Ahijah (the Prophet)," section "Biblical Data" (John Dyneley Prince)',JE+'980-ahijah-the-prophet')
jeAr=cite('The Jewish Encyclopedia (1906), "Ahijah (the Prophet)," section "In Rabbinical Literature" (Kaufmann Kohler)',JE+'980-ahijah-the-prophet')

dru=f"""**Drusilla** (born AD 38) was a daughter of Agrippa I who married Felix, the Roman governor of Judea.«mt:Acts 24:24»{ejDr}

[[picture 1]]

## Betrothal and first marriage

Her father had promised her to Epiphanes, son of the king of Commagene, but the match was cancelled when Epiphanes would not convert to Judaism. Her brother Agrippa II then married her to Azizus, king of Emesa, who had agreed to be circumcised.{ejDr}

## Felix

She soon left Azizus for Felix, persuaded by a magician from Cyprus who was the governor's friend.{ejDr} Felix was not a Jew, and the marriage was contrary to the law of her people.{jeDr}

## Paul

The book of Acts calls her Felix's wife, "a Jewish woman," and says that Felix arrived with her and sent for Paul to hear him about faith in Christ Jesus. As Paul reasoned about righteousness, self-control and the coming judgment, Felix became terrified and sent him away.«mt:Acts 24:24»«mt:Acts 24:25»

## Her son

Drusilla and Felix had a son named Agrippa. Josephus alludes to the disappearance of this son and his wife in the eruption of Vesuvius in AD 79.{ejDr}
"""

ber=f"""**Berenice** (born AD 28) was the eldest daughter of Agrippa I, sister of Agrippa II and for years the companion of the Roman Titus.{ejBe}{jeBe}

[[picture 1]]

## Marriages

She was married at thirteen to Marcus, son of the alabarch of Alexandria, and after his death to her uncle Herod, king of Chalcis, by whom she had two sons. Widowed again in 48, she went to live with her brother.{ejBe} This gave rise to rumours of incest, which the Encyclopaedia Judaica calls slander{ejBe} and The Jewish Encyclopedia thought may not have been unfounded.{jeBe} A third marriage, to King Polemon, was short.{ejBe}

## Before Paul

Berenice came with Agrippa to Caesarea to greet the new governor Festus, and, after Agrippa had asked to hear Paul, entered the audience room with him the following day "with great display" to hear Paul.«mt:Acts 25:13»«mt:Acts 25:22»«mt:Acts 25:23» Afterward the king, the governor and Berenice withdrew, and the verdict among them was that the prisoner was doing nothing worthy of death or bonds.«mt:Acts 26:30»«mt:Acts 26:31»

## The Jewish revolt

In 66 she was in Jerusalem fulfilling a Nazirite vow when the governor Florus provoked riots. At the risk of her life she tried without success to restrain him; later the rioters burned her palace, and she and her brother went over to the Romans.{ejBe}{jeBe}

## Titus

Titus, son of Vespasian, fell in love with her. In 75 he installed her in the palace at Rome as if she were about to become his wife, but opposition among the ruling circles led to her being sent away. She returned after Vespasian's death in 79, and the relationship was not renewed.{ejBe}

## A namesake

An earlier Berenice, daughter of Herod the Great's sister Salome, was the mother of Agrippa I and Herodias.{ejBe}
"""

aug=f"""**Augustus** (63 BC – AD 14), son of Gaius Octavius and heir of Julius Caesar, was the first Roman emperor to bear the title "Augustus."{jeAu} The Gospel of Luke names him as the author of the decree for a registration at the time of Jesus' birth.«mt:Luke 2:1»«mt:Luke 2:6»«mt:Luke 2:7»

[[picture 1]]

## Rise

Julius Caesar had made him his sole heir. His victory at Actium in 31 BC left him sole ruler of the Roman world.{jeAu}

## Policy toward the Jews

Augustus continued Caesar's friendly policy. He renewed edicts that secured freedom of worship for Jews in Cyrene and Asia Minor, allowed the collection of money for the Temple and protected their sacred books and synagogues. Jews could not be required to appear in court on the Sabbath. He also sent gifts to the Temple and had the daily sacrifice offered in his name.{jeAu}

## Herod and Judea

Herod the Great, who had sided with Antony, went over to Augustus after Actium and was confirmed as king. He honoured his patron in the names of two cities, Sebaste, built out of Samaria, and the port of Caesarea. After Herod's death Augustus divided the realm among Archelaus, Philip and Antipas. About ten years later he banished Archelaus on complaints of cruelty, and Judea came under direct Roman rule.{jeAu}

## The census

After the removal of Archelaus, Quirinius was sent to take a census of Syria and Judea, which provoked resistance among those who followed Judas the Galilean.{jeAu} Luke calls the registration under Augustus the first, made while Quirinius was governing Syria, and connects it with the journey of Joseph and Mary to Bethlehem.«mt:Luke 2:2»«mt:Luke 2:4»«mt:Luke 2:5»
"""

cai=f"""**Cain** was the first son of Adam and Eve, a worker of the ground who killed his brother Abel.«mt:Genesis 4:1»{ejC}«mt:Genesis 4:2»«mt:Genesis 4:8»

[[picture 1]]

## The name

At his birth Eve said, "I have gotten a man with Jehovah," a play on the sound of the name.«mt:Genesis 4:1»{ejC} Nahum Sarna notes that the word itself actually means "smith."{ejC}

## The offerings and the murder

Cain brought an offering from the fruit of the ground and Abel from the firstborn of his flock. Jehovah had regard for Abel's offering but not for Cain's.«mt:Genesis 4:3»«mt:Genesis 4:4»«mt:Genesis 4:5» He warned the angry Cain that sin was "crouching at the door," but Cain rose up against his brother in the field and killed him.«mt:Genesis 4:7»«mt:Genesis 4:8» Asked where Abel was, he answered, "Am I my brother's keeper?"«mt:Genesis 4:9»

## Punishment and mark

Cain was cursed from the ground, which would no longer yield its strength to him, and was to be a restless wanderer.«mt:Genesis 4:11»«mt:Genesis 4:12» When he protested that whoever found him would kill him, Jehovah placed a mark on him to prevent it.«mt:Genesis 4:13»«mt:Genesis 4:14»«mt:Genesis 4:15» He settled in the land of Nod, on the eastern side of Eden, had a son Enoch and built a city named for him.«mt:Genesis 4:16»«mt:Genesis 4:17»

## In the New Testament

The letter to the Hebrews says that Abel offered a better sacrifice than Cain, and the first letter of John holds Cain up as one who killed his brother "because his works were evil."«mt:Hebrews 11:4»«mt:1 John 3:12»

## In critical study

Sarna regards the story as fragmentary: it gives no reason for the rejection of the offering and does not explain whom Cain feared or whom he married. He thinks a fuller account once existed, of which only the outline was kept for its teaching.{ejC}

## In Jewish tradition

Midrash supplies a quarrel: over the division of the world, or over a twin sister. Some teachers held that Cain repented; others took the mark as a sign of shame and a warning to murderers. One legend has him die by the arrow of his blind descendant Lamech, who mistook him for an animal.{ejCa}
"""

ahi=f"""**Ahijah the Shilonite** was a prophet from Shiloh who foretold that Jeroboam would rule ten tribes of Israel, and later announced the ruin of Jeroboam's house.«mt:1 Kings 11:29»«mt:1 Kings 11:31»«mt:1 Kings 14:10»

[[picture 1]]

## The torn cloak

Meeting Jeroboam alone in the field outside Jerusalem, Ahijah tore a new cloak into twelve pieces and told him to take ten, for Jehovah was tearing the kingdom from the hand of Solomon.«mt:1 Kings 11:29»«mt:1 Kings 11:30»«mt:1 Kings 11:31» One tribe would remain to Solomon's son for the sake of David, and Jeroboam was promised a faithful house if he obeyed as David had.«mt:1 Kings 11:36»«mt:1 Kings 11:38» Rehoboam's refusal to listen to the people is explained as the fulfilment of this word.«mt:1 Kings 12:1»«mt:1 Kings 12:15»

## The king's wife

Later, when his son was sick, Jeroboam sent his wife in disguise to Ahijah, who was by then unable to see because of age. Forewarned by Jehovah, he knew her as she entered.«mt:1 Kings 14:2»«mt:1 Kings 14:4»«mt:1 Kings 14:5»«mt:1 Kings 14:6» He declared that Jeroboam had made other gods, that his house would be cut off and that the child would die when she reached the city.«mt:1 Kings 14:9»«mt:1 Kings 14:10»«mt:1 Kings 14:12» Baasha's destruction of the house of Jeroboam is said to have happened according to the word spoken through Ahijah.«mt:1 Kings 15:27»«mt:1 Kings 15:29»

## Sources of the account

John Dyneley Prince judges that both narratives seem to come from a collection of tales of the prophets by various writers.{jeAh}

## In Jewish tradition

The rabbis identified him with Ahijah the priest of Saul's time and counted him among seven long-lived saints whose lives span human history. To explain why such a man had raised up Jeroboam, they said that he had trusted a promising pupil who disappointed him.{jeAr}
"""

pub([("drusilla","Drusilla (daughter of Agrippa I)","The wife of the governor Felix",dru,[("Paul before Felix and Drusilla painting","Paul speaking before Felix and Drusilla.")]),
("berenice","Berenice (daughter of Agrippa I)","Princess of the house of Herod",ber,[("Paul before Agrippa and Berenice painting","Paul before Agrippa and Berenice.")]),
("augustus","Augustus (Roman emperor)","The first Roman emperor to bear the title",aug,[("Bust of Augustus marble","A portrait head of Augustus.")]),
("cain","Cain (son of Adam)","The first son of Adam and Eve",cai,[("Tissot Cain leads Abel to death","Cain and Abel.")]),
("ahijah","Ahijah the Shilonite","The prophet who tore the new cloak",ahi,[("Prophet Ahijah and Jeroboam","Ahijah tearing the cloak before Jeroboam.")])])
