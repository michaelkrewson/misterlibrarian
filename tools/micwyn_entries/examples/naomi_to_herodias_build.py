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

R1=P("Ruth",1); S1=P("1 Samuel",1); G4=P("Galatians",4)
ejN=cite('Encyclopaedia Judaica (2007), "Naomi" (I. Avishur)',EJ+'naomi')
ejNa=cite('Encyclopaedia Judaica (2007), "Naomi," section "In the Aggadah"',EJ+'naomi')
nao=f"""**Naomi**, wife of Elimelech of Bethlehem, is the mother-in-law of Ruth in the book that bears Ruth's name.{R1}

[[picture 1]]

## Moab

In a famine in the days of the judges Naomi went with her husband and two sons to the fields of Moab. Elimelech died there, the sons married Orpah and Ruth, and after about ten years both sons died too.{R1}

## The return

Hearing that Jehovah had given his people bread, Naomi set out for Judah and urged her daughters-in-law to go home. Orpah kissed her goodbye, but Ruth clung to her.{R1} At Bethlehem Naomi told the women, "Do not call me Naomi — call me Mara," for she had gone out full and been brought back empty.{R1}

## Boaz and Obed

Boaz was a kinsman of her husband, and Naomi recognised him as one of the family's redeemers.«mt:Ruth 2:1»«mt:Ruth 2:20» She set about seeking rest for Ruth.«mt:Ruth 3:1» When Ruth bore a son, Naomi became his nurse, and the women said, "A son has been born to Naomi." The child, Obed, was the grandfather of David.«mt:Ruth 4:16»«mt:Ruth 4:17»

## Name

The name probably means "pleasantness."{ejN}

## In Jewish tradition

The rabbis described Naomi as very beautiful and as Elimelech's cousin, and counted her among twenty-two women of valour.{ejNa}
"""
ejH=cite('Encyclopaedia Judaica (2007), "Hagar" (M. Friedberg and S. D. Sperling)',EJ+'hagar')
ejHa=cite('Encyclopaedia Judaica (2007), "Hagar," section "In the Aggadah" (E. E. Halevy)',EJ+'hagar')
hag=f"""**Hagar** was the Egyptian slave of Sarai (Sarah) and the mother of Abram's son Ishmael.«mt:Genesis 16:1»«mt:Genesis 16:15»

[[picture 1]]

## Flight

Sarai, who had no children, gave Hagar to Abram as a wife. Once Hagar had conceived, her mistress "became slight in her eyes"; Sarai then afflicted her, and she fled.«mt:Genesis 16:2»«mt:Genesis 16:3»«mt:Genesis 16:4»«mt:Genesis 16:6» The angel of Jehovah told her to return, promised her countless offspring, and told her to name her son Ishmael. She called the one who spoke to her "El Ro'i," and the well was named Beer-lahai-roi.«mt:Genesis 16:7»«mt:Genesis 16:9»«mt:Genesis 16:10»«mt:Genesis 16:11»«mt:Genesis 16:13»«mt:Genesis 16:14»

## Expulsion

After Isaac's birth Sarah demanded that Hagar and her son be driven out, and Abraham, though it grieved him, sent them away on God's word.«mt:Genesis 21:10»«mt:Genesis 21:11»«mt:Genesis 21:12»«mt:Genesis 21:14» When the water ran out in the wilderness of Beersheba, an angel of God called to her, and she saw a well. Ishmael grew up in the wilderness, and Hagar took a wife for him from Egypt.«mt:Genesis 21:15»«mt:Genesis 21:17»«mt:Genesis 21:19»«mt:Genesis 21:21»

## Critical study

Scholars generally assign the first story mainly to the Yahwist source, with Priestly additions, and the second to the Elohist. The two share a departure, an angel and a well, and may once have been independent accounts.{ejH}

## Later interpretation

Paul treats Hagar allegorically, as the covenant from Mount Sinai, "bearing children for slavery."{G4} Jewish tradition makes her a daughter of Pharaoh and identifies her with Keturah, whom Abraham married after Sarah's death.{ejHa}
"""
jeAb=cite('The Jewish Encyclopedia (1906), "Abarim" (G. B. Levi)',JE+'119-abarim')
jeAr=cite('The Jewish Encyclopedia (1906), "Abarim," section "In Rabbinical Literature" (L. Ginzberg)',JE+'119-abarim')
aba=f"""**Abarim** is the name given in the Bible to the heights east of the Jordan from one of which Moses was told to view the land of Canaan.«mt:Numbers 27:12»«mt:Deuteronomy 32:49»

[[picture 1]]

## In the Bible

Jehovah told Moses to go up "this mountain of Abarim" and see the land. Deuteronomy identifies the height as Mount Nebo, in Moab, facing Jericho.«mt:Numbers 27:12»«mt:Deuteronomy 32:49» The Israelites' route also took them to camp in the mountains of Abarim before Nebo, and from there they moved down to the plains of Moab by the Jordan.«mt:Numbers 33:47»«mt:Numbers 33:48»

## Name and place

The name means "The Parts Beyond"; that is, beyond the Jordan. It applies to the edge of the Moabite plateau, from whose most prominent headland, Nebo, western Judea could be clearly seen.{jeAb}

## In Jewish tradition

A midrash gives the mountain four names, Abarim, Hor, Nebo and the Heights of Pisgah, because it stood where four kingdoms met and each, proud to share in the land, named it as its own.{jeAr}
"""
ejC=cite('Encyclopaedia Judaica (2007), "Cult Places, Israelite" (B. A. Levine and S. Gibson)',EJ+'cult-places-israelite')
jeS=cite('The Jewish Encyclopedia (1906), "Shiloh" (E. G. Hirsch and I. Benzinger)',JE+'13579-shiloh')
shi=f"""**Shiloh** was a town of Ephraim that held Israel's sanctuary and the ark before the time of the kings.«mt:Joshua 18:1»{jeS}

[[picture 1]]

## Place

Judges locates it north of Bethel, east of the road from Bethel to Shechem, and south of Lebonah.«mt:Judges 21:19» The description fits the modern Sailun, south of Nablus.{jeS}

## Sanctuary

There the assembly of Israel set up the tent of meeting, and there land was distributed by lot.«mt:Joshua 18:1»«mt:Joshua 19:51» A yearly feast was held, and Benjamites carried off wives from among the young women who danced there.«mt:Judges 21:19»«mt:Judges 21:23» Eli's sons Hophni and Phinehas were priests there. Hannah brought the young Samuel to the house of Jehovah at Shiloh, and Jehovah later revealed himself to Samuel there.{S1}«mt:1 Samuel 3:21»

## Loss of the ark and destruction

The Israelites fetched the ark from Shiloh to battle against the Philistines.«mt:1 Samuel 4:3»«mt:1 Samuel 4:4» It did not return there afterwards, and the Jewish Encyclopedia assumes that the sanctuary was destroyed in the war.{jeS} Jeremiah was later told to warn those who came to worship in Jerusalem that Jehovah would make that house "like Shiloh."«mt:Jeremiah 26:2»«mt:Jeremiah 26:6»

## Excavations

Excavations suggest that Shiloh in the early Iron Age was not an ordinary village with a place of worship but a sacred precinct, at its height in the first half of the eleventh century BCE. There are also signs of worship at the site in the Middle and Late Bronze Ages. Little is known about the temple itself, and why Shiloh was chosen is not clear.{ejC}

## Later mention

The prophet Ahijah came from Shiloh. The word also stands in the blessing of Judah, "until Shiloh comes"; the Jewish Encyclopedia doubts that the town is meant there.«mt:Genesis 49:10»{jeS}
"""
ejHe=cite('Encyclopaedia Judaica (2007), "Herodias" (A. Schalit)',EJ+'herodias')
her=f"""**Herodias** was a granddaughter of Herod the Great, through his son Aristobulus, and the wife of Herod Antipas.{ejHe}

[[picture 1]]

## Marriages

She was first married to a son of Herod I also called Herod, to whom she bore a daughter, Salome. Divorced from him, she married his brother Antipas.{ejHe} The Gospels of Matthew and Mark call the former husband Philip.«mt:Matthew 14:3»«mt:Mark 6:17»

## John the Baptist

John told Herod, "It is not lawful for you to have your brother's wife," and was imprisoned.«mt:Mark 6:17»«mt:Mark 6:18» According to Mark, Herodias held a grudge and wanted John dead, but Herod feared him. At Herod's birthday banquet her daughter danced, was promised whatever she asked, and on her mother's word asked for John's head. He was beheaded in prison.«mt:Mark 6:27»«mt:Mark 6:19»«mt:Mark 6:20»«mt:Mark 6:22»«mt:Mark 6:24»«mt:Mark 6:28» The Encyclopaedia Judaica holds that this story has no historical foundation and that Antipas apparently had John executed partly from fear of the messianic movement he had stirred up.{ejHe}

Antipas held John at the fortress of Machaerus.{ejHe}

## Exile

When her brother Agrippa became king, Herodias persuaded Antipas to go to Rome and ask for a crown. Agrippa's accusations instead got him exiled to Gaul. The emperor would have let Herodias return home, but she went into exile with her husband.{ejHe}
"""
E=[
("naomi","Naomi","Mother-in-law of Ruth",nao,[("Naomi entreating Ruth and Orpah William Blake","Naomi with Ruth and Orpah on the road from Moab.")]),
("hagar","Hagar","Mother of Ishmael",hag,[("Corot Hagar in the Wilderness","Hagar in the wilderness, as Corot painted her.")]),
("abarim","Abarim","The heights where Moses was sent to see Canaan",aba,[("View from Mount Nebo","The view from Mount Nebo.")]),
("shiloh","Shiloh (biblical town)","Israel's sanctuary before the kings",shi,[("Tel Shiloh ruins","Ruins of a synagogue at Shiloh.")]),
("herodias","Herodias","Wife of Herod Antipas",her,[("Machaerus","Machaerus, east of the Jordan, where Antipas imprisoned John.")]),
]
pub(E)
