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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
jCh=ej('barzillai','Barzillai','Israel Moses Ta-Shma')
iCh=isb('C/chimham','Chimham','Horace J. Wolf'); iEp=isb('E/ephes-dammim','Ephes-dammim','E. W. G. Masterman'); iTe=isb('T/telaim','Telaim','E. W. G. Masterman'); jGe=ej('geshem-gashmu','Geshem, Gashmu','Yuval Kamrat and S. David Sperling'); iGe=isb('G/geshem','Geshem','J. J. Reeve'); iEz=isb('E/ezel','Ezel')

ch=f"""**Chimham** was the man whom the aged Barzillai asked David to take across the Jordan in his own place.«mt:2 Samuel 19:37»{iCh}

## In the Bible

Barzillai says of Chimham, "let him cross over with my lord the king".«mt:2 Samuel 19:37» The king agrees: "Chimham shall cross over with me".«mt:2 Samuel 19:38» At the crossing, "the king crossed over to Gilgal, and Chimham crossed with him".«mt:2 Samuel 19:40» David later charges Solomon, "to the sons of Barzillai the Gileadite show kindness, and let them be among those who eat at your table".«mt:1 Kings 2:7»

## Chimham in the reference work

Horace J. Wolf, in the International Standard Bible Encyclopedia, calls Chimham a son of Barzillai the Gileadite, who supported David in his exile at Mahanaim. Wolf says that after Absalom's death Barzillai was invited to spend the rest of his life with the king but refused and sent Chimham in his stead. Wolf adds that the later mention of the habitation of Chimham near Bethlehem (Jeremiah 41:17) has led to the inference that Chimham received a grant of land from David's patrimony there, which kept his name for at least four centuries, and reports the suggestion that his name was probably Ahinoam.{iCh}

## Where the works differ

The Encyclopaedia Judaica (Ta-Shma), in its article on Barzillai, gives the son's name also as Chimhan, calls the father a wealthy man of Rogelim who sustained David at Mahanaim and went with him as far as the west bank of the Jordan, and says that Chimham and his family lived from then on at the king's court (1 Kings 2:7). It reads the Chimham residence of Jeremiah 41:17 as a quarter near Bethlehem set aside for Chimham and his relatives. Wolf, by contrast, speaks of a grant of land from David's patrimony and reports the suggestion that Chimham's name was Ahinoam.{iCh}{jCh}
"""

ep=f"""**Ephes-dammim** was the place between Socoh and Azekah where the Philistines encamped before Goliath's challenge.«mt:1 Samuel 17:1»{iEp}

## In the Bible

The Philistines gathered at Socoh, "and they encamped between Socoh and Azekah, in Ephes-dammim."«mt:1 Samuel 17:1»

## Ephes-dammim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, notes that the Chronicles give the name as Pas-dammim (1 Chronicles 11:13) and says that Ephes means end or boundary, so that the whole may mean boundary of blood. Masterman observes that the newly plowed soil there is a noticeable deep red, which may have suggested blood, and reports Cheyne's suggestion that the name came from a word for red-brown soil. Masterman adds that no other satisfactory locality has been found to explain the name or fix the site.{iEp}
"""

te=f"""**Telaim** was the place where Saul mustered the army before his campaign against Amalek.«mt:1 Samuel 15:4»{iTe}

## In the Bible

"Saul summoned the people, and mustered them at Telaim: two hundred thousand on foot, and ten thousand, the men of Judah."«mt:1 Samuel 15:4»

## Telaim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the name as meaning the young lambs. Masterman notes that the Septuagint and Josephus have Gilgal in its place, on what ground is not known, that some read Telam for Havilah in verse 7 and find the name again in 1 Samuel 27:8, and that Telaim is probably the same as Telem, though it may have been the name of a Bedouin tribe living in that district, compared with the Dhallam Arabs now south of Tell el-Milch.{iTe}
"""

ge=f"""**Geshem** was the Arab who joined Sanballat and Tobiah in mocking and opposing the rebuilding of Jerusalem's wall.«mt:Nehemiah 2:19»{iGe}

## In the Bible

Nehemiah reports that "Geshem the Arab" with Sanballat and Tobiah heard of the plan, and "they mocked us and despised us".«mt:Nehemiah 2:19»

## Geshem in the reference work

J. J. Reeve, in the International Standard Bible Encyclopedia, gives the name as meaning rain storm and calls him probably the chief of an Arabian tribe settled in southern Palestine during the exile or placed in or near Samaria by Sargon. Reeve says that Geshem, with Sanballat and Tobiah, strenuously opposed the building of the wall under Nehemiah, mocked the first efforts, and later repeatedly tried to entice Nehemiah to the plains of Ono (Nehemiah 6:1-2, 6). Reeve notes the form Gashmu as perhaps an Assyrian form of the same name.{iGe}

## Where the works differ

The Encyclopaedia Judaica (Kamrat and Sperling) dates the opposition to about 450 BCE and says the label Arab is supported by the name's wide use in North Arabia. It adds that Geshem may be the king of Kedar named in an Aramaic votive inscription on a bowl from Tell al-Maskhuta in Egypt, a suggestion Reeve's article does not make, and that the later attempts to dispose of Nehemiah or compromise his position show Geshem was an influential figure.{iGe}{jGe}
"""

ez=f"""**Ezel** was a stone, named once, beside which Jonathan told David to wait while the matter of Saul's anger was settled.«mt:1 Samuel 20:19»{iEz}

## In the Bible

Jonathan says to David, "come to the place where you hid yourself on the day of the deed, and sit beside the stone Ezel."«mt:1 Samuel 20:19» After the signal, "David rose from beside the south".«mt:1 Samuel 20:41»

## Ezel in the reference work

The International Standard Bible Encyclopedia notes that the name occurs only in 1 Samuel 20:19, that there is general agreement the text is corrupt, and that there is none on how to restore it. It reports that the Septuagint reads this mound, or yonder cairn, and in verse 41 reads from beside the mound where the English version has a place toward the south, and that Cheyne suggests yonder juniper tree.{iEz}
"""
pub([("chimham","Chimham","Son of Barzillai who crossed with David",ch,[]),("ephes-dammim","Ephes-dammim","Philistine camp between Socoh and Azekah",ep,[]),("telaim","Telaim","Where Saul mustered the army against Amalek",te,[]),("geshem","Geshem","Arab opponent of Nehemiah",ge,[]),("ezel","Ezel","Stone where David was to wait",ez,[])])
