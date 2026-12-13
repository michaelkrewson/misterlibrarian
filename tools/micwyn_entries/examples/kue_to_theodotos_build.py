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
jQ=ej('que','Que')
jSy=ej('synagogue','Synagogue')
jW=ej('weill-raymond','Weill, Raymond')
cd=cite('City of David, "The Theodotos Inscription: the Most Ancient Synagogue in Jerusalem"','https://timeline.cityofdavid.org.il/event/the-most-ancient-synagogue-in-jerusalem/')
jSl=ej('synagogue','Synagogue','L. I. Rabinowitz')
jSa=ej('synagogue','Synagogue','M. Avi-Yonah')
jPr=cite('New Catholic Encyclopedia, "Proverbs, Book of" (W. G. Heidt)',EJ+'proverbs-book')
cK=cite('Center for Online Judaic Studies, "Silver Scroll Amulets from Ketef Hinnom, c. 600 BCE"','https://cojs.org/?p=7652')
sm=cite('J. D. Smoak, "The Ketef Hinnom Amulets: Wearing the Priestly Blessing for Protection", TheTorah.com','https://thetorah.com/article/the-ketef-hinnom-amulets-wearing-the-priestly-blessing-for-protection')
ab=cite('S. Caesar, "The Blessing of the Silver Scrolls", Associates for Biblical Research','https://biblearchaeology.org/research/divided-kingdom/3567-the-blessing-of-the-silver-scrolls')
bk=cite('Biblical Archaeology Society, "The Blessings of YHWH"','https://library.biblicalarchaeology.org/sidebar/the-blessings-of-yhwh')
bp=cite('Biblical Archaeology Society, "How Egyptian Is the Book of Proverbs?"','https://library.biblicalarchaeology.org/sidebar/how-egyptian-is-the-book-of-proverbs/')
db=cite('Deep Bible, "Instruction of Amenemope (British Museum papyrus EA 10474)"','https://deepbible.org/texts/archaeology/instruction-of-amenemope-papyrus')
vd=cite('W. van den Dungen, "The Wisdom of Amenemope, son of Kanakht"','https://www.maat.sofiatopia.org/amen_em_apt.htm')
sc=cite('B. U. Schipper, "Proverbs in Egyptian Scribal Style", TheTorah.com','https://www.thetorah.com/article/proverbs-in-egyptian-scribal-style')
il=cite('Center for Online Judaic Studies, "Theodotus Inscription, 1st century CE" (quoting O. Ilan)','https://cojs.org/?p=8282')
um=cite('The Land of Israel / Palestine Image Database, "Jerusalem: The Theodotus Inscription"','https://image-database.nes.lsa.umich.edu/items/show/196')

ku=f"""**Kue** (Que, in Assyrian *Quwe*) is an ancient name of Cilicia, the land on the southern coast of what is now Turkey.{jQ} In the Bible it appears in the account of Solomon's trade in horses.«mt:1 Kings 10:28»

## In the Bible

The export of Solomon's horses was "from Egypt, and from Kue: the king’s traders would take them from Kue at a price."«mt:1 Kings 10:28» The statement is repeated in 2 Chronicles.{P("2 Chronicles",1)} Horses went on in this way to all the kings of the Hittites and the kings of Aram.«mt:1 Kings 10:29»

## The word

The Hebrew word read here as "from Kue" is *miqveh*, and according to the Encyclopaedia Judaica it was generally misunderstood.{jQ} The same letters also mean a gathering, and older versions divide: the King James Version has "linen yarn" and the American Standard Version "in droves".{P("1 Kings",10)}

## The land

Cilicia lay south of the Taurus Mountains, reaching east to the Amanus. Its eastern end widens into a fertile plain watered by the rivers Pyramus, Sarus and Cydnus, the last of them the river of Tarsus.{jQ} The region was an important link in the trade routes of the ancient Near East.{jQ}

## History

The eastern part of the country, then called Kizzuwatna, was for a time under Hittite control and then had two precarious centuries of independence. It fell into obscurity when the Hittite Empire collapsed about 1200 BC.{jQ} Que comes back into view in the Bible, and from the ninth century BC it joined northern coalitions against Assyria.{jQ} Shalmaneser III crushed the coalition. A later king of Que is known from a bilingual inscription at Karatepe and from the annals of Tiglath-pileser III, and the country's connections with Assyria continued down to the time of Neriglissar.{jQ}
"""

kh=f"""**Ketef Hinnom** is a burial site beside the Hinnom Valley at Jerusalem where two small silver amulets inscribed with the words of the priestly blessing were found.{cK}

## The discovery

The Israeli archaeologist G. Barkay found the amulets in 1979 while excavating burial caves there.{cK} They came from a repository, a space in one of the tombs that also held pottery, jewelry, shells, textiles and personal items.{sm} One silver sheet, rolled like a tiny scroll, lay near the bottom of the deposit, and the second turned up when the debris was sifted.{bk} Unrolling them was delicate work, and conservators at the Israel Museum opened them three years after the discovery.{ab}

## The blessing

The Biblical Archaeology Society calls the inscriptions the oldest known reference to a passage from the Bible.{bk}

In the book of Numbers, Aaron and his sons are told to bless the children of Israel with these words:«mt:Numbers 6:23»

"Jehovah bless you, and keep you."«mt:Numbers 6:24» "Jehovah make his face shine on you, and be gracious to you."«mt:Numbers 6:25» "Jehovah lift up his face to you, and give you peace."«mt:Numbers 6:26»

The two amulets carry an early version of this blessing.{sm} They need not be quotations from the book of Numbers: the blessing may have been a well-known piece of worship that was used on amulets and also recorded there.{cK} The inscriptions are among the earliest references to Israel's God by name outside the Bible.{bk}

## Date

The amulets are dated to about 600 BC, hundreds of years before the oldest known copy of any biblical manuscript.{cK} Some had argued for a much later date from the shapes of the letters as they appeared in early photographs. New high-resolution images led Barkay and three colleagues to reaffirm a date at the end of the Judean monarchy, in the late seventh or early sixth century BC.{ab}

## Use

The amulets were made to be worn, and their words were meant to protect the one who wore them.{sm} They are kept in the Israel Museum.{cK}
"""

am=f"""**The Instruction of Amenemope** is an Egyptian book of teaching in thirty numbered chapters, given in the name of Amenemope son of Kanakht.{db} It is known above all for its close parallels with a part of the book of Proverbs.{jPr}

## The papyrus

The fullest copy is a papyrus roll about twelve feet long in the British Museum, numbered EA 10474, written in the hieratic script by a copyist named Senu son of Pamiu.{db} E. A. W. Budge brought it to the museum in 1888, and it was published with photographs in 1923.{vd} Portions of the work also survive elsewhere: on a papyrus in Stockholm, on writing tablets in Turin, Paris and Moscow, and on a potsherd in Cairo.{vd}

## Date

The work is generally assigned to the Ramesside period, about 1292–1075 BC.{vd} The age of the British Museum copy is a separate question and is still debated.{db}

## The teaching

The book is a poem in numbered chapters. Among its themes are the contrast between the quiet person and the heated one, honesty and dishonesty, and the power of the god over a person's fate.{vd} The book says of itself, "See thou these thirty chapters: They entertain; they instruct."{bp}

## Amenemope and Proverbs

Budge remarked on the likeness of some passages to sayings in Proverbs.{vd} In 1924 A. Erman published a study of the connection.{sc} The parallels lie chiefly in the collection called the words of the wise, which begins at Proverbs 22:17.{jPr} Both books ask the pupil to listen and take the words to heart.«mt:Proverbs 22:17»«mt:Proverbs 22:18»{bp} Both warn against moving a boundary marker,«mt:Proverbs 22:28»{bp} against befriending a hot-tempered man,«mt:Proverbs 22:24»{bp} and against wearing oneself out to become rich, since riches can fly away.«mt:Proverbs 23:4»«mt:Proverbs 23:5»{bp}

## The thirty

Proverbs 22:20 asks, "Have I not written for you noble things of counsel and knowledge".«mt:Proverbs 22:20» The Hebrew is difficult here. W. G. Heidt, calling it a formerly vexing line, reads it as speaking of the *Thirty*,{jPr} and the Biblical Archaeology Society likewise renders it *thirty sayings*.{bp} Read so, it matches the thirty chapters of Amenemope.

## Borrowing

The closeness of the parallels has led some scholars to think that the Egyptian book directly influenced the Hebrew one.{bp} B. U. Schipper argues that the Hebrew author did more than borrow Egyptian wisdom, and composed in an Egyptian manner using the techniques by which scribes there studied and handed on such texts.{sc}
"""

th=f"""**The Theodotos inscription** (also spelled Theodotus) is a Greek inscription recording that Theodotos, a priest and leader of a synagogue, built a synagogue in Jerusalem before the city's destruction in AD 70.{um}{jSa}

## The discovery

R. Weill found the inscription in the southern part of the City of David at Jerusalem.{cd} He directed excavations there on the hill of Ophel.{jW} The stone, a square block of limestone, lay in a cistern south of the Temple Mount.{il} Accounts give the year of discovery as 1913 or 1914.{il}{um}

## The text

It reads: "Theodotus Vettanos [or, son of Vettanos], priest and synagogue leader [archisynagogos], son of a synagogue leader [archisynagogos], built [or 'restored'] this synagogue for the purpose of the reading of the Law and for the instruction of the commandments of the Law, the hostel and guest rooms, and the baths for foreigners who need them. This synagogue was established by his forefathers, the elders and Simonides."{um}

## Date

One database dates the lettering to the reign of King Herod and reads the wording as pointing to a synagogue founded at least two generations earlier.{um} O. Ilan places the building of the synagogue in the first century BC,{il} and the Encyclopaedia Judaica speaks of a first-century synagogue.{jSl} It is the one remnant that has survived of the synagogues of Jerusalem from before the destruction.{il}

## What it shows about synagogues

The inscription names reading the Law and teaching the commandments as the purpose of the building, together with lodging for visitors who needed it.{um} The Encyclopaedia Judaica connects such lodging with the annexes of synagogues where travelers ate and slept.{jSl}

## The synagogue of Acts

Acts tells how some from "the synagogue called that of the Freedmen and Cyrenians and Alexandrians", with others from Cilicia and Asia, disputed with Stephen.«mt:Acts 6:9» The synagogue of Theodotos is possibly the one meant.{jSa} The inscription itself does not mention Freedmen, Cyrenians or Alexandrians.{um}
"""
pub([('kue','Kue','The Assyrian and Hebrew name of Cilicia, a source of Solomon\'s horses',ku,[]),
('ketef-hinnom','Ketef Hinnom','The Jerusalem burial site where the priestly blessing was found on silver',kh,[]),
('amenemope','The Instruction of Amenemope','An Egyptian book of teaching with close parallels in Proverbs',am,[]),
('theodotos-inscription','The Theodotos Inscription','A Greek dedication from a Jerusalem synagogue',th,[])])
