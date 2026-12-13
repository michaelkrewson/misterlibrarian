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


iTe=isb('T/tekoa','Tekoa','E. W. G. Masterman')
tk=f"""**The wise woman of Tekoa** was the woman Joab sent to King David with a story that led him to bring home his banished son Absalom.«mt:2 Samuel 14:2»«mt:2 Samuel 14:21»{iTe}

## Joab's plan

Knowing that the king's heart was toward Absalom, Joab fetched a wise woman from Tekoa, told her to put on mourning as for one long dead, "and Joab put the words in her mouth".«mt:2 Samuel 14:1»«mt:2 Samuel 14:2»«mt:2 Samuel 14:3»

## Her story

She presented herself as a widow whose two sons had quarreled in the field, where one killed the other. The clan now demanded the survivor, and so would "quench my coal that is left".«mt:2 Samuel 14:5»«mt:2 Samuel 14:6»«mt:2 Samuel 14:7» David swore that not one hair of her son would fall to the ground.«mt:2 Samuel 14:11»

## The turn

She then applied the case to the king, who did not bring back his own banished one: "we shall surely die, and are like water poured out on the ground".«mt:2 Samuel 14:13»«mt:2 Samuel 14:14» David asked whether the hand of Joab was in all this; she owned that it was, and the king ordered Joab to bring the young man back.«mt:2 Samuel 14:19»«mt:2 Samuel 14:21» Absalom returned to Jerusalem but was not allowed to see the king's face.«mt:2 Samuel 14:23»«mt:2 Samuel 14:24»

## Tekoa

E. W. G. Masterman identifies her town with Khirbet Tequa, an extensive ruin about 6 miles south of Bethlehem.{iTe}
"""
iDa=isb('D/darda','Darda'); iEt=isb('E/ethan','Ethan'); iCa=isb('C/calcol-chalkol','Calcol; Chalkol'); iHe=isb('H/heman','Heman','Edward Bagby Pollard'); iMa=isb('M/mahol','Mahol')
sm=f"""**The sons of Mahol** were wise men of renown with whom Solomon's wisdom was compared.«mt:1 Kings 4:31»{iMa}

## In the Bible

Solomon "was wiser than every man — than Ethan the Ezrahite, and Heman, and Calcol, and Darda, the sons of Mahol".«mt:1 Kings 4:31»

## Mahol

The Hebrew word *machol* means *dance*, and the phrase has been compared to *sons of dance*.{iMa}

## The four

Another list calls these men sons of Zerah, son of Judah, at 1 Chronicles 2:6, where the last name appears as Dara.{iDa} Calcol appears there too, as a brother of Heman and Ethan.{iCa} *Darda* has been taken to mean *pearl of wisdom*, and rabbinic lore read it as *the generation of knowledge*, that of the wilderness.{iDa} Psalm 89 is ascribed by its title to Ethan the Ezrahite.{iEt} Psalm 88 is inscribed to Heman the Ezrahite, who Edward Bagby Pollard says is probably the Heman of this group.{iHe} Both names were also borne by Levite leaders of the temple singing appointed by David.{iEt}{iHe}
"""
iAh=isb('A/ahijah','Ahijah','Willis J. Beecher'); jAh=ej('ahijah','Ahijah')
ah=f"""**Ahijah son of Ahitub** was a priest of the house of Eli who attended King Saul.«mt:1 Samuel 14:3»{jAh}

## In the Bible

He is introduced as "Ahijah son of Ahitub, the brother of Ichabod, son of Phinehas son of Eli, the priest of Jehovah at Shiloh, carrying an ephod".«mt:1 Samuel 14:3» In the war with the Philistines Saul told him, "Bring the ark of God here."«mt:1 Samuel 14:18»

## Ark or ephod

Some Greek copies read *ephod* instead of *ark* in that order. Willis J. Beecher finds the evidence for the change far from decisive, and remarks that if the Hebrew is right the ark was not as completely withdrawn from use before David's time as many have supposed.{iAh} The Judaica article holds that *ephod* should be read, since only the ephod is otherwise mentioned as a means of consulting the divine will.{jAh}

## Ahijah and Ahimelech

Several scholars identify Ahijah with Ahimelech son of Ahitub, the priest at Nob, supposing that one name is a form of the other.{jAh} Beecher allows that Ahijah is either that same man or his father or brother.{iAh}
"""
iEl=isb('E/eliezer','Eliezer','S. F. Hunter')
el=f"""**Eliezer son of Moses** was the second of the two sons Zipporah bore to Moses.«mt:Exodus 18:4»{iEl}

## The name

When Jethro brought Zipporah and her sons to Moses, the elder was Gershom and "the name of the other was Eliezer — ‘for the God of my father was my help, and delivered me from the sword of Pharaoh.’"«mt:Exodus 18:2»«mt:Exodus 18:3»«mt:Exodus 18:4» The name means *God is help*.{iEl}

## Elsewhere

He is named again in the genealogies of 1 Chronicles 23.{iEl} He is not the only Eliezer in the Bible: the same name belonged to Abram's chief servant, to a priest in David's time and to several others.{iEl}
"""
iJo=isb('J/jonathan-%281%29','Jonathan (1)','David Francis Roberts')
js=f"""**Jonathan son of Shimeah** was a nephew of David who struck down a man of great stature who had taunted Israel at Gath.«mt:2 Samuel 21:21»{iJo}

## The fight at Gath

In a war at Gath there was a man of great stature with six fingers on each hand and six toes on each foot, born to the Rapha.«mt:2 Samuel 21:20» "And he taunted Israel; and Jonathan son of Shimeah, David's brother, struck him down."«mt:2 Samuel 21:21» The same exploit is told in 1 Chronicles 20:7.{iJo}

## The family

His father, called Shimea or Shimei, was David's brother.{iJo} David Francis Roberts notes that the relative of David described in 1 Chronicles 27:32 as a counselor, a man of understanding and a scribe, will be the same person if the word used there for the relationship means nephew.{iJo}
"""
pub([('wise-woman-of-tekoa','The Wise Woman of Tekoa','She spoke to David with words Joab gave her',tk,[]),
('sons-of-mahol','The Sons of Mahol','The sages Solomon surpassed',sm,[]),
('ahijah-priest','Ahijah son of Ahitub',"Saul's priest, of the house of Eli",ah,[]),
('eliezer-son-of-moses','Eliezer son of Moses','The second son of Moses and Zipporah',el,[]),
('jonathan-son-of-shimeah','Jonathan son of Shimeah',"David's nephew, who fought at Gath",js,[])])
