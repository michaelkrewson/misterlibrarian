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

def isb(w,t,who): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'" ('+who+')','https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iC=isb('C/chaldea-chaldeans','Chaldea; Chaldeans','T. G. Pinches'); iK=isb('C/caphtor-caphtorim','Caphtor; Caphtorim','W. Ewing'); iI=isb('I/ishmaelites','Ishmaelites','H. Porter'); iH=isb('H/hor-mount','Hor, Mount','W. Ewing'); iA=isb('A/ashtaroth-ashteroth-karnaim-beeshterah','Ashtaroth; Ashteroth-karnaim; Beeshterah','W. Ewing')
D1=P("Deuteronomy",1)
jK=ej('caphtor','Caphtor','Bustanay Oded'); jI=ej('ishmaelites','Ishmaelites',"Israel Eph'al")

cha=f"""**Chaldeans** were a people settled at the northwest end of the Persian Gulf whose name came to be used for the Babylonians as a whole, and for learned men.{iC}

## Homeland

In the strict sense their territory was what Assyrian and Babylonian texts call the Land of the Sea. T. G. Pinches notes that their time of arrival and original home are uncertain, and that they were closely related to the Arameans.{iC} The Bible calls Abram's city of origin Ur of the Chaldeans.«mt:Genesis 11:31»

## Rise to power

Assyrian kings mention Chaldean chiefs from the ninth century BC. One Chaldean, Merodach-baladan, made himself master of Babylon; he fled before Sargon of Assyria, returned to the throne, and fled again from Sennacherib.{iC} After the death of Assur-bani-apli, about 626 BC, Nabopolassar, father of Nebuchadnezzar, revolted from Assyria and took Babylonia. Pinches reports the view that he was probably a Chaldean, which would explain why the whole country came to be called Chaldea.{iC}

## Wise men

In the book of Daniel the Chaldeans are named with magicians, enchanters and sorcerers as those summoned to explain the king's dreams.«mt:Daniel 2:2» Pinches holds that this sense belongs to the name as a synonym for Babylonian, and that there is no sign that the Chaldeans proper were more learned than other Babylonians.{iC}
"""

cap=f"""**Caphtorim** were the people of Caphtor, a land from which, in biblical tradition, the Philistines also came.«mt:Deuteronomy 2:23»{jK}

## In the Bible

The table of nations lists them among the descendants of Egypt.{jK} Its text names the Casluhim as those from whom the Philistines came, and then the Caphtorim;«mt:Genesis 10:14» W. Ewing holds that the clause about the Philistines probably belongs after the Caphtorim.{iK} They are said to have come from Caphtor, destroyed the Avvim, who lived in villages as far as Gaza, and settled in their place.«mt:Deuteronomy 2:23» The books of Amos and Jeremiah also connect the Philistines with Caphtor.{jK}

## Where Caphtor lay

The location is disputed. Bustanay Oded reports that most scholars take Caphtor to be Crete and the islands around it, and that it is accepted to be the land the Egyptians called Keftiu.{jK} Others look to the southern coast of Asia Minor near Cilicia, partly because the old Greek and Aramaic versions put Cappadocia for Caphtor.{jK} W. Ewing judged that no certain decision was possible but that the balance of probability favored Crete.{iK}
"""

ish=f"""**Ishmaelites** were desert peoples whom the Bible traces to Ishmael, the son of Abraham and Hagar.«mt:Genesis 25:12»{jI}

## The twelve

Ishmael's sons, from Nebaioth and Kedar to Kedemah, are listed as twelve chieftains by their tribes. They settled from Havilah to Shur, which faces Egypt.«mt:Genesis 25:13»«mt:Genesis 25:15»«mt:Genesis 25:16»«mt:Genesis 25:18»

## Caravans and desert life

An Ishmaelite caravan coming from Gilead with camels carrying gum, balm and ladanum bought Joseph and took him to Egypt. The same account speaks of Midianite traders.«mt:Genesis 37:25»«mt:Genesis 37:28»«mt:Genesis 39:1» In the story of Gideon, the golden earrings taken as plunder from the Midianites are explained by their being Ishmaelites.«mt:Judges 8:24»{iI} Israel Eph'al writes that they are described as desert dwellers who raised camels, raided settled land and also engaged in caravan trade.{jI}

## A wider name

H. Porter concludes that the name was not confined to Ishmael's descendants but was applied to the desert tribes in general.{iI} Israel Eph'al notes that no source outside the Bible from the biblical period has been found using it of nomads, and holds that the Ishmaelites were for a time the chief nomads on the borders of Palestine, no longer mentioned in the historical and literary sources of the Bible after about the middle of the tenth century BC. He treats the twelve names of the list as later nomad peoples, known in Assyrian sources as Arabs.{jI}
"""

hor=f"""**Mount Hor** is the mountain on the border of Edom where Aaron died.«mt:Numbers 20:23»«mt:Numbers 20:28»

[[picture 1]]

## The death of Aaron

The Israelites came there from Kadesh. At Jehovah's command Moses took Aaron and his son Eleazar up in the sight of the whole congregation, stripped Aaron of his garments and put them on Eleazar. Aaron died on the summit, and the people wept for him thirty days.«mt:Numbers 20:22»«mt:Numbers 20:25»«mt:Numbers 20:27»«mt:Numbers 20:28»«mt:Numbers 20:29» He was a hundred and twenty-three years old.«mt:Numbers 33:39»

## Where it was

A tradition traceable from Josephus identifies it with Jebel Neby Harun, a peak of about 4,800 feet. W. Ewing rejects this as impossible: the peak is much more than a day's journey from Kadesh, it lies within Mount Seir, and a march toward it could not have alarmed the king of Arad. He proposes Jebel Maderah, northeast of Kadesh, while allowing that certainty is impossible.{iH}

## A second Mount Hor

A mountain of the same name marks the northern border of the land in Numbers.«mt:Numbers 34:7»«mt:Numbers 34:8» Attempts to identify it have not succeeded.{iH}
"""

ash=f"""**Ashtaroth** was a city of Bashan, east of the Jordan, the seat of King Og.{D1}«mt:Joshua 9:10»{iA}

## In the Bible

Og is called the one who dwelt in Ashtaroth, at Edrei.{D1} Both are named as cities of his kingdom that went to the sons of Machir son of Manasseh.«mt:Joshua 13:31» An Ashteroth-karnaim appears as the place where Chedorlaomer and his allies struck the Rephaim.«mt:Genesis 14:5»

## The name

It is the plural of Ashtoreth, a goddess, and W. Ewing takes it to mark a place associated with her worship. The city has been identified with names in Egyptian lists of Tahutmes III and in the Amarna letters.{iA}

## The site

Ewing notes that Ashtaroth and Ashteroth-karnaim may be one city, discusses Tell Ashtara and other sites, and concludes that the question is obscure and must await excavation.{iA}
"""

pub([("chaldeans","Chaldeans (ancient Babylonia)","A people whose name was given to Babylonia",cha,[]),
("caphtorim","Caphtorim","The people of Caphtor",cap,[]),
("ishmaelites","Ishmaelites","Desert peoples traced to Ishmael",ish,[]),
("hor","Mount Hor","Where Aaron died",hor,[("Jabal Harun Petra mountain Aaron tomb","Jebel Harun, the traditional site.")]),
("ashtaroth","Ashtaroth (city of Bashan)","The royal city of Og",ash,[])])
