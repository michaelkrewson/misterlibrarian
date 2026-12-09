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
iEm=isb('E/emmaus','Emmaus','E. W. G. Masterman'); jEm=ej('emmaus','Emmaus','M. Avi-Yonah')
iEn=isb('E/en-dor','En-dor','W. Ewing'); jEn=ej('en-dor','En-dor','M. Avi-Yonah')
iGa=isb('G/galatia','Galatia','W. M. Ramsay'); jGa=cite('New Catholic Encyclopedia, "Galatia" (L. F. Hartman)',EJ+'galatia')
iGo=isb('G/goshen-%281%29','Goshen (1)','C. R. Conder'); iGo2=isb('G/goshen-%282%29','Goshen (2)'); jGo=ej('goshen','Goshen','P. Artzi')
iHa=isb('H/havilah','Havilah','A. S. Fulton'); jHa=ej('havilah','Havilah','M. I. Gruber')

em=f"""**Emmaus** was the name of a town in the Judean Shephelah, famous in the Maccabean wars and later called Nicopolis, and of the village, 60 stadia from Jerusalem, to which two disciples were walking on the day of Jesus' resurrection; the identification of that village is disputed.«mt:Luke 24:13»{iEm}{jEm}

## In the Bible

"Two of them were going that very day to a village called Emmaus, about seven miles from Jerusalem,"«mt:Luke 24:13» and "they were talking with each other about all these things that had happened."«mt:Luke 24:14» While they were talking, "Jesus himself approached and began to journey with them,"«mt:Luke 24:15» but "their eyes were kept from recognizing him."«mt:Luke 24:16» Both reference works also cite the Maccabean town in 1 Maccabees 3:40 and 9:50.{iEm}{jEm}

## Emmaus in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, says the name is of uncertain derivation but probably comes from the Hebrew *chammath*, "a hot spring," and quotes Josephus on a place of that name near Tiberias, "a warm bath." Masterman distinguishes two places. The Emmaus of the Apocrypha, where Judas Maccabeus defeated Gorgias and which Bacchides later fortified, is the modern mud village of 'Amwas, 20 miles from Jerusalem on the Jaffa road, called Nicopolis in the third century. For the Emmaus of Luke, a village 60 stadia from Jerusalem, Masterman says that Eusebius and Jerome place it at 'Amwas, but that this was a city rather than a village and the distance of 40 miles there and back is almost impossible for the narrative; early Christian tradition appears to have identified Luke's village with it, and to harmonize the distance some manuscripts read 160 furlongs. Masterman notes that in Crusading times Kubeibeh was chosen instead, and calls Quloniyeh, about 35 stadia from Jerusalem on the Jaffa road, a much more probable site, citing Josephus's account that Vespasian settled 800 discharged soldiers at a place called Emmaus 60 furlongs from Jerusalem. Masterman lists other suggestions (el Khamsa, Koriet el 'enab and 'Artas) and observes that in none of the sites proposed are there hot springs.{iEm}

M. Avi-Yonah, in the Encyclopaedia Judaica, treats the town of the Shephelah, 20 miles (33 km) northwest of Jerusalem. Avi-Yonah writes that it first appears as the camp of the Seleucid army under Gorgias, routed by Judas Maccabeus in 166 BC; that Bacchides fortified it six years later; that in 43 BC the Roman general Cassius sold its inhabitants into slavery for unpaid taxes; that Varus burned it after Herod's death in 4 BC; that Vespasian set up a fortified camp there in AD 68 with the Fifth Macedonian Legion; and that talmudic sources treat it as the boundary between the central hill country and the Shephelah and mention its fair waters and probable hot springs, perhaps the origin of its Hebrew name Hammat. Avi-Yonah says that, according to Christian tradition, Jesus appeared to disciples there (Luke 24:13-16), that Julius Africanus lived there and in AD 221 headed a deputation that won it the status of a city called Nicopolis, that Jews continued to live there until the Arab conquest in 639, and that excavations in 1924-25 by the French Ecole biblique uncovered a Roman villa and a Christian basilica.{jEm}
"""

en=f"""**En-dor** was a town in the territory of Issachar assigned to Manasseh, remembered as the home of the woman whom Saul consulted on the night before the battle of Gilboa.«mt:Joshua 17:11»«mt:1 Samuel 28:7»{iEn}{jEn}

## In the Bible

The town list for Manasseh includes "the inhabitants of En-dor and its towns."«mt:Joshua 17:11» On the night before the battle of Gilboa Saul said to his servants, "Seek out for me a woman who is mistress of a ghost, and let me go to her and inquire of her," and was told, "there is a woman who is mistress of a ghost at En-dor."«mt:1 Samuel 28:7» "Saul disguised himself, and put on other garments, and went, he and two men with him, and they came to the woman by night."«mt:1 Samuel 28:8» Both reference works say Psalm 83 mentions En-dor in connection with an earlier defeat of Israel's enemies.{iEn}{jEn}

## En-dor in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, reads Psalm 83:10 as saying that fugitives from Sisera's army perished at En-dor after their defeat at the Kishon, so that the place was not far from the Kishon and Tabor. Ewing says it is generally identified with the modern village of Endur on the northern slope of Jebel ed-Duchy, with several ancient caves, not far from Nain and Shunem, and describes Saul coming from Gilboa across the Vale of Jezreel, eluding the Philistine outposts in the dark and passing around the eastern base of the mountain.{iEn}

M. Avi-Yonah, in the Encyclopaedia Judaica, instead connects the psalm's reference with Gideon's triumph over the Midianites, which fits En-dor's location north of the hill of Moreh. Avi-Yonah says Saul disguised himself because he and his army were at Gilboa and the Philistines at Shunem, so that he had to pass near the enemy camp. Avi-Yonah cites Eusebius for a very large village 4 miles (6½ km) south of Mount Tabor and near Nain, says the name survives in a village east of Nain, and notes that two tells near Nain have been suggested as the ancient site.{jEn}
"""

ga=f"""**Galatia** was a region in central Asia Minor settled by Celtic (Gaulish) invaders in the third century BC, and later the name of a large Roman province that took in Lycaonia, Pisidia and southern Phrygia; which of the two Paul meant in addressing "the congregations of Galatia" has long been disputed.{P("Galatians",1)}«mt:Acts 16:6»{iGa}{jGa}

## In the Bible

Paul writes "to the congregations of Galatia"{P("Galatians",1)} and addresses them: "O senseless Galatians."{P("Galatians",3)} He tells the Corinthians, "as I directed the congregations of Galatia, so you also are to do."{P("1 Corinthians",16)} Peter's letter is addressed "to the chosen exiles of the Dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia."{P("1 Peter",1)} Second Timothy reports of one of Paul's companions: "Crescens to Galatia."«mt:2 Timothy 4:10»

In Acts, the travelers "went through Phrygia and the Galatian country, having been hindered by the Holy Spirit from speaking the word in Asia,"«mt:Acts 16:6» and later Paul "went out, passing through the Galatian country and Phrygia in order, strengthening all the disciples."«mt:Acts 18:23» The earlier journey took Paul to Pisidian Antioch«mt:Acts 13:14» and to "the cities of Lycaonia, Lystra and Derbe."«mt:Acts 14:6»

## Galatia in the reference works

W. M. Ramsay, in the International Standard Bible Encyclopedia, says "Galatia" was used in the first century in two senses: a country in the north of the central plateau of Asia Minor, and a large Roman province that included Paphlagonia and parts of Pontus, Phrygia, Pisidia, Lycaonia and Isauria. Ramsay says the Gauls crossed from Europe in 278-277 BC at the invitation of Nikomedes of Bithynia, formed three tribes (the Tolistobogioi, Tektosages and Trokmoi) with centers at Pessinus, Ankyra and Tavia, and kept an independent state until 25 BC, when Amyntas bequeathed his kingdom to Rome. Ramsay argues that Acts uses "Galatic region" for districts of the province, not "Galatia" itself, that Paul habitually named his churches by Roman provinces (Asia, Macedonia, Achaia, Galatia), and that the letter's "Galatians" were the churches of Antioch, Iconium, Lystra and Derbe, who spoke Greek and lived under Greco-Asiatic law, rather than the Gauls of the north.{iGa}

L. F. Hartman, in the New Catholic Encyclopedia, describes the same Gaulish settlement, the 25 BC incorporation into the Roman Empire, the Roman province larger than the original region, Diocletian's division of it about AD 295, and conquest by the Seljuks in the eleventh century and the Ottoman Turks in the fourteenth. Hartman calls the biblical meaning often uncertain and still much disputed: 1 Peter 1:1 most likely names the province; Acts 16:6 and 18:23 probably refer to the southwest part of the province, and Acts has no clear reference to Paul evangelizing Galatia proper. Hartman adds that many modern scholars still hold that the "churches of Galatia" of the letter were in Galatia proper, citing as the strongest arguments the form of address "O Galatians" (Galatians 3:1) and the possibility that the "Galatian country" in Acts means Galatia proper.{jGa}
"""

go=f"""**Goshen** (Hebrew *Goshen*) was the grazing region of Egypt, east of the Nile delta, where Jacob's family settled and where the Israelites lived until the Exodus; the name is also given to a district and a town in Judah.«mt:Genesis 45:10»«mt:Exodus 9:26»{iGo}{jGo}

## In the Bible

Joseph sends word to his father that "you will dwell in the land of Goshen, and you will be near to me."«mt:Genesis 45:10» Jacob "sent Judah ahead of him to Joseph, to point the way before him to Goshen; and they came to the land of Goshen."«mt:Genesis 46:28» Joseph "went up to meet Israel his father, to Goshen."«mt:Genesis 46:29» Pharaoh agrees: "in the best of the land settle your father and your brothers — let them dwell in the land of Goshen."«mt:Genesis 47:6» "Joseph settled his father and his brothers, and gave them a holding in the land of Egypt, in the best of the land, in the land of Rameses, as Pharaoh had commanded."«mt:Genesis 47:11»

During the plagues, Jehovah says, "I will set apart the land of Goshen, where my people stand, so that no swarms shall be there,"«mt:Exodus 8:22» and of the hail: "Only in the land of Goshen, where the sons of Israel were, there was no hail."«mt:Exodus 9:26» A different Goshen appears in the conquest of the south: "Joshua struck them from Kadesh-barnea as far as Gaza, and all the land of Goshen as far as Gibeon,"«mt:Joshua 10:41» and Judah's town list includes "Goshen, and Holon, and Giloh."«mt:Joshua 15:51»

## Goshen in the reference works

C. R. Conder, in the International Standard Bible Encyclopedia, says the Septuagint reads *Gesem* and that the Hebrew form has no known meaning, with the Septuagint form perhaps meaning "cultivated" and Egyptologists proposing a link with the Egyptian *qas*, "inundated land." Conder says it is generally agreed that Goshen was the region east of the Bubastic branch of the Nile, apparently identified in the Psalms with the "field of Zoan," probably the same as the "land of Rameses"; that it covered about 900 square miles and included some of the best land in Egypt; and that the Septuagint extends it as far south as Heroopolis, so that the Wady Tumeilat, the natural route toward the Red Sea, may be included. Conder adds that the use of the name for places in Judah suggests the word is not of Egyptian origin.{iGo}

The second International Standard Bible Encyclopedia entry on the name, unsigned, lists a country called Goshen in the south of Judah, distinct from the hill country, the Negeb and the Shephelah (Joshua 10:41; 11:16) and unidentified, and a town in the southwest of the hill country of Judah (Joshua 15:51), very probably connected with it.{iGo2}

P. Artzi, in the Encyclopaedia Judaica, calls Goshen a grazing area in the northeast of lower Egypt east of the delta, whose name is currently assumed to come from a Semitic root meaning compact, solid and fertile land. Artzi notes the Bible's description of it as "the best part of the land," its other name "the land of Rameses," and its probable identity with or nearness to the "field of Zoan," and says the Septuagint's rendering as Heroonpolis (Pithom) leads most scholars to locate Goshen in the Wady Tumeilat. Artzi cites a papyrus of the end of the thirteenth century BC describing nomadic shepherds who moved from Edom past the fortress of Merneptah at Teku (the Wady Tumeilat) to the wells of Pithom as support, suggesting that Egyptian rulers allowed nomadic Semitic tribes to graze there.{jGo}
"""

ha=f"""**Havilah** (Hebrew *Chawilah*) is the name of a region rich in gold and of two men in the Table of Nations; its location is unknown and has been proposed in Arabia, Africa and elsewhere.«mt:Genesis 2:11»«mt:Genesis 10:7»«mt:Genesis 10:29»{iHa}{jHa}

## In the Bible

The river Pishon "winds through the whole land of Havilah, where there is gold,"«mt:Genesis 2:11» and "the gold of that land is good; bdellium is there, and onyx stone."«mt:Genesis 2:12» Havilah is among "the sons of Cush: Seba, Havilah, Sabtah, Raamah, and Sabteca,"«mt:Genesis 10:7» and again among Joktan's sons: "Ophir, Havilah, and Jobab — all these were sons of Joktan."«mt:Genesis 10:29» The Ishmaelites "settled from Havilah to Shur, which faces Egypt,"«mt:Genesis 25:18»{iHa} and Saul "struck Amalek from Havilah as you come to Shur, which faces Egypt."«mt:1 Samuel 15:7»

## Havilah in the reference works

A. S. Fulton, in the International Standard Bible Encyclopedia, separates a Cushite Havilah (Genesis 10:7), a Joktanite Havilah (Genesis 10:29), and the region of Genesis 2 and 25:18, rich in gold, bdellium and the "shoham-stone." Fulton says the context of Genesis 10:7 favors the Ethiopian shore, perhaps preserved in the Aualites gulf and the Abalitai near the straits of Bab-el-Mandeb or in Aualis, now Zeila in Somaliland, while the Joktanite Havilah favors Arabia; South Arabian inscriptions mention a district of Khaulan, and Strabo's Chaulotaioi and Chuwaila in Bahrein point to the Persian Gulf shore. Fulton concludes that no exact identification has yet been made.{iHa}

M. I. Gruber, in the Encyclopaedia Judaica, says the proper identification is still unknown. Gruber reports that Josephus and most Church Fathers placed Havilah in the Ganges Valley; that Y. M. Grintz identifies it with Aualis, an Abyssinian district; that Friedrich Delitzsch placed it in the Syrian Desert; that P. Haupt identified it with Arabia; that E. A. Speiser, preferring the identification of Cush with the Kassites of Mesopotamia, keeps its background in the Garden of Eden in Babylonia; and that Cassuto finds a common element in the ethnic ties of peoples on either bank of the Red Sea. Gruber notes that the Bible distinguishes the Havilah on the Ishmaelite boundary from all other places of that name by a qualifying phrase tying it to Shur near Egypt, and that the Joktanite Havilah apparently stands for a locality in South Arabia, as do Hadoram, Sheba and Ophir.{jHa}
"""

pub([("emmaus","Emmaus","The Maccabean town and the village of Luke 24",em,[]),
("en-dor","En-dor","The village of the woman Saul consulted",en,[]),
("galatia","Galatia","The Celtic region and Roman province of Paul's churches",ga,[]),
("goshen","Goshen (in Egypt)","The delta pasture land where Israel settled",go,[]),
("havilah","Havilah","The gold land watered by the Pishon",ha,[])])
