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

K1=P("1 Kings",1); C=P("1 Corinthians",15); G1=P("Galatians",1); G2=P("Galatians",2); Ja=P("James",1); Ju=P("Jude",1)
naB=cite('The Catholic Encyclopedia (1907), "The Brethren of the Lord" (F. Bechtel)',NA+'02767a.htm')
je=cite('The Jewish Encyclopedia (1906), "James" (K. Kohler)',JE+'8507-james')
na=cite('The Catholic Encyclopedia (1910), "St. James the Less" (A. Camerlynck)',NA+'08280a.htm')
jam=f"""**James**, called "the Lord's brother," was a brother of Jesus who became a leading figure of the congregation at Jerusalem.{G1}«mt:Acts 15:13» Later writers gave him the name James the Just.{je}

[[picture 1]]

## During Jesus' ministry

James heads the lists of Jesus' brothers, with Joses, Judas and Simon.«mt:Mark 6:3» John says that "not even his own brothers believed in him."«mt:John 7:5»

## In Jerusalem

Paul names James among those who saw the risen Jesus.{C} On his visit to Jerusalem he saw no other apostle "except James the Lord's brother," and he later counts James, Cephas and John as those "who seemed to be pillars."{G1}{G2} Peter, freed from prison, asked that the news be taken to James.«mt:Acts 12:17» At the meeting that debated what to require of believers from the nations, James gave as his judgment that they should not be troubled, but should be written to and told to abstain from things polluted by idols, from sexual immorality, from what is strangled and from blood.«mt:Acts 15:19»«mt:Acts 15:20» When some came from James to Antioch, Cephas drew back from eating with people of the nations.{G2} Later, in Jerusalem, Paul went in to see James, with all the elders present.«mt:Acts 21:18»

## Death

Josephus writes that the high priest Anan had James, "the brother of Jesus," the so-called Christ, brought with others before the Sanhedrin as a lawbreaker and handed over to be stoned, an act that angered fair-minded citizens. Hegesippus tells a fuller story in which James is thrown from the temple, stoned and finally killed with a fuller's club.{je} Hegesippus, who wrote about the middle of the second century, also portrays James as an ascetic who drank no wine and let no razor touch his head.{na}

## Relationship and identity

How James was Jesus' brother is disputed. The Jewish Encyclopedia speaks of Jesus' brothers as younger than he, and most Protestant interpreters have taken them to be sons of Mary and Joseph.{je}{naB} Some early Christians held that James was a son of Joseph by an earlier marriage.{je} Catholic writers have taken him to be a cousin.{naB} Most of their interpreters also identify him with the apostle James son of Alphaeus, an identification that many critics contest.{na}

The letter of James opens in the name of James, "a slave of God and of the Lord Jesus Christ," and the writer of Jude calls himself "brother of James."{Ja}{Ju} The Catholic Encyclopedia holds that this last James is certainly the Lord's brother.{na} He is not the apostle James son of Zebedee, who was put to death with a sword.«mt:Acts 12:2»{je}
"""
ejB=cite('Encyclopaedia Judaica (2007), "Baasha" (H. Reviv)',EJ+'baasha')
baa=f"""**Baasha**, son of Ahijah, of the house of Issachar, was a king of Israel who took the throne by killing Nadab, son of Jeroboam.«mt:1 Kings 15:25»«mt:1 Kings 15:27»«mt:1 Kings 15:28» He reigned twenty-four years at Tirzah.«mt:1 Kings 15:33» The Encyclopaedia Judaica dates him to 906–883 BCE.{ejB}

[[picture 1]]

## Seizure of power

The blow was struck at Gibbethon, a Philistine town that Nadab was besieging. Once king, Baasha destroyed the whole house of Jeroboam, leaving none alive.«mt:1 Kings 15:27»«mt:1 Kings 15:29» He may have been an officer in Nadab's army. His coup ended the dominance of the tribe of Ephraim over the others.{ejB}

## War with Judah

There was war between him and King Asa of Judah throughout.«mt:1 Kings 15:16» Baasha fortified Ramah, a height north of Jerusalem,{ejB} to stop movement to and from Asa. Asa sent silver and gold to Ben-hadad of Aram to break his covenant with Israel; when the Aramean army struck Ijon, Dan, Abel-beth-maacah, Chinneroth and Naphtali, Baasha gave up the work. Asa then carried off his building materials and used them for Geba and Mizpah.«mt:1 Kings 15:17»«mt:1 Kings 15:18»«mt:1 Kings 15:19»«mt:1 Kings 15:20»«mt:1 Kings 15:21»«mt:1 Kings 15:22»

## Condemnation and the end of his house

Baasha walked in the way of Jeroboam, and the prophet Jehu son of Hanani announced that his house would share the fate of Jeroboam's.«mt:1 Kings 15:34»«mt:1 Kings 16:1»«mt:1 Kings 16:3» Baasha died and was buried at Tirzah, and his son Elah succeeded him. Zimri then wiped out the family.«mt:1 Kings 16:6»«mt:1 Kings 16:11»«mt:1 Kings 16:12»
"""
ejP=cite('Encyclopaedia Judaica (2007), "Potiphar" (A. R. Schulman)',EJ+'potiphar')
ejPa=cite('Encyclopaedia Judaica (2007), "Potiphar," section "In the Aggadah"',EJ+'potiphar')
pot=f"""**Potiphar** was the Egyptian who bought Joseph. Genesis calls him an official of the court and "chief of the executioners."«mt:Genesis 37:36»«mt:Genesis 39:1»

[[picture 1]]

## Joseph in his house

Joseph found favour with him and was put in charge of his house and all he owned, and the house prospered for Joseph's sake.«mt:Genesis 39:4»«mt:Genesis 39:5» Potiphar's wife pressed Joseph to lie with her. When he fled, leaving his garment in her hand, she accused him, and her husband in anger put him in the prison where the king's prisoners were held.«mt:Genesis 39:7»«mt:Genesis 39:12»«mt:Genesis 39:17»«mt:Genesis 39:19»«mt:Genesis 39:20» That prison was in the house of the chief of the executioners, who later assigned Joseph to attend two imprisoned officials of Pharaoh.«mt:Genesis 40:2»«mt:Genesis 40:3»«mt:Genesis 40:4»

## Name and title

The name reflects an Egyptian one meaning "the one whom the sun god Re has given." His titles may translate Egyptian ones, the second a title for the king's butler or cook that was borne by very high officials; on that reading he was chief of the cooks. The name and title have been taken to show that the story was written down no earlier than the late Twentieth Dynasty. The attempted seduction also has a parallel in the Egyptian "Tale of the Two Brothers."{ejP}

## In Jewish tradition

The sages identified him with Potiphera, whose daughter Joseph married.«mt:Genesis 41:45» One tradition holds that he doubted his wife's account, since otherwise he would have put Joseph to death.{ejPa}
"""
jeA=cite('The Jewish Encyclopedia (1906), "Ahinoam" (I. M. Price)',JE+'990-ahinoam')
ahi=f"""**Ahinoam of Jezreel** was a wife of David and the mother of Amnon, his firstborn.«mt:1 Samuel 25:43»«mt:2 Samuel 3:2»

[[picture 1]]

## With David in flight

She is named beside Abigail, the widow of Nabal. The two women were with David when he lived under Achish at Gath.«mt:1 Samuel 27:3» Amalekite raiders took them captive, and David rescued them.«mt:1 Samuel 30:5»«mt:1 Samuel 30:18»

## At Hebron

Both went up with him to Hebron, and there Amnon was born.«mt:2 Samuel 2:2»«mt:2 Samuel 3:2»

## Another Ahinoam

The only other woman of the name in the Bible is Ahinoam daughter of Ahimaaz, the wife of Saul.«mt:1 Samuel 14:50»{jeA}
"""
ejA=cite('Encyclopaedia Judaica (2007), "Adonijah"',EJ+'adonijah')
ejAa=cite('Encyclopaedia Judaica (2007), "Adonijah," section "In the Aggadah"',EJ+'adonijah')
ado=f"""**Adonijah** was David's fourth son, born to Haggith at Hebron.«mt:2 Samuel 3:2» He tried to succeed his father and was put to death by his half-brother Solomon.«mt:2 Samuel 3:4»«mt:1 Kings 2:25»

[[picture 1]]

## Bid for the throne

With David old, Adonijah declared, "I will be king," and equipped himself with chariot, horsemen and fifty runners. His father had never rebuked him.{K1} Joab and the priest Abiathar backed him; Zadok, Benaiah and the prophet Nathan did not. He held a sacrificial feast near En Rogel to which Solomon was not invited.{K1} With Amnon, Absalom and presumably Chileab dead, he was behaving as heir apparent.{ejA}

David had Solomon anointed instead.{ejA} When the noise of the celebration reached the feast, the guests scattered and Adonijah took hold of the horns of the altar. Solomon promised him safety if he proved worthy, and sent him home.{K1}

## Abishag and death

After David died, Adonijah asked Bathsheba to obtain for him Abishag the Shunammite as his wife.«mt:1 Kings 2:13»«mt:1 Kings 2:17» Solomon answered that she might as well ask the kingdom for him too, and sent Benaiah, who struck him down.«mt:1 Kings 2:22»«mt:1 Kings 2:25» Solomon read the request as a bid for the throne, Abishag having been his father's concubine.{ejA}

## In Jewish tradition

The sages grouped him with Absalom as a rebel against a king, and counted him among those who sought what was not meant for them and lost what they had.{ejAa}
"""
E=[
("james","James (brother of Jesus)","Leader of the congregation at Jerusalem",jam,[("Saint James the Just icon","James the Just in later Christian art.")]),
("baasha","Baasha (king of Israel)","He took the throne of Israel by force",baa,[("Tell el-Farah North Tirzah","Tell el-Farah (North), a site identified with Tirzah.")]),
("potiphar","Potiphar","Joseph's Egyptian master",pot,[("Joseph accused by Potiphar's wife Rembrandt","Potiphar's wife accuses Joseph.")]),
("ahinoam","Ahinoam of Jezreel","Wife of David and mother of Amnon",ahi,[("Hebron David Roberts lithograph","Hebron, where Amnon was born, in a nineteenth-century view.")]),
("adonijah","Adonijah (son of David)","The son who claimed the throne before Solomon",ado,[("The anointing of Solomon painting","The anointing of Solomon, which ended Adonijah's bid.")]),
]
pub(E)
