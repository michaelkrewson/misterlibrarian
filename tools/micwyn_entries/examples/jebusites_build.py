import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
J='«src:Judges 1, Mister Translation|https://mistertranslation.com/judges-1.html»'
head='''The Jebusites were the people who held Jerusalem before David captured it. The Bible counts them among the nations of Canaan, usually naming them last, and also calls their city Jebus.«je»«mt:Judges 19:10»

[[picture 1]]

## Among the peoples of Canaan

The table of nations makes the Jebusite a descendant of Canaan.«mt:Genesis 10:16» The Jebusites are placed in the hill country, with the Hittites and Amorites.«mt:Numbers 13:29»

## Jerusalem

The books of Joshua and Judges both say that the Jebusites stayed on in Jerusalem, though they differ over which tribe shared the city with them. Joshua says that the sons of Judah "could not drive them out," and that they lived with Judah in Jerusalem;«mt:Joshua 15:63» Judges says the same of Benjamin,'''+J+''' and Joshua lists "the Jebusite — that is Jerusalem" in Benjamin's territory.«mt:Joshua 18:28» Judges also reports that the sons of Judah captured Jerusalem and set it on fire,'''+J+''' yet the city appears later as still in Jebusite hands. In the story of a traveling Levite, his servant proposes lodging in "this city of the Jebusites."«mt:Judges 19:11»

## David's capture

When David comes against the city, its defenders taunt him that he will not get in "unless you remove the blind and the lame." He nevertheless takes the stronghold of Zion, which becomes the City of David; his order of the day mentions the water channel.«mt:2 Samuel 5:6»«mt:2 Samuel 5:7»«mt:2 Samuel 5:8»«mt:2 Samuel 5:9»

[[picture 2]]

## Afterwards

The Jebusites were not wiped out. David is told to build an altar on the threshing floor of "Araunah the Jebusite," and he insists on buying it, for fifty shekels of silver, rather than accept it free.«mt:2 Samuel 24:18»«mt:2 Samuel 24:24»«mt:2 Samuel 24:25» Solomon put the surviving Jebusites, with other peoples, to forced labor.«mt:1 Kings 9:20»«mt:1 Kings 9:21»

## In rabbinic legend

The rabbis explained why Jerusalem held out so long. When Abraham bought the cave of Machpelah, they said, the Jebusites made him promise that his descendants would not take their city against their will, and set up the covenant on bronze figures. Neither Joshua's generation nor David could take Jebus while those stood. Joab destroyed them for David, who then paid the inhabitants the full value of the city, with money collected from all the tribes, so that it belonged to all Israel. Another version makes the figures a blind man and a lame man, standing for Isaac and Jacob, which explains the taunt about the blind and the lame.«je»
'''+CREDIT
fixed={'je':'"Jebusites," Emil G. Hirsch, M. Seligsohn, Solomon Schechter and Louis Ginzberg, *The Jewish Encyclopedia* (1906): '+JE+'8542-jebusites'}
build(head,fixed,"","Jebusites","The people who held Jerusalem before David","jebusites",pictures=[{'search': 'City of David Jerusalem', 'caption': 'The City of David, the old ridge of Jerusalem.'}, {'search': 'David Araunah', 'caption': "An artist's picture of David at the threshing floor of Araunah."}])
