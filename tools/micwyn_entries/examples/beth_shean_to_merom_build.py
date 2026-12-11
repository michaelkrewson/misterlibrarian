# -*- coding: utf-8 -*-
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
jCa=ej('kefar-kanna','Kefar Kanna','Michael Avi-Yonah')
iBs=isb('B/beth-shean-beth-shan','Beth-shean; Beth-shan','W. Ewing'); iCa=isb('C/cana-of-galilee','Cana, of Galilee','W. Ewing'); iGe=isb('G/gennesaret-land-of','Gennesaret, Land of','W. Ewing'); iMa=isb('M/maon-maonites','Maon; Maonites','W. Ewing'); iMe=isb('M/merom-waters-of','Merom, Waters of','George Frederick Wright')

bs=f"""**Beth-shean** (also Beth-shan) was a city at the point where the Vale of Jezreel descends to the Jordan valley, in Issachar's territory but assigned to Manasseh.«mt:Joshua 17:11»{iBs}

## In the Bible

"Manasseh had, within Issachar and Asher, Beth-shean and its towns".«mt:Joshua 17:11» Yet "Manasseh did not drive out Beth-shean and its daughter-towns".{P("Judges",1)} After Gilboa, David took the bones of Saul and Jonathan from the citizens of Jabesh-gilead, who had stolen them from "the broad place of Beth-shan, where the Philistines had hanged them".«mt:2 Samuel 21:12»

## Beth-shean in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the Canaanites were put to taskwork when Israel was strong, that they were doubtless in league with the Philistines who exposed Saul's body on the city wall, and that the name also applied to the surrounding district (1 Kings 4:12). Ewing adds that the Greeks called it Scythopolis, perhaps from a Scythian invasion, that Tryphon failed there in his first attempt on Jonathan the Maccabee, that it fell to John Hyrcanus, was taken from the Jews by Pompey, rebuilt by Gabinius and joined the league of the ten cities, and that Josephus and the Mishna speak ill of its idolatry. Ewing places it at modern Beisan, in the throat of the Vale of Jezreel, with the ruins on the plain and a great mound where the citadel probably stood.{iBs}
"""

ca=f"""**Cana of Galilee** was the Galilean village where Jesus performed the first of his signs, at a wedding.«mt:John 2:1»{iCa}

## In the Bible

John writes that "on the third day there was a wedding at Cana of Galilee".«mt:John 2:1» Of the sign, "This, the beginning of the signs, Jesus did at Cana of Galilee, and revealed his glory".«mt:John 2:11» Jesus "came again to Cana of Galilee, where he had made the water wine."«mt:John 4:46» Nathanael was "from Cana of Galilee".«mt:John 21:2»

## Cana of Galilee in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the Gospel notices show only that Cana lay in the uplands west of the lake, and that the name probably transliterates a Hebrew word for a place of reeds. Ewing sets out three candidates: Khirbet Qana, a ruined site with rock-hewn tombs, cisterns and a pool on the northern edge of the plain of Asochis, near marshes where reeds still grow; Kefr Kennah, nearly four miles from Nazareth, which the Greek and Latin churches accept and where stone jars and a house of Nathanael are shown, though the name change is hard and no reeds grow near; and Conder's Ain Kana, near Nazareth. Ewing notes that the Onomasticon puts Cana in Asher toward Great Sidon, that medieval pilgrims were divided, and that the Crusaders adopted Khirbet Qana, and concludes that, while no absolute decision is possible, the evidence points to Khirbet Qana.{iCa}

## Where the works differ

The Encyclopaedia Judaica (Michael Avi-Yonah), in its article on Kefar Kanna, describes the village four miles northeast of Nazareth on the Nazareth-Tiberias road, the site that has been identified since Byzantine times with the Cana of the Gospels. It reports a mosaic inscription showing that the village church stands on the ruins of a Byzantine synagogue, that Quaresmius firmly established the identification in the seventeenth century, and that a recent proposal equates the village with Josephus's Garis. The International Standard Bible Encyclopedia (Ewing) describes the same village as a candidate and, unlike the Judaica article, prefers Khirbet Qana.{iCa}{jCa}
"""

ge=f"""**Gennesaret** was the fertile plain on the northwest shore of the Sea of Galilee, where Jesus and his disciples landed.«mt:Matthew 14:34»{iGe}

## In the Bible

Matthew writes that when they had crossed over, "they came to the land, to Gennesaret."«mt:Matthew 14:34» Mark writes that "they came to land at Gennesaret and moored the boat."«mt:Mark 6:53»

## Gennesaret in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, derives the name from the Hebrew word for garden, possibly princely gardens, and describes a plain now called el-Ghuweir, curving over three miles from el-Mejdel in the south to Khan Minyeh in the north, about a mile wide, with deep, rich loam watered by wadis and springs. Ewing reports Josephus's praise of its fruitfulness, with walnut, palm, olive and fig flourishing together and grapes and figs for ten months of the year, and the rabbis' rule that its fruits were not allowed in Jerusalem at the feasts. Ewing adds that centuries of neglect left it overgrown with thorns and thistles, until purchases in Ewing's day by German Catholics and Jews cleared almost all of it.{iGe}
"""

ma=f"""**Maon** was a town in the hill country of Judah, near Carmel, in whose wilderness David hid from Saul.«mt:Joshua 15:55»{iMa}

## In the Bible

Judah's list reads "Maon, Carmel, and Ziph, and Juttah".«mt:Joshua 15:55» Nabal's home was there: "there was a man in Maon, and his business was in Carmel".«mt:1 Samuel 25:2» David "stayed in the wilderness of Maon."«mt:1 Samuel 23:25» Maon is also named among Israel's oppressors: "The Sidonians too, and Amalek, and Maon, oppressed you".«mt:Judges 10:12»

## Maon in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says that the genealogy of 1 Chronicles 2:44-45 makes Maon a son of Shammai and father of Beth-zur, evidently meaning that Shammai founded the town, and identifies the site with Tell Main, about a mile south of el-Karmil, which suits the narratives, since the surrounding wilderness is still wide pasture for flocks. Ewing treats the Maonites of Judges 10:12 as the Meunim of 1 Chronicles 4:41, an Edomite tribe of Mount Seir that is also met in the wars of Jehoshaphat and Uzziah, and connects them with Ma'an, southeast of Petra. Ewing adds that Meunim appear among those who returned from exile (Ezra 2:50), perhaps as descendants of captives set to menial temple tasks.{iMa}
"""

me=f"""**Merom**, in the phrase "the waters of Merom", was the scene of Joshua's victory over the northern coalition.«mt:Joshua 11:7»{iMe}

## In the Bible

The kings "came and camped together at the waters of Merom, to fight against Israel."«mt:Joshua 11:5» Then "Joshua came, and all the people of war with him, against them, at the waters of Merom, suddenly, and fell upon them."«mt:Joshua 11:7»

## Merom in the reference work

George Frederick Wright, in the International Standard Bible Encyclopedia, says the waters of Merom are commonly identified with Lake Huleh, but with doubtful propriety. Wright gives the reasons: Josephus puts the allies' camp at Beroth in upper Galilee, the pursuit ran west to Sidon and Hazor, the confederates' names are places of lower Galilee and the coastal plain, and chariots would hardly be brought into the narrow, swampy plain of Huleh; Wright adds that a lake would be called a sea, not waters, of Merom. Wright reports Conder's suggestion, which Wright finds well reasoned, of the perennial stream Wady el-Melek, near Semunieh, five miles west of Nazareth.{iMe}
"""
pub([("beth-shean","Beth-shean","City at the mouth of the Vale of Jezreel",bs,[]),("cana","Cana of Galilee","Village of the first sign",ca,[]),("gennesaret","Gennesaret","Fertile plain on the Sea of Galilee",ge,[]),("maon","Maon","Judahite town and wilderness near Carmel",ma,[]),("merom","Waters of Merom","Site of Joshua's victory over the northern kings",me,[])])
