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

Ph=P("Philemon",1); J6=P("Judges",6)
jeC=cite('The Jewish Encyclopedia (1906), "Caleb," section "In Rabbinical Literature" (Marcus Jastrow and L. Ginzberg)',JE+'3918-caleb')
jeK=cite('The Jewish Encyclopedia (1906), "Caleb," section "Critical View" (Morris Jastrow Jr. and G. A. Barton)',JE+'3918-caleb')
jep=f"""**Jephunneh** was the father of Caleb, one of the men who scouted out Canaan.«mt:Numbers 13:6»«mt:Numbers 14:6» Joshua assigns Hebron to "Caleb the son of Jephunneh."«mt:Joshua 14:13»

[[picture 1]]

## His son

Caleb represented the tribe of Judah among the scouts.«mt:Numbers 13:6» He and Joshua son of Nun were excepted from the sentence that kept their generation out of the land.«mt:Numbers 14:30» Caleb later received Hebron as his inheritance.«mt:Joshua 14:13»«mt:Joshua 14:14»

## The Kenizzite

Several passages call Caleb son of Jephunneh "the Kenizzite."«mt:Numbers 32:12»«mt:Joshua 14:6»«mt:Joshua 14:14»

## In critical study

Modern critics distinguish layers in the accounts of Caleb: the oldest writer calls him simply Caleb, while the Deuteronomic and Priestly writers call him son of Jephunneh and make him one of the twelve scouts.{jeK}

## In Jewish tradition

Rabbinic interpreters identified this Caleb with Caleb son of Hezron, and took "Jephunneh" to be a description of Caleb himself, who "turned away" from the plan of the other scouts. They explained "Kenizzite" by making Kenaz, the father of Othniel, Caleb's stepfather.{jeC}
"""
ejA=cite('Encyclopaedia Judaica (2007), "Abiezer" (H. Weiner)',EJ+'abiezer')
abi=f"""**Abiezer** was a clan of the tribe of Manasseh, the family to which the judge Gideon belonged.«mt:Joshua 17:2»{J6}{ejA}

[[picture 1]]

## In the genealogies

The sons of Abiezer head the list of Manasseh's remaining families that received land by lot.«mt:Joshua 17:2» In Numbers the name appears in the variant form Iezer, among the sons of Gilead.«mt:Numbers 26:30»{ejA}

## Gideon's clan

Gideon's father Joash was an Abiezrite, and his home was "Ophrah of the Abiezrites."{J6} When Gideon blew the horn, Abiezer was called out to follow him.{J6} When the men of Ephraim later quarrelled with him, he calmed their anger, asking whether their gleaning was not better than "the vintage of Abiezer."«mt:Judges 8:1»«mt:Judges 8:2»«mt:Judges 8:3» He was buried in his father's tomb at Ophrah.«mt:Judges 8:32»

## Outside the Bible

The Samaria ostraca name Abiezer as a district, and two places they connect with it lie south and west of Shechem. This has been read as evidence that a clan settled in a group of neighbouring towns and gave them its name.{ejA}

## Meaning and a namesake

The name means either that the Father, meaning God, is help or that he is a hero.{ejA} Another Abiezer, from Anathoth, was one of David's warriors.«mt:2 Samuel 23:27»
"""
ari=f"""**Aristarchus**, a Macedonian from Thessalonica, was a companion of the apostle Paul.«mt:Acts 27:2»

[[picture 1]]

## At Ephesus

During an uproar in defence of the Ephesian Artemis the crowd rushed into the theatre, seizing Aristarchus and Gaius, Macedonians who were travelling with Paul.«mt:Acts 19:28»«mt:Acts 19:29»

## Journeys

He is named, with Secundus, as one of the two Thessalonians among those who accompanied Paul on his return through Macedonia.«mt:Acts 20:3»«mt:Acts 20:4» He was also on board when Paul, a prisoner, was sent by sea to Italy.«mt:Acts 27:1»«mt:Acts 27:2»

## In the letters

Colossians sends greetings from "Aristarchus my fellow prisoner."«mt:Colossians 4:10» The letter to Philemon lists him, with Mark, Demas and Luke, among Paul's fellow workers.{Ph}
"""
ejR=cite('Encyclopaedia Judaica (2007), "Rezin" (S. D. Sperling)',EJ+'rezin')
jeR=cite('The Jewish Encyclopedia (1906), "Rezin" (E. G. Hirsch and S. Ochser)',JE+'12723-rezin')
rez=f"""**Rezin** was the last king of the Aramean kingdom of Damascus. With Pekah king of Israel he made war on Ahaz of Judah.«mt:Isaiah 7:1»{ejR}

[[picture 1]]

## The attack on Jerusalem

The two kings went up against Jerusalem but could not overcome it. Their plan, as Isaiah reports it, was to set up "the son of Tabeel" as king in Judah.«mt:Isaiah 7:1»«mt:Isaiah 7:6» Isaiah told Ahaz not to fear "these two smoking tail-ends of firebrands," and declared that the plan would not stand.«mt:Isaiah 7:4»«mt:Isaiah 7:7» According to the Jewish Encyclopedia, the allies first tried to win Ahaz to a coalition against Assyria and attacked when he refused.{jeR}

## Fall

Rezin appears in a tribute list of the Assyrian king Tiglath-pileser III. Ahaz made a large payment to Tiglath-pileser, who attacked Aram and Israel. Damascus was taken in 732 BCE, Rezin was killed and his kingdom was annexed to Assyria.{ejR}

## Name

The Hebrew form stands for an Aramaic name meaning "the man of favor".{ejR}
"""
ejN=cite('Encyclopaedia Judaica (2007), "Nebaioth"',EJ+'nebaioth')
neb=f"""**Nebaioth** was the firstborn son of Ishmael. The name also belongs to a nomadic people.«mt:Genesis 25:13»{ejN}

[[picture 1]]

## In Genesis

Esau took as a wife Mahalath, daughter of Ishmael and sister of Nebaioth.«mt:Genesis 28:9» A later list names Basemath, Ishmael's daughter and sister of Nebaioth, among Esau's wives.«mt:Genesis 36:3»{ejN}

## The people

An Isaiah oracle promises that "the rams of Nebaioth" will serve and go up on the altar, naming them beside the flocks of Kedar.«mt:Isaiah 60:7» The Nebaioth were a tribe or group of tribes in the deserts bordering Israel, identified with a people named in Assyrian records from the time of Ashurbanipal.{ejN}

## Not the Nabataeans

Josephus and Jerome connected Nebaioth with the Nabataeans. The Encyclopaedia Judaica rejects the connection as a mistake.{ejN}
"""
E=[
("jephunneh","Jephunneh","Father of Caleb",jep,[("Poussin Autumn spies with grapes","The scouts bring back a cluster of grapes from Canaan.")]),
("abiezer","Abiezer (clan of Manasseh)","The clan of Gideon",abi,[("Gideon and the fleece painting","Gideon of Abiezer with the fleece, as a painter imagined him.")]),
("aristarchus","Aristarchus (companion of Paul)","A Thessalonian who travelled with Paul",ari,[("Theatre of Ephesus","The theatre at Ephesus.")]),
("rezin","Rezin","Last king of Aramean Damascus",rez,[("Tiglath-Pileser III relief British Museum","Tiglath-pileser III on an Assyrian relief.")]),
("nebaioth","Nebaioth","Son of Ishmael and a desert people",neb,[("Camel caravan desert","A camel caravan in the desert.")]),
]
pub(E)
