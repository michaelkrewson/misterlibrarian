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
jZe=ej('zebah-and-zalmunna','Zebah and Zalmunna','Gershon Bacon')
iSo=isb('S/socoh-soco','Socoh; Soco','E. W. G. Masterman'); iZe=isb('Z/zebah-and-zalmunna','Zebah and Zalmunna','David Francis Roberts'); iZo=isb('Z/zophim-the-field-of','Zophim, the Field of'); iPh=isb('P/philadelphia','Philadelphia','E. J. Banks'); iHe=isb('H/hereth-the-forest-of','Hereth, the Forest of','E. W. G. Masterman')

so=f"""**Socoh** was a town in the lowland of Judah, beside Azekah, where the Philistines gathered before Goliath's challenge; another Socoh lay in the south of Judah.«mt:Joshua 15:35»{iSo}

## In the Bible

The lowland list reads "Jarmuth, and Adullam, Socoh, and Azekah".«mt:Joshua 15:35» The Philistines "were gathered at Socoh, which belongs to Judah", and encamped between Socoh and Azekah.«mt:1 Samuel 17:1» One of Solomon's officers had a district in which "to him belonged Socoh and all the land of Hepher".«mt:1 Kings 4:10»

## Socoh in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the name as meaning branches and describes the lowland Socoh as a city of the Shephelah that Rehoboam fortified (2 Chronicles 11:7) and the Philistines captured in the days of Ahaz (2 Chronicles 28:18). Masterman identifies it with Khirbet esh Shuweikeh, a hilltop with clear traces of walls on the south side of the Vale of Elah, steep on three sides, with a spring in the valley below, and says Jerome knew the site. Masterman lists a second Socoh in southern Judah, with Shamir and Jattir (Joshua 15:48), at another Khirbet Shuweikeh ten miles southwest of Hebron, and notes Cheyne's doubtful placing there of the Socoh of 1 Kings 4:10.{iSo}
"""

ze=f"""**Zebah and Zalmunna** were the two kings of Midian whom Gideon pursued beyond the Jordan and killed.«mt:Judges 8:5»{iZe}

## In the Bible

Gideon asks the men of Succoth for bread, saying, "I am pursuing Zebah and Zalmunna, the kings of Midian."«mt:Judges 8:5» "Zebah and Zalmunna fled, and he pursued them and took the two kings of Midian, Zebah and Zalmunna, and threw the whole army into panic."«mt:Judges 8:12» In the end, "Gideon rose and killed Zebah and Zalmunna".«mt:Judges 8:21»

## Zebah and Zalmunna in the reference work

David Francis Roberts, in the International Standard Bible Encyclopedia, gives the names as meaning victim and protection refused, and reports Moore's view that Zalmunna is probably a genuine Midianite name and Noldeke's conjecture that it contains the name of a deity. Roberts reads Judges 8:4-21 as a daring raid with three hundred men: the refusal of food by Succoth and Penuel, the surprise of the Midianites at Karkor, the capture of the two chiefs, vengeance on the two towns, and the killing of the chiefs to avenge Gideon's kin slain at Ophrah, after Gideon's eldest son, apparently a boy, hesitated to do it. Roberts adds that the narrative is a characteristic picture of early Hebrew life, in which avenging the dead was a sacred duty.{iZe}

## Where the works differ

The Encyclopaedia Judaica also reads the pursuit as Gideon's personal quest for blood revenge, undertaken without the tribes' support, and names the hesitating son as Jether and, citing Rashi, says the youth was too frightened to draw his sword. The Judaica adds that the two kings asked Gideon to kill them himself, so that they would die at the hands of a kingly person like themselves, and reports Kaufmann's view that Gideon had only heard his brothers were captured and learned of their deaths from the kings' answer. Roberts instead sets the story among the early Hebrew texts that show vengeance as a sacred duty and discusses how the verses of Judges 8 are connected.{iZe}{jZe}
"""

zo=f"""**The Field of Zophim** was one of the heights to which Balak led Balaam.«mt:Numbers 23:14»{iZo}

## In the Bible

Balak "took him to the Field of Zophim, to the top of Pisgah, and built seven altars, and offered up a bull and a ram on each altar."«mt:Numbers 23:14»

## Field of Zophim in the reference work

The International Standard Bible Encyclopedia describes the place as on the top of Pisgah, whence only part of the host of Israel could be seen, and suggests that the name may simply mean the field of watchers. It notes Conder's remark that the name Tal'at es-Sufa belongs to an ascent leading to the ridge of Neba from the north, perhaps a survival of the old name.{iZo}
"""

ph=f"""**Philadelphia** was a city of Asia Minor, one of the seven churches addressed in Revelation.«mt:Revelation 3:7»{iPh}

## In the Bible

The message is addressed "to the angel of the congregation in Philadelphia", and describes its sender as "the Holy One, the True One, the one who has the key of David, who opens and no one will shut, and shuts and no one opens".«mt:Revelation 3:7»

## Philadelphia in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, places Philadelphia on a terrace 650 feet above the sea on the Cogamus River, 105 miles from Smyrna, beside volcanic cliffs and very fertile land that produced a wine praised by Virgil. Banks says it was founded after 189 BC on a highway to the interior and named in honor of Attalus II's loyalty to his brother Eumenes II, that it also bore the names Neo-kaisaria and Flavia and the title Little Athens, and that it became an important trading center with a Jewish synagogue and a bishop. Banks adds that an earthquake destroyed it under Tiberius, that it was quickly rebuilt, that the Seljuk Turks besieged it in 1306 and 1324, and that it kept its independence until after 1390 and that in his day Ala-shehir, as it is now called, was still a Christian town.{iPh}
"""

he=f"""**Hereth** was the forest in Judah to which David went when the prophet Gad told him to leave his stronghold.«mt:1 Samuel 22:5»{iHe}

## In the Bible

"David went, and came to the forest of Hereth."«mt:1 Samuel 22:5»

## Hereth in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, notes that Gad told David to leave Mizpah of Moab for the land of Judah, that the Septuagint has a city where the Hebrew has a forest, and that Horesh has been suggested as another reading. Masterman proposes the village of Kharas, on an ancient high road three miles southeast of Aid el-ma, which probably represents Adullam, as a place that may answer to it.{iHe}
"""
pub([("socoh","Socoh","Lowland town beside Azekah",so,[]),("zebah","Zebah and Zalmunna","The two kings of Midian pursued by Gideon",ze,[]),("zophim","Field of Zophim","Lookout on Pisgah where Balak took Balaam",zo,[]),("philadelphia-asia","Philadelphia (Asia Minor)","Church city of Asia Minor",ph,[]),("hereth","Hereth","Forest where David went from his stronghold",he,[])])
