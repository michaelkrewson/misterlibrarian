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

R4=P('Ruth',4); M=P("Matthew",1); J4=P("Judges",4)
ejB=cite('Encyclopaedia Judaica (2007), "Boaz" (N. M. Sarna)',EJ+'boaz')
ejBa=cite('Encyclopaedia Judaica (2007), "Boaz," section "In the Aggadah"',EJ+'boaz')
boa=f"""**Boaz** was a landowner of Bethlehem who married Ruth. Through their son Obed he was an ancestor of King David.«mt:Ruth 2:1»«mt:Ruth 4:13»«mt:Ruth 4:21»{ejB}

[[picture 1]]

## In the fields

A kinsman of Naomi's husband, he told Ruth to stay close to his young women, ordered his young men not to touch her, and had them leave grain for her to gather. He had heard what she had done for her mother-in-law.«mt:Ruth 2:1»«mt:Ruth 2:8»«mt:Ruth 2:9»«mt:Ruth 2:11»«mt:Ruth 2:16»

## Redeemer

When Ruth asked him to act as redeemer, he agreed, but said that there was a redeemer nearer than he.«mt:Ruth 3:9»«mt:Ruth 3:12» That man declined, for fear of ruining his own inheritance.{R4} Later, before the elders, he declared that he had bought all that had belonged to Elimelech and his sons and had taken Ruth as wife, so that the name of the dead should not be cut off.«mt:Ruth 4:9»«mt:Ruth 4:10»

## Later mentions

Matthew's genealogy names Rahab as the mother of Boaz.{M} One of the two pillars at the porch of the temple was also called Boaz.«mt:1 Kings 7:21»

## In Jewish tradition

The aggadah makes him a prince of Israel and head of the court at Bethlehem, and some identify him with the judge Ibzan. It also credits him with the custom of using the divine name in greeting.{ejBa}
"""
ejJ=cite('Encyclopaedia Judaica (2007), "Jethro" (N. M. Sarna and S. D. Sperling)',EJ+'jethro')
jet=f"""**Jethro**, priest of Midian, was the father-in-law of Moses.«mt:Exodus 3:1»«mt:Exodus 18:1»

[[picture 1]]

## Moses in Midian

The priest of Midian had seven daughters. After Moses defended them from shepherds at a well, their father had him called in and gave him his daughter Zipporah. In that account the father is called Reuel.«mt:Exodus 2:15»«mt:Exodus 2:16»«mt:Exodus 2:17»«mt:Exodus 2:20»«mt:Exodus 2:18»«mt:Exodus 2:21» Moses tended Jethro's flock, and asked his leave before returning to Egypt.«mt:Exodus 3:1»«mt:Exodus 4:18»

## At the mountain

After the exodus Jethro came to Moses at the mountain of God.«mt:Exodus 18:5» There he blessed Jehovah, declared him "greater than all gods," and offered sacrifices, and Aaron and the elders ate with him.«mt:Exodus 18:10»«mt:Exodus 18:11»«mt:Exodus 18:12» Seeing Moses sit alone to judge the people from morning until evening, he advised him to appoint able men over thousands, hundreds, fifties and tens, keeping only the great matters. Moses did as he said.«mt:Exodus 18:14»«mt:Exodus 18:17»«mt:Exodus 18:21»«mt:Exodus 18:22»«mt:Exodus 18:24»

## Several names

Numbers speaks of Hobab son of Reuel, and Judges calls Hobab the father-in-law of Moses.«mt:Numbers 10:29»{J4} Proposals include different literary sources, the identity of Jethro with Reuel, and W. F. Albright's view that Reuel was a clan name and Hobab a son-in-law. The Encyclopaedia Judaica thinks it probably wisest to assume that different traditions have been combined.{ejJ}

## The Midianite hypothesis

Some scholars have proposed that the Hebrews learned of Jehovah from the Midianites, pointing to Jethro's priesthood and sacrifices. His actual role cannot be determined, since nothing is known of the religion of Midian.{ejJ}
"""
nc=cite('New Catholic Encyclopedia, "John, Apostle, St." (R. E. Brown and F. J. Moloney)',EJ+'john-apostle-st')
bel=f"""**The disciple whom Jesus loved**, often called the Beloved Disciple, is an unnamed follower of Jesus in the Gospel of John.«mt:John 13:23»

[[picture 1]]

## Appearances

At the last supper he reclined close beside Jesus.«mt:John 13:23» At the cross Jesus entrusted his mother to him, and from that hour he took her into his own home.«mt:John 19:26»«mt:John 19:27» Told by Mary Magdalene that the Lord had been taken from the tomb, he ran with Peter to the tomb, arrived first, and on entering "saw and believed."«mt:John 20:1»«mt:John 20:2»«mt:John 20:4»«mt:John 20:8» When Jesus stood on the beach unrecognised and the disciples made a great catch, it was this disciple who told Peter, "It is the Lord!"«mt:John 21:4»«mt:John 21:6»«mt:John 21:7»

## Witness and author

The last chapter corrects a saying that this disciple would not die, and states that he is the one "who testifies about these things and who wrote these things."«mt:John 21:23»«mt:John 21:24»

## Identity

Tradition has identified him with the apostle John, son of Zebedee. Irenaeus, late in the second century, was the first to link that John with the Gospel. Brown and Moloney, in the New Catholic Encyclopedia, judge the identification speculative at best. They think it more likely that a former disciple of John the Baptist was the founding figure of a "Johannine community" and the "author" of the Gospel, the quotation marks being theirs.{nc}

## About the sources

The reference work cited here is Catholic.
"""
jeP=cite('The Jewish Encyclopedia (1906), "Pharaoh" (E. G. Hirsch and L. H. Gray)',JE+'12086-pharaoh')
ejF=cite('Encyclopaedia Judaica (2007), "Pharaoh" (A. R. Schulman)',EJ+'pharaoh')
pha=f"""The **Pharaoh of Abraham** is the unnamed king of Egypt who, in Genesis, took Sarai into his house.«mt:Genesis 12:15»

[[picture 1]]

## The account

When Abram entered Egypt, Pharaoh's officials praised Sarai's beauty to the king, and she was taken into his house. Abram was treated well for her sake and acquired flocks, herds and servants.«mt:Genesis 12:14»«mt:Genesis 12:15»«mt:Genesis 12:16» Jehovah then struck Pharaoh and his household with plagues. The king summoned Abram, asked why he had not said that she was his wife, and ordered, "Take her and go!" His men sent them away with all they had.«mt:Genesis 12:17»«mt:Genesis 12:18»«mt:Genesis 12:19»«mt:Genesis 12:20»

## The title

"Pharaoh" comes from an Egyptian expression for "great house," which first meant the royal palace and only later came to designate the king.{ejF}

## Identification

The Jewish Encyclopedia observes that Abram's date lies long before the period when the word was commonly used for the king, so that the narrative is not free from difficulty on this point, and that it gives too little information to identify the ruler with any king known from other sources.{jeP}
"""
ejP=cite('Encyclopaedia Judaica (2007), "Plagues of Egypt" (M. Greenberg)',EJ+'plagues-egypt')
god=f"""The **gods of Egypt** are named in the book of Exodus as objects of judgment: "against all the gods of Egypt I will execute judgments."«mt:Exodus 12:12»

[[picture 1]]

## In the exodus story

The words belong to the announcement of the death of the firstborn.«mt:Exodus 12:12»«mt:Exodus 12:29» Numbers looks back on it: as the Egyptians buried their firstborn, Jehovah had executed judgments on their gods as well.«mt:Numbers 33:4» Jethro afterwards declared Jehovah "greater than all gods."«mt:Exodus 18:11»

## The contest

The plagues answer Pharaoh's question, "Who is Jehovah?" Their stated aim is that the Egyptians should know who Jehovah is.«mt:Exodus 5:2»«mt:Exodus 7:5» Egypt's magicians compete at first, but at the third plague they confess, "This is the finger of God."«mt:Exodus 8:19»{ejP}

## The plagues and particular deities

Some modern writers have read the plagues as humiliations of particular deities, looking for deities such as Hapi, the Nile god, a frog-headed goddess, or the sun god Re. The idea has an ancient starting point: Philo and the Midrash understood the plague of blood as an attack on the deified Nile. Moshe Greenberg, in the Encyclopaedia Judaica, nevertheless finds no hint of such a design in the biblical narrative, and notes that most of the plagues can be linked with local or seasonal events in Egypt.{ejP}
"""
E=[
("boaz","Boaz","Husband of Ruth and ancestor of David",boa,[("Julius Schnorr Ruth in Boaz's field","Ruth gleaning in the field of Boaz.")]),
("jethro","Jethro","Priest of Midian and father-in-law of Moses",jet,[("Tissot Moses defends the daughters of Jethro","Moses defends the daughters of the priest of Midian at the well, by James Tissot.")]),
("beloved","Disciple whom Jesus loved","The unnamed disciple of John's Gospel",bel,[("Peter and John running to the tomb Burnand","Peter and the other disciple run to the tomb, painted by Eugène Burnand.")]),
("pharaohab","Pharaoh of Abraham","The king who took Sarai into his house",pha,[("Abraham Sarah and Pharaoh","Abram, Sarai and Pharaoh, as an artist pictured them.")]),
("godsegypt","Gods of Egypt (in Exodus)","The deities on whom judgment is announced",god,[("Egyptian gods temple relief","Egyptian deities on a temple relief.")]),
]
pub(E)
