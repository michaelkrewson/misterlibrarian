import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
def SRC(n,s): return f'«src:{n}, Mister Translation|https://mistertranslation.com/{s}.html»'
head='''Naphtali was the sixth son of Jacob and the second born to Bilhah, Rachel's maidservant, and the ancestor of the Israelite tribe of the same name, whose land lay in Galilee.«ej»

## The son

Rachel named him with the words, "With wrestlings of God I have wrestled with my sister, and I have prevailed."«mt:Genesis 30:8» The exact origin of the name is uncertain.«ej» Little is told of him personally beyond his four sons, Jahzeel, Guni, Jezer and Shillem.«mt:Genesis 46:24»«ej» Jacob's blessing says, "Naphtali is a doe let loose, giving beautiful words."«mt:Genesis 49:21»

## The land

[[picture 1]]

Joshua records that the sixth lot fell to the sons of Naphtali.«mt:Joshua 19:32» Their land ran along the Jordan and its lakes on the east, with Zebulun to the south and Asher to the west.«jet» Kedesh, one of the cities of refuge,«mt:Joshua 20:2» lay "in the hill country of Naphtali."«mt:Joshua 20:7» The land was rich.«jet» Moses' blessing calls Naphtali "satisfied with favor, and full of the blessing of Jehovah."«mt:Deuteronomy 33:23»

## In the time of the judges

Judges says that Naphtali did not drive out the people of Beth-shemesh and Beth-anath but lived among the Canaanites.'''+SRC('Judges 1','judges-1')+''' Barak, who led the war against Sisera at Deborah's urging,«jet» came from Kedesh in Naphtali,'''+SRC('Judges 4','judges-4')+''' and the Song of Deborah praises Naphtali "on the heights of the field."'''+SRC('Judges 5','judges-5')+'''«jet»

[[picture 2]]

## Under the kings

Under Solomon, Naphtali formed an administrative district, and the officer over it was the king's son-in-law.«ej» Ben-hadad of Aram struck "all the land of Naphtali" in the reign of Baasha.«mt:1 Kings 15:20»«ej» In 732 BCE the Assyrian king Tiglath-pileser III conquered it and carried people away to Assyria, though probably only part of the population.«ej»

## Later mention

The Gospel of Matthew says that Jesus settled at Capernaum, "in the districts of Zebulun and Naphtali," and connects this with Isaiah's words about the land of Zebulun and Naphtali.«mt:Matthew 4:13»«mt:Matthew 4:14»«mt:Matthew 4:15»
'''+CREDIT
fixed={'ej':'"Naphtali," Isaac Avishur, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'naphtali',
'jet':'"Naphtali, Tribe of," J. F. McLaughlin, *The Jewish Encyclopedia* (1906): '+JE+'11310-naphtali-tribe-of'}
build(head,fixed,"","Naphtali","Jacob's son, and the tribe in Galilee","naphtali",pictures=[{'search': 'Upper Galilee landscape', 'caption': 'Hill country in Upper Galilee.'}, {'search': 'Tel Kedesh Galilee', 'caption': 'The site of Kedesh in Galilee.'}])
