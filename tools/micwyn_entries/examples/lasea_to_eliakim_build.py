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
iLa=isb('L/lasea','Lasea'); iEl=isb('E/eliakim','Eliakim','S. F. Hunter')

la=f"""**Lasea** was a city on the south coast of Crete, near the roadstead of Fair Havens where Paul's ship was held up on the way to Rome.«mt:Acts 27:8»{iLa}

## In the Bible

Luke writes that, "with difficulty coasting along it, we came to a certain place called Fair Havens, near which was the city of Lasea."«mt:Acts 27:8» It is the only mention of the city.

## Lasea in the reference work

The International Standard Bible Encyclopedia places Lasea on the south coast of Crete about five miles east of Fair Havens, and says its ruins were examined in 1856 by G. Brown. The article reasons that if Paul's ship was held long at the anchorage, stores would have had to be bought from Lasea, which together with the discomfort of the roadstead would probably explain the captain's reluctance to winter there.{iLa}
"""

el=f"""**Eliakim** ("God sets up") was the name of several men in the Bible; the best known is the officer over the household whom Hezekiah sent to Isaiah.«mt:2 Kings 19:2»{iEl}

## In the Bible

Hezekiah "sent Eliakim, who was over the household, and Shebna the scribe, and the elders of the priests, covered with sackcloth, to Isaiah the prophet, son of Amoz."«mt:2 Kings 19:2» The office had long existed: under Solomon, "Ahishar was over the household".«mt:1 Kings 4:6» An Eliakim also stands in the genealogy of Jesus, "Abiud fathered Eliakim, and Eliakim fathered Azor",{P("Matthew",1)} and another in the line "of Jonam, of Eliakim".«mt:Luke 3:30»

## Eliakim in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, lists five men of the name. The first is the son of Hilkiah who succeeded Shebna as governor of the palace under Hezekiah (Isaiah 22:20): Isaiah's oracle clothes him with robe and girdle, gives him a father's care over Jerusalem and Judah, and lays the key of the house of David on his shoulder as the sign of authority as the king's representative. Hunter notes that the office is found from Solomon's time in both kingdoms, and that when Sennacherib sent an army against Jerusalem in 701 Eliakim was one of the princes who parleyed with the Assyrians (2 Kings 18:18, 26, 37) before being sent to Isaiah. The second is the original name of Jehoiakim, made king by Pharaoh Necho (2 Kings 23:34); the third a priest at the dedication of the rebuilt wall (Nehemiah 12:41); the fourth and fifth ancestors of Jesus.{iEl}
"""
pub([("lasea","Lasea","City near Fair Havens",la,[]),("eliakim","Eliakim","Officer over Hezekiah's household",el,[])])
