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


I='International Standard Bible Encyclopedia'
iAe=isb('A/aeneas','Aeneas')
ae=f"""**Aeneas** was a paralyzed man of Lydda who was healed by Peter.«mt:Acts 9:33»«mt:Acts 9:34»{iAe}

## The healing

Peter, passing through the region, came down to the holy ones who lived at Lydda.«mt:Acts 9:32» There he found a man named Aeneas, who was paralyzed and had been lying on a mat for eight years.«mt:Acts 9:33» Peter said to him, "Aeneas, Jesus Christ heals you; rise and make your own bed," and immediately he rose.«mt:Acts 9:34»

## The result

All who lived at Lydda and the Sharon saw him, and they turned to the Lord.«mt:Acts 9:35»
"""
iAh=isb('A/ahimelech','Ahimelech','Willis J. Beecher'); jAh=ej('ahimelech','Ahimelech','Yuval Kamrat')
ah=f"""**[Ahimelech the Hittite](https://mistertranslation.com/1-samuel-26.html)** was a companion of David during the time when David was hiding from Saul in the wilderness.«mt:1 Samuel 26:6»{iAh}

## At Saul's camp

David asked this Hittite and Abishai son of Zeruiah, Joab's brother, who would go down with him to Saul's camp. It was Abishai who answered, "I will go down with you."«mt:1 Samuel 26:6» The two went by night and found Saul asleep, with his spear stuck in the ground at his head.«mt:1 Samuel 26:7»

## Among David's followers

Yuval Kamrat, writing in the Encyclopaedia Judaica, judges that this man was probably one of David's warriors, since the two are named with Abishai, and counts him as one of many foreigners who attached themselves to David.{jAh} He is a different man from Ahimelech the priest of Nob, although the two share a name.{jAh}{iAh}
"""
iAn=isb('A/ahinoam','Ahinoam','Willis J. Beecher')
an=f"""**Ahinoam daughter of Ahimaaz** was the wife of King Saul.«mt:1 Samuel 14:50»{iAn}

## In the Bible

She is named in the account of Saul's household: "the name of Saul's wife was Ahinoam daughter of Ahimaaz." The same verse names Abner son of Ner as the commander of Saul's army.«mt:1 Samuel 14:50»

## The name

Willis J. Beecher explains the name as *my brother is pleasantness*.{iAn} It was also borne by a woman from Jezreel whom David married.«mt:1 Samuel 25:43»{iAn}
"""
iBs=isb('B/baal-shalishah','Baal-shalishah','W. Ewing')
bs=f"""**Baal-shalishah** was the home of a man who brought Elisha a gift of firstfruits while the prophet was at Gilgal.«mt:2 Kings 4:38»«mt:2 Kings 4:42»{iBs}

## In the Bible

The man came from Baal-shalishah with bread of the firstfruits, twenty loaves of barley, and fresh grain in his sack. Elisha said, "Give to the people, that they may eat."«mt:2 Kings 4:42» His attendant asked how this could be set before a hundred men, but they ate and had some left over, according to the word of Jehovah.«mt:2 Kings 4:43»«mt:2 Kings 4:44»

## Location

W. Ewing places it probably not far from Gilgal. Eusebius locates it 15 miles north of Lydda, a position that the ruin of Khirbet Sirisia almost exactly fits. Khirbet Kefr Thilth, 3 1/2 miles farther north, has also been suggested, its Arabic name *Thilth* corresponding to the Hebrew *Shalishah*.{iBs} Ewing also notes the saying of the Talmud that nowhere did fruits ripen so quickly.{iBs}
"""
iBa=isb('B/baalath','Baalath')
ba=f"""**Baalath** is the name of a town on the border of the tribe of Dan and of a town that Solomon built; the two may be the same place.{iBa}

## In Dan's territory

Baalath is listed with Eltekeh and Gibbethon among the towns of Dan.«mt:Joshua 19:44» The International Standard Bible Encyclopedia suggests that it may be the modern Bela`in.{iBa}

## Solomon's city

Solomon built "Baalath and Tadmor in the wilderness," in a list that also names Gezer and Lower Beth-horon and speaks of his store cities.«mt:1 Kings 9:17»«mt:1 Kings 9:18»«mt:1 Kings 9:19» The town is mentioned again with Beth-horon in 2 Chronicles 8:6, and it is possibly the same as the town of Dan.{iBa}
"""
pub([('aeneas','Aeneas','A paralyzed man of Lydda healed by Peter',ae,[]),
('ahimelech-hittite','Ahimelech the Hittite',"One of David's companions in the wilderness",ah,[]),
('ahinoam-saul','Ahinoam Wife of Saul','The daughter of Ahimaaz',an,[]),
('baal-shalishah','Baal-shalishah','Home of the man who brought firstfruits to Elisha',bs,[]),
('baalath','Baalath','A town of Dan and a city Solomon built',ba,[])])
