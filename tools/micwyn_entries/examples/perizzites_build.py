import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
J1='«src:Judges 1, Mister Translation|https://mistertranslation.com/judges-1.html»'
J3='«src:Judges 3, Mister Translation|https://mistertranslation.com/judges-3.html»'
head='''The Perizzites were a people of Canaan before the Israelites. They appear in the repeated biblical lists of the nations of the promised land.«ej» Unlike most of the others, they are not counted among the descendants of Canaan in the table of nations in Genesis 10.«ej»«je»

[[picture 1]]

## In the Bible

When Abram and Lot parted, "the Canaanite and the Perizzite were dwelling in the land."«mt:Genesis 13:7» The land of the Perizzite is among those promised to Abram's offspring.«mt:Genesis 15:20» After the violence at Shechem, Jacob feared that the Canaanites and Perizzites would join against his small household.«mt:Genesis 34:30» They stand in the list at the burning bush,«mt:Exodus 3:8» among the "seven nations" of Deuteronomy,«mt:Deuteronomy 7:1» and among those Joshua says God will drive out.«mt:Joshua 3:10»

When the tribes of Joseph complained that they lacked room, Joshua told them to clear the forest "in the land of the Perizzites and the Rephaim."«mt:Joshua 17:15» Judges says that Judah struck down the Canaanite and the Perizzite at Bezek.'''+J1+''' It also says that Israel then lived among them and the other peoples,'''+J3+''' intermarrying with them and serving their gods.'''+J3+''' Under Solomon, those left of the Perizzites and other peoples were put to forced labor.«mt:1 Kings 9:20»«mt:1 Kings 9:21»

[[picture 2]]

## Where they lived

The passages about Shechem, Joshua and Bezek point to the central hill country. Bezek is identified with a ruin northeast of Shechem.«ej» The *Jewish Encyclopedia* placed them instead in the south.«je»

## Name and origin

The origin of the name is unknown.«ej» One old proposal connects it with a Hebrew word for unwalled villages, so that "Perizzite" would mean village dwellers of any stock.«ej»«je» Others have linked it with words for iron and suggested wandering metalworkers. A further view starts from the name Pirizzi, borne by an envoy of Tushratta, king of Mitanni, to Egypt, in the Amarna letters, and takes the Perizzites to have come from Anatolia with Hurrian connections. The authors who set out that evidence call the conclusion tentative.«ej»
'''+CREDIT
fixed={'ej':'"Perizzites," Pinhas Artzi and Irene Grumach, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'perizzites',
'je':'"Perizzites," Gotthard Deutsch and Schulim Ochser, *The Jewish Encyclopedia* (1906): '+JE+'12035-perizzites'}
build(head,fixed,"","Perizzites","A people of Canaan before Israel","perizzites",pictures=[{'search': 'Samaria hills landscape', 'caption': 'An old postcard view of the site of the city of Samaria.'}, {'search': 'Amarna letter Tushratta tablet', 'caption': 'A letter of Tushratta of Mitanni from the Amarna archive.'}])
