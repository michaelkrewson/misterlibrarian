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

ejJ=cite('Encyclopaedia Judaica (2007), "Jericho"',EJ+'jericho')
jer=f"""**Jericho** is a city in the Jordan Valley, west of the river on the road to Jerusalem, and said to be one of the oldest fortified cities of the ancient Near East. The ancient mound, Tell es-Sultan, lies beside a spring about a kilometre and a half northwest of the modern town, some 250 metres below sea level.{ejJ}

[[picture 1]]

## Before the Bible

The warm climate and abundant water drew settlers from prehistoric times, with the first settlement in the eighth millennium BCE. A town of the early farming period had a stone wall two metres thick with a stone tower nine metres high, though whether these served as defences has been questioned. The city was destroyed and rebuilt many times; in the Middle Bronze Age it again prospered behind imposing fortifications.{ejJ}

## In the Hebrew Bible

Joshua sent two spies there, who lodged with Rahab, whose house was in the city wall.«mt:Joshua 2:1»«mt:Joshua 2:15» The Israelites were told to march round the city for six days and seven times on the seventh; at the trumpets and the shout "the wall fell down flat."«mt:Joshua 6:3»«mt:Joshua 6:4»«mt:Joshua 6:20» The city was burned, Rahab's household was spared, and Joshua cursed whoever should rebuild it.«mt:Joshua 6:24»«mt:Joshua 6:25»«mt:Joshua 6:26» The curse is said to have fallen on Hiel of Bethel, who rebuilt it in Ahab's day at the cost of two sons.«mt:1 Kings 16:34»{ejJ} Elisha healed its bad water with salt.«mt:2 Kings 2:19»«mt:2 Kings 2:21»{ejJ}

[[picture 2]]

## Archaeology and Joshua

The mound has been excavated several times, extensively by J. Garstang in the 1930s and K. Kenyon in the 1950s. No fortification that can be assigned to the Canaanite city of Joshua's story has been found. Some scholars suggest that the mud-brick wall eroded away; others that the city reused an older wall; still others that the story arose to explain the older ruins.{ejJ}

## Later history

Hasmonean and Herodian palaces have been uncovered west of the old mound. Jericho was destroyed in the Jewish war of 66 to 70 CE, and in Byzantine times the town moved east to its present position.{ejJ}

## In the Gospels

As Jesus drew near Jericho a blind beggar sat by the road, and Jesus gave him his sight; and in the town he stayed with Zacchaeus, a chief tax collector who had climbed a sycamore fig to see him.«mt:Luke 18:35»«mt:Luke 18:42»«mt:Luke 18:43»«mt:Luke 19:1»«mt:Luke 19:2»«mt:Luke 19:4»«mt:Luke 19:5» His parable of the Samaritan who helped a man fallen among robbers is set on the road from Jerusalem down to Jericho.«mt:Luke 10:30»«mt:Luke 10:33»
"""
ejB=cite('Encyclopaedia Judaica (2007), "Ben-Hadad" (I. Gafni and H. L. Ginsberg)',EJ+'ben-hadad')
ben=f"""**Ben-hadad**, "son of Hadad," a god's name, is the name the Bible gives to two or perhaps three kings of Aram who ruled from Damascus. Aramaic inscriptions write it with the Aramaic word for "son" in place of the Hebrew.{ejB}

[[picture 1]]

## The ally of Asa

Ben-hadad son of Tabrimmon was paid by King Asa of Judah, with silver and gold from the temple and palace treasuries, to break with Baasha of Israel; he struck Ijon, Dan and the whole land of Naphtali.«mt:1 Kings 15:18»«mt:1 Kings 15:19»«mt:1 Kings 15:20»

## The opponent of Ahab

A Ben-hadad with thirty-two kings besieged Samaria.«mt:1 Kings 20:1» He was routed and escaped on horseback. Beaten again later, he fled into Aphek, and his servants went out in sackcloth to beg for his life. Ahab called him "my brother," made a covenant with him in return for cities and trading streets in Damascus, and let him go.«mt:1 Kings 20:20»«mt:1 Kings 20:30»«mt:1 Kings 20:31»«mt:1 Kings 20:32»«mt:1 Kings 20:34»{ejB}

[[picture 2]]

## Death

When Ben-hadad lay sick he sent Hazael to ask Elisha whether he would recover. The day after Hazael returned, a wet cloth was spread over the king's face, he died, and Hazael reigned in his place.«mt:2 Kings 8:7»«mt:2 Kings 8:8»«mt:2 Kings 8:14»«mt:2 Kings 8:15»

## Son of Hazael

Hazael's son, also called Ben-hadad, saw the Assyrians besiege Damascus and exact a heavy tribute, a setback that let Israel throw off Aramean rule.{ejB}

## How many kings?

Scholars disagree over whether the opponent of Ahab was the same man as the ally of Asa or a successor. Assyrian inscriptions call the king of Damascus who led a coalition against them at Qarqar in 853 BCE Adad-idri, or Hadadezer, perhaps his personal name. H. L. Ginsberg argued that some of the stories set in Ahab's reign belong to later kings of Israel.{ejB}
"""
isbe=cite('International Standard Bible Encyclopedia (1915), "Joanna" (C. M. Kerr)','https://www.biblestudytools.com/encyclopedias/isbe/joanna.html')
joa=f"""**Joanna** was a follower of Jesus, the wife of Chuza, who was steward to Herod.«mt:Luke 8:3»

[[picture 1]]

## Supporter of Jesus

As Jesus went through towns and villages with the Twelve, there were with him women who had been healed of evil spirits and sicknesses. Luke names Mary Magdalene, Joanna and Susanna, and says that they and many others provided for the company out of their own means.«mt:Luke 8:1»«mt:Luke 8:2»«mt:Luke 8:3»

## At the tomb

The women who had come with Jesus from Galilee saw the tomb and how his body was laid, and prepared spices and perfumed oils.«mt:Luke 23:55»«mt:Luke 23:56» Joanna is named, with Mary Magdalene and Mary the mother of James, among those who came back from the tomb and told the apostles.«mt:Luke 24:9»«mt:Luke 24:10» The International Standard Bible Encyclopedia accordingly counts her among the women who went with him on his last journey from Galilee to Jerusalem and found the grave empty.{isbe}

[[picture 2]]
"""
ejH=cite('Encyclopaedia Judaica (2007), "Hamor" (E. Stern)',EJ+'hamor')
ham=f"""**Hamor** was a Hivite ruler at Shechem in the time of Jacob, and the father of a son named Shechem.«mt:Genesis 34:2»{ejH} The name means "ass," or donkey.{ejH}

[[picture 1]]

## Jacob's land

Jacob bought the plot where he had pitched his tent from the sons of Hamor.«mt:Genesis 33:19» There the bones of Joseph were later buried.«mt:Joshua 24:32»

## Dinah and the treaty

After his son violated Jacob's daughter Dinah, Hamor went to ask for her as the young man's wife and proposed that the two peoples intermarry and trade.«mt:Genesis 34:2»«mt:Genesis 34:6»«mt:Genesis 34:8»«mt:Genesis 34:9»«mt:Genesis 34:10» At the city gate he and his son persuaded the men to be circumcised, as Jacob's sons required, pointing out that the newcomers' livestock and property would become theirs.«mt:Genesis 34:20»«mt:Genesis 34:22»«mt:Genesis 34:23»«mt:Genesis 34:24»

[[picture 2]]

## Death

On the third day Simeon and Levi attacked the city, killed every male, Hamor and his son among them, and took Dinah away. Jacob rebuked them for making him hated by the people of the land.«mt:Genesis 34:25»«mt:Genesis 34:26»«mt:Genesis 34:30»

## The men of Hamor

The Shechemites of the period of the judges are called "men of Hamor." W. F. Albright proposed that the phrase meant "allies," since in texts from Mari "to kill an ass" means to make an alliance.{ejH}
"""
ejT=cite('Encyclopaedia Judaica (2007), "Bethuel"',EJ+'bethuel')
bet=f"""**Bethuel** was a nephew of Abraham, the son of Nahor and Milcah, and the father of Rebekah and Laban.«mt:Genesis 22:22»«mt:Genesis 22:23»«mt:Genesis 28:5»

[[picture 1]]

## Family

He is the last listed of the eight sons Milcah bore to Nahor.«mt:Genesis 22:21»«mt:Genesis 22:22» Genesis calls him "the Aramean" of Paddan-aram.«mt:Genesis 25:20» The name is explained as "house of God" or "man of God."{ejT}

## Rebekah's marriage

When Abraham's servant came seeking a wife for Isaac, Rebekah ran to tell her mother's household, and it was her brother Laban who went out to meet him.«mt:Genesis 24:28»«mt:Genesis 24:29» Laban and Bethuel answered together that the matter had come from Jehovah and that Rebekah might go.«mt:Genesis 24:50»«mt:Genesis 24:51» Afterwards only her brother and mother are heard asking for a delay.«mt:Genesis 24:55»

[[picture 2]]

The Encyclopaedia Judaica suggests that Bethuel was no longer alive, so that Laban acted as head of the family, and that the mention of Bethuel in the answer may be a later addition.{ejT}

## In Jewish tradition

The Midrash explains his disappearance by a sudden death during the negotiations; in one telling he tried to poison the servant and ate the poisoned dish himself after an angel switched them.{ejT}
"""
pub([
("jer","Jericho","City of the Jordan Valley",jer,[("Tell es-Sultan","The mound of Tell es-Sultan."),("Tissot taking of Jericho","The fall of the walls of Jericho.")]),
("ben","Ben-hadad (kings of Aram)","Royal name at Damascus",ben,[("Ben-hadad Ahab painting engraving","Ben-hadad before Ahab."),("Kurkh monolith Shalmaneser","A monument of Shalmaneser III of Assyria.")]),
("joa","Joanna (follower of Jesus)","Wife of Herod's steward",joa,[("Myrrhbearers women at the tomb icon","The women at the tomb."),("Saint Joanna myrrhbearer","A myrrh-bearing woman.")]),
("ham","Hamor","Hivite ruler of Shechem",ham,[("Tell Balata","Ruins at Tell Balata."),("Tissot Simeon and Levi Shechem","The attack on Shechem.")]),
("bet","Bethuel","Father of Rebekah",bet,[("Rebekah at the well painting","Rebekah at the well."),("Eliezer and Rebekah leaving her family painting","Rebekah and Abraham's servant.")]),
])
