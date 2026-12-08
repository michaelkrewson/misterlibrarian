import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''The Rephaim are, in the Hebrew Bible, an ancient people of enormous size who lived in and around Canaan. The same word is also used in poetry for the dead, the "shades" of the underworld.«ej»

[[picture 1]]

## The giant people

The Rephaim appear among the peoples defeated by an eastern coalition in Abraham's time, and among those whose land is promised to his descendants.«mt:Genesis 14:5»«mt:Genesis 15:20» Deuteronomy treats the name as a broad one: the Emim of Moab and the Zamzummim of Ammon were "counted as Rephaim," a people "great and many and tall as the Anakim."«mt:Deuteronomy 2:11»«mt:Deuteronomy 2:20»«mt:Deuteronomy 2:21»

Og king of Bashan is called the only one left "of the remnant of the Rephaim," and his iron bed was nine cubits long.«mt:Deuteronomy 3:11»«mt:Joshua 12:4» In the wars of David, Philistine champions are described as born "to the Rapha": one carries a spear weighing three hundred shekels of bronze, another has six fingers on each hand and six toes on each foot.«mt:2 Samuel 21:16»«mt:2 Samuel 21:20» The biblical writers thus seem to derive the name from an ancestor called Rapha.«ej» A valley near Jerusalem bore the name of the Rephaim.«mt:Joshua 15:8»«jeG»

The ancient Greek translation often renders the word "giants" or "titans."«ej»

## The shades

In poetry the Rephaim are the inhabitants of the netherworld.«ej» Sheol rouses them to greet the fallen king of Babylon;«mt:Isaiah 14:9» the guests of Folly do not know that "the shades of the dead are there";«mt:Proverbs 9:18» and one passage of Isaiah says "the shades do not rise," while a few verses later the earth "will give birth to the shades."«mt:Isaiah 26:14»«mt:Isaiah 26:19» Phoenician inscriptions use the word the same way: King Tabnit of Sidon curses anyone who robs his tomb with having no resting place among the Rephaim.«ej»

[[picture 2]]

## At Ugarit

Texts from Ugarit mention beings called *rpum*. The passages are broken and hard to interpret. These beings are spoken of as divine and seem to have something to do with warfare, riding in chariots; one text names a god Rpu, "the eternal king." S. David Sperling suggests, as an admittedly hypothetical reading, that this explains the biblical picture of the Rephaim as mighty warriors, the ancestor Rapha being what remains of the god. How the word came to mean the dead is still unexplained, and the old attempts to derive it from verbs meaning "heal" or "gather" do not fit the Ugaritic evidence.«ej»

## History

The Jewish Encyclopedia of 1906 reported the view that the Rephaim were the earliest population of the land, later conquered and absorbed by Canaanites, Philistines and Hebrews.«jeG»
'''+CREDIT
fixed={'ej':'"Rephaim," S. David Sperling, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'rephaim',
'jeG':'"Giants," *The Jewish Encyclopedia* (1906): '+JE+'6658-giants'}
build(head,fixed,"","Rephaim","The giant people of the old stories, and the shades of the dead","rephaim",pictures=[{'search': 'Golan dolmen', 'caption': 'An old drawing of a dolmen near Dabura in the Golan, the region of ancient Bashan.'}, {'search': 'Tabnit sarcophagus', 'caption': 'The sarcophagus of King Tabnit of Sidon, whose curse names the Rephaim.'}])
