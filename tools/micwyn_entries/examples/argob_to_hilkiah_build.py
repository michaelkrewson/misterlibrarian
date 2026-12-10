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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iAr=isb('A/argob-%282%29','Argob (2)','W. Ewing'); iAr1=isb('A/argob-%281%29','Argob (1)','H. J. Wolf'); jAr=ej('argob','Argob','M. Avi-Yonah')
iHa=isb('H/harosheth-of-the-gentiles-of-the-nations','Harosheth, of the Gentiles, of the Nations','W. Ewing'); jHa=ej('harosheth-goiim','Harosheth-goiim','M. Avi-Yonah')
iEn=isb('H/harod-well-of','Harod, Well of','W. Ewing'); jEn=ej('en-harod','En-Harod','M. Avi-Yonah'); jEn2=ej('en-harod','En-Harod','E. Orni')
iPa=isb('P/pashhur-pashur','Pashhur, Pashur','H. Wallace'); jPa=ej('pashhur','Pashhur','J. Segal')
iHi=isb('H/hilkiah','Hilkiah','H. Wallace'); jHi=ej('hilkiah','Hilkiah')

ar=f"""**Argob** was a region in Bashan, east of the Jordan, described in Deuteronomy as holding sixty fortified cities in the kingdom of Og; it passed to the half-tribe of Manasseh and later formed part of one of Solomon's districts.«mt:Deuteronomy 3:4»«mt:Deuteronomy 3:13»«mt:1 Kings 4:13»{iAr}{jAr}

## In the Bible

Moses recalls the conquest: "we captured all his cities at that time. There was not a city that we did not take from them — sixty cities, all the region of Argob, the kingdom of Og in Bashan."«mt:Deuteronomy 3:4» "All these were fortified cities, with high walls, gates, and bars, besides a great many unwalled towns."«mt:Deuteronomy 3:5» The region went to Manasseh: "all the region of Argob, all that Bashan, which used to be called the land of the Rephaim",«mt:Deuteronomy 3:13» and "Jair son of Manasseh took all the region of Argob, as far as the border of the Geshurites and the Maacathites".«mt:Deuteronomy 3:14» In Solomon's time one officer held "the region of Argob, which is in Bashan — sixty great cities, with wall and bronze bar".«mt:1 Kings 4:13»

## Argob in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, takes Argob to lie in Bashan and no closer, since on the available data nothing more can be certain. Ewing sets out the proposal that the region is el-Leja', a volcanic tract of lava about 20 miles south of Damascus and 30 miles east of the Sea of Galilee, roughly triangular, about 25 miles long, whose name means "the refuge" and which has traces of many ruined cities. Ewing then argues against it: Argob as Greek *trachon*, "stony," depends on a precarious derivation, the word in Job means "clod," so Argob should probably be "a region of clods," that is, arable land, and the ruins above ground in Bashan are no older than the start of our era, though excavation may show earlier occupation. Ewing reports that Guthe suggests the western part of el-Chauran, between Edrei and Nawa, and Buhl the district of ec-Cuweit, which seems too far south, and prefers the southwest slopes of Jebel ed-Druze.{iAr}

H. J. Wolf, in a separate article, notes a locality or person Argob in 2 Kings 15:25 whose text is obscure, and says Argob is more likely the name of a place there than a person.{iAr1}

M. Avi-Yonah, in the Encyclopaedia Judaica, defines Argob as a region of northern Transjordan, part of Bashan and probably between two rivers, heavily populated before the Israelite conquest, according to Thutmose III's geographical list (no. 126) and the el-Amarna letters. Avi-Yonah says it was allotted by Moses to the half-tribe of Manasseh and possibly settled by Jair, and was in Solomon's sixth district, whose governor lived at Ramoth-gilead. Avi-Yonah adds that the Aramaic translations identify Argob with Trachonitis, the basaltic highland desert, but that this later tradition is inconsistent with the early sources.{jAr}

## Identification

Neither work accepts the identification with the Trachonitis of later tradition: Ewing argues against el-Leja', and Avi-Yonah reports the Targumic identification with Trachonitis and judges it inconsistent with the early sources. They place Argob differently. Ewing prefers the southwest slopes of Jebel ed-Druze, while Avi-Yonah says it probably lay between two rivers of northern Transjordan.{iAr}{jAr}
"""

ha=f"""**Harosheth-goiim** (Hebrew, with *goiim* meaning "nations") was the home of Sisera, the commander of Jabin's army, and the place from which he led his chariots to the brook Kishon and to which his army fled after Barak's victory.{P("Judges",4)}{iHa}{jHa}

## In the Bible

Jehovah sold Israel "into the hand of Jabin king of Canaan, who reigned in Hazor; the commander of his army was Sisera, who lived in Harosheth-goiim."{P("Judges",4)} Sisera "gathered all his chariots, nine hundred iron chariots, and all the people with him, from Harosheth-goiim to the brook Kishon",{P("Judges",4)} and after the defeat "Barak pursued the chariots and the camp as far as Harosheth-goiim; and all the camp of Sisera fell by the sword, and not one was left."{P("Judges",4)}

## Harosheth-goiim in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says there is now no means of discovering what is meant by the phrase "of the nations." Ewing finds that no site so well meets the narrative as el Charithiyeh, a great double mound on the north bank of the Kishon at the mouth of the pass by the base of Carmel from the coast to the plain of Esdraelon, where there are the remains of an ancient stronghold commanding the road, about 16 miles from Megiddo, and where the modern name keeps a memory of the ancient one. Ewing notes that Cheyne by emending the text finds a name "Kadshon," to be identified with Kedesh in Galilee, and calls the emendation unnecessary.{iHa}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it the seat of Sisera and says the sites proposed are Khirbat al-Harbaj or another tell. Avi-Yonah reports that B. Mazar disputes these identifications, arguing that Harosheth-goiim is not a city but a general term for the forested regions of central Galilee, over which Sisera tried to impose his rule, and Avi-Yonah adds that the root means "forest" in Hebrew and related languages and that the Septuagint translates the name "forest" (*drymos*).{jHa}

## City or forest

The works differ. Ewing treats Harosheth as a particular place, the stronghold at el Charithiyeh, while Avi-Yonah reports Mazar's view that it names the forested country of central Galilee.{iHa}{jHa}
"""

en=f"""**En-harod** (Hebrew, "the spring of Harod") was the spring beside which Gideon and his army camped before the battle with Midian, at the foot of Mount Gilboa on the edge of the Jezreel valley.{P("Judges",7)}{iEn}{jEn}

## In the Bible

Gideon "and all the people with him rose early and camped beside the spring of Harod. The camp of Midian was north of them, by the hill of Moreh, in the valley."{P("Judges",7)} Before the battle at Gilboa, "Israel was camping by the spring that is in Jezreel."«mt:1 Samuel 29:1» Two of David's warriors are called "Shammah the Harodite, Elika the Harodite".«mt:2 Samuel 23:25»

## En-harod in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, writes under the heading Harod, Well of, glossing the name as "fountain of trembling," and says the common view that places the spring at Ain Jalud, on the edge of the vale of Jezreel about 2 miles east of Zer'in under the northern cliffs of Gilboa, has no good reason against it. Ewing describes a copious spring of clear, cold water rising in a rocky cave and flowing into a large pool and down the Nahr Jalud past Beisan to the Jordan, and holds that it is probably also the spring in Jezreel of 1 Samuel 29:1. Ewing notes that Moore argues, inconclusively, for a spring near Shechem, and that Ain el-Meiyiteh, below Zer'in, is hardly large enough to rival it.{iEn}

M. Avi-Yonah, in the Encyclopaedia Judaica, identifies it with a spring on a northwestern spur of Mount Gilboa, possibly also the fountain where Saul camped against the Philistines. Avi-Yonah says Byzantine tradition placed the fight between David and Goliath there and the Arabs named it Ain Jalud ("Spring of Goliath"), a name made famous by the Mongol defeat by the Mamluk sultan Kotuz in 1260, and that En-harod is also an unidentified locality, the home of Shammah and Elika.{jEn}

E. Orni, in the same article, notes that En-harod is also the name of two modern kibbutzim in the Harod Valley, the first founded in 1921 at the foot of Mount Gilboa near the spring by a pioneer group of the Gedud ha-Avodah.{jEn2}

## Location

Both works put the spring at Ain Jalud under Gilboa, and both link it with the spring where Saul's army camped in 1 Samuel 29.{iEn}{jEn}
"""

pa=f"""**Pashhur** was the priest and chief overseer in the Temple at Jerusalem in the last years of the kingdom of Judah who struck the prophet Jeremiah and put him in the stocks, and was told that his name would be changed to Terror on Every Side; the name was also borne by several other men in the Bible.«mt:Jeremiah 20:1»«mt:Jeremiah 20:2»{iPa}{jPa}

## In the Bible

"Pashhur son of Immer, the priest — and he was chief overseer in the house of Jehovah — heard Jeremiah prophesying these things."«mt:Jeremiah 20:1» He "struck Jeremiah the prophet, and put him in the stocks at the upper Benjamin Gate, which was by the house of Jehovah."«mt:Jeremiah 20:2» The next day Jeremiah told him, "Not Pashhur has Jehovah called your name — but Magor-Missaviv", and foretold that he and his household would go into captivity in Babylon, where he would die.«mt:Jeremiah 20:3»«mt:Jeremiah 20:6» A different Pashhur, the son of Malchiah, was sent by King Zedekiah to Jeremiah.«mt:Jeremiah 21:1»

## Pashhur in the reference works

H. Wallace, in the International Standard Bible Encyclopedia, writes that the name belongs to several persons difficult to individuate and lists five. The first is the priest, son of Immer, whom Wallace calls chief governor in the Temple, who persecuted Jeremiah; the second is the son of Malchiah, a prince of Judah sent by Zedekiah to consult Jeremiah, perhaps of the larger delegation of Jeremiah 38; the third is another Pashhur of Jeremiah 38:1, who may be the one mentioned in Chronicles and Nehemiah; the fourth is a priest who sealed Nehemiah's covenant; and the fifth is the head of a priestly family called the sons of Pashhur, some of whom married foreign wives. Wallace describes how Jeremiah changed the name from a masterful sense to a cowering one, "Terror on every side."{iPa}

J. Segal, in the Encyclopaedia Judaica, describes the priest son of Immer as chief officer in the Temple in the last years of Judah, deputy to the high priest and responsible for the maintenance of order there. Segal notes that Jeremiah's play on words has been read as deriving the name from an Aramaic root meaning "to rest" and a word meaning "round about," so that where there had been quiet there would now be terror all about.{jPa}

## The new name

The two works give the same oracle. Wallace calls the new name a change from "stable strength" to terror; Segal gives an Aramaic derivation for the original name and the reversal.{iPa}{jPa}
"""

hi=f"""**Hilkiah** was the high priest in the reign of King Josiah of Judah who found the book of the law in the Temple and led the delegation to the prophetess Huldah; the name was also borne by several other men in the Old Testament.«mt:2 Kings 22:4»«mt:2 Kings 22:8»{iHi}{jHi}

## In the Bible

Josiah's instruction to Shaphan was: "Go up to Hilkiah the high priest, and let him add up the money that is brought into the house of Jehovah".«mt:2 Kings 22:4» Hilkiah then said to Shaphan, "The book of the instruction I have found in the house of Jehovah", and "gave the book to Shaphan, and he read it."«mt:2 Kings 22:8» Hilkiah is named first among those who "went to Huldah the prophetess".«mt:2 Kings 22:14» The name also appears for the father of the prophet Jeremiah, "of the priests who were in Anathoth",{P("Jeremiah",1)} and for the father of Gemariah, whom Zedekiah sent to Babylon.«mt:Jeremiah 29:3»

## Hilkiah in the reference works

H. Wallace, in the International Standard Bible Encyclopedia, counts eight individuals of this name, or seven if two are the same, five clearly priestly, and calls the son of Shallum the best known. Wallace says Hilkiah discovered the lost Book of the Law while the Temple was being repaired, became chief leader in the reform of 621 BC, showed the book to Shaphan the scribe, and at Josiah's request led a deputation to Huldah; Wallace says the book is usually identified with Deuteronomy. Among the other bearers Wallace lists Levites of Merari, the father of Eliakim, Hezekiah's majordomo, and a priest of Anathoth who was the father of Jeremiah, and notes that the father of Gemariah (Jeremiah 29:3) is listed separately.{iHi}

The Encyclopaedia Judaica entry, which is unsigned, calls Hilkiah the son of Shallum or Meshullam, high priest in Josiah's day and a principal promoter of the reform, who found the Scroll of the Law while arranging repairs, gave it to Shaphan, and headed the delegation to Huldah. The Judaica says that on Josiah's orders he removed the appurtenances of pagan worship that Manasseh had introduced into the Temple, and that according to the genealogy in Ezra 7:1 as restored from Chronicles he was an ancestor of Ezra. The Judaica lists as other bearers the father of Eliakim, two Levites, the father of Jeremiah, the father of Gemariah, a priest who returned with Zerubbabel, and one who stood beside Ezra at the reading of the law.{jHi}

## The father of Gemariah

The works differ on one identification. The Judaica says the father of Gemariah (Jeremiah 29:3) is probably the same man as the high priest of Josiah's time; the ISBE lists him as a separate person.{iHi}{jHi}
"""

pub([("argob","Argob","Region of Bashan with sixty fortified cities",ar,[]),
("harosheth-goiim","Harosheth-goiim","Home of Sisera, commander of Jabin's army",ha,[]),
("en-harod","En-harod","Spring where Gideon camped",en,[]),
("pashhur","Pashhur","Priest who put Jeremiah in the stocks",pa,[]),
("hilkiah","Hilkiah","High priest who found the book of the law",hi,[])])
