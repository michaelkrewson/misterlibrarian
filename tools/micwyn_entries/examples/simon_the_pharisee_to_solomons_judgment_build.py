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


M='https://mistertranslation.com/'
def L(t,p): return f'[{t}]({M}{p}.html)'
iSm=isb('S/simon-%282%29','Simon (2)','S. F. Hunter')
sm=f"""**{L('Simon the Pharisee','luke-7')}** was the host at whose table a woman known as a sinner poured perfumed oil on the feet of Jesus.«mt:Luke 7:36»«mt:Luke 7:40»{iSm}

## The meal

One of the Pharisees asked Jesus to eat with him. A woman of the town brought an alabaster jar of perfumed oil, wet his feet with her tears, wiped them with her hair, kissed them and put the oil on them.«mt:Luke 7:36»«mt:Luke 7:37»«mt:Luke 7:38» The host said to himself that if Jesus were a prophet he would know what sort of woman was touching him.«mt:Luke 7:39»

## The two debtors

Jesus told him of a moneylender who forgave two debtors, one owing five hundred denarii and the other fifty, and asked which would love him more. The Pharisee answered that it would be the one forgiven more.«mt:Luke 7:41»«mt:Luke 7:42»«mt:Luke 7:43» Jesus then contrasted the woman's acts with the water, the kiss and the oil that his host had not given.«mt:Luke 7:44»«mt:Luke 7:45»«mt:Luke 7:46» He told her, "Your faith has saved you; go in peace."«mt:Luke 7:50»

## Other accounts

Some identify this man with Simon the leper, in whose house at Bethany, according to Matthew and Mark, a woman poured ointment on the head of Jesus, taking Luke's account to be another version of the same event. Others strongly deny it.{iSm}
"""
nDv=cite('New Catholic Encyclopedia, "David" (F. Buck)',EJ+'david'); iDv=isb('D/david','David','T. H. Weir')
ds=f"""**David's sons born in Jerusalem** are listed by name in 2 Samuel, after his move to the city from Hebron.«mt:2 Samuel 5:13»«mt:2 Samuel 5:14»

## The list

David took more wives and concubines in Jerusalem, and more sons and daughters were born to him.«mt:2 Samuel 5:13» The eleven names are {L('Shammua, Shobab, Nathan, Solomon, Ibhar, Elishua, Nepheg, Japhia, Elishama, Eliada and Eliphelet','2-samuel-5')}.«mt:2 Samuel 5:14»«mt:2 Samuel 5:15»«mt:2 Samuel 5:16»

## Differences among the lists

F. Buck, writing in the New Catholic Encyclopedia, counts six sons born in Hebron and thirteen born in Jerusalem, citing 2 Samuel 5:14 and 1 Chronicles 3:5-9 for the latter.{nDv} T. H. Weir holds that the true name of Eliada was Beeliada, the form found in 1 Chronicles 14:7.{iDv}
"""
jCo=ej('concubine','Concubine')
dc=f"""**David's ten concubines** were the women whom David left to keep the house when he fled from Jerusalem before Absalom.«mt:2 Samuel 15:16»

## The flight

The king went out with all his household, but he left ten women, concubines, to keep the house.«mt:2 Samuel 15:16»

## Absalom

Ahithophel advised Absalom to go in to his father's concubines, so that all Israel would hear of the breach and his supporters would be strengthened.«mt:2 Samuel 16:21» A tent was spread on the roof, and Absalom did so before the eyes of all Israel.«mt:2 Samuel 16:22» The Encyclopaedia Judaica explains that to lie with a monarch's concubine was tantamount to usurping the throne.{jCo}

## Afterward

When David returned to Jerusalem, he put the ten women in a house of ward and provided for them, but did not go in to them. They were shut up until the day of their death, "in a living widowhood."«mt:2 Samuel 20:3»
"""
jKi=ej('kings-book','Kings, Book of','J. Gray'); jSo=cite('Jewish Encyclopedia, "Solomon"',JE+'13842-solomon')
pr=f"""**Solomon's prayer of dedication** was the prayer that King Solomon offered before the altar at the dedication of the temple in Jerusalem.«mt:1 Kings 8:22»«mt:1 Kings 8:23»{jKi}

## The opening

Standing before the altar with his hands spread toward heaven, Solomon declared that there was no God like Jehovah.«mt:1 Kings 8:22»«mt:1 Kings 8:23» He asked whether God could indeed have a dwelling here, since "heaven and the heaven of heavens cannot contain you," and prayed that God's eyes might be open toward the house night and day.«mt:1 Kings 8:27»«mt:1 Kings 8:28»«mt:1 Kings 8:29»

## The petitions

Solomon asked that God hear in heaven in a series of cases: an oath sworn at the altar, defeat by an enemy, drought, and famine or plague.«mt:1 Kings 8:31»«mt:1 Kings 8:33»«mt:1 Kings 8:35»«mt:1 Kings 8:37» He included the foreigner who comes from a far land, Israel at war, and Israel carried captive and turning back to God.«mt:1 Kings 8:41»«mt:1 Kings 8:44»«mt:1 Kings 8:46»«mt:1 Kings 8:48»

## The answer

Jehovah later told Solomon that he had heard the prayer and had hallowed the house, "to put my name there forever."«mt:1 Kings 9:3»

## Composition

J. Gray, in the Encyclopaedia Judaica, describes the prayer as a formal address marking a decisive phase in Israel's history, looking both backward and forward, and finds in its wording traces of a compiler who worked before the Exile, with probable signs, in the references to exile, of a later hand that finished the work afterward.{jKi} The Jewish Encyclopedia holds that the prayer reflects the Deuteronomic prophetic point of view.{jSo}
"""
jSl=ej('solomon','Solomon')
jd=f"""**The judgment of Solomon** was the king's decision between two women who each claimed the same living child.«mt:1 Kings 3:16»{jSl}

## The dispute

Two prostitutes who lived in one house came before the king. Each had borne a son; one child had died in the night, and each woman said that the living one was hers.«mt:1 Kings 3:16»«mt:1 Kings 3:17»«mt:1 Kings 3:19»«mt:1 Kings 3:22»

## The verdict

Solomon called for a sword and ordered the living child cut in two.«mt:1 Kings 3:24»«mt:1 Kings 3:25» One woman, moved with compassion for her son, asked that the child be given to the other and not killed; the other said, "Neither mine nor yours shall he be; cut."«mt:1 Kings 3:26» The king ruled that the child be given to the first, saying, "she is his mother."«mt:1 Kings 3:27» All Israel saw that the wisdom of God was in him to do justice.«mt:1 Kings 3:28»

## In later tradition

The Encyclopaedia Judaica observes that Solomon was considered above all a wise judge. A rabbinic legend holds that the two women were spirits sent by God to reveal his wisdom, and that a heavenly voice confirmed the verdict. In the Middle Ages the scene was regarded as an example of justice and was often depicted in law courts.{jSl}
"""
pub([('simon-the-pharisee','Simon the Pharisee','The host at whose table a sinful woman anointed Jesus',sm,[]),
('davids-sons-in-jerusalem',"David's Sons Born in Jerusalem",'The names listed in 2 Samuel',ds,[]),
('davids-ten-concubines',"David's Ten Concubines",'The women left to keep the house',dc,[]),
('solomons-dedication-prayer',"Solomon's Prayer of Dedication",'The prayer at the opening of the temple',pr,[]),
('solomons-judgment','The Judgment of Solomon','Two women, one child and a sword',jd,[])])
