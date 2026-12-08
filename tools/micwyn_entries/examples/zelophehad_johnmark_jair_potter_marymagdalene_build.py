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

# Zelophehad
ejZ=cite('Encyclopaedia Judaica (2007), "Zelophehad"',EJ+'zelophehad')
jeZ=cite('The Jewish Encyclopedia (1906), "Zelophehad" (J. Jacobs and M. Seligsohn)',JE+'15234-zelophehad')
zel=f"""**Zelophehad** was a man of the tribe of Manasseh who died in the wilderness leaving five daughters and no son. Their claim to his share of the land produced a new rule of inheritance in Israel.«mt:Numbers 26:33»{ejZ}

[[picture 1]]

## The daughters' petition

Mahlah, Noah, Hoglah, Milcah and Tirzah came before Moses, Eleazar the priest, the chieftains and the whole congregation.«mt:Numbers 27:1»«mt:Numbers 27:2» Their father, they said, had not joined Korah's rebellion but "died in his own sin," and they asked: "Why should the name of our father be subtracted from the midst of his clan, because he has no son?"«mt:Numbers 27:3»«mt:Numbers 27:4» Moses brought the case before Jehovah, and the answer was that the daughters "speak rightly."«mt:Numbers 27:5»«mt:Numbers 27:7» The ruling was made general: if a man dies without a son, his inheritance passes to his daughter.«mt:Numbers 27:8»

## The condition

The heads of their clan then objected«mt:Numbers 36:1» that if the women married outside the tribe, the land would go with them.«mt:Numbers 36:3» They were therefore told to marry whom they liked, but only within their father's tribe.«mt:Numbers 36:6» All five married cousins.«mt:Numbers 36:11»{ejZ} Under Joshua they came to claim what had been promised and received their holding.«mt:Joshua 17:4»

## Names on the land

Two of the names, Noah and Hoglah, appear in the ostraca found at Samaria as names of districts in Manasseh.{ejZ}

[[picture 2]]

## In rabbinic tradition

The rabbis praised the sisters for their wisdom in choosing when and how to argue their case.{ejZ} They also asked what Zelophehad's "own sin" had been: Rabbi Akiva identified him with the man stoned for gathering wood on the Sabbath, while another teacher put him among those who tried to invade Canaan against orders.{jeZ}
"""
# John Mark
nceM=cite('New Catholic Encyclopedia, "Mark, Evangelist, St." (C. P. Ceroke)',EJ+'mark-evangelist-st')
ceM=cite('The Catholic Encyclopedia (1910), "Gospel of Saint Mark"',NA+'09674b.htm')
mark=f"""**John Mark**, often simply Mark, was an early Christian of Jerusalem who travelled with Barnabas and Paul. Church tradition identifies him as the author of the Gospel of Mark.{nceM}

[[picture 1]]

## Jerusalem and Antioch

His mother Mary had a house in Jerusalem where many were gathered praying when Peter, freed from prison, knocked at the door.«mt:Acts 12:12»«mt:Acts 12:13» Barnabas, who was his cousin,«mt:Colossians 4:10» and Saul took him with them when they returned to Antioch.«mt:Acts 12:25»

## The quarrel

He set out with them as an attendant on their first missionary journey, but at Perga in Pamphylia he left and returned to Jerusalem.{P('Acts',13)} Acts gives no reason. When a second journey was planned, Barnabas wished to take him, but Paul refused to take a man "who had deserted them." The disagreement was so sharp that the two parted, and Barnabas sailed with Mark to Cyprus.«mt:Acts 15:37»«mt:Acts 15:38»«mt:Acts 15:39»

## Later years

Paul's later letters show the breach healed. Mark sends greetings as one of his fellow workers,{P('Philemon',1)} and Timothy is told to bring him, "for he is useful to me for ministry."«mt:2 Timothy 4:11» The first letter of Peter calls him "Mark my son."«mt:1 Peter 5:13»

## The Gospel

Papias, writing not later than about 130, passed on an elder's statement that Mark had been Peter's interpreter and wrote down accurately, though not in order, what he remembered of Peter's teaching about Jesus. Irenaeus and Clement of Alexandria give similar accounts.{ceM} The New Catholic Encyclopedia sees no reason to doubt that the man Papias meant is the John Mark of the New Testament.{nceM}

## Legend and art

Later legend made him bishop of Alexandria and a martyr there. In art he is accompanied by a winged lion. His feast is 25 April.{nceM}

[[picture 2]]

## About the sources

The two reference works cited here are Catholic, and their judgment on the Gospel's authorship reflects that tradition.
"""
# Jair
ejJ=cite('Encyclopaedia Judaica (2007), "Jair" (Y. M. Grintz and S. D. Sperling)',EJ+'jair')
jeJ=cite('The Jewish Encyclopedia (1906), "Jair" (E. G. Hirsch and M. Seligsohn)',JE+'8504-jair')
jair=f"""**Jair** is the name of two figures associated with settlements of the same name east of the Jordan, the Havvoth-jair or "villages of Jair": a clan leader of Manasseh in the time of Moses, and a later judge of Israel.{ejJ}

[[picture 1]]

## Jair son of Manasseh

Numbers says that Jair son of Manasseh captured a group of tent-villages and named them Havvoth-jair.«mt:Numbers 32:41» Deuteronomy says that he took the whole region of Argob in Bashan, as far as the border of the Geshurites and the Maacathites.«mt:Deuteronomy 3:14» Joshua counts sixty towns,«mt:Joshua 13:30» and under Solomon the district, with its "sixty great cities, with wall and bronze bar," belonged to one of the king's officers.«mt:1 Kings 4:13»

Chronicles gives a different pedigree. There Jair is a grandson of Hezron of Judah through Hezron's marriage to a daughter of Machir of Manasseh, he is counted with Manasseh, the towns number twenty-three, and the settlement appears to be peaceful.{ejJ}

## Jair the Gileadite

The second Jair judged Israel for twenty-two years, in the generation before Jephthah. He had thirty sons who rode thirty young donkeys and held thirty towns, also called Havvoth-jair, and he was buried at Kamon.«mt:Judges 10:3»«mt:Judges 10:4»«mt:Judges 10:5»{ejJ}

## One or two?

The Jewish Encyclopedia judged that the two are probably the same man.{jeJ} The Encyclopaedia Judaica treats them separately, while allowing that the two sets of towns are somehow connected.{ejJ}

## The meaning of the name

The name means "he gives light."{jeJ} The word ''havvot'' has been compared with Ugaritic and Arabic words for a stockade or a circle of tents.{ejJ}
""".replace("''havvot''","*havvot*")
# Potter
jeP=cite('The Jewish Encyclopedia (1906), "Pottery" (E. G. Hirsch, W. Nowack and F. J. Bliss)',JE+'12319-pottery')
ejP=cite('Encyclopaedia Judaica (2007), "Pottery"',EJ+'pottery')
pot=f"""The **potter** made the everyday vessels of the ancient world out of clay. In the Bible the craft supplies an image for God's power over people and nations.«mt:Jeremiah 18:6»

[[picture 1]]

## The work

The potter's clay was kneaded by treading it with the feet.{jeP} It was shaped on a wheel made of two stone discs, one above the other, the upper one turning on a pivot in the lower.{ejP}{jeP} Jeremiah, visiting a potter's house, found him working "at the two stones."«mt:Jeremiah 18:3» The same Hebrew word is used of birthing stones, where the king of Egypt tells the Hebrew midwives to look on "the two stones" as Hebrew women give birth.{P('Exodus',1)}

A shaped pot was left to dry, given its handles and decoration, dried again and then fired, first in open pits and later in kilns, at temperatures of about 450 to 950 degrees Celsius.{ejP}

[[picture 2]]

## In Israel

The Jewish Encyclopedia held that the Israelites learned pottery from the Canaanites after settling, since breakable wares do not suit nomads, and that the craft developed chiefly under the later kings.{jeP}

## The potter as image

Genesis describes God as having "formed the human from the dust of the ground,"«mt:Genesis 2:7» using the verb for a potter's shaping of clay.{P('Genesis',2)} Jeremiah watched a vessel spoil in the potter's hand and be made into another, and heard: "as the clay in the potter's hand, so are you in my hand, house of Israel."«mt:Jeremiah 18:4»«mt:Jeremiah 18:6» In a second sign he broke a potter's flask to show a ruin that could not be mended.«mt:Jeremiah 19:10»«mt:Jeremiah 19:11» Paul used the same picture, asking whether the potter has no authority to make from one lump one vessel for honour and another for dishonour.«mt:Romans 9:21»

## Pottery and archaeology

Pottery is one of the chief tools of the archaeologist: it was used for everything, and although pots break easily, the sherds survive.{ejP}
"""
# Mary Magdalene
nceMM=cite('New Catholic Encyclopedia, "Mary Magdalene, St." (J. E. Fallon)',EJ+'mary-magdalene-st')
mm=f"""**Mary Magdalene** was a follower of Jesus from Magdala, on the western shore of the Sea of Galilee. The Gospels make her a witness of his death and burial and among the first witnesses of the resurrection.{nceMM}

[[picture 1]]

## In Galilee

Luke introduces her as one from whom seven demons had gone out, and names her among the women who supported Jesus and his companions from their own means.«mt:Luke 8:2»«mt:Luke 8:3» The New Catholic Encyclopedia takes the expression about demons to describe a severe illness, probably, rather than a sinful state.{nceMM}

## The crucifixion and the tomb

She watched the crucifixion with other women«mt:Mark 15:40» and saw where Jesus was laid.«mt:Mark 15:47» John places her by the cross itself with Jesus' mother.«mt:John 19:25» When the Sabbath was over she and others bought spices to anoint the body.«mt:Mark 16:1»

In John she goes alone, while it is still dark, and finds the stone taken away.«mt:John 20:1» Jesus calls her by name, she recognises him, and he sends her to his brothers. She announces to the disciples, "I have seen the Lord!"«mt:John 20:16»«mt:John 20:17»«mt:John 20:18» Matthew also has the risen Jesus meet her and the other Mary.«mt:Matthew 28:9» The longer ending of Mark, a later addition to that Gospel, says that he appeared to her first.«mt:Mark 16:9»

[[picture 2]]

## The penitent

Immediately before introducing her, Luke tells of an unnamed "sinner" who anointed Jesus' feet.«mt:Luke 7:37»«mt:Luke 7:38» Pope Gregory the Great identified that woman, and also Mary of Bethany, with Mary Magdalene, and the Western church generally followed him; the Greek churches kept the three apart. The New Catholic Encyclopedia says the identification is without adequate justification.{nceMM} Because of it, much Western art shows her as a weeping penitent.{nceMM}

## Legend and feast

A late legend carried her to southern France in a boat without oars. Her feast is 22 July.{nceMM}

## About the sources

The reference work cited in this entry is Catholic.
"""
pub([
("zel","Zelophehad","The man whose five daughters won the right to inherit",zel,[("daughters of Zelophehad","The daughters of Zelophehad before Moses."),("Samaria ostraca","Drawings of inscribed sherds found at Samaria.")]),
("jmk","John Mark","Companion of Barnabas and Paul, traditionally the evangelist",mark,[("Saint Mark evangelist painting lion","Saint Mark with his lion."),("Liberation of Saint Peter painting","Peter freed from prison, before he went to Mark's mother's house.")]),
("jair","Jair (Bible)","A clan leader of Manasseh and a judge of Israel, and their villages",jair,[("Yarmouk River valley","The Yarmuk valley, south of the district the Bible gives to Jair.")]),
("pot","Potter (in the Bible)","The craft of clay and wheel, and the image it gave the prophets",pot,[("Potter at work","Hands shaping clay on a potter's wheel."),("Judean pillar jar Iron Age","Pottery of the Iron Age from Judah.")]),
("mm","Mary Magdalene","Follower of Jesus and witness of the resurrection",mm,[("Noli me tangere Christ as gardener Mary Magdalene","Mary Magdalene and the risen Jesus."),("Georges de La Tour Magdalene with the smoking flame","Georges de La Tour, The Magdalen with the Smoking Flame.")]),
])
