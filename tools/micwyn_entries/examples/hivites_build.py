import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
T='«src:Judges 3, Mister Translation|https://mistertranslation.com/judges-3.html»'
head='''The Hivites were one of the peoples of Canaan named in the Hebrew Bible. They are not attested in any source outside it.«ej»

[[picture 1]]

## Among the nations

The table of nations counts the Hivite among the descendants of Canaan.«mt:Genesis 10:17» The Hivites stand in the list of seven nations "greater and mightier" than Israel,«mt:Deuteronomy 7:1» which Deuteronomy orders to be devoted to destruction.«mt:Deuteronomy 20:17» They are absent from the list of peoples given to Abraham in Genesis 15.«je» In the Hebrew text the name occurs only in the singular, "the Hivite."«je»

## Shechem

In the story of Dinah, Shechem is the son of "Hamor the Hivite, the prince of the land."«mt:Genesis 34:2»

## Gibeon

The Hivites of Gibeon are the one people said to have made peace with Israel.«mt:Joshua 11:19» Claiming to come from a distant land, they obtain a covenant from Joshua, who does not first inquire of Jehovah.«mt:Joshua 9:6»«mt:Joshua 9:7»«mt:Joshua 9:14»«mt:Joshua 9:15» When the truth comes out they are allowed to live, as woodcutters and water-drawers for the congregation and the altar.«mt:Joshua 9:21»«mt:Joshua 9:27» Their four cities were Gibeon, Chephirah, Beeroth and Kiriath-jearim.«mt:Joshua 9:17»

[[picture 2]]

## In the north

Other passages place Hivites far to the north: under Mount Hermon in the land of Mizpah,«mt:Joshua 11:3» and on Mount Lebanon, from Baal-hermon to the entrance of Hamath.'''+T+''' David's census takers pass "all the cities of the Hivites" near Tyre.«mt:2 Samuel 24:7» Those who remained in the land were put to forced labor by Solomon.«mt:1 Kings 9:20»«mt:1 Kings 9:21»

## Who were they?

The question is open. Older scholars explained the name as "villager" or "midlander."«je» E. A. Speiser argued that "Hivite" was a biblical word for the Hurrians, a people well known from the ancient Near East who are missing from the lists of Canaanite nations. He pointed to Hurrian personal names connected with Shechem and other Hivite areas, and to Genesis calling Zibeon a Hivite in one verse and a Horite in another.«mt:Genesis 36:2»«ej» The Greek translation also sometimes reads "Horite" where the Hebrew has "Hivite," though the Encyclopaedia Judaica cautions that it is hard to draw conclusions from such variants.«ej» S. Ahituv has instead connected the name with a land mentioned in Neo-Babylonian sources. The Encyclopaedia Judaica notes that most references to the Hivites are in Genesis and Joshua, which it counts among the least historical parts of the Bible, though it thinks it likely that ancient Israel knew some such group.«ej»
'''+CREDIT
fixed={'ej':'"Hivites," Mayer Irwin Gruber, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'hivites',
'je':'"Hivites," Joseph Jacobs and M. Seligsohn, *The Jewish Encyclopedia* (1906): '+JE+'7776-hivites'}
build(head,fixed,"","Hivites","A people of Canaan, best known from Gibeon and Shechem","hivites",pictures=[{'search': 'Gibeon el-Jib pool', 'caption': 'The pool at Gibeon.'}, {'search': 'Mount Hermon', 'caption': 'Mount Hermon, below which Joshua places some of the Hivites.'}])
