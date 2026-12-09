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

ejG=cite('Encyclopaedia Judaica (2007), "Gideon" (Nahum M. Sarna)',EJ+'gideon-0')
ejGa=cite('Encyclopaedia Judaica (2007), "Gideon," section "In the Aggadah"',EJ+'gideon-0')
ejE=cite('Encyclopaedia Judaica (2007), "Eve" (Marvin H. Pope and S. David Sperling)',EJ+'eve-0')
ejEa=cite('Encyclopaedia Judaica (2007), "Eve," section "In the Aggadah"',EJ+'eve-0')
ejCy=cite('Encyclopaedia Judaica (2007), "Cyrus" (Uriel Rappaport)',EJ+'cyrus')
ncL=cite('New Catholic Encyclopedia, "Luke, Evangelist, St." (R. T. A. Murphy)',EJ+'luke-evangelist-st')
caL=cite('The Catholic Encyclopedia (1910), "Gospel of Saint Luke" (Cornelius Aherne)',NA+'09420a.htm')
ejA=cite('Encyclopaedia Judaica (2007), "Abiathar"',EJ+'abiathar')
J6=P("Judges",6); J7=P("Judges",7); E1=P("Ezra",1)
jeCy=cite('The Jewish Encyclopedia (1906), "Cyrus" (Richard Gottheil and Eduard Meyer)',JE+'4828-cyrus')

gid=f"""**Gideon**, also called Jerubbaal, was a deliverer of Israel from the Midianites, a man of the clan of Abiezer in the tribe of Manasseh.{J6}{ejG}

[[picture 1]]

## The call

For seven years Midian and its allies had stripped the land.{J6} Gideon was beating out wheat in a winepress to hide it when the angel of Jehovah greeted him as "mighty man of valour." He objected that his clan was the poorest in Manasseh and he the least in his father's house, and was told that Jehovah would be with him.{J6}

## The altar of Baal

By night, for fear of his family and townsmen, he tore down his father's altar to Baal and built an altar to Jehovah. When the townsmen demanded his death, his father Joash answered that if Baal was a god he could contend for himself; hence the name Jerubbaal.{J6}

## The fleece and the three hundred

Gideon asked for a sign, first dew on a fleece alone and then dew everywhere but on the fleece.{J6} His army was then reduced, lest Israel boast that its own hand had saved it, until three hundred men remained, those who lapped water.{J7} They surrounded the Midianite camp by night, blew horns, broke jars and cried, "The sword of Jehovah and of Gideon!" The camp fled.{J7}

## After the victory

The men of Ephraim complained that they had not been called, and he soothed them.«mt:Judges 8:1»«mt:Judges 8:2»«mt:Judges 8:3» When Israel asked him and his descendants to rule, he replied, "Jehovah will rule over you."«mt:Judges 8:22»«mt:Judges 8:23» Yet from the golden earrings of the spoil he made an ephod, after which all Israel went astray.«mt:Judges 8:24»«mt:Judges 8:27» He had seventy sons, and by a concubine in Shechem a son named Abimelech. He died in old age and was buried at Ophrah.«mt:Judges 8:30»«mt:Judges 8:31»«mt:Judges 8:32»

## Assessment

Nahum Sarna observes that the offer of hereditary rule appears to mark an intermediate step toward monarchy, and that although Gideon refused it he went on playing a leading part.{ejG}

## In Jewish tradition

One rabbinic judgment ranked Gideon, with Jephthah and Samson, among the least worthy of the judges; another held that he was chosen because he asked what had become of God's wonders.{ejGa}
"""

eve=f"""**Eve** is the first woman in the book of Genesis, wife of the first man and mother of Cain, Abel and Seth.«mt:Genesis 3:20»«mt:Genesis 4:1»«mt:Genesis 4:2»«mt:Genesis 4:25»

## Creation

Jehovah God took one of the sleeping human's sides and built it into a woman. The man hailed her as "Bone of my bones, and flesh of my flesh," and the narrator adds that this is why a man leaves his parents and clings to his wife.«mt:Genesis 2:21»«mt:Genesis 2:22»«mt:Genesis 2:23»«mt:Genesis 2:24»

## The serpent

The serpent questioned the woman about God's command. She saw that the tree was good for food and desirable for gaining wisdom, ate its fruit, and gave some to her husband.«mt:Genesis 3:1»«mt:Genesis 3:6» The sentence on her speaks of pain in childbirth and of her husband ruling over her.«mt:Genesis 3:16»

## The name

The man named her Eve "because she would become the mother of all the living."«mt:Genesis 3:20» The Greek translation renders the name with the word for life. The Encyclopaedia Judaica holds that the title has strong mythical overtones suggesting an older goddess, and notes that rabbinic interpreters linked the name with an Aramaic word for serpent.{ejE}

## In the New Testament

Paul fears that his readers may be led astray as the serpent deceived Eve.{P("2 Corinthians",11)} The first letter to Timothy appeals to Adam's having been formed first and to Eve's having been deceived.«mt:1 Timothy 2:13»«mt:1 Timothy 2:14»

## In Jewish tradition

The rabbis told how God did not make her from the head lest she be proud, nor from the eye, ear, mouth, heart, hand or foot, each for a reason of its own; and that God himself gave her away in marriage. She was said to be buried beside Adam in the cave of Machpelah.{ejEa}
"""

cyr=f"""**Cyrus** II was the king of Persia (reigned 559–529 BC) who founded the Persian empire and allowed the exiles of Judah to return and rebuild the Temple in Jerusalem.{ejCy}{jeCy}{E1}

[[picture 1]]

## Conquests

Cyrus began as king of Anshan. He overthrew Astyages of Media in 550 BC and defeated Croesus of Lydia in 546. In 539 Babylon fell to him without a blow, and its king Nabonidus was captured.{jeCy} He was killed fighting a people on his frontier, the Massagetae, by which time he had built the most extensive empire yet known.{ejCy}

## The proclamation

In the first year of Cyrus, Jehovah stirred up his spirit, and he proclaimed that the God of the heavens had appointed him to build a house in Jerusalem. Any of that God's people might go up, and their neighbours were to help them.{E1} He also brought out the vessels that Nebuchadnezzar had taken and had them counted out to Sheshbazzar, prince of Judah.{E1}

## In Isaiah

The later part of the book of Isaiah names Cyrus and calls him God's anointed, though he does not know the God of Israel.{ejCy}

## His policy

Uriel Rappaport explains his treatment of the Jews by his general policy: he showed goodwill to conquered peoples, restored the Babylonian gods to their temples and returned exiles to their homes, as his cylinder inscription relates. Just as the proclamation credits Jehovah, he credited his deeds in Babylon to the god Marduk.{ejCy}
"""

luk=f"""**Luke** was a physician and companion of Paul, to whom early Christian tradition ascribes the third Gospel and the book of Acts.«mt:Colossians 4:14»{ncL}

[[picture 1]]

## In Paul's letters

He is named three times in the New Testament:{ncL} as "the beloved physician," among Paul's "fellow workers," and in the words "Luke alone is with me."«mt:Colossians 4:14»{P("Philemon",1)}«mt:2 Timothy 4:11»

## Origin

He was a Greek-speaking convert of Gentile origin.{ncL} The 1910 Catholic Encyclopedia reports it as the general view that he was a native of Antioch, as the historian Eusebius says.{caL}

## The writer

The preface to the Gospel distinguishes its author from the eyewitnesses whose accounts had been handed down, and says that he had followed all things closely.{P("Luke",1)} Parts of Acts are told in the first person, as when "we" put out from Troas for Macedonia.«mt:Acts 16:10»«mt:Acts 16:11» On the view that these passages are Luke's own, he met Paul at Troas, rejoined him at Philippi, went with him to Jerusalem and reached Rome with him.{ncL}«mt:Acts 20:6»«mt:Acts 28:16»

## Later tradition

An early prologue to the Gospel, dated to about 160–180, says that he never married. The New Catholic Encyclopedia gives his age at death from it as eighty-four;{ncL} the older Catholic Encyclopedia, citing an ancient preface, gives seventy-four.{caL} Whether he died a martyr is disputed.{caL} His feast is 18 October, and his usual symbol in art is the ox.{ncL}

## About the sources

The reference works cited here are Catholic.
"""

abi=f"""**Abiathar** was a priest who joined David as a fugitive, served him through his reign and was removed from office by Solomon.«mt:1 Samuel 22:20»«mt:1 Kings 2:27»

[[picture 1]]

## Escape from Nob

When Saul had the priests of Nob killed, one son of Ahimelech escaped.{ejA} Abiathar brought David the news, and David told him to stay: "you are in safekeeping with me."«mt:1 Samuel 22:20»«mt:1 Samuel 22:21»«mt:1 Samuel 22:23» He had come with an ephod, which David had him bring when he sought guidance about Saul at Keilah and about pursuing raiders.«mt:1 Samuel 23:6»«mt:1 Samuel 23:9»«mt:1 Samuel 23:11»«mt:1 Samuel 30:7»«mt:1 Samuel 30:8»

## David's priest

During Absalom's revolt Abiathar and Zadok took the ark back to Jerusalem and stayed there, where Hushai brought them word of the rebels' plans and their sons carried it to David.{ejA}«mt:2 Samuel 15:29»«mt:2 Samuel 15:36»«mt:2 Samuel 17:15»«mt:2 Samuel 17:17» Afterward David used them to urge the elders of Judah to bring him back.«mt:2 Samuel 19:11»

## Downfall

In David's old age Abiathar took the side of Adonijah.{P("1 Kings",1)} Solomon sent him to his fields at Anathoth, sparing his life because he had carried the ark before David and shared David's hardships, and put Zadok in his place.«mt:1 Kings 2:26»«mt:1 Kings 2:35» This is said to fulfil the word spoken against the house of Eli.«mt:1 Kings 2:27»

## A difficulty in the lists

A list of David's officers names "Ahimelech son of Abiathar" as priest.«mt:2 Samuel 8:17» It has been suggested that the names should be reversed, as in the Syriac version.{ejA}

## In Jewish tradition

The rabbis explained his replacement by saying that the Urim and Thummim would not answer him.{ejA}
"""

pub([("gideon","Gideon (judge)","The judge who defeated Midian with three hundred",gid,[("Gideon and the fleece","Gideon and the sign of the fleece.")]),
("eve","Eve (first woman)","The first woman in Genesis",eve,[]),
("cyrus","Cyrus the Great","The Persian king who let the exiles return",cyr,[("Tomb of Cyrus Pasargadae","The tomb of Cyrus at Pasargadae.")]),
("luke","Luke (evangelist)","The beloved physician",luk,[("Abraham Bloemaert The Four Evangelists","The four evangelists by Abraham Bloemaert. Luke's usual symbol in art is the ox.")]),
("abiathar","Abiathar","David's priest, removed by Solomon",abi,[("Abiathar David ephod","Abiathar and David.")])])
