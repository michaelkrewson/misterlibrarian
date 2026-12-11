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
iSc=isb('S/sceva','Sceva','S. F. Hunter'); iTe=isb('T/tertius','Tertius','S. F. Hunter'); iTy=isb('T/tyrannus','Tyrannus','S. F. Hunter'); iZe=isb('Z/zebul','Zebul','David Francis Roberts'); iIb=isb('I/ibzan','Ibzan','Ella Davis Isaacs')

sc=f"""**Sceva** was a Jew at Ephesus called a high priest, whose seven sons tried to drive out evil spirits in the name of Jesus.«mt:Acts 19:14»{iSc}

## In the Bible

Luke writes: "there were seven sons of a certain Sceva, a Jewish high priest, doing this."«mt:Acts 19:14» The evil spirit answered, "Jesus I know, and Paul I know, but who are you?"«mt:Acts 19:15» and the man "mastered both of them and prevailed against them, so that they fled out of that house naked and wounded."«mt:Acts 19:16»

## Sceva in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, gives the name as Greek Skeua and notes Ewald's view that it is the Hebrew shekhabhyah. Hunter says Sceva was not an officiating priest, since Asia Minor had only synagogues, and suggests he may have belonged to a high-priestly family or once headed one of the twenty-four courses of the temple. Hunter points to a difficulty in the narrative: seven sons are mentioned, yet the possessed man overpowers "both". The Received Text omits the word, while Hunter counts Sinaiticus, Alexandrinus, Vaticanus and Bezae, with Tischendorf and Westcott and Hort, among those that keep the difficult reading, and explains the passage as stating a custom in verse 14 and then a particular case in which two sons took part. Hunter adds that Codex Bezae and the Syriac have an expansion, which Blass thought original, giving the words of the exorcism.{iSc}
"""

te=f"""**Tertius** was the scribe who wrote down the letter to the Romans at Paul's dictation and added his own greeting.«mt:Romans 16:22»{iTe}

## In the Bible

In the closing greetings of the letter the writer breaks in: "I, Tertius, who wrote this letter, greet you in the Lord."«mt:Romans 16:22» Paul elsewhere marks his own hand, "The greeting is in my own hand, Paul's."«mt:Colossians 4:18»

## Tertius in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, quotes Denney that Tertius greets the Romans as a Christian, not through any other tie to them. Hunter mentions two guesses, that Tertius was Silas because shalish is Hebrew for "third (officer)" as tertius is Latin for third, and that Tertius was a Roman Christian living in Corinth, and calls the guesswork "merely conjecture". Hunter adds that Paul seems to have dictated his letters to a secretary, adding only the closing sentences as his token in every letter (2 Thessalonians 3:17, Colossians 4:18, 1 Corinthians 16:21), and refers to Sanday and Headlam's discussion of how far this may have shaped the style.{iTe}
"""

ty=f"""**Tyrannus** was the man whose lecture hall at Ephesus Paul used for two years of daily teaching after withdrawing from those who spoke evil of the Way.«mt:Acts 19:9»«mt:Acts 19:10»{iTy}

## In the Bible

Luke writes that Paul "withdrew from them and separated the disciples, reasoning daily in the lecture hall of Tyrannus."«mt:Acts 19:9» "And this went on for two years, so that all those living in Asia heard the word of the Lord, both Jews and Greeks."«mt:Acts 19:10»

## Tyrannus in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, says the Greek schole is the lecture-room of a philosopher or orator, found in every Greek city, and notes that the Western text adds after Tyrannus the hours "from the 5th hour unto the 10th". Hunter sets out three views of Tyrannus himself. The common opinion makes him a Greek rhetorician, perhaps the sophist of that name mentioned by Suidas, so that Paul appears as one of the traveling rhetors hiring a hall (Ramsay). Meyer takes the room as the house of study of a Jewish rabbi, since Tyrannus is not called a God-fearer. Overbeck holds that the phrase was the standing name of the place after its first owner.{iTy}
"""

ze=f"""**Zebul** was the officer who ruled Shechem under Abimelech and drove Gaal out of the city.«mt:Judges 9:28»«mt:Judges 9:30»{iZe}

## In the Bible

Gaal son of Ebed asked of Abimelech, "Is he not the son of Jerubbaal, and Zebul his officer?"«mt:Judges 9:28» When "Zebul the ruler of the city heard the words of Gaal son of Ebed, his anger burned."«mt:Judges 9:30» Zebul sent word to Abimelech,«mt:Judges 9:31» and when Gaal saw people coming and cried, "Look, people are coming down from the tops of the mountains." Zebul told him, "You see the shadow of the mountains as if they were men."«mt:Judges 9:36» He then taunted Gaal: "Where is your mouth now, that you said: Who is Abimelech, that we should serve him?"«mt:Judges 9:38» Afterward "Zebul drove Gaal and his brothers out, so that they could not live in Shechem."«mt:Judges 9:41»

## Zebul in the reference work

David Francis Roberts, in the International Standard Bible Encyclopedia, takes the title in Judges 9:30, "ruler of the city", to make Zebul the commandant of Shechem, and reads the "officer" of verse 28 as his deputy to Abimelech. Roberts follows Moore and Budde in reading Gaal's words as pointing out that Jerubbaal's son and his deputy had once served the people of Hamor, and says that Wellhausen and Nowack instead make Zebul head of the Shechemite community, with Wellhausen and Kittel linking him to the earlier revolt, for which Roberts finds no proof. Roberts also surveys the critical division of the chapter into sources, and doubts that it is as clear as Moore makes it.{iZe}
"""

ib=f"""**Ibzan** was the judge of Israel after Jephthah, from Bethlehem, who had thirty sons and thirty daughters.«mt:Judges 12:8»«mt:Judges 12:9»{iIb}

## In the Bible

"After him Ibzan of Bethlehem judged Israel."«mt:Judges 12:8» "He had thirty sons; thirty daughters he sent outside, and thirty daughters he brought in from outside for his sons. He judged Israel seven years."«mt:Judges 12:9» "Then Ibzan died and was buried in Bethlehem."«mt:Judges 12:10»

## Ibzan in the reference work

Ella Davis Isaacs, in the International Standard Bible Encyclopedia, counts Ibzan as the tenth judge, says the text does not say whether his Bethlehem was in Judah or in Zebulun, and notes that the only personal details are his thirty sons and thirty daughters. Isaacs says the exact sense of the Hebrew for "abroad" is speculation, and reads the narrative as suggesting his great social importance and possibly alliances among tribes. Isaacs adds that Jewish tradition identifies Ibzan with Boaz of Bethlehem-Judah (Talmud, Bava Batra 91a).{iIb}
"""
pub([("sceva","Sceva","Jewish high priest at Ephesus",sc,[]),("tertius","Tertius","Scribe of the letter to the Romans",te,[]),("tyrannus","Tyrannus","Owner of the lecture hall at Ephesus",ty,[]),("zebul","Zebul","Ruler of Shechem under Abimelech",ze,[]),("ibzan","Ibzan","Judge of Israel from Bethlehem",ib,[])])
