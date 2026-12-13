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
iSb=isb('S/shobach','Shobach'); iSi=isb('S/shobi','Shobi'); iNa=isb('N/nahash','Nahash','W. W. Davies'); jBz=ej('barzillai','Barzillai','I. M. Ta-Shma')
sb=f"""**Shobach** was the commander of the army of Hadadezer who led the Arameans against David at Helam.«mt:2 Samuel 10:16»{iSb}

## In the Bible

Hadadezer brought out the Arameans from beyond the River, and they came to Helam with Shobach at their head.«mt:2 Samuel 10:16» David gathered all Israel, crossed the Jordan and fought them there.«mt:2 Samuel 10:17» The Arameans fled, and David struck down Shobach, who died there.«mt:2 Samuel 10:18» The kings who had served Hadadezer then made peace with Israel.«mt:2 Samuel 10:19»

## The other spelling

In the parallel account in 1 Chronicles 19:16 and 19:18 the name is Shophach.{iSb}
"""
si=f"""**Shobi son of Nahash** was an Ammonite from Rabbah who brought supplies to David at Mahanaim during Absalom's revolt.«mt:2 Samuel 17:27»{iSi}

## In the Bible

When David came to Mahanaim, Shobi, together with Machir of Lo-debar and Barzillai the Gileadite, brought beds, vessels and food, "for they said: \"The people are hungry and weary and thirsty in the wilderness.\""«mt:2 Samuel 17:27»«mt:2 Samuel 17:28»«mt:2 Samuel 17:29»

## His family

W. W. Davies takes Shobi's father to have been a resident of the Ammonite capital, perhaps the same man as Nahash the king of Ammon, and reports that some believe Shobi was a brother of King Hanun.{iNa} The Encyclopaedia Judaica names Shobi among the prominent men east of the Jordan who welcomed David.{jBz}
"""
si=si.replace('"for they said: "The people are hungry and weary and thirsty in the wilderness.""','saying that the people were hungry, weary and thirsty in the wilderness.')
iTb=isb('T/tabbath','Tabbath')
tb=f"""**Tabbath** was a place named in the account of the Midianite flight before Gideon.{P("Judges",7)}{iTb}

## In the Bible

When Gideon's three hundred blew their horns, the Midianite camp fled as far as Beth-shittah toward Zererah, to the border of Abel-meholah, by Tabbath.{P("Judges",7)}

## Location

Because it is named after Abel-meholah, the International Standard Bible Encyclopedia concludes that Tabbath must have been in the Jordan valley, east of Beth-shan. No trace of the name has been recovered.{iTb}
"""
iTa=isb('T/tamar-%282%29','Tamar (2)','W. Ewing'); jTa=ej('tamar','Tamar','M. Avi-Yonah and S. Gibson')
ta=f"""**[Tamar]({M}ezekiel-47.html)** was a place marking the southern border of the land in Ezekiel's vision of restored Israel.«mt:Ezekiel 47:19»{iTa}

## In the Bible

The south side of the land runs from this place to the waters of Meribath-kadesh, along the brook to the Great Sea.«mt:Ezekiel 47:19»«mt:Ezekiel 48:28»

## Solomon's town

At 1 Kings 9:18, where Solomon builds a town in the wilderness, the written Hebrew has [Tamar](https://mistertranslation.com/1-kings-9.html) and the traditional reading Tadmor. W. Ewing identifies that town, with some confidence, with the place in Ezekiel, and takes it to have protected the trade road from Ezion-geber to Jerusalem. 2 Chronicles 8:4 has Tadmor.{iTa}

## Location

The place lay somewhere southwest of the Dead Sea.{iTa} A Roman fort called Thamara appears on the Peutinger Table, a Roman road map, and Eusebius puts it a day's journey from Mampsis. The Encyclopaedia Judaica reports that Alt identified the fort with Qasr al-Juhayniyya, and that Aharoni argued for En Hezeva instead.{jTa}
"""
iZe=isb('Z/zereth-shahar','Zereth-shahar')
ze=f"""**Zereth-shahar** was a town in the territory of Reuben, "in the mount of the valley."«mt:Joshua 13:19»{iZe}

## In the Bible

It is listed with Kiriathaim and Sibmah among the towns given to the tribe of Reuben.«mt:Joshua 13:19»

## Location

The site has not been identified. The International Standard Bible Encyclopedia suggests that an echo of the old name may survive at the hot springs near Machaerus, but says that no identification is possible.{iZe}
"""
pub([('shobach','Shobach',"Hadadezer's commander, who fell at Helam",sb,[]),
('shobi-son-of-nahash','Shobi Son of Nahash','An Ammonite who brought David supplies',si,[]),
('tabbath','Tabbath',"A point on the line of the Midianite flight",tb,[]),
('tamar-south','Tamar on the Southern Border',"A boundary point in Ezekiel's vision",ta,[]),
('zereth-shahar','Zereth-shahar','A town of Reuben in the mount of the valley',ze,[])])
