import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Lot was the son of Haran and nephew of Abraham.«mt:Genesis 11:27» Genesis tells how he travelled with Abraham to Canaan, settled at Sodom, escaped its destruction and became the ancestor of the Moabites and Ammonites.«ej»

## With Abraham

When Abram left Haran at Jehovah's word, Lot went with him.«mt:Genesis 12:4» In time their flocks grew too large for them to live together, and their herdsmen quarreled.«mt:Genesis 13:6»«mt:Genesis 13:7» Abram offered him the choice of land.«mt:Genesis 13:9» Lot saw that the plain of the Jordan was well watered, "like the garden of Jehovah," and took it,«mt:Genesis 13:10»«mt:Genesis 13:11» pitching his tents as far as Sodom, whose men were "great sinners against Jehovah."«mt:Genesis 13:12»«mt:Genesis 13:13» When raiding kings carried him off, Abram brought him back with his goods.«mt:Genesis 14:12»«mt:Genesis 14:16»

[[picture 1]]

## Sodom

Lot was sitting in the city gate when two angels arrived, and he pressed them to stay at his house.«mt:Genesis 19:1»«mt:Genesis 19:3» When the men of the city demanded his guests, he offered his two daughters in their place.«mt:Genesis 19:8» The angels urged him to leave, and as he lingered they took him, his wife and daughters by the hand and led them out.«mt:Genesis 19:15»«mt:Genesis 19:16» His wife looked back "and she became a pillar of salt."«mt:Genesis 19:26»

[[picture 2]]

## The cave

Lot first fled to the small town of Zoar.«mt:Genesis 19:22» Afraid to stay there, he went to live in a cave in the hills with his daughters.«mt:Genesis 19:30» There, believing that no other men were left,«ej» they made him drunk and each conceived a son by him.«mt:Genesis 19:36» The elder's son was Moab and the younger's Ben-Ammi, ancestor of the Ammonites.«mt:Genesis 19:37»«mt:Genesis 19:38» Deuteronomy calls both peoples "the sons of Lot" and tells Israel not to take their land.«mt:Deuteronomy 2:9»«mt:Deuteronomy 2:19» Some scholars read the story as one that explains these peoples' origins in a way that puts Israel above them.«ej»

## Later views

In the Gospel of Luke, Jesus compares the day of the Son of Man with "the days of Lot" and adds, "Remember Lot's wife."«mt:Luke 17:28»«mt:Luke 17:30»«mt:Luke 17:32» Second Peter calls him "righteous Lot," tormented by the lawless deeds around him.«mt:2 Peter 2:7»«mt:2 Peter 2:8»

Rabbinic writers mostly judge him harshly, as greedy and drawn to Sodom by its vices, though some praise his hospitality.«je» The Quran counts him among the prophets, sent to rebuke the wicked.«ej»
'''+CREDIT
fixed={'ej':'"Lot," *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'lot',
'je':'"Lot," Emil G. Hirsch and others, *The Jewish Encyclopedia* (1906): '+JE+'10122-lot'}
build(head,fixed,"","Lot (nephew of Abraham)","Abraham's nephew, who escaped from Sodom","lot",pictures=[{'search': 'Mount Sodom salt pillar', 'caption': 'Rock salt at Mount Sodom, near the Dead Sea.'}, {'search': 'Lot flees Sodom painting', 'caption': "An artist's picture of Lot's flight from Sodom."}])
