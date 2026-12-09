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

ejB=cite('Encyclopaedia Judaica (2007), "Benaiah" (Yehoshua M. Grintz)',EJ+'benaiah')
ejAs=cite('Encyclopaedia Judaica (2007), "Asahel"',EJ+'asahel')
ejI=cite('Encyclopaedia Judaica (2007), "Ish-Bosheth" (Bustanay Oded)',EJ+'ish-bosheth')
jeI=cite('The Jewish Encyclopedia (1906), "Ish-bosheth" (Emil G. Hirsch and M. Seligsohn)',JE+'8250-ish-bosheth')
ejAh=cite('Encyclopaedia Judaica (2007), "Ahimaaz"',EJ+'ahimaaz')
ejIt=cite('Encyclopaedia Judaica (2007), "Ittai"',EJ+'ittai')
K1=P("1 Kings",1)
ejAsa=cite('Encyclopaedia Judaica (2007), "Asahel," section "In the Aggadah"',EJ+'asahel')

ben=f"""**Benaiah** son of Jehoiada was a warrior from Kabzeel who commanded David's guard and became head of the army under Solomon.«mt:2 Samuel 23:20»«mt:2 Samuel 23:23»«mt:1 Kings 2:35»

[[picture 1]]

## Exploits

He is credited with striking "the two Ariels of Moab," with killing a lion in a pit on a snowy day, and with taking an Egyptian's spear while armed only with a rod and killing him with it.«mt:2 Samuel 23:20»«mt:2 Samuel 23:21» He was honoured above the thirty, though he did not reach the three, and David set him over his guard.«mt:2 Samuel 23:22»«mt:2 Samuel 23:23» He also commanded the Cherethites and Pelethites.«mt:2 Samuel 8:18»«mt:2 Samuel 20:23»

## Solomon's accession

Benaiah did not side with Adonijah. David summoned him with Zadok and Nathan to have Solomon anointed, and Benaiah answered "Amen!" They brought Solomon to Gihon on David's mule, where Zadok anointed him.{K1}

## Under Solomon

At Solomon's command Benaiah put to death Adonijah, then Joab, who had taken refuge at the altar of the Tent of Jehovah, and later Shimei.«mt:1 Kings 2:25»{ejB}«mt:1 Kings 2:29»«mt:1 Kings 2:34»«mt:1 Kings 2:46» The king gave him Joab's place over the army.«mt:1 Kings 2:35»«mt:1 Kings 4:4»

## A note on the guard

The Encyclopaedia Judaica reports that some scholars identify the guard Benaiah headed with the Cherethites and Pelethites.{ejB}
"""

asa=f"""**Asahel**, son of David's sister Zeruiah and brother of Joab and Abishai, was a swift runner among David's men who was killed by Abner.«mt:2 Samuel 2:18»«mt:2 Samuel 2:23»{ejAs}

[[picture 1]]

## The pursuit

Asahel was "light of foot, like one of the gazelles that are in the field." After a battle at Gibeon went against Abner, Asahel chased him and would not turn aside.«mt:2 Samuel 2:17»«mt:2 Samuel 2:18»«mt:2 Samuel 2:19» Abner twice urged him to stop, asking how he could face Joab if he struck him down.«mt:2 Samuel 2:21»«mt:2 Samuel 2:22» When he refused, Abner struck him with the back end of his spear, and he died on the spot. He was buried in his father's tomb at Bethlehem.«mt:2 Samuel 2:23»«mt:2 Samuel 2:32»

## The revenge

Joab later drew Abner aside in the gate of Hebron and killed him "for the blood of Asahel his brother."«mt:2 Samuel 3:27»«mt:2 Samuel 3:30»

## A later list

The first book of Chronicles names Asahel as commander of David's division for the fourth month. Since he died early in the reign, some scholars think his name was entered to honour him, while others question the list.{ejAs}

## In Jewish tradition

The rabbis said that he was so light that he could run over ears of grain without breaking them.{ejAsa}
"""

ish=f"""**Ish-bosheth** was a son of Saul who reigned over Israel for two years while David ruled Judah.«mt:2 Samuel 2:8»«mt:2 Samuel 2:10»

[[picture 1]]

## The name

His original name was Eshbaal, as it appears in the books of Chronicles. The element "baal" was later replaced by "bosheth," a word for shame.{jeI}

## King at Mahanaim

After Saul's death{ejI} Abner, the commander of Saul's army, took him across to Mahanaim and made him king. He was forty years old.«mt:2 Samuel 2:8»«mt:2 Samuel 2:9»«mt:2 Samuel 2:10» Bustanay Oded judges that he was king in title and dependent on Abner, who held the real authority.{ejI}

## The quarrel with Abner

Ish-bosheth asked Abner why he had gone in to Saul's concubine Rizpah. Abner angrily swore to transfer the kingdom to David, and the king, afraid of him, could not answer.«mt:2 Samuel 3:7»«mt:2 Samuel 3:8»«mt:2 Samuel 3:9»«mt:2 Samuel 3:10»«mt:2 Samuel 3:11» At David's demand he also had Michal taken from the man she was with, to be returned to David.{jeI}«mt:2 Samuel 3:14»«mt:2 Samuel 3:15»

## Death

When he heard that Abner was dead, "his hands grew slack." Two men, Rechab and Baanah, entered his house during the midday rest, killed him on his bed and took his head to David at Hebron.«mt:2 Samuel 4:1»«mt:2 Samuel 4:5»«mt:2 Samuel 4:7»«mt:2 Samuel 4:8» David had them put to death and buried the head in Abner's grave.«mt:2 Samuel 4:12»
"""

ahi=f"""**Ahimaaz** son of Zadok the priest served David as a secret messenger during Absalom's revolt and was known as a runner.«mt:2 Samuel 15:36»«mt:2 Samuel 18:27»{ejAh}

[[picture 1]]

## The hidden messenger

David sent Zadok back to Jerusalem with Ahimaaz and Abiathar's son Jonathan, so that the sons could bring him news.«mt:2 Samuel 15:27»«mt:2 Samuel 15:36» The two waited at En-rogel. Seen and reported to Absalom, they hid in a well in a courtyard at Bahurim, where a woman spread a covering with grain over its mouth. Afterward they reached David and urged him to cross the water.«mt:2 Samuel 17:17»«mt:2 Samuel 17:18»«mt:2 Samuel 17:19»«mt:2 Samuel 17:20»«mt:2 Samuel 17:21»

## The run to the king

After the battle Ahimaaz begged to carry the news. Joab refused because the king's son was dead and sent a Cushite instead, but Ahimaaz insisted, took the way of the plain and passed him.«mt:2 Samuel 18:19»«mt:2 Samuel 18:20»«mt:2 Samuel 18:21»«mt:2 Samuel 18:23» David, told that the first runner ran like Ahimaaz, said that a good man came with good tidings.«mt:2 Samuel 18:27» Ahimaaz announced the victory but, asked about Absalom, said only that he had seen a great tumult. The Cushite then brought word of the death.«mt:2 Samuel 18:28»«mt:2 Samuel 18:29»«mt:2 Samuel 18:32»

## Others of the name

Saul's father-in-law was an Ahimaaz, and so was a son-in-law of Solomon who governed Naphtali. Some identify the latter with Zadok's son.{ejAh}
"""

itt=f"""**Ittai the Gittite**, a man of Gath, was a foreign soldier who stayed loyal to David during Absalom's revolt.{ejIt}«mt:2 Samuel 15:19»«mt:2 Samuel 15:21»

[[picture 1]]

## The pledge

As David fled Jerusalem he urged Ittai to turn back, since he was a foreigner and an exile who had only just arrived.«mt:2 Samuel 15:19»«mt:2 Samuel 15:20» Ittai swore that wherever the king might be, "whether for death or for life, there your servant will be." David let him cross over with his men and their little ones.«mt:2 Samuel 15:21»«mt:2 Samuel 15:22»

## Commander

For the battle David divided his forces into thirds under Joab, Abishai and Ittai, and charged all three to deal gently with Absalom.«mt:2 Samuel 18:2»«mt:2 Samuel 18:5»

## In scholarship

The Encyclopaedia Judaica describes him as the leader of a unit of six hundred Gittite mercenaries, and finds in his oath words that recall Ruth's pledge to Naomi.{ejIt}

## Another Ittai

One of David's "mighty men," a Benjaminite of Gibeah, bore the same name.{ejIt}
"""

pub([("benaiah","Benaiah son of Jehoiada","David's guard captain and Solomon's general",ben,[("Benaiah slays lion in pit snow painting","Benaiah and the lion.")]),
("asahel","Asahel (brother of Joab)","The runner who would not turn aside",asa,[("Abner slays Asahel engraving","Abner and Asahel.")]),
("ishbosheth","Ish-bosheth","Saul's son who reigned two years",ish,[("Ish-bosheth son of Saul engraving","Ish-bosheth, Saul's son.")]),
("ahimaaz","Ahimaaz son of Zadok","The runner who brought David news",ahi,[("Ahimaaz and Jonathan hidden in the well Bahurim","The messengers hidden at Bahurim.")]),
("ittai","Ittai the Gittite","The foreigner who would not leave David",itt,[("Tissot Ittai David","Ittai pledges himself to David.")])])
