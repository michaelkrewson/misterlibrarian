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

ejA=cite('Encyclopaedia Judaica, "Amasa" (J. Segal)',EJ+'amasa')
ejB=cite('Encyclopaedia Judaica, "Barzillai" (I. M. Ta-Shma)',EJ+'barzillai')
ejH=cite('Encyclopaedia Judaica, "Hushai the Archite" (T. S. Frymer)',EJ+'hushai-archite')
ejJ=cite('Encyclopaedia Judaica, "Jonathan" (S. Balter)',EJ+'jonathan')
isE=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Eunice" (J. Rutherfurd)','https://www.internationalstandardbible.com/E/eunice.html')
K1=P("1 Kings",1); T1=P("2 Timothy",1)

ama=f"""**Amasa** was a kinsman of David who commanded Absalom's army in his rebellion, was then offered command of David's own, and was killed by Joab.«mt:2 Samuel 17:25»«mt:2 Samuel 19:13»

[[picture 1]]

## Family

His mother was Abigal, sister of Joab's mother Zeruiah; his father was Ithra, or Jether.«mt:2 Samuel 17:25»«mt:1 Kings 2:5» Accounts differ on whether his father was an Israelite or an Ishmaelite.{ejA}

## Two armies

Absalom set him over the army in place of Joab.«mt:2 Samuel 17:25» After the revolt failed, David sent him word that he should be commander in Joab's place, calling him "my bone and my flesh."«mt:2 Samuel 19:13» The Encyclopaedia Judaica reads this as an attempt to reconcile him and the hostile elements in Judah.{ejA}

## Death

Told to summon the men of Judah within three days Amasa took longer than the time set.«mt:2 Samuel 20:4»«mt:2 Samuel 20:5» The summons was meant to put down the revolt of Sheba son of Bichri.{ejA} At the great stone in Gibeon, Joab greeted him, took him by the beard as if to kiss him, and killed him with a sword.«mt:2 Samuel 20:8»«mt:2 Samuel 20:9»«mt:2 Samuel 20:10» David later reminded Solomon of what Joab had done.«mt:1 Kings 2:5»

## Another Amasa?

Josef Segal judges that he can probably be identified with Amasai, a leader of warriors who joined David earlier, though this requires further assumptions. It would help explain why he sided with Absalom.{ejA}
"""

hus=f"""**Hushai** the Archite was David's friend, who stayed in Jerusalem during Absalom's revolt to defeat the advice of Ahithophel.«mt:2 Samuel 15:32»«mt:2 Samuel 15:34»

[[picture 1]]

## Sent back

He met the fleeing David at the summit, his tunic torn and soil on his head. David asked him to return, offer Absalom his service, and pass on what he heard through the priests' sons, Ahimaaz and Jonathan.«mt:2 Samuel 15:32»«mt:2 Samuel 15:34»«mt:2 Samuel 15:36»

## The contest of advice

Absalom accepted him. When Ahithophel had given his plan, Hushai said that it was not good this time: David and his men were fighters, and Absalom should first gather all Israel and go into battle in person. Absalom and the men of Israel judged his advice better.«mt:2 Samuel 16:16»«mt:2 Samuel 17:7»«mt:2 Samuel 17:8»«mt:2 Samuel 17:11»«mt:2 Samuel 17:14» Hushai then sent word to David to cross over without delay.«mt:2 Samuel 17:15»«mt:2 Samuel 17:16»

## Title and family

Chronicles lists him as holding the office of the king's friend. The name Archite points to a clan on the border of Ephraim and Benjamin, and Baana son of Hushai, one of Solomon's officers, is probably his son.{ejH}«mt:1 Kings 4:16»
"""

bar=f"""**Barzillai** the Gileadite was a wealthy man of Rogelim who supplied David during Absalom's revolt.{ejB}«mt:2 Samuel 19:32»

[[picture 1]]

## At Mahanaim

With Shobi of Rabbah and Machir of Lo-debar, he brought bedding, vessels and food for David and his people, who were "hungry and weary and thirsty in the wilderness."«mt:2 Samuel 17:27»«mt:2 Samuel 17:28»«mt:2 Samuel 17:29»

## The invitation

When David returned, Barzillai, then eighty, came down to see him over the Jordan. The king invited him to live at Jerusalem, but he answered that he was too old to enjoy it and wished to die in his own city, by the grave of his father and mother. He sent Chimham in his place, and the king kissed Barzillai and blessed him.«mt:2 Samuel 19:31»«mt:2 Samuel 19:32»«mt:2 Samuel 19:35»«mt:2 Samuel 19:37»«mt:2 Samuel 19:39»

## Afterward

Later David told Solomon to show kindness to Barzillai's sons.«mt:1 Kings 2:7» After the exile, priestly families that claimed descent from him were disqualified from the priesthood.{ejB}

## Another Barzillai

The Bible also names a Barzillai of Meholah, father of a son-in-law of Saul; it has been suggested that the two are the same.{ejB}
"""

jon=f"""**Jonathan** son of Abiathar was a priest's son in the time of David who carried news to the king during Absalom's revolt. He is not the Jonathan who was Saul's son.{ejJ}«mt:2 Samuel 15:27»

[[picture 1]]

## The messenger

David sent him back to Jerusalem with Ahimaaz son of Zadok, to bring him whatever their fathers learned.«mt:2 Samuel 15:27»«mt:2 Samuel 15:36» The two waited at En-rogel, where a servant girl brought them messages. A young man saw them and told Absalom, and they went down a well in a courtyard at Bahurim, and a woman spread a covering over it and scattered grain on top. When the searchers had gone, they came up and warned David, who crossed the Jordan by morning.«mt:2 Samuel 17:17»«mt:2 Samuel 17:18»«mt:2 Samuel 17:19»«mt:2 Samuel 17:21»«mt:2 Samuel 17:22»

## Solomon's accession

Later he brought Adonijah the news that David had made Solomon king.{K1} Like his father he had supported Adonijah. Nothing more is said of him, and he probably fell into disgrace with Abiathar.{ejJ}
"""

eun=f"""**Eunice** was the mother of Timothy, Paul's companion.{isE}{T1}

[[picture 1]]

## At Lystra

She was a believing Jewish woman, and Timothy's father was a Greek.«mt:Acts 16:1»

## Her faith

Paul speaks of the unfeigned faith that dwelt first in Timothy's grandmother Lois and his mother Eunice.{T1} Timothy had known the sacred writings from infancy, and was urged to remember from whom he had learned.«mt:2 Timothy 3:14»«mt:2 Timothy 3:15»

## The name

Her name is Greek and means "conquering well." This might suggest that she was a Gentile, but Acts shows otherwise. Lois was in all probability her mother.{isE}
"""

pub([("amasa","Amasa","Commander for Absalom, then for David",ama,[("Joab slaying Amasa engraving","Joab and Amasa.")]),
("hushai","Hushai the Archite","David's friend at Absalom's court",hus,[("Hushai Absalom counsel engraving","Hushai before Absalom.")]),
("barzillai","Barzillai the Gileadite","The old man who fed David",bar,[("David and Barzillai painting","David and Barzillai.")]),
("jonathanab","Jonathan son of Abiathar","A messenger for David",jon,[("Jonathan and Ahimaaz hidden in the well","The messengers hidden in the well.")]),
("eunice","Eunice (mother of Timothy)","A believing mother at Lystra",eun,[("Rembrandt Timothy and his grandmother Lois","Timothy with his grandmother Lois.")])])
