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

ejJ=cite('Encyclopaedia Judaica, "Jabin" (Y. Aharoni and S. D. Sperling)',EJ+'jabin')
ejA=cite('Encyclopaedia Judaica, "Asenath" (N. M. Sarna)',EJ+'asenath')
ejP=cite('Encyclopaedia Judaica, "Perez"',EJ+'perez')
ejPa=cite('Encyclopaedia Judaica, "Perez", section "In the Aggadah"',EJ+'perez')
ejK=cite('Encyclopaedia Judaica, "Keturah" (I. Eph\'al and S. D. Sperling)',EJ+'keturah')
ejKa=cite('Encyclopaedia Judaica, "Keturah", section "In the Aggadah"',EJ+'keturah')
isO=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Obed" (D. F. Roberts)','https://www.internationalstandardbible.com/O/obed.html')
J4=P("Judges",4); M1=P("Matthew",1)

jab=f"""**Jabin** was a king of the Canaanite city of Hazor who led an alliance against Israel. The name appears in two accounts, one in Joshua and one in Judges.{ejJ}

[[picture 1]]

## In Joshua

Jabin summoned the kings of the north, who camped together at the waters of Merom with very many horses and chariots.«mt:Joshua 11:1»«mt:Joshua 11:2»«mt:Joshua 11:4»«mt:Joshua 11:5» Joshua afterward captured Hazor, which had been the head of those kingdoms, killed its king and burned the city.«mt:Joshua 11:10»«mt:Joshua 11:11»

## In Judges

Here "Jabin king of Canaan," reigning at Hazor, oppresses Israel, with Sisera commanding his army. After Sisera's defeat the Israelites pressed harder and harder on Jabin until they destroyed him.{J4}

## The puzzle

How a Jabin can appear again in the time of Deborah has long puzzled scholars. Some take him to be a descendant of the first, in a rebuilt Hazor. Others hold that Sisera was the real leader, since the Song of Deborah does not mention Jabin, or that the two wars belong to the same period. The Encyclopaedia Judaica finds none of these satisfying and regards the account in Joshua as secondary to that in Judges.{ejJ}

## Hazor

Excavations show that Hazor was the largest and most important city of the country in the days of the Hyksos and of the Amarna letters.{ejJ}
"""

obe=f"""**Obed** was the son of Boaz and Ruth, the father of Jesse and grandfather of David.«mt:Ruth 4:13»«mt:Ruth 4:17»

[[picture 1]]

## Birth

When he was born, the women told Naomi that she had not been left without a redeemer, and that the child would restore her life and sustain her old age. Naomi laid him in her bosom and became his nurse.«mt:Ruth 4:14»«mt:Ruth 4:15»«mt:Ruth 4:16»

## The name

The neighbor women gave him his name, saying, "A son has been born to Naomi."«mt:Ruth 4:17»

## Others of the name

Several other men in the Bible are called Obed, among them one of David's warriors.{isO}

## In the genealogies

He stands in the line from Boaz to David at the close of the book of Ruth, and in the genealogy that opens Matthew's Gospel.«mt:Ruth 4:21»«mt:Ruth 4:22»{M1}
"""

ase=f"""**Asenath** was the wife whom Pharaoh gave to Joseph and the mother of Manasseh and Ephraim.«mt:Genesis 41:45»«mt:Genesis 41:50»

[[picture 1]]

## Marriage

She was the daughter of Potiphera, priest of On.«mt:Genesis 41:45» On is Heliopolis, and the Encyclopaedia Judaica calls her father its high priest.{ejA}

## Her sons

She bore Joseph two sons before the famine came. He named the first Manasseh, saying that God had made him forget his toil, and the second Ephraim, saying that God had made him fruitful in the land of his affliction.«mt:Genesis 41:50»«mt:Genesis 41:51»«mt:Genesis 41:52»

## The name

Her name is Egyptian and means that she belongs to, or serves, the goddess Neith.{ejA}
"""

per=f"""**Perez** was one of the twin sons of Judah and Tamar, and an ancestor of David.{ejP}

## Birth

One twin put out a hand, and the midwife tied a scarlet thread on it; but the hand was drawn back and the other child was born first. "How you have broken out," she said, and he was named Perez. His brother Zerah followed.«mt:Genesis 38:27»«mt:Genesis 38:28»«mt:Genesis 38:29»«mt:Genesis 38:30»

## His clan

His sons were Hezron and Hamul.«mt:Genesis 46:12» The standing of the clan shows in the blessing given to Boaz: "may your house be like the house of Perez."«mt:Ruth 4:12»{ejP} The Encyclopaedia Judaica suggests that the birth story may reflect a time when the older clan of Zerah lost its leading place to the clan of Perez.{ejP}

## Later tradition

David was descended from him through Boaz, and Matthew's genealogy names him.{ejP}{M1} Jewish tradition holds that the Messiah too would claim descent from him.{ejPa}
"""

ket=f"""**Keturah** was a wife or concubine of Abraham and the mother of six of his sons.«mt:Genesis 25:1»«mt:Genesis 25:2»

[[picture 1]]

## Her sons

They were Zimran, Jokshan, Medan, Midian, Ishbak and Shuah.«mt:Genesis 25:2» Abraham gave all he had to Isaac; to the sons of his concubines he gave gifts, and while still living he sent them away eastward.«mt:Genesis 25:5»«mt:Genesis 25:6» The Encyclopaedia Judaica takes this sending away to apply to her sons.{ejK}

## Peoples

The names of her sons and grandsons are those of peoples and places. Several, such as Sheba, Dedan and Midian, are connected with the ancient trade that brought spices, gold and precious stones from southern Arabia.{ejK}

## The name

Since these places lay on the incense route, it is probable, in the view of the Encyclopaedia Judaica, that the writer chose the name Keturah to connect her with the Hebrew word for incense.{ejK} Rabbinic tradition identified her with Hagar.{ejKa}
"""

pub([("jabin","Jabin (king of Hazor)","A Canaanite king in Joshua and Judges",jab,[("Tel Hazor excavation ruins","Ruins at Tel Hazor.")]),
("obed","Obed (son of Ruth)","The grandfather of David",obe,[("Naomi holding Obed painting","Naomi with the child Obed.")]),
("asenath","Asenath","The wife of Joseph",ase,[("Joseph and Asenath painting","Joseph and Asenath.")]),
("perez","Perez (son of Judah)","A son of Judah and Tamar",per,[]),
("keturah","Keturah","The mother of six sons of Abraham",ket,[("Abraham and Keturah painting","Abraham and Keturah.")])])
