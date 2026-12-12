# -*- coding: utf-8 -*-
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
iAs=isb('A/asaiah','Asaiah','W. W. Davis'); iAh=isb('A/asahiah','Asahiah'); iHu=isb('H/huldah','Huldah','J. J. Reeve'); iCr=isb('C/cushan-rishathaim','Cushan-rishathaim','William Baur'); iZi=isb('Z/zimri-%282%29','Zimri (2)','S. K. Mosiman'); iTz=isb('T/tirzah','Tirzah'); iEn=isb('E/en-eglaim','En-eglaim'); iCu=isb('C/cushan','Cushan'); iAr=isb('A/arza','Arza'); iEg=isb('E/eglon-%282%29','Eglon (2)','W. Ewing')

asa=f"""**Asaiah** was an officer of King Josiah, one of the men who went to the prophetess Huldah.«mt:2 Kings 22:14»{iAs}

## In the Bible

The king commanded Hilkiah the priest, Ahikam, Achbor, Shaphan the scribe "and Asaiah the king's servant".«mt:2 Kings 22:12» The account then says that "Hilkiah the priest, and Ahikam, and Achbor, and Shaphan, and Asaiah went to Huldah the prophetess".«mt:2 Kings 22:14»

## Asaiah in the reference work

The International Standard Bible Encyclopedia article by Davis lists four men of the name; the officer of Josiah sent to Huldah the prophetess to ask advice about the law book found by Hilkiah is the third.{iAs} The other three are a Levite of the family of Merari who helped bring the ark to Jerusalem, a leading man of Simeon in the attack on the Meunim in the valley of Gedor, and a Shilonite resident of Jerusalem, called Maaseiah in Nehemiah 11:5.{iAs} Davis notes that the King James Version writes the name Asahiah in 2 Kings 22:12 and 22:14.{iAs} The separate article on Asahiah (unsigned) says he was sent by Josiah with Hilkiah the priest and others to inquire of Jehovah about the words of the book found in the temple (2 Kings 22:12, 22:14; 2 Chronicles 34:20).{iAh} The article on Huldah, by Reeve, describes her as a prophetess of Jerusalem in Josiah's reign, the wife of Shallum, keeper of the wardrobe, living in the second quarter of the city, and says the king, the high priest and the counselors appealed to her rather than to Jeremiah and her word was accepted by all.{iHu}
"""

ene=f"""**En-eglaim** is a place named in Ezekiel's vision of the waters as one end of the stretch where fishermen will stand.«mt:Ezekiel 47:10»{iEn}

## In the Bible

In the vision, "fishermen shall stand beside it, from En-gedi to En-eglaim".«mt:Ezekiel 47:10»

## En-eglaim in the reference work

The International Standard Bible Encyclopedia article (unsigned) explains the name tentatively as meaning fountain of calves and says the situation must be near the entrance of the Jordan into the Dead Sea.{iEn} The article reports that Tristram identifies it with 'Ain Hajlah and that Robinson identifies it with 'Ain Feshkah.{iEn}
"""

cus=f"""**Cushan** is a name in the psalm of Habakkuk, in a line about the tents of Cushan, and the first half of the name Cushan-rishathaim, the king who ruled Israel for eight years.{P("Habakkuk",3)}{iCu}

## In the Bible

The prophet says: "I have seen the tents of Cushan; the curtains of the land of Midian tremble."{P("Habakkuk",3)} In Judges, Jehovah sold Israel into the hand of Cushan-rishathaim, king of Aram-naharaim, and the sons of Israel served him eight years.{P("Judges",3)}

## Cushan in the reference work

The International Standard Bible Encyclopedia article (unsigned) takes the verse as part of a description of the effects of a theophany, in which the second line is parallel to the first.{iCu} The article notes that the Septuagint renders the name with a word meaning Ethiopians, perhaps reading a different form, and concludes from the context that the land or people meant is the one the Old Testament elsewhere calls Cush, vaguely and not in any strict geographical usage that would limit it to Africa.{iCu} The article on Cushan-rishathaim, by Baur, says he is named in Judges 3:8-10 as a king of Mesopotamia chosen by God as a tool to chastise Israel for idolatry, that nothing else is known of him, and that after eight years Othniel son of Kenaz, the younger brother of Caleb, was raised up as the first of the judges.{iCr}
"""

arz=f"""**Arza** was the man over the household in Tirzah, in whose house Elah was drinking when Zimri conspired against him.«mt:1 Kings 16:9»{iAr}

## In the Bible

Zimri, a commander of half the chariots, conspired against Elah, who was "drinking himself drunk in the house of Arza, who was over the household in Tirzah."«mt:1 Kings 16:9»

## Arza in the reference work

The International Standard Bible Encyclopedia article (unsigned) calls Arza a steward of King Elah, in whose house at Tirzah Zimri murdered the king, and adds that the text is not quite clear and that Arza might have been a servant of Zimri.{iAr} The article on Zimri, by Mosiman, calls Arza the steward of Elah, who may have been an accomplice in the plot, and says Elah was murdered while in a drunken debauch in his house.{iZi} The article on Tirzah (unsigned) says Tirzah was the capital of the Northern Kingdom, where Elah was assassinated in the house of his steward and Zimri died in the flames of his palace.{iTz}
"""

egl=f"""**Eglon** was a royal Canaanite city of the Shephelah of Judah whose king joined the league of kings headed by Adoni-zedek of Jerusalem against Gibeon and was defeated by Joshua.«mt:Joshua 10:3»{iEg}

## In the Bible

Adoni-zedek of Jerusalem sent to the other kings, including "Debir king of Eglon".«mt:Joshua 10:3» The city appears in the list of Judah's towns: "Lachish, and Bozkath, and Eglon".«mt:Joshua 15:39»

## Eglon in the reference work

The International Standard Bible Encyclopedia article by Ewing describes Eglon as a royal Canaanite city whose king joined the league headed by Adonizedek of Jerusalem against the Gibeonites, and which suffered overwhelming defeat at the hands of Joshua (Joshua 10:1-43).{iEg} Ewing says Joshua passed from Libnah to Lachish, and from Lachish to Eglon, on his way to Hebron, and that the city lay in the Shephelah of Judah.{iEg}

Ewing reports that the name seems to be preserved in Khirbet 'Ajlan, about 10 miles west of Beit Jibrin, but that Petrie thinks Tell Nejileh, fully three miles southeast of Tell el-Hesy, better suits the requirements, since Khirbet 'Ajlan is a comparatively modern site.{iEg}
"""

pub([("asaiah","Asaiah (servant of Josiah)","The officer sent with Hilkiah to the prophetess Huldah",asa,[]),
("en-eglaim","En-eglaim","The far end of the fishermen's line in Ezekiel's vision",ene,[]),
("cushan","Cushan","'The tents of Cushan' in the psalm of Habakkuk",cus,[]),
("arza","Arza","The steward in whose house Elah was killed at Tirzah",arz,[]),
("eglon","Eglon (Canaanite city)","A royal city of the Judean Shephelah in Joshua's campaign",egl,[])])
