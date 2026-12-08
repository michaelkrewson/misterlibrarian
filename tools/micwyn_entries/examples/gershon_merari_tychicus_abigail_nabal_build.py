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

ejG=cite('Encyclopaedia Judaica (2007), "Gershon, Gershonites" (S. Balter and S. D. Sperling)',EJ+'gershon-gershonites')
jeL2=cite('The Jewish Encyclopedia (1906), "Levites"','https://jewishencyclopedia.com/articles/9866-levites-temple-servants')
ger=f"""**Gershon** was the eldest son of Levi{ejG} and the ancestor of the Gershonites, one of the three great divisions of the Levites, beside those descended from his brothers Kohath and Merari.«mt:Genesis 46:11»«mt:Numbers 3:17»

[[picture 1]]

## Family

His sons were Libni and Shimei, from whom came the clans of the Libnites and the Shimeites.«mt:Numbers 3:18»«mt:Numbers 3:21» The count of Gershonite males a month old and upward was 7,500,«mt:Numbers 3:22» and of those from thirty to fifty who were fit for service, 2,630.«mt:Numbers 4:40»

## Service at the tabernacle

The Gershonites camped behind the tabernacle, to the west.«mt:Numbers 3:23» Their charge was its fabrics: the coverings of the tent, the screens for the entrances, the hangings of the court and the cords.«mt:Numbers 3:25»«mt:Numbers 3:26» They worked under Ithamar, son of Aaron,«mt:Numbers 4:28» and were given two wagons and four oxen for the work.«mt:Numbers 7:7»

[[picture 2]]

## Cities

In the settlement of the land they received thirteen cities from the tribes of Issachar, Asher and Naphtali and the half-tribe of Manasseh in Bashan.«mt:Joshua 21:6»

## Later history

Chronicles usually spells the name Gershom. The guild of temple singers called the Asaphites was said to be descended from him, and Asaphites are reported to have taken up residence in Jerusalem after the exile. The Encyclopaedia Judaica suggests that the tradition making Gershon the firstborn arose when his clan was important, although in the ranking of the Levites the Kohathites, who carried the sacred vessels, seem to stand higher.{ejG}

Moses also had a son named Gershom, who is a different person.«mt:Exodus 2:22»
"""
mer=f"""**Merari** was a son of Levi, listed third after Gershon and Kohath, and the ancestor of the Merarites, one of the three great divisions of the Levites.«mt:Genesis 46:11»«mt:Exodus 6:16»{jeL2}

[[picture 1]]

## Family

His sons were Mahli and Mushi, heads of the clans of the Mahlites and the Mushites.«mt:Numbers 3:20»«mt:Numbers 3:33» The count of Merarite males a month old and upward was 6,200,«mt:Numbers 3:34» and of those from thirty to fifty who were fit for service, 3,200.«mt:Numbers 4:44»

## Service at the tabernacle

The Merarites camped on the north side of the tabernacle under their chieftain Zuriel son of Abihail.«mt:Numbers 3:35» Theirs was the framework: the frames, bars, pillars and sockets, and the pillars of the court with their sockets, pegs and cords.«mt:Numbers 3:36»«mt:Numbers 3:37» They worked under Ithamar, son of Aaron.«mt:Numbers 4:33»

[[picture 2]]

They were given four wagons and eight oxen "according to their work," twice as many as the Gershonites.«mt:Numbers 7:7»«mt:Numbers 7:8» On the march the sons of Gershon and of Merari set out carrying the tabernacle ahead of the Kohathites, and it was set up before the holy things arrived.«mt:Numbers 10:17»«mt:Numbers 10:21»

## Cities

The Merarites received twelve cities from the tribes of Reuben, Gad and Zebulun, among them Ramoth in Gilead, a city of refuge.«mt:Joshua 21:7»«mt:Joshua 21:38»«mt:Joshua 21:40»
"""
neT=cite('The Catholic Encyclopedia (1912), "St. Tychicus" (F. Mershman)',NA+'15106c.htm')
tyc=f"""**Tychicus** was a companion of the apostle Paul and a carrier of his letters. He came from the Roman province of Asia.«mt:Acts 20:4»{neT}

[[picture 1]]

## With Paul

He is named among those who accompanied Paul on the journey that took Paul through Greece and Macedonia.«mt:Acts 20:2»«mt:Acts 20:3»«mt:Acts 20:4» The Catholic Encyclopedia calls him Paul's constant companion and supposes that he was probably born at Ephesus.{neT}

## Letter carrier

The letter to the Ephesians calls him "the beloved brother and faithful servant in the Lord" and says that he is being sent to tell its readers how Paul is and to encourage them.«mt:Ephesians 6:21»«mt:Ephesians 6:22» The letter to the Colossians says much the same, adding that he is a "fellow slave," and sends Onesimus with him.«mt:Colossians 4:7»«mt:Colossians 4:8»«mt:Colossians 4:9»

[[picture 2]]

## Later missions

Writing to Titus, Paul proposes to send either Artemas or Tychicus to him, so that Titus can join Paul at Nicopolis for the winter.«mt:Titus 3:12» In the second letter to Timothy Paul says, "Tychicus I sent to Ephesus."«mt:2 Timothy 4:12»

## Traditions

Nothing certain is known of his later life. Several cities have claimed him as their bishop, among them Colophon and Chalcedon, and his feast is kept on 29 April.{neT}

## About the sources

The reference work cited here is Catholic.
"""
ejA=cite('Encyclopaedia Judaica (2007), "Abigail"',EJ+'abigail')
abg=f"""**Abigail** was the wife of Nabal, a rich sheep owner,«mt:1 Samuel 25:2» and after his death a wife of King David. She is described as "good of understanding and beautiful of form."«mt:1 Samuel 25:3»

[[picture 1]]

## The meeting with David

David, then living in the wilderness with an armed band, asked Nabal for a gift at sheep-shearing time and was insulted.«mt:1 Samuel 25:10»«mt:1 Samuel 25:11» Warned by one of the young men of the household, Abigail loaded donkeys with bread, wine, mutton, grain, raisins and figs and went to meet him, telling her husband nothing.«mt:1 Samuel 25:14»«mt:1 Samuel 25:18»«mt:1 Samuel 25:19»

She fell at David's feet, took the blame on herself, and argued that Jehovah was keeping him from bloodguilt. The life of her lord, she said, would be "bound in the bundle of life with Jehovah your God."«mt:1 Samuel 25:24»«mt:1 Samuel 25:26»«mt:1 Samuel 25:29» David blessed her good sense, accepted what she had brought and sent her home in peace.«mt:1 Samuel 25:32»«mt:1 Samuel 25:33»«mt:1 Samuel 25:35»

## David's wife

When Nabal died some ten days later, David sent for her, and she became his wife.«mt:1 Samuel 25:38»«mt:1 Samuel 25:39»«mt:1 Samuel 25:42» She went with him to Gath and to Hebron,«mt:2 Samuel 2:1» and was among the captives carried off by the Amalekites whom David rescued.«mt:1 Samuel 27:3»«mt:2 Samuel 2:2»«mt:1 Samuel 30:5»«mt:1 Samuel 30:18» Her son was Chileab, David's second,«mt:2 Samuel 3:3» who is called Daniel in Chronicles.{ejA}

[[picture 2]]

## In Jewish tradition

The Midrash praises her beauty, wisdom and gift of prophecy, and counts her with Sarah, Rahab and Esther as the four most beautiful women in the world. Yet her request that David remember her was judged unbecoming in a married woman.{ejA}

## Another Abigail

A second Abigail was the mother of Amasa, Absalom's army commander. She is called the daughter of Nahash and sister of Zeruiah.«mt:2 Samuel 17:25» Chronicles makes her a sister of David.{ejA}
"""
ejN=cite('Encyclopaedia Judaica (2007), "Nabal" (Y. Aharoni and others)',EJ+'nabal')
ejN2=cite('Encyclopaedia Judaica (2007), "Nabal"',EJ+'nabal')
nab=f"""**Nabal** was a wealthy man of Maon whose refusal to help David nearly brought destruction on his household. He was the first husband of Abigail.«mt:1 Samuel 25:2»«mt:1 Samuel 25:3»

[[picture 1]]

## The man

His business was at Carmel, a town near Maon southeast of Hebron on the edge of the desert of Judah,{ejN} where he had three thousand sheep and a thousand goats. A Calebite, he is described as "harsh and evil in his deeds."«mt:1 Samuel 25:2»«mt:1 Samuel 25:3»

## The refusal

At the shearing David sent ten young men to ask for a gift, pointing out that his band had taken nothing from Nabal's shepherds.«mt:1 Samuel 25:5»«mt:1 Samuel 25:7»«mt:1 Samuel 25:8» One of Nabal's own men said that they had been "a wall around us, both by night and by day."«mt:1 Samuel 25:16» But Nabal answered, "Who is David? And who is the son of Jesse?" and likened him to a runaway servant.«mt:1 Samuel 25:10» David set out with about four hundred armed men.«mt:1 Samuel 25:13»

[[picture 2]]

## The name

Abigail, interceding, punned on her husband's name: "Nabal is his name, and folly is with him."«mt:1 Samuel 25:25»{ejN}

## Death

She came home to find him holding a feast "like the feast of a king," very drunk. When she told him in the morning, "his heart died within him, and he became as a stone"; about ten days later Jehovah struck him and he died.«mt:1 Samuel 25:36»«mt:1 Samuel 25:37»«mt:1 Samuel 25:38» The Encyclopaedia Judaica calls it a death by stroke, and judges the story one of the finest narratives in the Bible and a faithful picture of life among the prosperous stockmen on the edge of the Judean desert.{ejN}

## In Jewish tradition

Later teachers painted him as a scoundrel who denied God, and noted that the Hebrew letters of his name are those of Laban. One explanation of the ten days is that God was giving him time to repent.{ejN2}
"""
pub([
("ger","Gershon","Eldest son of Levi",ger,[("Tabernacle in the wilderness illustration","The tabernacle, whose coverings and hangings the Gershonites carried."),("Levites carrying tabernacle illustration","Levites and the tabernacle.")]),
("mer","Merari","Son of Levi",mer,[("Tabernacle boards sockets illustration","The framework of the tabernacle, the charge of the Merarites."),("Tabernacle camp of Israel plan","The camp of Israel around the tabernacle.")]),
("tyc","Tychicus","Companion of Paul",tyc,[("Tychicus saint icon","Saint Tychicus."),("Papyrus 46 Ephesians","A page of Papyrus 46.")]),
("abg","Abigail (wife of David)","Wife of Nabal and then of David",abg,[("Rubens David and Abigail painting","Abigail meets David with provisions."),("David and Abigail 17th century painting","Abigail kneels before David.")]),
("nab","Nabal","Rich man of Maon",nab,[("Sheep flock Judean desert","A flock in the Judean desert."),("Guido Reni David and Abigail","Abigail, Nabal's wife, goes to meet David.")]),
])
