import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Absalom was the third son of David, born at Hebron to Maacah, daughter of Talmai king of Geshur.«mt:2 Samuel 3:3»«je» He killed his half-brother Amnon, later raised a revolt that drove David from Jerusalem, and died in the battle that ended it.«je»

## Tamar and Amnon

Absalom's sister Tamar was violated by Amnon, David's eldest son. Absalom told her to be silent and took her into his house. He said nothing to Amnon, good or bad, "for Absalom hated Amnon."«mt:2 Samuel 13:20»«mt:2 Samuel 13:22» Two years later, at a feast, he had his servants kill him,«mt:2 Samuel 13:28»«mt:2 Samuel 13:29»«je» and fled to his grandfather in Geshur, where he stayed three years.«mt:2 Samuel 13:37»«mt:2 Samuel 13:38» Joab persuaded David to let him return, and in the end the king received him and kissed him.«mt:2 Samuel 14:33»«je»

## Revolt

The account praises his looks: from foot to crown "there was no blemish in him," and the hair he cut each year weighed two hundred shekels.«mt:2 Samuel 14:25»«mt:2 Samuel 14:26» He told people with lawsuits what he would do for them as judge, and so "stole the heart of the men of Israel."«mt:2 Samuel 15:4»«mt:2 Samuel 15:6» Then he had himself proclaimed king in Hebron,«mt:2 Samuel 15:10» and David fled.«mt:2 Samuel 15:14» In Jerusalem Absalom went in to his father's concubines in the sight of all Israel,«mt:2 Samuel 16:22» a claim to royal power.«je» Ahithophel advised pursuing David at once, but Absalom preferred the advice of Hushai, David's secret supporter, which gave David time.«mt:2 Samuel 17:14»«ej»

[[picture 1]]

## Death

David ordered his commanders to deal gently with the young man.«mt:2 Samuel 18:5» In the fighting in the forest of Ephraim Absalom's head caught in a great terebinth while the mule he rode went on,«mt:2 Samuel 18:9»«je» and Joab drove three rods into his heart.«mt:2 Samuel 18:14» His body was thrown into a pit under a heap of stones.«mt:2 Samuel 18:17» The king wept: "Would that I had died, I, in your place."«mt:2 Samuel 18:33»

## Sons and monument

He had set up a pillar in the king's valley, saying that he had no son to keep his name in memory.«mt:2 Samuel 18:18» An earlier passage, however, gives him three sons and a daughter named Tamar.«mt:2 Samuel 14:27» The monument in the Kidron Valley now called Absalom's Pillar is much later, from the Second Temple or Roman period, and its link with him goes back no further than the sixteenth century.«ej»

[[picture 2]]

## Later memory

Rabbinic writers made him a warning against vanity and against turning on one's father, saying that the hair he gloried in brought about his death. The biblical text itself says that it was his head that caught.«ej» John Dryden's *Absalom and Achithophel* (1681) is a political satire in verse built on the story, and William Faulkner's novel *Absalom, Absalom* (1936) is among the modern works that take it up.«ej»
'''+CREDIT
fixed={'ej':'"Absalom," *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'absalom',
'je':'"Absalom," Henry Hyvernat and Kaufmann Kohler, *The Jewish Encyclopedia* (1906): '+JE+'637-absalom'}
build(head,fixed,"","Absalom (son of David)","The prince who rebelled against his father","absalom",pictures=[{'search': 'Absalom hanging oak', 'caption': 'A drawing of Absalom caught in the tree.'}, {'search': 'Tomb of Absalom Kidron Valley', 'caption': 'The so-called Pillar of Absalom in the Kidron Valley, Jerusalem.'}])
