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


iGb=isb('G/gibeah','Gibeah','W. Ewing')
lc=f"""**The Levite's concubine** was a woman of Bethlehem, never named, whose abuse at Gibeah, and what was done to her afterward, led to war between Israel and the tribe of Benjamin.«mt:Judges 19:1»«mt:Judges 19:25»{iGb}

## The journey

A Levite living on the far side of the hill country of Ephraim took her as a concubine. She "played the harlot against him" and went back to her father's house for four months, and he went after her "to speak to her heart and bring her back".«mt:Judges 19:1»«mt:Judges 19:2»«mt:Judges 19:3» Evening overtook them on the way home near Gibeah, where no one took them in until an old man from Ephraim offered them lodging.«mt:Judges 19:14»«mt:Judges 19:15»«mt:Judges 19:16»

## The outrage

Men of the city surrounded the house. The host offered them his daughter and the concubine, and the Levite seized the woman and put her out to them; they abused her all night.«mt:Judges 19:22»«mt:Judges 19:24»«mt:Judges 19:25» At dawn she fell at the doorway of the house, "with her hands on the threshold".«mt:Judges 19:26»«mt:Judges 19:27» Her husband said "Get up, let us go", and there was no answer; at home he cut her up, limb by limb, into twelve pieces and sent her through all Israel.«mt:Judges 19:28»«mt:Judges 19:29»

## The aftermath

W. Ewing calls it a horrible story, followed by a terrible revenge on the Benjamites, who would not give up the guilty men of Gibeah to justice.{iGb}
"""
iSo=isb('S/solomon','Solomon','Thomas Hunter Weir')
so=f"""**Solomon's officials** were the chief officers of his government, listed at the opening of the fourth chapter of 1 Kings.«mt:1 Kings 4:2»{iSo}

## The list

- Azariah son of Zadok, the priest.«mt:1 Kings 4:2»
- Elihoreph and Ahijah, sons of Shisha, scribes; Jehoshaphat son of Ahilud, the recorder.«mt:1 Kings 4:3»
- Benaiah son of Jehoiada, over the army; Zadok and Abiathar, priests.«mt:1 Kings 4:4»
- Azariah son of Nathan, over the officers; Zabud son of Nathan, a priest and the king's friend.«mt:1 Kings 4:5»
- Ahishar, over the household; Adoniram son of Abda, over the forced labor.«mt:1 Kings 4:6»

## Compared with David's

Thomas Hunter Weir sets the list beside those of David's officers and finds much resemblance, but a machine of state that was growing more complicated: two scribes were now needed instead of one, the foreign bodyguard was abolished and its captain Benaiah promoted to command the army, and twelve officers were appointed to supply the royal household from their districts.{iSo} Weir remarks that Solomon seems to have kept his father's old servants as far as possible.{iSo}
"""
iEj=isb('E/elijah','Elijah','F. K. Farr')
ti=f"""**Tishbe** is the place thought to lie behind the prophet Elijah's title, the Tishbite.«mt:1 Kings 17:1»{iEj}

## The verse

"Elijah the Tishbite, of the settlers of Gilead, said to Ahab" that there would be no dew or rain except by his word.«mt:1 Kings 17:1»

## Where was it?

F. K. Farr reasons that the title implies a native place called Tishbeh. A Thisbe in the territory of Naphtali is known from Tobit 1:2. But if the reading of the Greek translation in Kings is followed, as most modern commentators do, the word translated *settlers* is itself *Tishbeh*: the place was then in Gilead, and the prophet a native of that mountain region and not merely a sojourner there.{iEj}
"""
iAr=isb('A/army','Army','T. Nicol')
mm=f"""**David's mighty men** were the picked warriors who formed the core of David's army, listed by name near the end of 2 Samuel.«mt:2 Samuel 23:8»{iAr}

## The Three

First come three: Josheb-basshebeth, Eleazar son of Dodo and Shammah son of Agee, each remembered for a great feat; Eleazar and Shammah stood against the Philistines.«mt:2 Samuel 23:8»«mt:2 Samuel 23:9»«mt:2 Samuel 23:11» Three of the thirty chiefs once broke through the Philistine camp to bring David water from the cistern of Bethlehem, which he would not drink but poured out to Jehovah.«mt:2 Samuel 23:13»«mt:2 Samuel 23:16»«mt:2 Samuel 23:17»

## The Thirty

Abishai, brother of Joab, was head of the three, and Benaiah son of Jehoiada, "more honored than the thirty", was set over David's guard.«mt:2 Samuel 23:18»«mt:2 Samuel 23:20»«mt:2 Samuel 23:23» The roll of the rest ends with Uriah the Hittite and the sum "Thirty and seven in all".«mt:2 Samuel 23:39»

## The band behind the names

T. Nicol traces them to the men who gathered round David in the cave of Adullam, first 400 and then 600. When David came to the throne the band stayed attached to him and became the backbone of his army.{iAr} Nicol identifies these warriors, the *gibborim*, with the Cherethites and Pelethites, and notes that they have been compared to the Praetorian Cohort of the Roman emperors and the Swiss Guards of the French kings.{iAr}
"""
iAb=isb('A/abel-beth-maacah','Abel-beth-maacah','Willis J. Beecher')
ww=f"""**The wise woman of Abel** saved her city from destruction by persuading its people to give up the rebel Sheba to Joab.«mt:2 Samuel 20:16»«mt:2 Samuel 20:22»

## The siege

Sheba son of Bichri, in revolt against David, took refuge in Abel of Beth-maacah, and Joab's army raised a mound against the city and worked to bring down the wall.«mt:2 Samuel 20:14»«mt:2 Samuel 20:15»

## The parley

A wise woman called from the city and asked to speak with Joab.«mt:2 Samuel 20:16»«mt:2 Samuel 20:17» She recalled that people used to say, "Let them surely ask at Abel", called herself one of the peaceable and faithful of Israel, and asked why he would swallow up "a city and a mother in Israel".«mt:2 Samuel 20:18»«mt:2 Samuel 20:19» Joab answered that he wanted only one man. She promised that his head would be thrown over the wall, went to the people "in her wisdom", and it was done; Joab sounded the horn and withdrew.«mt:2 Samuel 20:20»«mt:2 Samuel 20:21»«mt:2 Samuel 20:22»

## The city

Abel-beth-maacah, *the meadow of the house of Maacah*, is usually identified with Abil, a few miles west of the city of Dan, on a height overlooking the Jordan near its sources, in rich and well-watered country.{iAb}
"""
pub([('levites-concubine',"The Levite's Concubine",'Her fate at Gibeah set Israel against Benjamin',lc,[]),
('solomons-officials',"Solomon's Officials",'The chief officers of the kingdom',so,[]),
('tishbe','Tishbe',"The town behind Elijah's title",ti,[]),
('davids-mighty-men',"David's Mighty Men",'The Three, the Thirty and the band behind them',mm,[]),
('wise-woman-of-abel','The Wise Woman of Abel','She saved her city from Joab',ww,[])])
