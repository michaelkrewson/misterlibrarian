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


iMs=isb('M/moserah','Moserah'); iMt=isb('M/moseroth','Moseroth')
ms=f"""**Moserah** was a station of Israel in the wilderness, named in Deuteronomy as the place where Aaron died and was buried.«mt:Deuteronomy 10:6»{iMs}

## In Deuteronomy

The sons of Israel journeyed from Beeroth-bene-jaakan to Moserah. There Aaron died and was buried, and his son Eleazar served as priest in his place.«mt:Deuteronomy 10:6»

## Moseroth

The itinerary in Numbers has a camp called Moseroth, reached from Hashmonah and followed by Bene-jaakan.«mt:Numbers 33:30»«mt:Numbers 33:31» It is probably the same place as Moserah, though Deuteronomy puts Moserah after Bene-jaakan.{iMt} The same itinerary places Aaron's death on Mount Hor.«mt:Numbers 33:38»

## The name

The Hebrew *mocerah* means *bond*, and *Moserah* may be the form *Moser* with an ending of direction, *to Moser*.{iMs}
"""
iRm=isb('R/ramath-mizpeh','Ramath-mizpeh'); iMz=isb('M/mizpah-mizpeh','Mizpah; Mizpeh','W. Ewing')
rm=f"""**Ramath-mizpeh** was a point on the border of the territory of Gad, east of the Jordan.«mt:Joshua 13:26»{iRm}

## In the Bible

Gad's land is described as reaching "from Heshbon as far as Ramath-mizpeh, and Betonim; and from Mahanaim as far as the border of Debir."«mt:Joshua 13:26»

## Identification

It may be the same as the Mizpah of Gilead.{iRm} W. Ewing thinks it probable that one place is meant by that Mizpah and Ramath-mizpeh: the place where Jacob and Laban parted and the home of Jephthah. It would then have lain north of Mahanaim. The site has not been fixed; Ewing mentions a ruin called Macfa, northwest of Jerash, as one that claims consideration.{iMz}
"""
iRo=isb('R/rogelim','Rogelim'); jBz=ej('barzillai','Barzillai','Israel Moses Ta-Shma')
ro=f"""**Rogelim** was the home of Barzillai the Gileadite, who supported King David during Absalom's revolt.«mt:2 Samuel 17:27»{iRo}

## In the Bible

When David came to Mahanaim, Barzillai the Gileadite from Rogelim was among those who brought beds, vessels and food for the king and his people.«mt:2 Samuel 17:27»«mt:2 Samuel 17:28»«mt:2 Samuel 17:29» On David's return, Barzillai came down from Rogelim to send the king on at the Jordan.«mt:2 Samuel 19:31» Barzillai, then eighty years old, declined the invitation to live at court in Jerusalem, and after the king's blessing returned home.«mt:2 Samuel 19:32»«mt:2 Samuel 19:33»«mt:2 Samuel 19:34»«mt:2 Samuel 19:39» The Encyclopaedia Judaica describes Barzillai as a wealthy man.{jBz}

## Location

The International Standard Bible Encyclopedia judges that Rogelim probably lay near the path David followed, but its site is not fixed.{iRo}
"""
iSe=isb('S/sela-hammahlekoth','Sela-hammahlekoth')
se=f"""**Sela-hammahlekoth**, *the Crag of the Divisions*, was the place in the wilderness of Maon where Saul broke off his pursuit of David.«mt:1 Samuel 23:28»{iSe}

## The pursuit

David was in the wilderness of Maon when Saul came after him. Saul went on one side of the mountain and David on the other, and Saul and his men were closing in when a messenger arrived with news that the Philistines had raided the land.«mt:1 Samuel 23:25»«mt:1 Samuel 23:26»«mt:1 Samuel 23:27» Saul turned back to meet the Philistines, and so the place was called Sela-hammahlekoth.«mt:1 Samuel 23:28»

## Name and site

The International Standard Bible Encyclopedia gives the meaning as *the rock of divisions*, or possibly *of escape*. The name seems to survive in Wady Malaki, described by the Palestine Exploration Fund survey as "the great gorge which breaks down between Carmel and Maon eastward, with vertical cliffs."{iSe}
"""
iSr=isb('S/serah','Serah'); jSr=cite('Jewish Encyclopedia, "Serah" (Wilhelm Bacher and Isaac Broydé)',JE+'13435-serah')
sr=f"""**Serah** was the daughter of Asher, one of the sons of Jacob.«mt:Genesis 46:17»{iSr}

## In the Bible

She is named among those who went down to Egypt, after her brothers Imnah, Ishvah, Ishvi and Beriah, as "Serah their sister."«mt:Genesis 46:17» Her name appears again in the census taken in the wilderness: "And the name of Asher's daughter was Serah."«mt:Numbers 26:46» She is listed a third time among the descendants of Asher in 1 Chronicles 7:30.{iSr}

## In rabbinic legend

Wilhelm Bacher and Isaac Broydé explain that because Serah was the only woman named in these genealogical lists, the Rabbis concluded that there was something extraordinary in her history, and she became the heroine of several legends. In one she was not Asher's daughter but his stepdaughter, brought up in Jacob's house. She was the first to tell Jacob that Joseph was still alive, and for this Jacob blessed her with eternal life. Moses went to her to learn where Joseph's remains were to be buried, and one Midrash identifies her with the wise woman of 2 Samuel 20 who brought about the death of Sheba son of Bichri.{jSr}
"""
pub([('moserah','Moserah','Where Deuteronomy places the death of Aaron',ms,[]),
('ramath-mizpeh','Ramath-mizpeh',"A point on the border of Gad",rm,[]),
('rogelim','Rogelim',"The town of Barzillai the Gileadite",ro,[]),
('sela-hammahlekoth','Sela-hammahlekoth','The crag where Saul turned back from David',se,[]),
('serah','Serah','The daughter of Asher',sr,[])])
