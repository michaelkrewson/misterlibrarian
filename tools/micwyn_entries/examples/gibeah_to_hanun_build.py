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

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iGi=isb('G/gibeah','Gibeah','W. Ewing'); iZo=isb('Z/zorah','Zorah','E. W. G. Masterman'); iSe=isb('S/seir','Seir','W. Ewing'); iNa=isb('N/naioth','Naioth','W. Ewing'); iHa=isb('H/hanun','Hanun','Byron H. Dement')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
jGi=ej('gibeah-geba','Gibeah, Geba','Simcha Shalom Brooks'); jSe=ej('seir-mount','Seir, Mount','Michael Avi-Yonah')

gi=f"""**Gibeah** ("hill") was a town of Benjamin a few miles north of Jerusalem, the scene of the outrage that led to war with Benjamin and later the home of Saul.«mt:Judges 19:14»{iGi}{jGi}

## In the Bible

A Levite and his concubine "passed on and went"; as evening came they were "near Gibeah, which belongs to Benjamin."«mt:Judges 19:14» They turned aside there to spend the night, and "he went in and sat down in the city square, and no one took them into the house to spend the night."«mt:Judges 19:15» After Saul was chosen, "Saul too went to his house, to Gibeah".«mt:1 Samuel 10:26» When the news of Jabesh came, "the messengers came to Gibeah of Saul".«mt:1 Samuel 11:4» Saul kept three thousand men, of whom "a thousand were with Jonathan at Gibeah of Benjamin",«mt:1 Samuel 13:2» and Samuel "went up from Gilgal to Gibeah of Benjamin."«mt:1 Samuel 13:15» The Gibeonites asked that seven of Saul's sons be hanged "to Jehovah in Gibeah of Saul",«mt:2 Samuel 21:6» and the king agreed. Rizpah kept watch over them "from the beginning of harvest until water was poured on them from the heavens".«mt:2 Samuel 21:10»

## Gibeah in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the Hebrew word means a hill, and that Geba, Gibeah and Gibeon are easily confused. Ewing separates an unidentified Gibeah in Judah (Joshua 15:57), probably southeast of Hebron, from Gibeah of Benjamin, which appears also as "Gibeah of Saul" and possibly, in the margin of one verse, "Gibeah of God". Ewing retells the story of the Levite and the Benjamites who would not give up the culprits, notes Saul's election and the summons to relieve Jabesh-gilead, and mentions its place in Isaiah's description of the Assyrian advance (Isaiah 10:29). Ewing identifies it with Tell el-Ful, an artificial mound about four miles north of Jerusalem, east of the Shechem road, where, a little way north, the road forks toward Geba and Bethel, and says Titus camped there on his way to Jerusalem. Ewing reads the "Maareh-geba" of Judges 20:33,«mt:Judges 20:33» by a slight emendation, as "from the west of Gibeah".{iGi}

Simcha Shalom Brooks, in the Encyclopaedia Judaica, calls Gibeah a central city of Benjamin and the royal capital at the time of Saul, on the main road from Judah to Mount Ephraim, and notes how easily Gibeon, Geba and Gibeah are confused, all coming from the Hebrew word for "hill". Brooks says the identification with Tell el-Ful, 3.5 miles north of the Damascus Gate, is generally accepted but still debated, and that J. M. Miller and P. M. Arnold have proposed Geba (modern Jaba) instead; Brooks rejects this because surveys found no pottery from the early period of Israelite settlement at Jaba and ample at Tell el-Ful, and holds that the name Gibeah was transferred as Geba to Jaba. Brooks describes the excavations of Albright (1922-23, 1933) and Lapp (1964), with five phases of occupation, a tower or fortress from the time of Saul, and ruins left standing until the eighth century BCE. Brooks adds that after the battle of Michmash Gibeah became Saul's capital and was renamed "Gibeah of Saul" (1 Samuel 15:34),«mt:1 Samuel 15:34» while the genealogical lists in 1 Chronicles suggest Saul's ancestral home was Gibeon.{jGi}

## Where the works differ

Both put Gibeah at Tell el-Ful. W. Ewing holds that the mound suits the data satisfactorily and reads Geba for Gibeah in Judges 20:31; the Encyclopaedia Judaica says the identification is still debated, reports the excavations, and argues that the name Gibeah passed to Jaba as Geba. Ewing also separates a second Gibeah in Judah (Joshua 15:57), which the Judaica article, in the part read here, does not take up.{iGi}{jGi}
"""

zo=f"""**Zorah** was a lowland town between the Danite and Judahite territories, the home of Samson's father and the place near which Samson was buried.«mt:Judges 13:2»«mt:Judges 16:31»{iZo}

## In the Bible

Joshua lists it in two ways: "the border of their inheritance was Zorah, and Eshtaol, and Ir-shemesh",«mt:Joshua 19:41» and, among Judah's cities, "In the lowland: Eshtaol, and Zorah, and Ashnah".«mt:Joshua 15:33» Samson's father was "a certain man of Zorah, of the clan of the Danites, whose name was Manoah",«mt:Judges 13:2» and the spirit of Jehovah began to stir Samson "between Zorah and Eshtaol."«mt:Judges 13:25» His family "buried him between Zorah and Eshtaol in the tomb of Manoah his father."«mt:Judges 16:31» The Danites sent five men "from Zorah and from Eshtaol, to spy out the land",«mt:Judges 18:2» and six hundred set out from the same two towns.«mt:Judges 18:11»

## Zorah in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, adds the later notices: Zorah is among the places Rehoboam fortified (2 Chronicles 11:10), was reinhabited by Judah after the exile (Nehemiah 11:29), and is probably the Tsarkha of the Tell el-Amarna Letters, attacked by the Khabiri. Masterman identifies it with the modern Sura, near the summit of a high hill on the north side of the Vale of Sorek, where the summit carries a shrine under a tall palm and there are old tombs, cisterns and wine presses, and from which Eshtaol, Beth-shemesh and Timnah are all visible.{iZo}
"""

se=f"""**Seir** was the mountain country east of the Arabah occupied by the descendants of Esau, and also the name of a wooded height on Judah's border.«mt:Genesis 36:8»{iSe}{jSe}

## In the Bible

Before Esau, "the Horites in their hill country of Seir"«mt:Genesis 14:6» held the land. Jacob "sent messengers ahead of him to Esau his brother, to the land of Seir, the country of Edom."«mt:Genesis 32:3» The record says, "Esau dwelt in the hill country of Seir"«mt:Genesis 36:8» and "These are the sons of Seir the Horite, the inhabitants of the land".«mt:Genesis 36:20» Another Mount Seir is named on the border of Judah: the border "turned about from Baalah westward to Mount Seir".«mt:Joshua 15:10»

## Seir in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, gives two entries. The first is the Mount and Land of Seir, the mountainous tract along the east side of the Arabah, taken by Esau's descendants from the Horites, whom Ewing calls "cave-dwellers". The second is the landmark on Judah's boundary near Kiriath-jearim and Chesalon, where the name means "shaggy" and probably denoted a wooded height, perhaps part of the range running northeast from Saris by Karyat el-Anab and Biddu to the plateau of el-Jib, where traces of an ancient forest remain.{iSe}

Michael Avi-Yonah, in the Encyclopaedia Judaica, says the name originally meant "hairy", that is, wooded, and lists three places. The first is the area inhabited by the Horites and later by the Edomites (Genesis 14:6; Deuteronomy 2:4),«mt:Deuteronomy 2:4» where a survey south of the Zered River found an Early Bronze Age population until about the twentieth century BCE and the kingdom of Edom was established about 1300 BCE; Avi-Yonah gives the modern name as Jebel, a well-watered and partly wooded region whose highest point is Jebel Harun. The second is the area on Judah's northern border between Kiriath-jearim and Chesalon (Joshua 15:10), mostly wooded until the United Monarchy. The third is an unidentified locality where Ehud escaped after killing Eglon (Judges 3:26, as Seirah).{jSe}{P("Judges",3)}

## Where the works differ

Both give the Edomite country and the wooded height on Judah's border. The International Standard Bible Encyclopedia ties "shaggy" to the Judah landmark and suggests a range near el-Jib; the Encyclopaedia Judaica gives "hairy" for the name generally, adds the archaeology of Edom, and lists a third, unidentified Seirah.{iSe}{jSe}
"""

na=f"""**Naioth** was a place in Ramah where David stayed with Samuel after escaping from Saul, and where Saul himself was seized by the prophetic spirit.«mt:1 Samuel 19:18»{iNa}

## In the Bible

David "fled and escaped, and came to Samuel at Ramah, and told him all that Saul had done to him. And he and Samuel went and stayed at Naioth."«mt:1 Samuel 19:18» Saul was told, "David is at Naioth in Ramah."«mt:1 Samuel 19:19» He went there himself, "to Naioth in Ramah; and the spirit of God came upon him also",«mt:1 Samuel 19:23» and "he also prophesied before Samuel, and fell down naked all that day and all that night. Therefore they say:"«mt:1 Samuel 19:24» "Is Saul also among the prophets?"«mt:1 Samuel 19:24»

## Naioth in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the name has often been taken to mean "houses" or "habitations", but that this cannot be justified and the exact sense is uncertain. Ewing concludes that it clearly belonged to a particular locality in Ramah and denoted a place where the prophets lived together, and notes that on approaching it Saul was overcome by the Spirit of God, giving rise to the proverb about Saul among the prophets.{iNa}
"""

ha=f"""**Hanun** was the son of Nahash, who became king of the Ammonites and whose treatment of David's envoys led to war.«mt:2 Samuel 10:1»{iHa}

## In the Bible

When the king of the Ammonites died, "Hanun his son reigned in his place."«mt:2 Samuel 10:1» David said, "I will do kindness with Hanun son of Nahash, as his father did kindness with me."«mt:2 Samuel 10:2» He sent servants to comfort him. The princes of Ammon told Hanun that David had sent them to search the city and overturn it,«mt:2 Samuel 10:3» and "Hanun took David's servants, and shaved off half of their beards, and cut off their garments in the middle, to their buttocks; and sent them away."«mt:2 Samuel 10:4» David told the men to "Stay at Jericho until your beards grow, and then return."«mt:2 Samuel 10:5»

## Hanun in the reference work

Byron H. Dement, in the International Standard Bible Encyclopedia, gives the name as meaning "favored" or "pitied", and says that David's sympathetic message was misinterpreted and the messengers dishonored. Dement adds that David waged war against Hanun for the indignity, which caused the Ammonites to lose their independence (1 Chronicles 19:1 ff). Dement lists two other men of the name, a son of Zalaph and an inhabitant of Zanoah, who helped repair the wall of Jerusalem (Nehemiah 3:30, 3:13).{iHa}
"""
pub([("gibeah","Gibeah","Hill town of Benjamin and home of Saul",gi,[]),("zorah","Zorah","Home town of Samson's father",zo,[]),("seir","Seir","Mountain country of Edom",se,[]),("naioth","Naioth","Place of the prophets in Ramah",na,[]),("hanun","Hanun","King of the Ammonites",ha,[])])
