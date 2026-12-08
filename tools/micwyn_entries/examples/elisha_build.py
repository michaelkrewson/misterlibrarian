import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Elisha son of Shaphat was a prophet in the northern kingdom of Israel in the ninth century BCE, the disciple and successor of Elijah. He is remembered above all as a worker of wonders. His name means "God is salvation."«ej»

[[picture 1]]

## The call

Elijah is told to anoint "Elisha son of Shaphat of Abel-meholah" as prophet in his place.«mt:1 Kings 19:16» He finds him plowing behind twelve yoke of oxen and throws his mantle on him. Elisha sacrifices a yoke of the oxen, feeds the people and goes after Elijah as his attendant.«mt:1 Kings 19:19»«mt:1 Kings 19:20»«mt:1 Kings 19:21» The size of the team suggests a family of means.«ej» He was later known as the man "who poured water on the hands of Elijah."«mt:2 Kings 3:11»

## Succeeding Elijah

Before Elijah is taken away, Elisha asks for "a double share of your spirit."«mt:2 Kings 2:9» The phrase alludes to the larger portion that a firstborn son received from his father's estate.«je» After Elijah goes up in the whirlwind, Elisha picks up the fallen mantle, strikes the Jordan so that it divides, and is acknowledged by the sons of the prophets at Jericho: "The spirit of Elijah has come to rest on Elisha."«mt:2 Kings 2:11»«mt:2 Kings 2:13»«mt:2 Kings 2:14»«mt:2 Kings 2:15»

## The wonders

Many short stories are told of him. He heals the bad water of Jericho with salt;«mt:2 Kings 2:21» he multiplies a widow's flask of oil so that she can pay her creditor and keep her two sons from slavery;«mt:2 Kings 4:1»«mt:2 Kings 4:7» he revives a dead boy;«mt:2 Kings 4:34»«mt:2 Kings 4:35» he feeds a hundred men with twenty barley loaves and fresh grain, with some left over;«mt:2 Kings 4:42»«mt:2 Kings 4:43»«mt:2 Kings 4:44» and he makes a borrowed iron ax head float.«mt:2 Kings 6:5»«mt:2 Kings 6:6»

His power could also harm. When youths mock him as "baldhead" on the road to Bethel, he curses them, and two she-bears tear forty-two of the children.«mt:2 Kings 2:23»«mt:2 Kings 2:24»

[[picture 2]]

## Naaman

Naaman the Syrian is healed of a skin disease by washing seven times in the Jordan, as Elisha's messenger tells him to.«mt:2 Kings 5:10»«mt:2 Kings 5:14» Elisha refuses any payment.«mt:2 Kings 5:16» When his servant Gehazi goes after the gift secretly, the disease passes to Gehazi.«mt:2 Kings 5:26»«mt:2 Kings 5:27»

## Kings and war

Unlike Elijah, who mostly appears alone, Elisha works with the bands of prophets.«ej» In a campaign against Moab he calls for a musician before he will prophesy.«mt:2 Kings 3:15» During war with Aram he prays that his frightened servant may see, and the young man sees the mountain "full of horses and chariots of fire."«mt:2 Kings 6:17» When the enemy soldiers are in Israel's hands he forbids their killing and has them fed and sent home.«mt:2 Kings 6:22»

He also reshaped two thrones. He weeps as he tells Hazael that he will be king of Aram, knowing what Hazael will do to Israel,«mt:2 Kings 8:12»«mt:2 Kings 8:13» and he sends one of the sons of the prophets to anoint Jehu as king of Israel, which brought down the house of Ahab.«mt:2 Kings 9:1»«mt:2 Kings 9:3» His last recorded act is to promise King Joash victories over the Aramaeans. Even after his burial, a dead man who touched his bones is said to have revived.«je»

## Later memory

In the New Testament Jesus recalls that of the many lepers in Israel in Elisha's time, only Naaman the Syrian was cleansed.«mt:Luke 4:27» Rabbinic tradition counted sixteen miracles for Elisha against eight for Elijah, in fulfilment of the double share. It also held that Elisha fell ill as a punishment for his anger at the youths and for his harshness to Gehazi.«ej» The Quran names him twice.«ej»

## Critical views

The Jewish Encyclopedia of 1906 treated the stories as a collection of popular legends, loosely strung together, with contradictions between them and many parallels to the stories of Elijah, though some preserve notes of historical value.«je»
'''+CREDIT
fixed={'ej':'"Elisha," Yehoshua M. Grintz, S. David Sperling and others, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'elisha',
'je':'"Elisha," Solomon Schechter, Emil G. Hirsch and Eduard König, *The Jewish Encyclopedia* (1906): '+JE+'5682-elisha'}
build(head,fixed,"","Elisha (prophet)","Elijah's successor, remembered for his wonders","elisha",pictures=[{'search': 'Elijah chariot of fire Elisha', 'caption': "James Tissot's drawing of Elijah taken up while Elisha watches."}, {'search': 'Elisha Naaman', 'caption': "Abraham van Dijck's painting of Elisha refusing Naaman's gifts."}])
