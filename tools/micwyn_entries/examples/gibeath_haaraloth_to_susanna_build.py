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
iGi=isb('G/gibeath-%281%29','Gibeath (1)','W. Ewing'); iGl=isb('G/gilgal','Gilgal','G. F. Wright')
gh=f"""**Gibeath-ha-araloth**, *the Hill of the Foreskins*, was the place where Joshua circumcised the Israelites after they crossed the Jordan.«mt:Joshua 5:3»{iGi}

## In the Bible

Jehovah told Joshua to make knives of flint and circumcise the sons of Israel, and Joshua did so at Gibeath-ha-araloth.«mt:Joshua 5:2»«mt:Joshua 5:3» The people stayed in their places in the camp until they had recovered, and Jehovah said, "Today I have rolled away the reproach of Egypt from off you," and the place was called Gilgal.«mt:Joshua 5:8»«mt:Joshua 5:9»

## Name and site

The English versions translate the name, with the proper name given in their margins. W. Ewing places the spot between the Jordan and Jericho.{iGi} It belongs to the account of the camp at Gilgal, Israel's first after the crossing.{iGl}
"""
iGo=isb('G/goiim','Goiim')
iGl2=isb('G/gilgal','Gilgal','G. F. Wright')
go=f"""**[The king of Goiim at Gilgal](https://mistertranslation.com/joshua-12.html)** was one of the kings defeated by Israel under Joshua.«mt:Joshua 12:23»{iGo}

## In the Bible

He appears in the roll of conquered kings, after the king of Dor: "[the king of Goiim at Gilgal](https://mistertranslation.com/joshua-12.html), one."«mt:Joshua 12:23»

## The word Goiim

*Goiim* is the Hebrew word commonly translated *nations*, rendered in the King James Version as "nations," "heathen" or "Gentiles." At Joshua 12:23, as at Genesis 14:1, the Revised Version keeps the Hebrew word as a proper name.{iGo} In Genesis it is the title of Tidal, king of Goiim.«mt:Genesis 14:1»

## Which place

Israel's first camp after crossing the Jordan was called Gilgal, but G. F. Wright treats the king's town as a third and separate place of the name, a royal city associated with Dor and evidently on the maritime plain, and notes that Conder identifies it with Jiljuilieh, 30 miles south of Dor.{iGl2} The Septuagint reads *Galilee* at this point, where the Hebrew has [Gilgal](https://mistertranslation.com/joshua-12.html).{P("Joshua",12)}
"""
iHs=isb('H/hosah','Hosah')
ho=f"""**Hosah** was a doorkeeper whom David left with the ark of the covenant.«mt:1 Chronicles 16:38»

## In the Bible

David left Asaph and his brothers before the ark to minister there continually, as each day's work required, and with them Obed-edom son of Jeduthun and Hosah as doorkeepers.«mt:1 Chronicles 16:37»«mt:1 Chronicles 16:38»

## Another Hosah

Hosah is also the name of a city on the border of Asher, near Tyre.{iHs}
"""
iLp=isb('L/leper-leprosy','Leper; Leprosy','A. Macalister'); jGe=ej('gehazi','Gehazi')
fm=f"""**The four men at the gate of Samaria** were sufferers from a scaly skin disease who discovered that the besieging Aramean army had fled.«mt:2 Kings 6:24»«mt:2 Kings 7:5»

## Their decision

Sitting at the entrance of the gate during the siege and famine, they reasoned that they would die if they stayed or if they entered the city, and that in the Aramean camp they might be spared.«mt:2 Kings 7:3»«mt:2 Kings 7:4» They went at twilight and found no one there.«mt:2 Kings 7:5» The Lord had made the Arameans hear the sound of chariots, horses and a great force, and they had fled for their lives.«mt:2 Kings 7:6»«mt:2 Kings 7:7»

## The good news

The four ate and drank in the tents, carried things off and hid them. Then they said, "We are not doing right. This day is a day of good news, and we are keeping silent," and they went to tell the city gatekeepers, who passed the word to the king's house.«mt:2 Kings 7:8»«mt:2 Kings 7:9»«mt:2 Kings 7:10»«mt:2 Kings 7:11»

## Their condition

The International Standard Bible Encyclopedia notes that the four had been excluded from the city and were outside the gate.{iLp}
"""
iSu=isb('S/susanna-the-history-of','Susanna, the History of','T. Witton Davies')
su=f"""**[Susanna]({M}luke-8.html)** was one of the women who traveled with Jesus and the Twelve and provided for them out of their own means.«mt:Luke 8:3»

## In the Gospel

Luke tells that Jesus went through towns and villages preaching, and that with him were the Twelve and some women who had been healed of evil spirits and sicknesses.«mt:Luke 8:1»«mt:Luke 8:2» Susanna is named after Mary Magdalene and Joanna the wife of Chuza, with "many others, who were providing for them out of their own means."«mt:Luke 8:2»«mt:Luke 8:3»

## The name

The name comes from the Hebrew *shoshannah*, *lily*. It is also the name of the heroine of the History of Susanna, one of the additions to the book of Daniel.{iSu}
"""
pub([('gibeath-haaraloth','Gibeath-ha-araloth',"The hill of Israel's circumcision at Gilgal",gh,[]),
('goiim-gilgal','The King of Goiim at Gilgal','One of the kings defeated by Joshua',go,[]),
('hosah','Hosah the Doorkeeper',"A gatekeeper before the ark in David's time",ho,[]),
('four-men-with-the-scaly-disease','The Four Men at the Gate of Samaria','The outcasts who found the siege lifted',fm,[]),
('susanna','Susanna the Follower of Jesus','A woman who supported Jesus and the Twelve',su,[])])
