import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Caiaphas, also called Joseph Caiaphas, was high priest in Jerusalem from about 18 to 36 CE, the period that included the public life and crucifixion of Jesus. In the Gospels he advises that Jesus should die and presides when Jesus is brought before the Jewish leaders.«ej»«je»

[[picture 1]]

## Office and family

The Roman governor Valerius Gratus appointed him. He stayed in office all through the government of Pontius Pilate and was removed by Vitellius, governor of Syria, who replaced him with Jonathan son of Anan.«ej» His tenure was longer than that of several high priests before and after him.«je»

He was son-in-law of Annas (Anan), a member of a powerful priestly family.«ej»«mt:John 18:13» Luke dates John the Baptist's call to "the high priest Annas and Caiaphas,"«mt:Luke 3:2» and Acts names the two together among the high-priestly family.«mt:Acts 4:6» The Catholic Encyclopedia explains that Caiaphas alone held the office, while Annas, a former high priest, kept the title and much of the influence.«cath»

## The advice

In John, after the raising of Lazarus, the leaders fear that if Jesus continues, "the Romans will come and take away both our place and our nation."«mt:John 11:47»«mt:John 11:48» Caiaphas answers that "it is better for you that one man should die for the people, than that the whole nation perish."«mt:John 11:49»«mt:John 11:50» The evangelist takes this as unwitting prophecy.«mt:John 11:51»«mt:John 11:52» Jewish scholars have noted that the saying resembles a rabbinic one.«ej»«je»

## The trial

Matthew has the plot to seize Jesus laid in the court of Caiaphas,«mt:Matthew 26:3»«mt:Matthew 26:4» and the arrested man taken to him.«mt:Matthew 26:57» There the high priest puts Jesus under oath to say whether he is the Messiah. At the answer he tears his garments, declares it blasphemy and asks for their judgment. They answer, "He deserves death."«mt:Matthew 26:63»«mt:Matthew 26:65»«mt:Matthew 26:66»

John tells it differently: Jesus is led first to Annas, who sends him bound to Caiaphas, and from there he goes to the Roman governor.«mt:John 18:13»«mt:John 18:24»«mt:John 18:28»

[[picture 2]]

## Assessments

Judgments differ widely. The Catholic Encyclopedia held that Caiaphas had the most discreditable part in the measures against Jesus, and took his long favor with Roman officials as no credit to him.«cath» The Encyclopaedia Judaica, by contrast, says that although he was high priest at the arrest, he does not seem to have played a major role in the matter.«ej»

## The burial cave

In 1990 a rock-cut tomb was found south of Jerusalem containing an ossuary, a box for bones, inscribed in Aramaic "Joseph son of Caiaphas" (Yehosef bar Qafa). It is assumed that the tomb belonged to the high priest's family.«ej»

## Later tradition

A later tradition of the Syrian church said that Caiaphas became a Christian, and identified him with the historian Josephus.«je»
'''+CREDIT
fixed={'ej':'"Caiaphas, Joseph," Lea Roth and Shimon Gibson, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'caiaphas-joseph',
'je':'"Caiaphas or Caiphas, Joseph," Richard Gottheil and Samuel Krauss, *The Jewish Encyclopedia* (1906): '+JE+'3903-caiaphas',
'cath':'"Joseph Caiphas," W. Reilly, *The Catholic Encyclopedia*, vol. 3 (1908): https://www.newadvent.org/cathen/03143b.htm'}
build(head,fixed,"","Caiaphas","The high priest of Jerusalem at the time of the trial of Jesus","caiaphas",pictures=[{"search":"Caiaphas ossuary Israel Museum","caption":"The stone bone box associated with Caiaphas."},{"search":"Giotto Christ before Caiaphas Scrovegni","caption":"Giotto's Christ before Caiaphas: the high priest tears open his robe."}])
