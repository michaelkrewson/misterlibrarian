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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')

iNa=isb('N/naamah-%281%29','Naamah (1)'); jNm=ej('naamah','Naamah')
nm=f"""**Naamah the Ammonite** was a wife of King Solomon and the mother of Rehoboam, who succeeded him on the throne of Judah.«mt:1 Kings 14:21»{iNa}

## In the Bible

The book of Kings names her twice in its account of Rehoboam, at the opening of the reign, "And his mother's name was Naamah the Ammonite",«mt:1 Kings 14:21» and again at its close.«mt:1 Kings 14:31» Chronicles names her as well (2 Chronicles 12:13).{iNa} Solomon loved many foreign women, Ammonite women among them.«mt:1 Kings 11:1»

## The name

The name means *pleasantness*. Another woman called Naamah appears in Genesis, the sister of Tubal-cain.«mt:Genesis 4:22»{jNm}

## In the Greek version

An addition in the Greek translation of Kings calls her the daughter of Ana son of Nahash, king of the Ammonites; the International Standard Bible Encyclopedia takes Ana to be Hanun.{iNa}
"""

iZe=isb('Z/zeresh','Zeresh')
ze=f"""**Zeresh** was the wife of Haman, the enemy of the Jews in the book of Esther.«mt:Esther 5:10»{iZe}

## The tree

When Haman came home from the queen's first banquet he called for his friends and for Zeresh, and boasted of his wealth and honors, but said that all of it was worth nothing to him while he saw Mordecai sitting in the king's gate.«mt:Esther 5:10»«mt:Esther 5:11»«mt:Esther 5:13» Zeresh and all his friends advised him to have a tree fifty cubits high made and to ask the king in the morning to hang Mordecai on it; the advice pleased him.«mt:Esther 5:14»

## The warning

The next day, after being made to honor Mordecai, Haman hurried home in mourning.«mt:Esther 6:12» This time his wise men and Zeresh told him that if Mordecai was of the seed of the Jews, "you will not prevail over him, but will surely fall before him".«mt:Esther 6:13» While they were still speaking, the king's eunuchs arrived to take him to the second banquet.«mt:Esther 6:14»
"""

iSe=isb('S/sebam','Sebam','W. Ewing')
si=f"""**Sibmah** was a town east of the Jordan, given to the tribe of Reuben and later held by Moab, and known for its vines.«mt:Joshua 13:19»{iSe}

## In the Bible

The tribes of Reuben and Gad asked for a district that included Sebam,«mt:Numbers 32:3» which is probably the same place as Sibmah.{iSe} The sons of Reuben built it, along with Heshbon and other towns.«mt:Numbers 32:37»«mt:Numbers 32:38» It is listed in Reuben's inheritance.«mt:Joshua 13:19»

By the time of Isaiah and Jeremiah it was a Moabite town, though there is no record of how or when it was lost to Israel.{iSe} The place seems to have been famous for its luxuriant vines and summer fruits (Isaiah 16:8-9; Jeremiah 48:32).{iSe}

## Location

Jerome describes it as a strong place about 500 paces from Heshbon.{iSe} Ewing suggests that it may be represented by Simia, on the south side of the Wadi Hesban about two miles from Heshbon, where there are considerable ruins and wine presses cut in the rock.{iSe}
"""

iTo=isb('T/tou','Tou')
to=f"""**Toi** (called Tou in Chronicles) was a king of Hamath who sent gifts to David after David's victory over Hadadezer, Toi's enemy.«mt:2 Samuel 8:9»«mt:2 Samuel 8:10»{iTo}

## The embassy

"And Toi king of Hamath heard that David had struck all the army of Hadadezer."«mt:2 Samuel 8:9» He sent his son to David to ask after his welfare and to bless him, for Hadadezer had often been at war with Toi. The son brought costly vessels with him,«mt:2 Samuel 8:10» and David dedicated them to Jehovah along with the spoil of the nations he had subdued.«mt:2 Samuel 8:11»«mt:2 Samuel 8:12»

## The name

Chronicles spells the king's name Tou (1 Chronicles 18:9-10). The International Standard Bible Encyclopedia describes the embassy as a message of congratulation.{iTo}
"""

iHg=isb('J/jerusalem-2','Jerusalem, 2','E. W. G. Masterman')
hg=f"""**The Horse Gate** was a gate of ancient Jerusalem on the eastern side of the city, near the royal palace.«mt:Jeremiah 31:40»{iHg}

## In the Bible

Jeremiah's promise that the city would be rebuilt traces its limits out to the Kidron Valley, "to the corner of the Horse Gate eastward".«mt:Jeremiah 31:38»«mt:Jeremiah 31:40» The gate stood close to the entrance of the king's house (2 Kings 11:16; 2 Chronicles 23:15).{iHg} In Nehemiah's rebuilding of the wall, the priests repaired the stretch above it, each opposite his own house (Nehemiah 3:28).{iHg}

## Location

Masterman writes that it cannot have been far from the present southeastern corner of the city.{iHg} The wording in Nehemiah, *above* the Horse Gate, may imply that the gate itself was undamaged, and Masterman suggests that it may have been a kind of passage or tunnel cut in the rock.{iHg}
"""

pub([("naamah-the-ammonite","Naamah the Ammonite","Wife of Solomon and mother of Rehoboam",nm,[]),
("zeresh","Zeresh","The wife of Haman in the book of Esther",ze,[]),
("sibmah","Sibmah","A town of Reuben famous for its vines",si,[]),
("toi","Toi (king of Hamath)","The king who sent gifts to David",to,[]),
("horse-gate","The Horse Gate","A gate on the east side of Jerusalem",hg,[])])
