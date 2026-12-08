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

H=P("Haggai",1); M=P("Matthew",1)
jeA=cite('The Jewish Encyclopedia (1906), "Annas" (H. G. Enelow)',JE+'1554-annas')
ann=f"""**Annas** (Anan, son of Seth, in Josephus) was a Jewish high priest and the father-in-law of Caiaphas.«mt:John 18:13»{jeA}

[[picture 1]]

## Office and family

Quirinius, governor of Syria, appointed him, and he held the office from AD 6 to 15, when Valerius Gratus, procurator of Judea, deposed him. His family produced five high priests, and his daughter was married to Caiaphas.{jeA}

## In the New Testament

Luke dates the call of John the Baptist "under the high priest Annas and Caiaphas," and Acts calls Annas "the high priest."«mt:Luke 3:2»«mt:Acts 4:6» John's Gospel has Jesus led first to Annas. "The high priest" questions him, and Annas then sends him bound to Caiaphas.«mt:John 18:13»«mt:John 18:19»«mt:John 18:24»

## His influence

The Jewish Encyclopedia concludes that although Caiaphas was the properly appointed high priest, Annas, as his father-in-law and a former holder of the office, kept much of its power. The Talmud speaks of the family of Anan as influential and as using that influence against the people. A son of the same name is said to have put to death James, known as the brother of Jesus.{jeA}
"""
jeH=cite('The Jewish Encyclopedia (1906), "Ahithophel" (I. M. Price)',JE+'993-ahithophel')
jeG=cite('The Jewish Encyclopedia (1906), "Ahithophel" (L. Ginzberg)',JE+'993-ahithophel')
jeR=cite('The Jewish Encyclopedia (1906), "Ahithophel" (K. Kohler)',JE+'993-ahithophel')
ahi=f"""**Ahithophel** the Gilonite, from Giloh, was David's counsellor who went over to Absalom.«mt:2 Samuel 15:12»«mt:2 Samuel 15:31» His advice was regarded as if one had inquired of the word of God.«mt:2 Samuel 16:23»

[[picture 1]]

## In the revolt

Absalom sent for him from his city, and David, hearing that he was among the conspirators, prayed that his counsel be made foolish.«mt:2 Samuel 15:12»«mt:2 Samuel 15:31» Ahithophel advised Absalom to go in to his father's concubines in public, so that his breach with David would be plain.«mt:2 Samuel 16:21»«mt:2 Samuel 16:22» He then proposed to take twelve thousand men that night, fall on the weary king and strike him alone.«mt:2 Samuel 17:1»«mt:2 Samuel 17:2»

## Rejection and death

The counsel of Hushai, whom David had sent back to oppose him, was preferred.«mt:2 Samuel 15:32»«mt:2 Samuel 15:34»«mt:2 Samuel 17:14» When Ahithophel saw that his advice was not followed, he went home, set his house in order and strangled himself.«mt:2 Samuel 17:23»

## Relation to Bathsheba

A warrior named Eliam was his son, and Bathsheba was the daughter of an Eliam.«mt:2 Samuel 23:34»«mt:2 Samuel 11:3» Jewish tradition makes the two the same man, so that Ahithophel is Bathsheba's grandfather.{jeG}

## In rabbinic literature

The sages compare him with Balaam: great wisdom, not received with humility as a gift from heaven, became his stumbling block.{jeR}
"""
ejZ=cite('Encyclopaedia Judaica (2007), "Zerubbabel" (B. Porten)',EJ+'zerubbabel')
jeZ=cite('The Jewish Encyclopedia (1906), "Zerubbabel" (E. G. Hirsch and J. F. McLaughlin)',JE+'15251-zerubbabel')
zer=f"""**Zerubbabel**, son of Shealtiel, was governor of Judah in the reign of Darius and, with the high priest Joshua, led the rebuilding of the temple.{H} He was a grandson of the exiled king Jehoiachin.{jeZ}

[[picture 1]]

## The temple

The prophet Haggai addressed him and Joshua in Darius's second year, and the two, with the rest of the people, set to work on the house of Jehovah.{H} Haggai called on them to be strong, and told Zerubbabel that Jehovah would make him "like a signet."«mt:Haggai 2:4»«mt:Haggai 2:23» Zechariah delivered to him the word, that the work would be done not by might or power "but by my spirit," and said that the hands that had laid the foundation would finish it.«mt:Zechariah 4:6»«mt:Zechariah 4:9»

## Hopes for the house of David

The Encyclopaedia Judaica reads the signet saying as a reversal of Jeremiah's words against Jehoiachin;  the prophecies of the period carried messianic hopes that came to nothing. Zerubbabel is not named at the dedication of the finished temple and does not appear again in an official role.{ejZ}

## Open questions

His name is Babylonian, probably meaning "seed or offspring of Babylon." Whether he is the same man as Sheshbazzar, who led the first return under Cyrus, is debated.{jeZ} A story that he won leave to rebuild the temple through a contest of wits as one of Darius's bodyguards appears in 1 Esdras and Josephus; the Jewish Encyclopedia judges that it appears to lack historicity.{jeZ} He appears in Matthew's genealogy of Jesus.{M}
"""
ejC=cite('Encyclopaedia Judaica (2007), "Achish" (J. Gutmann)',EJ+'achish')
ach=f"""**Achish** was a Philistine king of Gath with whom David took refuge from Saul.«mt:1 Samuel 21:10»«mt:1 Samuel 27:2»

[[picture 1]]

## David's first visit

The king's servants recalled the song that credited David with ten thousands. Afraid, David played the madman, and Achish asked, "Do I lack madmen?"«mt:1 Samuel 21:11»«mt:1 Samuel 21:13»«mt:1 Samuel 21:15»

## At Gath and Ziklag

Later David crossed over with six hundred men, and Achish, called son of Maoch, gave him Ziklag.«mt:1 Samuel 27:2»«mt:1 Samuel 27:6» He came to trust David, and told him that he would make him keeper of his head.«mt:1 Samuel 27:12»«mt:1 Samuel 28:2» When the other Philistine commanders refused to have David in the battle, Achish sent him back, while declaring him as good in his eyes as an angel of God.«mt:1 Samuel 29:6»«mt:1 Samuel 29:9»

## A second Achish?

In Solomon's reign Shimei's runaway servants fled to "Achish son of Maacah, king of Gath."«mt:1 Kings 2:39» There may have been two kings of the name.{ejC}

## The name

The name is not Semitic. It may be related to Ikusu, a king of Ekron named in an inscription found there, and some scholars have compared Agchioses, a king near Troy mentioned in the Iliad.{ejC}
"""
ejH=cite('Encyclopaedia Judaica (2007), "Hebron" (M. Avi-Yonah)',EJ+'hebron')
ejHa=cite('Encyclopaedia Judaica (2007), "Hebron," section "Arab Conquest" (M. Shapira)',EJ+'hebron')
heb=f"""**Hebron** is a city in the Judean hills, 32 kilometres (19 miles) south of Jerusalem and about 930 metres above sea level. It is also called Kiriath-arba in the Bible.«mt:Joshua 14:15»{ejH}

[[picture 1]]

## The patriarchs

Abram settled by the oaks of Mamre at Hebron and built an altar there. Sarah died at the city, and Abraham buried her in the cave of Machpelah.«mt:Genesis 13:18»«mt:Genesis 23:2»«mt:Genesis 23:19»

## Conquest

Numbers says that Hebron was built seven years before Zoan in Egypt, and that descendants of Anak lived there when the spies came.«mt:Numbers 13:22» Joshua gave it to Caleb. It became a city of refuge and was assigned to the priests of Aaron's line.«mt:Joshua 14:13»«mt:Joshua 20:7»«mt:Joshua 21:13»

## David's first capital

At Hebron the men of Judah anointed David king, and there the elders of Israel later anointed him over the whole nation. He reigned there seven years and six months.«mt:2 Samuel 2:4»«mt:2 Samuel 5:3»«mt:2 Samuel 5:5» Absalom's revolt was proclaimed from the same city.«mt:2 Samuel 15:10»

## Later history

The Canaanite and Israelite city stood on Jebel al-Rumayda, south of the modern town. After the destruction of the first temple Edomites settled there; John Hyrcanus brought it into Judea at the end of the second century BCE. Herod built the wall that still surrounds the Cave of Machpelah, and in Byzantine times a church was raised over the cave.{ejH}

The Arabs named the city for Abraham, calling it al-Khalil, after a phrase describing him as the beloved of God the Merciful, and turned the church into a mosque. The Crusaders took the city in 1100, and under the Mamluks, from about 1260, it was a district capital.{ejHa}
"""
E=[
("annas","Annas (high priest)","Father-in-law of Caiaphas",ann,[("Jesus before Annas painting","Jesus before Annas.")]),
("ahithophel","Ahithophel","David's counsellor who joined Absalom",ahi,[("Ahithophel hangs himself","The death of Ahithophel.")]),
("zerubbabel","Zerubbabel","Governor of Judah who rebuilt the temple",zer,[("Zerubbabel rebuilding the temple engraving","A Dutch print for young people with scenes of the Jews' return and the rebuilding of the temple.")]),
("achish","Achish (king of Gath)","The Philistine king who sheltered David",ach,[("David feigns madness before Achish","David plays the madman before Achish.")]),
("hebron","Hebron","Ancient city of the Judean hills",heb,[("Ibrahimi Mosque Hebron","The building over the Cave of Machpelah at Hebron.")]),
]
pub(E)
