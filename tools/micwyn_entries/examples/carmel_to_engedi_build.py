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
iCa=isb('C/carmel','Carmel','W. Ewing'); jCa=ej('carmel-mount','Carmel, Mount','M. Avi-Yonah, G. Biger, E. Orni and S. Gilboa')
iEu=isb('E/euphrates','Euphrates','G. F. Wright'); jEu=ej('euphrates','Euphrates','R. Kutscher and P. Artzi')
iGa=isb('G/gath','Gath','H. Porter'); jGa=ej('gath','Gath','M. Avi-Yonah')
iGe=isb('G/gerar','Gerar','H. Porter'); jGe=ej('gerar','Gerar','Y. M. Grintz')
iEn=isb('E/engedi','En-gedi','G. F. Wright'); jEn=ej('en-gedi','En-Gedi','B. Mazar and G. Hadas')
Am1=P("Amos",1); Na1=P("Nahum",1); So1=P("Song of Solomon",1); Mi1=P("Micah",1); S2_1=P("2 Samuel",1)

car=f"""**Mount Carmel** is the wooded mountain range that runs southeast from the Mediterranean coast at modern Haifa toward the plain of Jezreel, the scene of the contest between Elijah and the prophets of Baal.«mt:1 Kings 18:19»{iCa}{jCa}

## In the Bible

The boundary of Asher "reached to Carmel westward."«mt:Joshua 19:26» Of the contest in Ahab's reign: "Ahab sent among all the sons of Israel, and he gathered the prophets at Mount Carmel."«mt:1 Kings 18:20» Elijah told the people: "How long will you go limping on the two opinions? If Jehovah is God, go after him; and if Baal, go after him."«mt:1 Kings 18:21» After his prayer, "the fire of Jehovah fell and consumed the burnt offering and the wood and the stones and the dust,"«mt:1 Kings 18:38» and the people said: "Jehovah, he is God! Jehovah, he is God!"«mt:1 Kings 18:39» Afterward "Elijah went up to the top of Carmel, and he crouched to the ground and put his face between his knees."«mt:1 Kings 18:42»

Elsewhere Carmel serves as an image. Isaiah promises that the wilderness will have "the splendor of Carmel and Sharon,"«mt:Isaiah 35:2» the Song says "Your head upon you is like Carmel,"«mt:Song of Solomon 7:5» and in a drought passage "the top of Carmel dries up"{Am1} and "Bashan and Carmel wither."{Na1}

## Carmel in the reference works

W. Ewing describes the range as running about thirteen miles from the promontory near Haifa to the height of el-Machraqah over the plain of Esdraelon, the highest point being Esfiyeh at 1,742 feet, and calls it still "the garden with fruit trees" the name suggests. Ewing lists its figurative uses in Scripture, for beauty, fruitfulness and majesty and, when it languishes, for the vengeance of God on the land, and says it was allotted to Asher and later passed to Tyre. Ewing says the contest was traditionally located at el-Machraqah, "the place of burnt sacrifice," and that its caves have offered asylum to fugitives. Ewing also treats a Carmel in the hill country of Judah, named with Maon and Ziph, as a separate place.{iCa}

M. Avi-Yonah and G. Biger write that the striking promontory was a landmark for early seafarers, who venerated it as the seat of a god, the Baal of Carmel; that Assyrian inscriptions call it Bali-rasi, and that Tyre and Israel paid tribute to Shalmaneser III there in 841 BC. They say that from the Persian period it belonged to Acre and its altar and sanctuary were devoted to Zeus of Carmel, whose oracles were consulted by Vespasian and Trajan, that in Christian times Zeus was supplanted by St. Elias, and that a monastery was founded there in the Crusader period, destroyed in 1291. E. Orni and S. Gilboa add that much of the mountain, about 21,000 acres, is now a national park.{jCa}
"""

euph=f"""**Euphrates** is the great river of western Asia, named as the fourth river of Eden and as the northern boundary of the land promised to Israel, called in the Old Testament "the river."«mt:Genesis 2:14»«mt:Genesis 15:18»{iEu}{jEu}

## In the Bible

Genesis names the rivers of Eden: "The name of the third river is Tigris; it runs east of Asshur. And the fourth river is the Euphrates."«mt:Genesis 2:14» In the covenant with Abram: "To your offspring I have given this land, from the river of Egypt to the great river, the river Euphrates."«mt:Genesis 15:18» Moses repeats the boundary: "from the River, the river Euphrates, as far as the sea at your back, shall be your border."«mt:Deuteronomy 11:24»

## The Euphrates in the reference works

G. F. Wright calls it the longest (1,780 miles) and most important stream of western Asia, generally spoken of in the Old Testament as "the river," formed in Armenia from two branches, the Frat and the Murad, with annual floods from April to June from the melting snows. Wright describes the Babylonian plain as watered by an ancient system of irrigation canals that took water from the Euphrates, now largely out of use, and says that the sediment of the Euphrates and Tigris has filled the head of the Persian Gulf, which once reached as far as Ur.{iEu}

R. Kutscher gives the length as about 1,700 miles and says that in third-millennium texts from Mari the river occurs as a deity; Kutscher notes that Jeremiah 51:60–64, in the instruction to Seraiah to cast a book into the river as a sign of Babylon's fall, and the name Aram-Naharaim ("Aram of the [Two] Rivers") both refer to it, and lists Carchemish, Mari, Babylon, Erech and Ur among the cities built on or near its banks. P. Artzi writes that the phrase "beyond the river" changes with the viewpoint: in Joshua 24:2–3 it means the region east of the Euphrates, the patriarchs' place of origin, while in 1 Kings 5:4 it describes Solomon's empire from a viewpoint east of the river, and Assyrian royal inscriptions use the corresponding term for the western provinces, Esarhaddon's list of the western kings including those of Tyre, Judah, Edom and Moab. Artzi adds that the Perath of Jeremiah 13:4–7 is most probably not the river but Parah, near Anathoth.{jEu}
"""

gat=f"""**Gath** was one of the five chief cities of the Philistines, the home of Goliath and the city where David twice took refuge from Saul; its site is disputed, with Tell es-Safi the favored proposal.«mt:Joshua 13:3»«mt:1 Samuel 17:4»«mt:1 Samuel 21:10»{iGa}{jGa}

## In the Bible

The five lords of the Philistines are listed: "the Gazite, and the Ashdodite, the Ashkelonite, the Gittite, and the Ekronite."«mt:Joshua 13:3» When the ark was among the Philistines, they said: "Let the ark of the God of Israel be moved around to Gath."«mt:1 Samuel 5:8» Goliath is "from Gath."«mt:1 Samuel 17:4» Fleeing Saul, David "came to Achish king of Gath,"«mt:1 Samuel 21:10» and later "crossed over, he and the six hundred men who were with him, to Achish son of Maoch, king of Gath."«mt:1 Samuel 27:2» David's lament for Saul and Jonathan says: "Tell it not in Gath, proclaim it not in the streets of Ashkelon."{S2_1} The prophet's cry in Micah is "In Gath, tell it not."{Mi1}

## Gath in the reference works

H. Porter writes that Gath was a walled town not taken by Joshua and not captured, so far as the record shows, until David's time, and that it is named in the stories of Goliath and the other giants (2 Samuel 21:18–22), of the ark, and of David's two flights to Achish. Porter says it was restored by Rehoboam, taken by Uzziah, who razed its walls, and captured by Hazael of Damascus (2 Kings 12:17), and that it seems destroyed before Amos 6:2, in the middle of the eighth century BC, which would explain why the site is lost. Porter lists the suggested sites and says that modern opinion favors Tell es-Safi, a ridge with precipitous cliffs on the north and west, while observing that without further proof this is not decisive.{iGa}

M. Avi-Yonah writes that several Canaanite cities were called Gath, often with an added name such as Gath-Hepher, and that "Gath of the Philistines" was originally inhabited by Anakim and later ruled by one of the five Philistine lords. Avi-Yonah says that David received Ziklag from Achish, a fact indicating the extent of Gath's territory, that Ittai the Gittite became one of David's captains, that Hazael advanced as far as Gath in about 815–814 BC, that the Gath fortified by Rehoboam cannot be Gath of the Philistines (possibly Moresheth-Gath, as Aharoni proposed), that it is doubtful whether the references to Uzziah's and Sargon's captures are to the Philistine city, and that the identification is much debated: excavations at two other proposed mounds, one of them west of Bet Guvrin, found little or no Philistine-period material, and the current proposal returns to Tell es-Safi, a large mound excavated in 1899–1900 that has produced large quantities of Philistine pottery.{jGa}
"""

ger=f"""**Gerar** was a town and region in the Philistine plain south of Gaza, where both Abraham and Isaac stayed and met Abimelech its king.«mt:Genesis 20:2»«mt:Genesis 26:6»{iGe}{jGe}

## In the Bible

The border of the Canaanites "ran from Sidon toward Gerar as far as Gaza."«mt:Genesis 10:19» Of Abraham: "Abraham journeyed from there toward the land of the Negev and settled between Kadesh and Shur; and he sojourned in Gerar."«mt:Genesis 20:1» Abimelech king of Gerar took Sarah when Abraham said she was his sister.«mt:Genesis 20:2» In a later famine "Isaac went to Abimelech king of the Philistines, to Gerar,"«mt:Genesis 26:1» and "Isaac dwelt in Gerar."«mt:Genesis 26:6»

## Gerar in the reference works

H. Porter says the place is not fully identified but is probably in a branch of Wady Sheria at Um Jerrar, about nine miles from Gaza, which fits Eusebius's statement fairly well; Porter notes that Gerar was a bishop's seat in the first five centuries AD, and that the Philistines are said to have occupied the region only shortly before the Exodus, so that the writer of Genesis probably described the country as it was known in his own day. Porter adds that the town is mentioned in connection with Asa's defeat of the Ethiopian host (2 Chronicles 14:13).{iGe}

Y. M. Grintz writes that Gerar was on the way to Egypt, bordering Beersheba and Gaza on the north, and that its district included Rehoboth, Sitnah, Esek and the valley of Gerar; that Abraham's oath to Abimelech excluded it from the land destined to be conquered; and that the references to Philistines in the patriarchal stories are considered an anachronism. Grintz says that the name survived as a geographical term, Geradike or Geraritike, after the city was destroyed, and reports two earlier proposed sites, northwest of Beersheba and further west, and Y. Aharoni's suggestion of Tell Abu Hureira (Tell Haror), the largest tell in the area.{jGe}
"""

eng=f"""**En-gedi** ("spring of the kid") is the oasis spring and settlement on the west shore of the Dead Sea, where David took refuge from Saul and which the Song of Solomon names for its vineyards.«mt:1 Samuel 23:29»{So1}{iEn}{jEn}

## In the Bible

Among the cities of Judah in the wilderness: "En-gedi; six cities, with their villages."«mt:Joshua 15:62» Of David: "David went up from there, and stayed in the strongholds of En-gedi."«mt:1 Samuel 23:29» Saul was told: "Look — David is in the wilderness of En-gedi."«mt:1 Samuel 24:1» The Song says: "My beloved is to me a cluster of henna in the vineyards of En-gedi."{So1} In Jehoshaphat's reign the report is that a great multitude "are in Hazazon-tamar" — "that is, En-gedi."«mt:2 Chronicles 20:2» Ezekiel's vision of the river has "fishermen" standing "from En-gedi to En-eglaim."«mt:Ezekiel 47:10»

## En-gedi in the reference works

G. F. Wright says En-gedi is the present Ain Jidi, on the west shore of the Dead Sea about midway between its north and south ends, in the territory of Judah, with warm springs below limestone cliffs rising to 2,000 feet. Wright identifies it with the Hazazon-tamar of Genesis 14:7 and 2 Chronicles 20:2, mentions the palms and vines of Solomon's time and Josephus's palm groves, and says the cliffs' caves are where David took refuge.{iEn}

B. Mazar writes that En-Gedi is properly the name of the perennial spring, that the identification with Hazazon-tamar in 2 Chronicles 20:2 is rejected by most scholars, and that excavations in 1961–65 found the settlement was established only in the seventh century BC, with no evidence of occupation in David's time. Mazar says the oasis was famed for dates and balsam, that the first settlement was apparently destroyed by Nebuchadnezzar in 582/1 BC, and that a Byzantine synagogue there had a mosaic floor with the words "Peace on Israel." G. Hadas adds that the Byzantine village was destroyed and burnt in the sixth century AD, ending a Jewish settlement that had lasted almost continuously for about a thousand years.{jEn}
"""

pub([("mount-carmel","Mount Carmel","The wooded headland where Elijah met the prophets of Baal",car,[]),
("euphrates","Euphrates (river)","The great river of Eden and the northern boundary",euph,[]),
("gath","Gath (Philistine city)","The Philistine city of Goliath and Achish",gat,[]),
("gerar","Gerar","The town where Abraham and Isaac met Abimelech",ger,[]),
("en-gedi","En-gedi","The oasis on the Dead Sea where David hid",eng,[])])
