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


iEn=isb('E/enoch','Enoch','A. C. Grant'); nEn=cite('New Catholic Encyclopedia, "Enoch" (J. Plastaras)',EJ+'enoch')
en=f"""**[Enoch son of Cain](https://mistertranslation.com/genesis-4.html)** was Cain's eldest son, after whom Cain named a city.«mt:Genesis 4:17»{iEn}

## In Genesis

Cain's wife conceived and bore a son. Cain was building a city at the time, and he named it after the boy.«mt:Genesis 4:17» This son became the father of Irad, the first of a line that runs through Mehujael and Methushael to Lamech.«mt:Genesis 4:18»

## Two men of one name

A different Enoch, the son of Jared and father of Methuselah, belongs to the line of Seth and is the one who walked with God.{iEn} J. Plastaras, writing in the New Catholic Encyclopedia, assigns Cain's genealogy to the Yahwist writer of the Pentateuch and reads its purpose as showing the increase of sin and violence in the world from Cain to Lamech, in contrast with the picture of the other Enoch in the priestly genealogy.{nEn}
"""
iGi=isb('G/gizrites','Gizrites')
gi=f"""**The Girzites**, or **Gizrites**, were a people whom David raided while he was living in the country of the Philistines.«mt:1 Samuel 27:7»«mt:1 Samuel 27:8»{iGi}

## In the Bible

Achish had given David the town of Ziklag, and David stayed a year and four months in the country of the Philistines.«mt:1 Samuel 27:6»«mt:1 Samuel 27:7» David and his men raided the Geshurite, the Gizrite and the Amalekite, "for these were the inhabitants of the land from of old, as you come to Shur, and as far as the land of Egypt."«mt:1 Samuel 27:8»

## Two forms of the name

The Hebrew preserves two forms: the written text has *Girzi* and the traditional reading *Gizri*. Neither is found in any other verse of the Hebrew Bible, and the Greek translation does not name a third people at this point.{P("1 Samuel",27)}

## Identification

The International Standard Bible Encyclopedia takes the Gizrites to be inhabitants of Gezer.{iGi}
"""
iHz=isb('H/hazar','Hazar','W. Ewing')
he=f"""**Hazar-enan** was the point where the northern and eastern borders of the land promised to Israel met.«mt:Numbers 34:9»«mt:Numbers 34:10»{iHz}

## In the Bible

In the description of the borders, the northern line ends at Hazar-enan, and the eastern line is drawn from there to Shepham.«mt:Numbers 34:9»«mt:Numbers 34:10» Ezekiel's account of the restored land names it too, once in the form Hazar-enon, beside the border of Damascus and near the entrance of Hamath.«mt:Ezekiel 47:17»«mt:Ezekiel 48:1»

## Name and site

W. Ewing renders the name *village of springs*, noting that the second word, *enan*, is Aramaic. The place has not been identified. The sources of the Orontes seem too far north; Buhl located it at Banias, whose springs suit the name, while von Kesteren suggested el-Chadr, farther east. Ewing concludes that there is no certainty. Ewing also takes the Hazar-hatticon of Ezekiel 47:16 to be apparently another name for the same place, or possibly a scribal error.{iHz}
"""
iHe=isb('H/heldai','Heldai'); iTo=isb('T/tobijah','Tobijah'); iJe=isb('J/jedaiah','Jedaiah','David Francis Roberts'); iJo=isb('J/josiah','Josiah','John Franklin Genung'); iHm=isb('H/helem','Helem')
hd=f"""**[Heldai, Tobijah, Jedaiah and Josiah son of Zephaniah](https://mistertranslation.com/zechariah-6.html)** were four men of the time of the prophet Zechariah, connected with the making of crowns for the high priest Joshua.«mt:Zechariah 6:10»«mt:Zechariah 6:11»

## The gift from Babylon

Zechariah was told to take from the exiles, from Heldai, Tobijah and Jedaiah, and to go the same day into the house of Josiah.«mt:Zechariah 6:10» With silver and gold he was to make crowns and set them on the head of Joshua son of Jehozadak.«mt:Zechariah 6:11» Tobijah and Jedaiah belonged to the party that had come from Babylon with the gift,{iTo}{iJe} and Josiah was the man at whose house in Jerusalem the prophet met them.{iJo}

## The memorial

The crowns were to remain in the temple of Jehovah as a memorial for Helem, Tobijah, Jedaiah and Hen.«mt:Zechariah 6:14» Helem, a name the International Standard Bible Encyclopedia explains as *strength*, is probably the man called Heldai four verses earlier.{iHm}

## Another Heldai

Another man named Heldai was a captain of the temple-service, appointed for the twelfth month, in 1 Chronicles 27:15.{iHe}
"""
iMd=isb('M/mahaneh-dan','Mahaneh-dan','W. Ewing')
md=f"""**Mahaneh-dan**, *the camp of Dan*, was a place between Zorah and Eshtaol where the spirit of Jehovah began to stir Samson.«mt:Judges 13:25»{iMd}

## In the Bible

"And the spirit of Jehovah began to stir him in Mahaneh-dan, between Zorah and Eshtaol."«mt:Judges 13:25» Later, men of Dan camped at Kiriath-jearim in Judah, and the narrative says that for this reason the place is called Mahaneh-dan, behind Kiriath-jearim.«mt:Judges 18:12»

## One place or two

The two statements have been thought to contradict each other. W. Ewing argues that they can be reconciled if Zorah is the modern Surah, Eshtaol is Eshu`, and Kiriath-jearim is at least possibly Khirbet Erma: the area behind Khirbet Erma, along the Vale of Sorek, would meet the conditions of both passages. No name resembling Mahaneh-dan has been recovered there, and it may have been a permanent settlement or may have taken its name only from the Danite encampment.{iMd}
"""
pub([('enoch-cain-son','Enoch Son of Cain',"Cain's son, who gave his name to a city",en,[]),
('girzites','The Girzites','A people raided by David from Ziklag',gi,[]),
('hazar-enan','Hazar-enan','The northeastern corner of the promised land',he,[]),
('heldai','Heldai, Tobijah, Jedaiah and Josiah','The men of the crowns in Zechariah',hd,[]),
('mahaneh-dan','Mahaneh-dan','Where the spirit began to stir Samson',md,[])])
