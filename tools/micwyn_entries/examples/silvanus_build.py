import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
C='«src:2 Corinthians 1, Mister Translation|https://mistertranslation.com/2-corinthians-1.html»'
T='«src:1 Thessalonians 1, Mister Translation|https://mistertranslation.com/1-thessalonians-1.html»'
U='«src:2 Thessalonians 1, Mister Translation|https://mistertranslation.com/2-thessalonians-1.html»'
head='''Silvanus, called Silas in the book of Acts, was a leading member of the early church in Jerusalem and a companion of Paul on his missionary travels.«east»

[[picture 1]]

## Sent from Jerusalem

After the meeting in Jerusalem about the Gentile believers, the apostles and elders choose Judas called Barsabbas and Silas, "leading men among the brothers," to go to Antioch with Paul and Barnabas and confirm the decision by word of mouth.«mt:Acts 15:22»«mt:Acts 15:27» Both are prophets, and they encourage and strengthen the believers there.«mt:Acts 15:32»

## With Paul

Paul then chooses Silas as his companion for a new journey.«mt:Acts 15:40» At Philippi Paul drives a spirit of divination out of a servant girl, and her masters, seeing their hope of profit gone, drag the two before the rulers.«mt:Acts 16:12»«mt:Acts 16:16»«mt:Acts 16:18»«mt:Acts 16:19» Beaten and imprisoned, they sing hymns at midnight.«mt:Acts 16:25» When release comes, Paul objects that they have been beaten publicly without trial although they are Romans, which implies that Silas too was a Roman citizen.«mt:Acts 16:37»

[[picture 2]]

In Thessalonica«mt:Acts 17:1» a number of people join Paul and Silas, and when trouble follows the two are sent away by night to Beroea.«mt:Acts 17:4»«mt:Acts 17:10» Silas stays there with Timothy when Paul is hurried on,«mt:Acts 17:14» and the two rejoin him from Macedonia at Corinth.«mt:Acts 18:1»«mt:Acts 18:5»

## In the letters

Under the name Silvanus he is named with Paul and Timothy as a sender of both letters to the Thessalonians.'''+T+U+''' Paul recalls that Silvanus preached with him and Timothy in Corinth.'''+C+''' The first letter of Peter says that it was written "through Silvanus, the faithful brother."«mt:1 Peter 5:12»

## Afterwards

Nothing is recorded about the time or place of his death.«east»
'''+CREDIT
fixed={'east':'"Silas," M. G. Easton, *Easton\'s Bible Dictionary* (1897), on Wikisource: https://en.wikisource.org/wiki/Easton%27s_Bible_Dictionary_(1897)/Silas'}
build(head,fixed,"","Silvanus (Silas)","Paul's fellow traveler, prophet and letter bearer","silvanus",pictures=[{'search': 'Paul and Silas in prison painting', 'caption': "Michael Václav Halbax's painting of Paul and Silas in prison."}, {'search': 'Philippi forum', 'caption': 'Ruins at Philippi in Greece.'}])
