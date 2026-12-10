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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iAb=isb('A/abel-beth-maacah','Abel-beth-maacah','Willis J. Beecher'); jAb=ej('abel-beth-maacah','Abel-Beth-Maacah','M. Avi-Yonah'); jAm=ej('abel-meholah','Abel-Meholah','M. Avi-Yonah'); iAm=isb('A/abel-meholah','Abel-meholah','Willis J. Beecher'); iAc=isb('A/abel-cheramim','Abel-cheramim'); iAd=isb('A/admah','Admah'); iAk=isb('A/akrabbim','Akrabbim')

ab=f"""**Abel-beth-maacah** ("meadow of the house of Maacah") was a walled city far to the north of Israel, where Joab besieged the rebel Sheba son of Bichri, and which was later struck by Ben-hadad of Damascus and by the Assyrian king Tiglath-pileser.«mt:2 Samuel 20:15»«mt:1 Kings 15:20»{iAb}{jAb}

## In the Bible

In the revolt of Sheba, Joab's men "came and besieged him in Abel of Beth-maacah, and cast up a mound against the city".«mt:2 Samuel 20:15» In the time of Baasha, Ben-hadad of Damascus listened to King Asa and "struck Ijon and Dan and Abel-beth-maacah and all Chinneroth, with all the land of Naphtali."«mt:1 Kings 15:20» The book of Kings also lists it among the northern cities the king of Assyria captured.{iAb}{jAb}

## Abel-beth-maacah in the reference work

Willis J. Beecher, in the International Standard Bible Encyclopedia, notes that the name appears in several forms: Abel-beth-maacah in 1 Kings 15:20 and 2 Kings 15:29, Abel-beth-hammaacah (with the article) in the Hebrew of 2 Samuel 20:15, Beth-maacah in 2 Samuel 20:14, and simply Abel in verses 14 and 18. Beecher points to the account of Tiglath-pileser's capture of the city in the Assyrian king's own records, observes that the parallel account in Chronicles lists Ijon, Dan and Abel-maim, and says that Abel-maim is either another name for Abel-beth-maacah or a place in the same area. Beecher gives the prevailing identification as Abil, a few miles west of Dan on a height overlooking the Jordan near its sources, a district rich in farming and water, which would suit the name "meadow of water".{iAb}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls the city also Abel-Maim or simply Abel, and identifies it with Tell Abil northeast of Kefar Giladi and south of Metullah. Avi-Yonah reports Early Bronze Age and later pottery on the surface of the tell, a possible mention in the Egyptian Execration Texts of the early eighteenth century BCE, and a probable listing among the cities Thutmose III captured in his first campaign. In the twelfth and eleventh centuries, Avi-Yonah says, it may have passed to the Danites, but it was later considered part of Beth-Maacah, whose center lay in northern Golan and Bashan. In David's day it was a fortified place, "a city and a mother in Israel";«mt:2 Samuel 20:19»  it fell to the Arameans in the reign of Baasa and to Tiglath-Pileser III in his campaign of 733/32 BCE, when it was included in the province of Megiddo, and it is not mentioned again in ancient sources.{jAb}

## Where the works differ

Beecher treats Abel-maim as either another name or a neighboring place, while Avi-Yonah gives it flatly as another name for the same city. Both place it at Abil, and Avi-Yonah adds the archaeological and Egyptian evidence, the Danite connection and the fall to Assyria.{iAb}{jAb}
"""

am=f"""**Abel-meholah** ("meadow of dancing") was a town or district in the Jordan valley south of Beth-shean, the home of the prophet Elisha son of Shaphat and a place on the border of the Midianite flight in the story of Gideon.«mt:1 Kings 19:16»{iAm}{jAm}

## In the Bible

Elijah is told to anoint "Elisha son of Shaphat of Abel-meholah" as prophet in his own place.«mt:1 Kings 19:16» When Gideon's three hundred blew their horns, the Midianite camp fled as far as Beth-shittah toward Zererah, to the border of Abel-meholah, by Tabbath.{P("Judges",7)} In Solomon's administrative districts, Baana's territory reached "from Beth-shean to Abel-meholah".«mt:1 Kings 4:12»

## Abel-meholah in the reference work

Willis J. Beecher, in the International Standard Bible Encyclopedia, reads the Midianite flight as running down the valley of Jezreel and the Jordan toward Zererah, which Beecher equates with Zarethan, near where Solomon cast the metalwork of the Temple. Beecher concludes that Abel-meholah was a tract of country with a "border" west of the Jordan, some miles south of Beth-shean, in Issachar or western Manasseh. Jerome and Eusebius, Beecher notes, speak of it as a tract and a town about ten Roman miles south of Beth-shean, where the name seems to survive in a local wadi, and the town is commonly placed where a wadi comes down into the Jordan valley. Beecher adds that Adriel the Meholathite, who married Saul's daughter Merab,«mt:1 Samuel 18:19» presumably lived there.{iAm}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Abel-Meholah an ancient city in the Jordan valley that was the birthplace of Elisha, and part of Solomon's fifth administrative district. Avi-Yonah notes that Eusebius identified it with Bethmaela, ten Roman miles south of Beth-Shean, so that it is generally accepted to have lain west of the Jordan at the southern end of the Beth-Shean valley, perhaps at Tell Abu Sifri or Tell Abu Sus, and that Glueck's suggestion of a site in Transjordan has not been generally accepted.{jAm}

## Where the works differ

Beecher leans toward a tract of country with a border, as in the verse about the Midianite flight, while Avi-Yonah calls it a city and Elisha's birthplace. Both put it west of the Jordan, south of Beth-shean, on the authority of Eusebius.{iAm}{jAm}
"""

ac=f"""**Abel-cheramim** ("meadow of vineyards") was a place in Ammonite country where Jephthah's pursuit of the Ammonites ended; its site is not identified.«mt:Judges 11:33»{iAc}

## In the Bible

Jephthah's victory is summed up: "He struck them from Aroer as far as Minnith, twenty cities, and as far as Abel-cheramim, with a very great slaughter."«mt:Judges 11:33»

## Abel-cheramim in the reference work

The International Standard Bible Encyclopedia notes that the Revised Version has the name here, along with Aroer, Minnith and "twenty cities", while the King James Version has "the plain of the vineyards". The article adds that the site has not been identified, though Eusebius and Jerome speak of it as a village about seven Roman miles from the Ammonite city of Rabbah.{iAc}
"""

ad=f"""**Admah** was one of the cities of the plain, named beside Sodom, Gomorrah and Zeboiim, destroyed with them, and recalled by the prophet Hosea as the model of an overthrown city.«mt:Genesis 14:2»«mt:Hosea 11:8»{iAd}

## In the Bible

Its king, "Shinab king of Admah," was one of the five kings in the war of Genesis 14.«mt:Genesis 14:2» The border of the Canaanites ran toward "Sodom, Gomorrah, Admah, and Zeboiim".«mt:Genesis 10:19» Moses warns that the land of a faithless Israel would be "like the overthrow of Sodom and Gomorrah, Admah and Zeboiim, which Jehovah overthrew in his anger and in his wrath".«mt:Deuteronomy 29:23» Through Hosea Jehovah asks of Ephraim: "How can I make you like Admah?"«mt:Hosea 11:8»

## Admah in the reference work

The International Standard Bible Encyclopedia derives the name from a root signifying "red" and lists it as one of the cities of the plain destroyed with Sodom and Gomorrah. The article notes that Conder tentatively identifies it with the city of Adam at the Damieh ford, near the mouth of the Jabbok, but points out that this place could not have been seen from the heights of Bethel, from which Abraham and Lot looked over the cities of the plain, and refers the reader to the Vale of Siddim.{iAd}
"""

ak=f"""**Akrabbim** ("scorpions") is the name of an ascent or pass at the southwest end of the Dead Sea, part of the boundary between Judah and Edom, also called the Ascent of Scorpions.«mt:Numbers 34:4»«mt:Joshua 15:3»{iAk}

## In the Bible

In the description of the southern border of the promised land, the boundary turns "south of the Ascent of Scorpions".«mt:Numbers 34:4» The border of Judah "went out south of the Ascent of Akrabbim".«mt:Joshua 15:3» The border of the Amorite also ran "from the Ascent of Scorpions".{P("Judges",1)}

## Akrabbim in the reference work

The International Standard Bible Encyclopedia notes that the name occurs three times, in Numbers 34:4, Joshua 15:3 and Judges 1:36, and always with the Hebrew word for an ascent, and places it at the southwest of the Dead Sea on the boundary between Judah and Edom. The article adds that at this pass Judas Maccabeus won a victory over the Edomites (1 Maccabees 5:3), the place being called Arabattine in the King James Version.{iAk}
"""
pub([("abel-beth-maacah","Abel-beth-maacah","Northern city besieged by Joab",ab,[]),("abel-meholah","Abel-meholah","Home of Elisha in the Jordan valley",am,[]),("abel-cheramim","Abel-cheramim","Where Jephthah's pursuit ended",ac,[]),("admah","Admah","City of the plain destroyed with Sodom",ad,[]),("akrabbim","Akrabbim","The Ascent of Scorpions",ak,[])])
