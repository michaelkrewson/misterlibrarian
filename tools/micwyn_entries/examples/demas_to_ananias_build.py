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
isD=isb('D/demas','Demas'); isO=isb('O/onesiphorus','Onesiphorus','J. Rutherfurd'); isT=isb('T/trophimus','Trophimus','J. Rutherfurd'); isE=isb('E/epaphras','Epaphras','S. F. Hunter')
C1=P("Colossians",1); PH=P("Philemon",1); T1=P("2 Timothy",1)

dem=f"""**Demas** was for a time a fellow worker of the apostle Paul, who later wrote that Demas had deserted him.{isD}«mt:2 Timothy 4:10»

[[picture 1]]

## Fellow worker

He sends greetings with Luke to the Colossians.«mt:Colossians 4:14» The letter to Philemon names him with Mark, Aristarchus and Luke as Paul's "fellow workers."{PH}

## Departure

The second letter to Timothy says: "Demas has forsaken me, having loved the present age, and has gone to Thessalonica."«mt:2 Timothy 4:10» No other particulars are given about him.{isD}
"""

one=f"""**Onesiphorus** was a Christian of Ephesus who sought out the imprisoned Paul at Rome.{isO}{T1}

[[picture 1]]

## In Rome

Paul wrote that all in Asia had turned away from him, but that Onesiphorus often refreshed him, was not ashamed of his chain, and searched diligently until he found him. He also recalled how much Onesiphorus had served at Ephesus, and wished him mercy from the Lord "on that day."{T1}

## His household

The letter sends greetings to the household of Onesiphorus.«mt:2 Timothy 4:19» Because it speaks of the household in this way, it is possible that Onesiphorus had died by then, but John Rutherfurd holds that certainty is impossible.{isO}

## The risk

Rutherfurd dates the visit to the time of Nero's persecution, when seeking out a Christian prisoner involved great personal danger.{isO}
"""

tro=f"""**Trophimus** was a Christian from Ephesus who traveled with Paul.«mt:Acts 20:4»«mt:Acts 21:29»

[[picture 1]]

## The journey to Jerusalem

He is named with Tychicus, both of Asia, among those who accompanied Paul.«mt:Acts 20:4»

## The disturbance in the temple

Jews from Asia seized Paul in the temple, crying that he had brought Greeks into it. They had seen Trophimus with him in the city and supposed that Paul had taken him in. No Gentile was allowed past a barrier in the temple, on pain of death.{isT} The whole city was stirred, and Paul was dragged outside.«mt:Acts 21:27»«mt:Acts 21:28»«mt:Acts 21:29»«mt:Acts 21:30» John Rutherfurd calls Trophimus the innocent cause of Paul's arrest.{isT}

## At Miletus

The second letter to Timothy says: "Trophimus I left sick at Miletus."«mt:2 Timothy 4:20»

## A conjecture

It has been suggested that he is the unnamed brother whom Paul praises in his second letter to the Corinthians, though others of Paul's companions are also possible.{isT}
"""

epa=f"""**Epaphras** was a Christian from Colossae from whom the Colossians learned the good news.«mt:Colossians 4:12»{C1}{isE}

[[picture 1]]

## At Colossae

Paul calls him "our beloved fellow slave" and a faithful servant of Christ, and says that he reported their love.{C1} He was probably also the founder of the other congregations of the Lycus valley.{isE}

## With Paul

He is described as always struggling in prayer for the Colossians, and as taking great pains for them and for those in Laodicea and Hierapolis.«mt:Colossians 4:12»«mt:Colossians 4:13» The letter to Philemon calls him Paul's "fellow prisoner."{PH}

## The name

The name is a shortened form of Epaphroditus, but he is not the Epaphroditus sent by the Philippians.{isE}
"""

ana=f"""**Ananias** of Damascus was the disciple who restored sight to Saul, later the apostle Paul.«mt:Acts 9:10»«mt:Acts 9:17»«mt:Acts 9:18»

[[picture 1]]

## The vision

In a vision he was told to go to the street called Straight and ask at the house of Judas for Saul of Tarsus. He objected that he had heard how much harm this man had done in Jerusalem, but was told: "Go, because this man is to me a chosen vessel."«mt:Acts 9:11»«mt:Acts 9:13»«mt:Acts 9:15»

## The meeting

He entered the house, laid his hands on him and called him "Saul, brother." Something like scales fell from Saul's eyes, and he was baptized.«mt:Acts 9:17»«mt:Acts 9:18»

## In Paul's account

Speaking later in Jerusalem, Paul described Ananias as devout according to the law and well spoken of by the Jews who lived in Damascus, and said that Ananias told him he was to be a witness to all people.«mt:Acts 22:12»«mt:Acts 22:15»

## Others of the name

He is a different person from the Ananias who was the husband of Sapphira, and from the high priest of that name.«mt:Acts 5:1»«mt:Acts 23:2»
"""

pub([("demas","Demas","The fellow worker who left Paul",dem,[("Saint Paul writing epistles painting","Paul writing.")]),
("onesiphorus","Onesiphorus","The visitor who found Paul in Rome",one,[("Saint Paul in prison painting","Paul in prison.")]),
("trophimus","Trophimus","Paul's companion from Ephesus",tro,[("Temple warning inscription Greek Jerusalem","A temple warning inscription from Jerusalem.")]),
("epaphras","Epaphras","The teacher of the Colossians",epa,[("Colossae mound site photograph","The mound of ancient Colossae.")]),
("ananias","Ananias of Damascus","The disciple sent to Saul",ana,[("Ananias restoring sight to Saul painting","Ananias restores Saul's sight.")])])
