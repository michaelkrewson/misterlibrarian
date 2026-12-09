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

ejJ=cite('Encyclopaedia Judaica, "Jordan" (A. J. Brawer and M. Avi-Yonah)',EJ+'jordan')
ejH=cite('Encyclopaedia Judaica, "Hermon, Mount" (M. Avi-Yonah and E. Orni)',EJ+'hermon-mount')
ejG=cite('Encyclopaedia Judaica, "Gerizim, Mount" (Y. M. Grintz)',EJ+'gerizim-mount')
ejGx=cite('Encyclopaedia Judaica, "Gerizim, Mount", section "Later Findings" (S. Gibson)',EJ+'gerizim-mount')
isE=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Ebal, Mount" (W. Ewing)','https://www.internationalstandardbible.com/E/ebal-mount.html')
isB=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Baal-berith"','https://www.internationalstandardbible.com/B/baal-berith.html')

jor=f"""**The Jordan** is a river that flows south from the Anti-Lebanon mountains through the Sea of Galilee to the Dead Sea.{ejJ}

[[picture 1]]

## Course

Three headstreams, fed mainly by the precipitation on Mount Hermon and by many springs, unite into a single river. Measured directly the river covers about 205 km, but its windings below the Sea of Galilee lengthen it to about 300 km. Its largest tributary is the Yarmuk. It is not navigable.{ejJ}

## The name

The majority view connects the name with a Semitic root meaning to descend, or with an Arabic word for coming to water to drink.{ejJ}

## In the Bible

The Israelites crossed it opposite Jericho, the waters standing while the priests bearing the ark stood on dry ground.«mt:Joshua 3:16»«mt:Joshua 3:17» Naaman washed in it seven times and was cleansed.«mt:2 Kings 5:10»«mt:2 Kings 5:14»{ejJ} John baptized people in the river, and Jesus came there to be baptized by him.«mt:Matthew 3:6»«mt:Matthew 3:13»

## Barrier and boundary

Holding its fords could cut off a retreating army or stop an attack, and the river served as a boundary between kingdoms and later between tribes.{ejJ} The Encyclopaedia Judaica notes that earthquakes have blocked its flow several times in history, as in 1927, when it stopped for more than twenty hours.{ejJ}
"""

her=f"""**Mount Hermon** is a mountain at the southern end of the Anti-Lebanon range, with its highest peak at 2,814 m.{ejH}

[[picture 1]]

## The mountain

Its summit can be seen from more than 100 km away and is covered with snow for about two thirds of the year. Its waters feed the headstreams of the Jordan.{ejH}

## In the Bible

It marked the northern limit of the land taken from the two Amorite kings east of the Jordan.«mt:Deuteronomy 3:8»{ejH} The Sidonians called it Sirion and the Amorites Senir.«mt:Deuteronomy 3:9» A psalm speaks of "the dew of Hermon."«mt:Psalms 133:3»

## A sacred mountain

The name comes from a root meaning sacred, and like most high mountains Hermon was thought to be the home of a god. Jerome mentions a temple on it.{ejH}

## Names

Arabs have called it Jebel al-Sheikh, and also the mountain of snow.{ejH}
"""

ger=f"""**Mount Gerizim** is a mountain just south of the ancient city of Shechem, facing Mount Ebal. It is the holiest place of the Samaritans.{ejG}

[[picture 1]]

## Mountain of blessing

Israel was to set the blessing on Gerizim and the curse on Ebal.«mt:Deuteronomy 11:29»«mt:Deuteronomy 27:12» Jotham cried out to the people of Shechem from its top.«mt:Judges 9:7»

## The Samaritan temple

The Samaritans built a temple there. Josephus dates it to the time of Alexander the Great, but Yehoshua M. Grintz considers that apparently a mistake and places it about the time of Nehemiah. The Samaritan text of Deuteronomy names Gerizim where the Masoretic text names Ebal as the place for the stones of the law.«mt:Deuteronomy 27:4» John Hyrcanus destroyed the temple in 129 BC.{ejG}

## In John's Gospel

A Samaritan woman said to Jesus, "Our fathers worshipped on this mountain," and he answered that an hour was coming when worship would be neither there nor in Jerusalem.«mt:John 4:9»«mt:John 4:20»«mt:John 4:21» The mountain she meant is Gerizim.{ejG}

## Today

The Samaritans still keep their festivals there, including the sacrifice of the Passover lamb.{ejG} Excavations since 1979 under Yitzhak Magen have uncovered a Hellenistic city, a temple precinct and hundreds of inscriptions.{ejGx}
"""

eba=f"""**Mount Ebal** is a mountain on the north side of the valley of Shechem, facing Mount Gerizim on the south.{isE}

[[picture 1]]

## In the Bible

Israel was to set the blessing on Gerizim and the curse on Ebal, and to set up stones coated with lime on Ebal after crossing the Jordan.«mt:Deuteronomy 11:29»«mt:Deuteronomy 27:4» Joshua built an altar of whole stones there, sacrifices were offered on it, and he wrote on the stones a copy of the law of Moses.«mt:Joshua 8:30»«mt:Joshua 8:31»«mt:Joshua 8:32»

## The mountain

It is the higher of the two. Orchards and gardens cover its lower slopes, watered by springs at the foot of Gerizim, and the upper slopes are rough and rocky.{isE} The Encyclopaedia Judaica, by contrast, says that Ebal has comparatively little vegetation.{ejG} From the summit the view reaches from the Mediterranean to Mount Hermon.{isE}

## A difference in the text

The Samaritan text of Deuteronomy places the stones of the law on Gerizim instead of Ebal.{ejG}
"""

baa=f"""**Baal-berith**, "Baal of the covenant," was a god worshipped at Shechem in the time of the judges.{isB}«mt:Judges 8:33»

## In Judges

After Gideon died, the Israelites made Baal-berith their god.«mt:Judges 8:33» When Abimelech sought the support of the men of Shechem, he was given seventy pieces of silver from the house of Baal-berith, with which he hired reckless men to follow him.«mt:Judges 9:1»«mt:Judges 9:4»

## The name

The International Standard Bible Encyclopedia describes him as a god regarded as protector and guardian of agreements.{isB}
"""

pub([("jordan","Jordan River","The river from Hermon to the Dead Sea",jor,[("Jordan River Israel","The Jordan River.")]),
("hermon","Mount Hermon","The mountain at the head of the Jordan",her,[("Mount Hermon","Mount Hermon.")]),
("gerizim","Mount Gerizim","The holy mountain of the Samaritans",ger,[("Samaritans Passover Mount Gerizim","Samaritans on Mount Gerizim.")]),
("ebal","Mount Ebal","The mountain facing Gerizim",eba,[("Mount Ebal Nablus photograph","Mount Ebal.")]),
("baalberith","Baal-berith","A god of Shechem",baa,[])])
