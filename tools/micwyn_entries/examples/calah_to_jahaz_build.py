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
iCa=isb('C/calah','Calah','T. G. Pinches'); iEt=isb('E/etham','Etham','C. R. Conder'); iHo=isb('H/hobab','Hobab','Jesse L. Cotton'); iIt=isb('I/ituraea','Ituraea','W. Ewing'); iJa=isb('J/jahaz','Jahaz','W. Ewing')

ca=f"""**Calah** was an Assyrian royal city on the Tigris, one of the cities named in Genesis as built by the man who went out to Assyria; its ruins are the mound now called Nimrud.«mt:Genesis 10:11»{iCa}

## In the Bible

Genesis says that from that land he went out to Assyria and "built Nineveh, Rehoboth-ir, Calah,"«mt:Genesis 10:11» and adds "and Resen, between Nineveh and Calah"«mt:Genesis 10:12» as "the great city".«mt:Genesis 10:12» Jonah's Nineveh was "a city great to God, a journey of three days."«mt:Jonah 3:3»

## Calah in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, gives the Assyrian forms as Kalhu, Kalha and Kalah, says the meaning of the name is unknown, and allows that a Sumerian derivation could make it something like "Holy Gate". Pinches reads Genesis as making Calah about as old as Nineveh, which Hammurabi already mentions about 2000 BC. Pinches notes that the Assyrian king Assur-nacir-apli (about 885 BC) says Shalmaneser I made the city about 1300 BC, and that Assur-nacir-apli himself rebuilt it from ruin and made it practically the capital, restoring its temples and receiving tribute there; later kings built palaces on the site.{iCa}

Pinches places Calah in the triangle where the Greater Zab meets the Tigris, with the main ruins on a large rectangular platform, about 700 by 400 yards, beside the old bed of the Tigris. The platform carried a stepped temple-tower about 126 feet high at its northwest corner, which Layard took for a traditional tomb of Ninus, and the palaces of Assur-nacir-apli, of Esarhaddon (built partly from stone taken from the palace of Tiglath-pileser IV) and, last, of Assur-etil-ilani about 626 BC. Pinches describes the temple of Ninip with its man-headed lions and the temple sculptures now in the British Museum, the slabs of Assur-nacir-apli's campaigns in his palace, and a city wall enclosing about 1,000 acres with traces of 108 towers.{iCa} Because Ovid puts the tomb of Ninus at the entrance of Nineveh, Pinches reasons that Calah may have been counted the southern part of that great city, so that crossing it could take the three days of Jonah.{iCa}
"""

et=f"""**Etham** was a camp of the Israelites at the edge of the wilderness, reached after Succoth on the way out of Egypt.«mt:Exodus 13:20»{iEt}

## In the Bible

The record says, "And they journeyed from Succoth and camped at Etham, at the edge of the wilderness."«mt:Exodus 13:20» The list of stations repeats it, "camped in Etham, which is at the edge of the wilderness"«mt:Numbers 33:6» and then "they journeyed from Etham, and turned back to Pi-hahiroth, which faces Baal-zephon; and they camped before Migdol."«mt:Numbers 33:7»

## Etham in the reference work

C. R. Conder, in the International Standard Bible Encyclopedia, puts the camp at the edge of the desert west of the sea the Hebrews were to cross, probably near the north end of the Bitter Lakes and a march from Succoth. Conder records that the name was once explained as Coptic Atium, "border of the Sea" (Gesenius), and sets this beside the "wilderness of Etham" of Numbers 33:8,«mt:Numbers 33:8» which stands where Exodus has the wilderness of Shur.«mt:Exodus 15:22» Conder rejects Brugsch's comparison with the Egyptian Khetam, "fort", because the Hebrew word has no guttural and Khetam is not the name of a place, and Conder doubts that a fort of that name from the reigns of Seti II, Rameses II or Minepthah would suit the position.{iEt}
"""

ho=f"""**Hobab** was the son of Reuel the Midianite, whom Moses asked to go with Israel through the wilderness; his descendants are named among the Kenites.«mt:Numbers 10:29»{P("Judges",4)}{iHo}

## In the Bible

Moses said "to Hobab son of Reuel the Midianite, Moses' father-in-law: we are setting out for the place of which Jehovah said, I will give it to you."«mt:Numbers 10:29» He asked, "Come with us, and we will do you good".«mt:Numbers 10:29» Hobab answered, "I will not go; but I will go to my own land, and to my kindred."«mt:Numbers 10:30» Moses pressed him: "please do not leave us, for you know how we are to camp in the wilderness, and you shall be for us as eyes."«mt:Numbers 10:31» The record does not say here what Hobab decided. Of the later Kenites it is said that "the sons of the Kenite, Moses' father-in-law, went up from the City of Palms with the sons of Judah",{P("Judges",1)} and that "Heber the Kenite had separated himself from the Kenites, from the descendants of Hobab, Moses' father-in-law".{P("Judges",4)}

## Hobab in the reference work

Jesse L. Cotton, in the International Standard Bible Encyclopedia, says it is not certain whether the name denotes Moses' father-in-law or his brother-in-law. Cotton takes the direct statement of Numbers 10:29, that Hobab was the son of Reuel, as probably correct, supported by Exodus 18:27, where Moses lets his father-in-law depart to his own land,«mt:Exodus 18:27» and reads Judges 4:11 in that light. Cotton sets aside the Muslim tradition that Hobab is another name for Jethro, pictures Hobab as an experienced desert sheikh who could be, in the phrase Cotton quotes, "instead of eyes" to Israel, and leaves one difficulty unsolved: Hobab is called a Kenite in Judges 1:16 and 4:11, while Moses' father-in-law is "the priest of Midian" in Exodus 3:1 and 18:1.{iHo}
"""

it=f"""**Ituraea** was the country of the Itureans, an Arab people of the Hermon and Lebanon region, named with Trachonitis in the region of Philip's tetrarchy.«mt:Luke 3:1»{iIt}

## In the Bible

Luke dates John's ministry "while Pontius Pilate was governing Judea, and Herod was tetrarch of Galilee, and his brother Philip was tetrarch of the region of Ituraea and Trachonitis".«mt:Luke 3:1» It is the only mention.

## Ituraea in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, follows Ramsay in taking the word as an adjective for the country of the Itureans, never a noun before Eusebius. Ewing says the descent of the Itureans must probably be traced to Jetur, a son of Ishmael,«mt:Genesis 25:15» and says Latin writers knew them as skilled archers and as a lawless, predatory people. Ewing reports that Aristobulus compelled many to be circumcised and added a great part of their land to Judea, that Lysanias is called "king of the Itureans" with his capital at Chalcis, and that Augustus gave Zenodorus's country, with Paneas and Ulatha, to Herod in 20 BC. Josephus, defining Philip's tetrarchy, does not name the Itureans, and Ewing concludes that they lived mainly in the mountains and Coele-Syria, perhaps also southeast of Hermon, and that Luke's exact limits cannot be fixed. Ewing adds that the modern name Jedur has been derived from the Hebrew Jetur, and so made equivalent to Ituraea, but calls that derivation impossible.{iIt}
"""

ja=f"""**Jahaz** was the place where Sihon king of the Amorites brought out his whole army against Israel and was defeated.«mt:Numbers 21:23»{iJa}

## In the Bible

"Sihon gathered all his people and went out to meet Israel in the wilderness, and came to Jahaz, and fought against Israel."«mt:Numbers 21:23» Moses repeats that "Sihon came out against us, he and all his people, to fight at Jahaz."«mt:Deuteronomy 2:32» The town is listed with "Jahaz, and Kedemoth, and Mephaath"«mt:Joshua 13:18» in the land given to Reuben, and Jephthah's message to the king of the Ammonites recalls that Sihon "camped at Jahaz, and fought Israel."«mt:Judges 11:20»

## Jahaz in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, places Jahaz in the southeast of the Amorite territory, since it is named with Beth-baal-meon and Kedemoth, and notes that it fell to Reuben and to the Levites of Merari. Ewing records that Mesha says the king of Israel lived at Jahaz while at war with him until Mesha drove him out, and that Isaiah and Jeremiah then call it a city of Moab. Ewing cites Cheyne's thought that either Jahaz or Kedemoth must be the ruins of Umm er-Recac, about two and a half hours north of Dibon, and concludes that no certain identification is possible.{iJa}
"""
pub([("calah","Calah","Assyrian royal city on the Tigris",ca,[]),("etham","Etham","Camp at the edge of the wilderness",et,[]),("hobab","Hobab","Son of Reuel the Midianite",ho,[]),("ituraea","Ituraea","Region in Philip's tetrarchy",it,[]),("jahaz","Jahaz","Where Sihon met Israel",ja,[])])
