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

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iSi=isb('S/simeon-%282%29','Simeon (2)','S. F. Hunter'); iJb=isb('J/judas-barsabbas','Judas Barsabbas','S. F. Hunter'); iEl=isb('E/eliam','Eliam'); iJo=isb('J/joses','Joses'); iSh=isb('S/shimron-%282%29','Shimron (2)','W. Ewing'); iSh1=isb('S/shimron-%281%29','Shimron (1)')
jSh=ej('shimron','Shimron','Michael Avi-Yonah')
L2=P("Luke",2); A15=P("Acts",15); M1=P("Mark",6)

sim=f"""**Simeon of Jerusalem** was the righteous and devout man who took the infant Jesus into his arms in the temple and blessed God.{L2}{iSi}

## In the Gospel of Luke

"And there was a man in Jerusalem whose name was Simeon, and this man was righteous and devout, waiting for the consolation of Israel; and holy spirit was upon him."«mt:Luke 2:25» It had been disclosed to him by the Holy Spirit "that he would not see death before he had seen Jehovah's Christ."«mt:Luke 2:26» He came in the Spirit into the temple as the parents were bringing in the child Jesus, and "he himself took him into his arms and blessed God."«mt:Luke 2:27»«mt:Luke 2:28»

His words begin: "Now you are releasing your slave, Master, according to your word, in peace," "because my eyes have seen your salvation,"«mt:Luke 2:29»«mt:Luke 2:30» and he calls the child "a light for revelation to the nations, and glory for your people Israel."«mt:Luke 2:32» The child's father and mother were marvelling at what was said. Simeon blessed them and said to Mary, the child's mother: "Look — this one is set for the falling and the rising of many in Israel, and for a sign that is spoken against."«mt:Luke 2:33»«mt:Luke 2:34» He added: "and a sword will go through your own soul too — so that the reasonings of many hearts may be uncovered."«mt:Luke 2:35»

## Simeon among men of the name

S. F. Hunter, who lists this Simeon third among several men of the name, says his words are famous as the Nunc dimittis, and that legend has made him the son of Hillel and father of Gamaliel I, but that this has no historical basis.{iSi}
"""

jud=f"""**Judas called Barsabbas** was one of the leading men of the Jerusalem congregation, sent with Silas to Antioch with the letter of the apostles and elders.{A15}{iJb}

## The letter to Antioch

"Then it seemed good to the apostles and the elders, together with the whole congregation, to choose men from among them and send them to Antioch with Paul and Barnabas — Judas called Barsabbas, and Silas, leading men among the brothers."«mt:Acts 15:22» The letter said: "We have therefore sent Judas and Silas, who will themselves also report the same things by word of mouth."«mt:Acts 15:27» They went down to Antioch, gathered the assembly and delivered the letter, and when it was read "they rejoiced because of its encouragement."«mt:Acts 15:30»«mt:Acts 15:31»

"And Judas and Silas, since they themselves were also prophets, encouraged the brothers with many words and strengthened them."«mt:Acts 15:32» After some time "they were sent off in peace by the brothers, back to those who had sent them."«mt:Acts 15:33» S. F. Hunter says that it was Paul and Silas who some time afterward strengthened the churches in Syria and Cilicia.{iJb}

## Judas and the manuscripts

S. F. Hunter says the oldest manuscripts omit the verse that has Judas return to Jerusalem without Silas, which he thinks was probably a marginal note that crept into the text. Hunter says Barsabbas, a patronymic, suggests Judas was probably the brother of Joseph Barsabbas, and that he cannot be identified with any other Judas, such as "Judas not Iscariot." He adds that nothing more is heard of Judas after his return to Jerusalem.{iJb}
"""

eli=f"""**Eliam** is the name of two men in the books of Samuel: the father of Bathsheba, and one of David's Thirty.«mt:2 Samuel 11:3»«mt:2 Samuel 23:34»{iEl}

## The father of Bathsheba

David sent and inquired after the woman, and one said: "Is this not Bathsheba, daughter of Eliam, wife of Uriah the Hittite?"«mt:2 Samuel 11:3» The International Standard Bible Encyclopedia says that in 1 Chronicles the same man is called Ammiel.{iEl}

## The son of Ahithophel

The International Standard Bible Encyclopedia counts him among David's "thirty." The list reads: "Eliam son of Ahithophel the Gilonite."«mt:2 Samuel 23:34»{iEl}

## The name

The International Standard Bible Encyclopedia gives the meaning of the name, with a query, as "people's God."{iEl}
"""

jos=f"""**Joses** is a name borne in the Gospels by a brother of Jesus and by a son of Mary the mother of James the younger, and the King James Version's name for Barnabas in Acts 4:36.{M1}{iJo}

## In the Gospels

Someone asks: "Is not this the carpenter, the son of Mary and brother of James and Joses and Judas and Simon?"«mt:Mark 6:3» Matthew gives the same question with "his brothers James and Joseph and Simon and Judas."«mt:Matthew 13:55» There were also women looking on from a distance, "among them Mary Magdalene, and Mary the mother of James the younger and of Joses, and Salome," and "Mary Magdalene and Mary the mother of Joses were watching where he was laid."«mt:Mark 15:40»«mt:Mark 15:47»

## The three uses

The International Standard Bible Encyclopedia lists three uses of the name: one of the brothers of Jesus, where Matthew's Greek has "Joseph"; a son of Mary, perhaps the same man; and a name of Barnabas in the King James Version of Acts 4:36, where the Greek has "Joseph."{iJo} The verse reads: "Joseph, who was surnamed Barnabas by the apostles."«mt:Acts 4:36»
"""

shi=f"""**Shimron** was a Canaanite city of the north whose king joined the coalition under Jabin of Hazor, and which was listed among the cities of Zebulun.«mt:Joshua 11:1»«mt:Joshua 19:15»{iSh}{jSh}

## In the book of Joshua

Jabin king of Hazor "sent to Jobab king of Madon, and to the king of Shimron, and to the king of Achshaph."«mt:Joshua 11:1» A list of kings includes "the king of Shimron-meron, one."«mt:Joshua 12:20» Michael Avi-Yonah says several Septuagint manuscripts explain the name as two kings, one of Shimron and one of Meron.{jSh} In the inheritance of Zebulun the list runs: "and Kattath, and Nahalal, and Shimron,"«mt:Joshua 19:15» in a list that ends with twelve cities and their villages.

## Outside the Bible

Michael Avi-Yonah says the city appears in the Egyptian Execration Texts of the nineteenth to eighteenth centuries BC, in the list of conquered cities of Thutmosis III in the fifteenth century BC, and in the el-Amarna letters, where Shamu-Adda king of Shamhuna is an ally of the king of Acre. He says the city appears in later periods as Simonias, a village on the frontier of Galilee, and in talmudic sources, though various scholars doubt the identification of biblical Shimron with it, and that Shimron is identified with a prominent tell with springs in its vicinity, where surface pottery of the Early to Middle Bronze Ages and remains of a synagogue have been found.{jSh}

W. Ewing says no sure identification is yet possible, and records the proposal of Neubauer that it is the Simonia of the Talmud, now Semuniyeh, about 5 miles west of Nazareth.{iSh}

## Another Shimron

The International Standard Bible Encyclopedia lists a Shimron who was the fourth son of Issachar and ancestor of the Shimronites.{iSh1}
"""
pub([("simeon-of-jerusalem","Simeon of Jerusalem","The righteous man who took the child Jesus into his arms",sim,[]),
("judas-barsabbas","Judas called Barsabbas","The leading man of Jerusalem sent with Silas to Antioch",jud,[]),
("eliam","Eliam","The father of Bathsheba and a man of David's Thirty",eli,[]),
("joses","Joses","A form of the name Joseph in the Gospels and Acts",jos,[]),
("shimron","Shimron (Canaanite city)","The northern city whose king joined Jabin of Hazor",shi,[])])
