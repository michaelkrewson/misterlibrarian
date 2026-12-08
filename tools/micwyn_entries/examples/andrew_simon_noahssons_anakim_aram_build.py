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

# Andrew
nce=cite('New Catholic Encyclopedia, "Andrew, Apostle, St." (C. McMahon)',EJ+'andrew-apostle-st')
jeAn=cite('The Jewish Encyclopedia (1906), "Andrew" (J. Jacobs)',JE+'1507-andrew')
andrew=f"""**Andrew** was one of the twelve apostles of Jesus, a fisherman and the brother of Simon Peter.«mt:Matthew 10:2» His name is Greek, though Jews of the time also used it.{nce}

[[picture 1]]

## The call

In Mark and Matthew, Jesus sees Simon and Andrew casting a net into the Sea of Galilee and says, "Come after me, and I will make you fishers of men." They leave their nets at once.«mt:Matthew 4:18»«mt:Matthew 4:19»«mt:Matthew 4:20»{P('Mark',1)}

The Gospel of John tells it differently. There Andrew is first a disciple of John the Baptist, hears him call Jesus "the Lamb of God," follows Jesus, and then finds his brother with the news "We have found the Messiah."{P('John',1)} Because he comes to Jesus before Peter, he came to be called the "first called".{nce} John also says that Andrew and Peter came from the town of Bethsaida.{P('John',1)}

## In the Gospels

Andrew is listed among the Twelve,«mt:Luke 6:14»{P('Acts',1)} and he is with Peter, James and John when they ask Jesus privately about the destruction of the temple.«mt:Mark 13:3» In John he points out the boy with five barley loaves and two fish,«mt:John 6:8»«mt:John 6:9» and with Philip he brings to Jesus the request of some Greeks who wished to see him.«mt:John 12:20»«mt:John 12:22» Acts does not mention him again after its list of the apostles.{nce}

## Later traditions

The late second-century *Acts of Andrew*, which survives only partly, shows him as a missionary and tells of his death by crucifixion. Early writers placed his preaching in Scythia, by the Black Sea, or in Greece and Asia Minor. Constantinople later drew on these stories to claim an apostle as its founder.{nce} Tradition puts his martyrdom at Patras in Greece and says that an arm of his was carried to Scotland.{jeAn}

[[picture 2]]

From the Middle Ages he has been shown with an X-shaped cross, the saltire. He is a patron of Scotland and of Russia, and his feast is 30 November.{nce}
"""
# Simon of Cyrene
jeC=cite('The Jewish Encyclopedia (1906), "Cyrene" (R. Gottheil and S. Krauss)',JE+'4826-cyrene')
ceB=cite('The Catholic Encyclopedia (1907), "Basilides"',NA+'02326a.htm')
simon=f"""**Simon of Cyrene** was the man whom Roman soldiers forced to carry the cross of Jesus to the place of execution.«mt:Matthew 27:32»

[[picture 1]]

## In the Gospels

Matthew, Mark and Luke tell of him, each in a single verse. Mark's account is the fullest: "they press into service a certain passer-by, Simon of Cyrene, coming in from the field, the father of Alexander and Rufus, to carry his cross."«mt:Mark 15:21» Luke adds that the cross was laid on him "to carry behind Jesus."«mt:Luke 23:26»

## Cyrene

Cyrene was a large Greek city on the coast of Libya, west of Egypt. Jews had settled there under the Ptolemies, and several Cyrenian Jews are known by name, among them Jason, whose history lies behind the Second Book of Maccabees.{jeC} Acts speaks of Cyrenians in Jerusalem and, later, of men from Cyrene among those who first spoke to Greek-speakers at Antioch; one of the teachers of the church there was Lucius the Cyrenian.{jeC}«mt:Acts 11:20»«mt:Acts 13:1»

## Alexander and Rufus

Mark alone names Simon's sons. Paul's letter to the Romans greets a Rufus, "chosen in the Lord," and his mother.«mt:Romans 16:13» Whether he is Simon's son cannot be shown.

## A Gnostic version

In the second century the teacher Basilides, as early Christian writers report him, held that Christ did not suffer at all: Simon was given the likeness of Jesus and crucified by mistake in his place, while Jesus stood by and laughed.{ceB}
"""
# Shem, Ham and Japheth
ejS=cite('Encyclopaedia Judaica (2007), "Shem" (N. M. Sarna and others)',EJ+'shem')
ejH=cite('Encyclopaedia Judaica (2007), "Ham" (M. Wurmbrand and S. D. Sperling)',EJ+'ham-0')
ejJ=cite('Encyclopaedia Judaica (2007), "Japheth" (N. M. Sarna and others)',EJ+'japheth')
ejN=cite('Encyclopaedia Judaica (2007), "The Seventy Nations"',EJ+'nations-seventy')
shj=f"""**Shem, Ham and Japheth** were the three sons of Noah. They survived the flood with their father, and Genesis says that "from them the whole earth was peopled."«mt:Genesis 9:18»«mt:Genesis 9:19»

[[picture 1]]

## Noah's drunkenness

Noah planted a vineyard, drank and lay uncovered in his tent. Ham saw it and told his brothers; Shem and Japheth walked in backward with a cloak and covered their father without looking.«mt:Genesis 9:20»«mt:Genesis 9:22»«mt:Genesis 9:23» On waking, Noah cursed not Ham but Ham's son: "Cursed be Canaan; the lowest of servants he will be to his brothers."«mt:Genesis 9:25» He blessed Jehovah, "the God of Shem," and prayed that God would enlarge Japheth.«mt:Genesis 9:26»«mt:Genesis 9:27»

Why Canaan bears the curse is not explained.{ejH} Ancient Jewish interpreters proposed that Ham had done something worse than look, and the story was read as justifying Israel's possession of Canaan.{ejH}{ejS}

[[picture 2]]

## Their order

The three are always named Shem, Ham, Japheth. Yet the offence against Noah is called the work of "his youngest son,"«mt:Genesis 9:24» and so Ham appears to have been the youngest.{ejH} Rabbinic tradition disagreed about the others too, some holding that Japheth was the eldest.{ejJ}

## The table of nations

Genesis 10 arranges the peoples known to its writer as descendants of the three. Japheth's line includes peoples to the north and west, such as Gomer, Madai and Javan, usually identified with the Cimmerians, Medes and Ionians. Ham's includes Cush, Egypt (Mizraim), Put and Canaan. Shem's includes Elam, Asshur, Aram and the descendants of Eber, from whom Abraham comes.«mt:Genesis 10:2»«mt:Genesis 10:6»«mt:Genesis 10:21»«mt:Genesis 10:22»{ejN}

The grouping follows geography more than language or descent: the Canaanites, whose language was close to Hebrew, are placed with Ham, and the Elamites with Shem.{ejN}

## Later use

From Shem's name comes the word "Semitic."{ejS} From the fifteenth century the curse was invoked to justify the enslavement of black Africans, as the supposed descendants of Ham, and it served slaveholders in the Americas. Genesis contains no curse on Africans or on dark-skinned people.{cite('The Conversation (2024), "The Curse of Ham: how people of faith used a story in Genesis to justify slavery"','https://theconversation.com/the-curse-of-ham-how-people-of-faith-used-a-story-in-genesis-to-justify-slavery-225212')}
"""
# Anakim
jeA=cite('The Jewish Encyclopedia (1906), "Anakim" (C. H. Toy and K. Kohler)',JE+'1453-anakim')
ana=f"""The **Anakim**, or "sons of Anak," were a people of great height whom the Bible places in the hill country around Hebron before Israel's settlement.«mt:Deuteronomy 9:2»{jeA}

[[picture 1]]

## The scouts' report

When Moses' scouts reached Hebron they found there Ahiman, Sheshai and Talmai, "the offspring of the Anak."«mt:Numbers 13:22» The scouts who argued against invasion added: "there we saw the Nephilim — the sons of Anak, who come from the Nephilim — and in our own eyes we were like grasshoppers."«mt:Numbers 13:33» The clause joining them to the Nephilim is missing from the Greek translation, and the Jewish Encyclopedia judged it a late addition.{jeA}

## A byword for size

Deuteronomy uses them as a measure: other peoples were "great and many and tall as the Anakim,"«mt:Deuteronomy 2:10» and Israel had heard it said, "Who can take his stand before the sons of Anak?"«mt:Deuteronomy 9:2» It counts them among the Rephaim.«mt:Deuteronomy 2:11»

## Their defeat

The accounts of the conquest differ in who defeated them. Joshua is said to have cut them off from Hebron, Debir, Anab and the hill country, leaving some only in Gaza, Gath and Ashdod.«mt:Joshua 11:21»«mt:Joshua 11:22» Elsewhere it is Caleb who drives the three sons of Anak out of Hebron,«mt:Joshua 15:14» and Judges credits the victory over them to Judah.{P('Judges',1)} Hebron's older name, Kiriath-arba, is explained by Arba, "the greatest man among the Anakim."«mt:Joshua 14:15»

## The name

The Hebrew word ''anaq'' means a neck or necklace, and the name has been taken to mean "long-necked" or "necklace-wearers"; it may not be Semitic at all. To the Jewish Encyclopedia the three clan names looked Aramaic. Nothing certain is known of the people outside the Bible, as far as the Jewish Encyclopedia could say in 1906.{jeA}

## In legend

Rabbinic stories made the Anakim so tall that they seemed to reach the sun. In one, a daughter of Anak throws away a pomegranate rind without noticing that the twelve scouts are hiding inside it.{jeA}
""".replace("''anaq''","*anaq*")
# Aram
ejAr=cite('Encyclopaedia Judaica (2007), "Aram, Arameans" (A. Malamat)',EJ+'aram-arameans')
nceAr=cite('New Catholic Encyclopedia, "Aramaeans"',EJ+'aramaeans')
aram=f"""**Aram** is the biblical name for the Arameans and their lands, in what is now Syria and upper Mesopotamia. The Arameans were a group of West Semitic tribes who never formed a single empire but lived in many small states.{ejAr}{nceAr} Greek writers called the region Syria.«src:The Jewish Encyclopedia (1906), "Aram"|{JE}1698-aram»

[[picture 1]]

## In Genesis

Genesis makes Aram a son of Shem;«mt:Genesis 10:22» another genealogy has an Aram who is a grandson of Abraham's brother Nahor.«mt:Genesis 22:21» The patriarchs are presented as the Arameans' kin. Rebekah and her brother Laban belong to an Aramean family,«mt:Genesis 25:20» and the Israelite bringing first fruits was to say, "A wandering Aramean was my father."«mt:Deuteronomy 26:5»

## History

The first certain mention of the Arameans outside the Bible comes from the Assyrian king Tiglath-pileser I, who fought them along the Euphrates about 1113 BCE. The Encyclopaedia Judaica therefore regards the Arameans of the patriarchal stories as an anachronism.{ejAr}

## Aram and Israel

David defeated Hadadezer of Zobah and the Arameans of Damascus who came to help him.«mt:2 Samuel 8:5»«mt:2 Samuel 8:6» In Solomon's time Rezon seized Damascus,«mt:1 Kings 11:23»«mt:1 Kings 11:24» which became the chief Aramean power facing Israel; in the Bible "Aram" often means that kingdom.{nceAr} King Asa of Judah paid Ben-hadad of Damascus to attack Israel,«mt:1 Kings 15:18»«mt:1 Kings 15:19» a king of the same name, Ben-hadad, besieged Samaria,«mt:1 Kings 20:1» and Naaman, whom Elisha cured, commanded the Aramean army.«mt:2 Kings 5:1» Hazael took the throne of Damascus after the death of Ben-hadad.«mt:2 Kings 8:15» In the days of Ahaz, Rezin of Aram joined Israel in an attack on Jerusalem.«mt:Isaiah 7:1»

[[picture 2]]

Tiglath-pileser III of Assyria brought the independent Aramean kingdoms to an end in the later eighth century BCE.{ejAr}

## Religion and language

Their chief god in Syria was the storm god Hadad, whose name appears in the royal name Ben-hadad, and they also took up the cults of the lands where they settled.{ejAr} Their lasting legacy was their language. Aramaic, with its convenient script, spread through trade, deportations and imperial administration,{ejAr} and was widely used for international communication until Greek overtook it.{nceAr} Parts of Daniel and Ezra are written in it.«src:The Jewish Encyclopedia (1906), "Aram"|{JE}1698-aram»
"""
pub([
("andrew","Andrew (apostle)","The fisherman brother of Simon Peter, one of the Twelve",andrew,[("Caravaggio Calling of Saints Peter and Andrew","Caravaggio, The Calling of Saints Peter and Andrew."),("Martyrdom of Saint Andrew painting Ribera","The martyrdom of Saint Andrew.")]),
("simon","Simon of Cyrene","The passer-by made to carry the cross of Jesus",simon,[("Titian Christ carrying the cross Simon of Cyrene","Simon of Cyrene helps with the cross.")]),
("shj","Shem, Ham and Japheth","The three sons of Noah and the peoples traced to them",shj,[("Noah curses Canaan Dore","Gustave Doré, Noah cursing Canaan."),("Sacrifice of Noah painting","Noah and his family offering sacrifice after the flood.")]),
("ana","Anakim","The tall people of Hebron in the stories of the conquest",ana,[("Tissot grapes of Canaan spies","The scouts return from Canaan with a cluster of grapes.")]),
("aram","Aram (the Arameans)","The Syrian peoples and kingdoms, and the home of Aramaic",aram,[("Neirab stele Louvre","A funerary stele with an Aramaic inscription from Neirab, Syria."),("Hazael ivory Arslan Tash king","An Aramean-period ivory.")]),
])
