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

S1=P("1 Samuel",1); H1=P("Hosea",1); A1=P("Acts",1)
ejP=cite('Encyclopaedia Judaica (2007), "Hophni and Phinehas"',EJ+'hophni-and-phinehas')
phi=f"""**Hophni and Phinehas**, the two sons of Eli, were priests at Shiloh.{S1} Both died on the day the Philistines captured the ark.«mt:1 Samuel 4:11»

[[picture 1]]

## Conduct

They are called "sons of worthlessness." Through a servant they took meat from worshippers before the fat had been burned, by force if need be, and they lay with the women who served at the door of the tent of meeting.«mt:1 Samuel 2:12»«mt:1 Samuel 2:15»«mt:1 Samuel 2:16»«mt:1 Samuel 2:22» Their father did not restrain them.«mt:1 Samuel 3:13» A sign was announced to Eli: both would die on one day.«mt:1 Samuel 2:34»

## Death

The Israelites sent to Shiloh for the ark, and the two brothers were there with it. The ark was taken and both died.«mt:1 Samuel 4:4»«mt:1 Samuel 4:11» On hearing the news Eli fell and died, and the wife of Phinehas went into labour. As she was dying she named her son Ichabod, saying, "The glory has gone into exile from Israel."«mt:1 Samuel 4:18»«mt:1 Samuel 4:19»«mt:1 Samuel 4:20»«mt:1 Samuel 4:21»

[[picture 2]]

## Descendants

The priest Ahijah, who carried an ephod, was a grandson of Phinehas.«mt:1 Samuel 14:3»

## Names and meaning

Both names are Egyptian, Hophni meaning "tadpole" and Phinehas "the dark-skinned one." The story of the brothers' decline is told side by side with the rise of the boy Samuel, so that their characters stand in contrast.{ejP}

This Phinehas is not Phinehas son of Eleazar, Aaron's grandson.«mt:Exodus 6:25»
"""
jeM=cite('The Jewish Encyclopedia (1906), "Maacah" (E. G. Hirsch and I. M. Price)',JE+'10220-maacah')
maa=f"""The **Maacathites** were the people of Maacah, a small Aramean kingdom east of the Sea of Galilee.{jeM}

[[picture 1]]

## Neighbours of Israel

Their border is named together with that of the Geshurites. Jair son of Manasseh took the region of Argob as far as that border, and it is also named in descriptions of Bashan.«mt:Deuteronomy 3:14»«mt:Joshua 12:5»«mt:Joshua 13:11» The Israelites did not drive out either people, and "Geshur and Maacath have dwelt in the midst of Israel to this day."«mt:Joshua 13:13» The territory lay in the region assigned to the eastern half of the tribe of Manasseh.{jeM}

## War with David

When the Ammonites prepared to fight David, they hired troops from several Aramean states, among them the king of Maacah with a thousand men. Joab led David's army against them.«mt:2 Samuel 10:6»«mt:2 Samuel 10:7»«mt:2 Samuel 10:8»

[[picture 2]]

## Individuals and places

In a list of David's men one is named as a "son of the Maacathite."«mt:2 Samuel 23:34» The town of Abel of Beth-maacah in Naphtali probably took its name from its connection with this kingdom.{jeM}
"""
ejH=cite('Encyclopaedia Judaica (2007), "Hosea, Book of"',EJ+'hosea-book')
jeH=cite('The Jewish Encyclopedia (1906), "Hosea" (E. G. Hirsch and V. Ryssel)',JE+'7894-hosea-the-prophet')
hos=f"""**Hosea** son of Beeri was a prophet of the northern kingdom of Israel. His book dates his activity to the reigns of Uzziah, Jotham, Ahaz and Hezekiah of Judah and of Jeroboam son of Joash of Israel.{H1}{jeH}

[[picture 1]]

## Marriage and children

His message begins with his own household. Told to take "a wife of promiscuity," because the land had turned from Jehovah, he married Gomer daughter of Diblaim.{H1} Their three children were given names that were messages: Jezreel, a threat against the house of Jehu; Lo-Ruchamah, "Not-Pitied"; and Lo-Ammi, "Not-My-People."{H1}

## Message

His book is the first of the twelve Minor Prophets. Most of its oracles announce doom: Israel has forsaken the covenant for other gods and looks to foreign nations for help, and will go into exile. Yet God's love does not cease; punishment is to purify a remnant and bring it back. Love is the central theme.{ejH}

## The unfaithful wife

[[picture 2]]

Later in the book Hosea redeems his faithless wife from another's hands. Some have read the whole account as allegory. The Jewish Encyclopedia of 1906 holds that it is history, and that her unfaithfulness, which Hosea learned of only after the marriage, became for him a symbol of Israel's unfaithfulness to God.{jeH}

## In the New Testament

Paul quotes him by name: "I will call the one who is not my people 'my people.'"«mt:Romans 9:25»

## Traditions

Later Jewish and Christian writers gave various accounts of his birthplace, tribe and burial. The same encyclopedia judges them historically worthless.{jeH}
"""
ncJ=cite('New Catholic Encyclopedia, "Jude Thaddeus, St." (J. A. Lefrançois)',EJ+'jude-thaddeus-st')
jud=f"""**Judas son of James** was one of the twelve apostles, distinct from Judas Iscariot.«mt:Luke 6:16»

[[picture 1]]

## In the lists

He appears in Luke's list of the Twelve and again in Acts.«mt:Luke 6:16»{A1} The lists in Matthew and Mark have Thaddaeus in the corresponding place,«mt:Matthew 10:3» perhaps, the New Catholic Encyclopedia suggests, to avoid confusing him with Iscariot.{ncJ}

## His question

The Gospel of John records one saying of "Judas — not Iscariot," who is identified with him: "Lord, what has happened, that you are about to show yourself to us and not to the world?" Jesus answered that he and the Father would make their home with whoever loved him and kept his word.«mt:John 14:22»«mt:John 14:23»{ncJ}

[[picture 2]]

## Son or brother?

Luke's phrase is literally "Judas of James." Catholic tradition has usually read it as "brother of James" and identified him with the Jude who wrote the New Testament letter and calls himself brother of James. The ordinary meaning of the phrase, however, is "son of James," which would make him the son of an otherwise unknown man.{ncJ}

## Traditions

Accounts of his later preaching and martyrdom are completely unreliable, in the judgment of the same work. In art he is shown with a halberd, and he is commemorated with Simon the apostle on 28 October.{ncJ}

## About the sources

The reference work cited here is Catholic.
"""
eS=cite('Encyclopaedia Judaica (2007), "Samaritans" (B. Tsedaka and others)',EJ+'samaritans')
nS=cite('New Catholic Encyclopedia, "Samaritans" (T. A. Caldwell)',EJ+'samaritans-0')
smr=f"""The **Samaritans** are a religious community related to the Jews, centred since Hellenistic times near Mount Gerizim at the site of modern Nablus. Their name comes from Samaria, though they themselves explain it as "those who observe" the Law.{nS}

[[picture 1]]

## Origins

Their origins are problematic: the sources are late and the non-Samaritan ones tend to be hostile. One account derives them from the northern tribes, of whom only a small proportion were deported by the Assyrians. Samaritan tradition holds that theirs is the original Israelite faith, with its sanctuary on Mount Gerizim, and that the break came when the priest Eli set up a rival worship at Shiloh.{eS} The New Catholic Encyclopedia judges the old Jewish charge that they were merely imported foreigners exaggerated and polemical. The rift with Judah widened after the exile, over the temple, the walls of Jerusalem, intermarriage and the place of worship, and about 128 BCE John Hyrcanus destroyed their shrine.{nS}

## In the Gospels

"Jews have no dealings with Samaritans," John remarks.«mt:John 4:9» A Samaritan village refused to receive Jesus, and he rebuked the disciples who wanted fire called down on it.«mt:Luke 9:52»«mt:Luke 9:53»«mt:Luke 9:54»«mt:Luke 9:55» Yet he made a Samaritan the model of compassion,«mt:Luke 10:33» and of ten men cleansed it was a Samaritan who returned to give thanks.«mt:Luke 17:16»«mt:Luke 17:17» To a Samaritan woman he said that the hour was coming when the Father would be worshipped neither on her mountain nor in Jerusalem, and many from her town believed.«mt:John 4:21»«mt:John 4:39» Later Philip preached in Samaria, and Peter and John were sent there.«mt:Acts 8:5»«mt:Acts 8:14»

[[picture 2]]

## Belief and survival

Their scripture is the Pentateuch alone. Their creed affirms faith in God, in Moses, in the Law, in Mount Gerizim and in a day of judgment, and they await a figure often explained as "He Who Shall Return." {nS} There were once many more of them; by 2005 the community numbered around five hundred.{eS}
"""
pub([
("phi","Hophni and Phinehas","The sons of Eli, priests at Shiloh",phi,[("Capture of the Ark by the Philistines","The capture of the ark."),("Death of Eli","The ark amid the fighting, in an illuminated manuscript.")]),
("maa","Maacathites","A small Aramean people of Bashan",maa,[("Golan Heights Mount Hermon landscape","Mount Hermon under snow."),("Tel Abel Beth Maacah excavation","Excavations at Tel Abel Beth Maacah.")]),
("hos","Hosea (prophet)","Prophet of the northern kingdom",hos,[("Prophet Hosea icon","The prophet Hosea."),("Hosea and Gomer miniature","Hosea and Gomer.")]),
("jud","Judas (son of James)","One of the Twelve",jud,[("Saint Jude Thaddeus apostle painting","The apostle Jude Thaddeus."),("El Greco Saint Jude Thaddeus","El Greco's Saint Jude.")]),
("smr","Samaritans","A community of Mount Gerizim",smr,[("Samaritans Mount Gerizim Passover","Samaritans on Mount Gerizim."),("Samaritan Pentateuch scroll","A Samaritan scroll of the Pentateuch.")]),
])
