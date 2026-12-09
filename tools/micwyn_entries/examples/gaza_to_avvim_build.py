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

ejGz=cite('Encyclopaedia Judaica, "Gaza" (M. Avi-Yonah and S. Gibson)',EJ+'gaza')
ejEk=cite('Encyclopaedia Judaica, "Ekron" (S. Gitin)',EJ+'ekron')
ejGb=cite('Encyclopaedia Judaica, "Gibeon" (S. Shalom Brooks)',EJ+'gibeon')
ejEl=cite('Encyclopaedia Judaica, "Elimelech"',EJ+'elimelech')
ejAv=cite('Encyclopaedia Judaica, "Avvim" (T. S. Frymer)',EJ+'avvim')
isEl=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Elimelech" (J. J. Reeve)','https://www.internationalstandardbible.com/E/elimelech.html')
R1=P("Ruth",1); K2=P("2 Kings",1)

gaz=f"""**Gaza** is a city on the southern coastal plain of the land of Israel. In biblical times it was the southernmost of the five chief cities of the Philistines.{ejGz}«mt:Joshua 13:3»

[[picture 1]]

## Egyptian base

From early times it served as the base of Egyptian operations in Canaan, and it appears in Egyptian records and in the Amarna tablets as an administrative center.{ejGz}

## In the Bible

The Avvim are said to have lived in villages as far as Gaza before the Caphtorim displaced them.«mt:Deuteronomy 2:23» Samson carried off the doors of its city gate, was later brought there blinded as a prisoner, and died there when the house fell on the Philistine lords.«mt:Judges 16:3»«mt:Judges 16:21»«mt:Judges 16:30» In Acts, Philip is sent to the road that goes down from Jerusalem to Gaza.«mt:Acts 8:26»

## Empires

Tiglath-pileser III took it in 734 BC. Under the Persians it became an important royal fortress, and in 332 BC it resisted Alexander, who besieged it and sold its people into slavery. Alexander Yannai took it in 96 BC after a long siege; Pompey restored it, and it prospered under Rome, with a famous school of rhetoric.{ejGz}

## Late antiquity and after

The city held firmly to its god Marnas until the fifth century, when his temple was destroyed. A synagogue mosaic found at its harbor shows King David playing the lyre. The Arabs took the city soon after defeating the Byzantines nearby in 635.{ejGz}
"""

ekr=f"""**Ekron** was one of the five chief cities of the Philistines.{ejEk}«mt:Joshua 13:3»

[[picture 1]]

## In the Bible

When the captured ark of God was sent there, the people of Ekron cried out that it would kill them.«mt:1 Samuel 5:10» After the death of Goliath the Israelites pursued the Philistines to the gates of Ekron.«mt:1 Samuel 17:52» King Ahaziah, injured by a fall, sent to inquire of "Baal-zebub the god of Ekron."{K2}

## Assyrian rule

In 701 BC Sennacherib took the city, executed rebels and restored its king Padi, who had been handed over to Hezekiah of Judah.{ejEk}

## Excavation

Ekron is identified with Tel Miqne, a large mound southwest of Jerusalem, excavated from 1981 to 1996 by T. Dothan and S. Gitin. A royal dedicatory inscription from a temple of the seventh century BC names the city and its kings Padi and Ikausu. In that century Ekron had the largest center for producing olive oil yet known from antiquity. It was largely destroyed by fire in Nebuchadnezzar's campaign of 604 BC.{ejEk}
"""

gib=f"""**Gibeon** was a great city north of Jerusalem, in the territory of Benjamin.{ejGb}«mt:Joshua 10:2»

[[picture 1]]

## Joshua

Its inhabitants obtained a covenant of peace from Joshua and became cutters of wood and drawers of water.«mt:Joshua 9:3»«mt:Joshua 9:15»«mt:Joshua 9:21» When Joshua fought in their defense, he said, "Sun, be still at Gibeon."«mt:Joshua 10:12»

## Under the kings

The servants of David and those of Saul's house met at the pool of Gibeon,{ejGb} and Joab killed Amasa by the great stone there.«mt:2 Samuel 2:13»«mt:2 Samuel 20:8» A three-year famine was traced to Saul's killing of Gibeonites, and seven of his house were given to them and put to death.«mt:2 Samuel 21:1»«mt:2 Samuel 21:9» Solomon offered a thousand burnt offerings at Gibeon, "the great high place," and there Jehovah appeared to him in a dream.«mt:1 Kings 3:4»«mt:1 Kings 3:5»

## The site

Gibeon is identified with el-Jib. Excavations under J. B. Pritchard from 1956 confirmed this by finding jar handles inscribed with the name. They uncovered a massive city wall, a great rock-cut shaft with a spiral stair leading to water, and about forty wine cellars.{ejGb}

## A difficulty

No settlement has been found at Gibeon from the Late Bronze Age, the period in which the conquest stories are placed.{ejGb}
"""

eli=f"""**Elimelech** was a man of Bethlehem in Judah, the husband of Naomi, who moved to Moab in a time of famine and died there.{R1}

[[picture 1]]

## The move

In the days of the judges he went with his wife and their sons Mahlon and Chilion to the fields of Moab. He died, and Naomi was left with her two sons.{R1}

## His land

After Naomi returned, the field that had been his was offered to a redeemer, and Boaz bought all that had been Elimelech's and his sons'.«mt:Ruth 4:3»«mt:Ruth 4:9»

## The name

His name means "God is king" or "my God is king," and forms of it are found in the Amarna letters and in texts from Ugarit.{ejEl} J. J. Reeve takes him to have been a man of wealth and probably the head of a clan.{isEl}
"""

avv=f"""**The Avvim** were an early people who lived in villages near Gaza.{ejAv}«mt:Deuteronomy 2:23»

## Displacement

The Caphtorim, who came from Caphtor, destroyed them and lived in their place.«mt:Deuteronomy 2:23» The Encyclopaedia Judaica identifies the newcomers with the Philistines.{ejAv}

## Survivors

The Avvim are named after the five lords of the Philistines in the description of land still to be taken.«mt:Joshua 13:3» That difficult verse may show that they still lived in the region at the time of the conquest.{ejAv}

## Another group

The same name in Hebrew is given in the second book of Kings to settlers whom the king of Assyria brought to Samaria from a place called Avva.{ejAv}
"""

pub([("gaza","Gaza (ancient city)","A Philistine city on the southern coast",gaz,[("Gaza on the Madaba Map","Gaza on the Madaba mosaic map.")]),
("ekron","Ekron","A Philistine city",ekr,[("Ekron royal dedicatory inscription","The royal dedicatory inscription from Ekron.")]),
("gibeon","Gibeon","The city of the pool and the great high place",gib,[("Gibeon pool el-Jib","The great rock-cut pool at Gibeon.")]),
("elimelech","Elimelech","The husband of Naomi",eli,[("Naomi and her sons journey to Moab painting","The journey to Moab.")]),
("avvim","Avvim","An early people near Gaza",avv,[])])
