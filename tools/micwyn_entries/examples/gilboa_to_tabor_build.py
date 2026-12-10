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
iGi=isb('G/gilboa-mount','Gilboa, Mount','W. Ewing'); jGi=ej('gilboa','Gilboa','A. J. Brawer and S. Gilboa')
iEs=isb('E/eshtaol','Eshtaol'); jEs=ej('eshtaol','Eshtaol','M. Avi-Yonah and E. Orni')
iRe=isb('R/rephidim','Rephidim','W. Ewing'); jRe=ej('rephidim','Rephidim')
iGa=isb('G/gath-hepher','Gath-hepher','W. Ewing'); jGa=ej('gath-hepher','Gath-Hepher','M. Avi-Yonah')
iTa=isb('T/tabor-mount','Tabor, Mount','W. Ewing'); jTa=ej('tabor-mount','Tabor, Mount','M. Avi-Yonah and A. J. Brawer')

gi=f"""**Mount Gilboa** is the mountain ridge on the eastern edge of the plain of Jezreel where King Saul and his sons died in battle against the Philistines, and which David cursed in his lament over them.«mt:1 Samuel 31:1»«mt:1 Samuel 31:8»{iGi}{jGi}

## In the Bible

Before the last battle, "the Philistines gathered, and came and camped at Shunem; and Saul gathered all Israel, and they camped at Gilboa."«mt:1 Samuel 28:4» The battle went against Israel: "the men of Israel fled from before the Philistines, and fell slain on Mount Gilboa."«mt:1 Samuel 31:1» Saul, refusing to be taken, "took the sword, and fell on it."«mt:1 Samuel 31:4» On the next day the Philistines "found Saul and his three sons fallen on Mount Gilboa."«mt:1 Samuel 31:8» In David's lament, "Mountains in Gilboa — let there be no dew and no rain on you, nor fields of offerings".{P("2 Samuel",1)}

## Mount Gilboa in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says that, unless "Gilboa" should be read for "Gilead" in the account of Gideon's army, the mountain is mentioned in Scripture only in connection with Saul's last conflict with the Philistines. Ewing reasons that if Zer'in is the same as Jezreel (a point on which Ewing notes that R. A. S. Macalister has cast some doubt), Saul must have occupied the slopes on the northwest side of the mountain, near "the spring that is in Jezreel",«mt:1 Samuel 29:1» and that the Philistines attacked from the plain, so that Jonathan and two other sons of Saul fell in the flight. Ewing gives the modern name as Jebel Faqu'a, says the mountain rises on the eastern edge of the plain of Esdraelon, runs from Zer'in to the southeast and sweeps south to join the Samarian uplands, and gives its highest point, Sheikh Burqan, as not more than 1,696 feet above sea level. The higher reaches are rugged and barren, Ewing says, and the lower slopes, especially to the west, are well vegetated. Ewing adds that the Kishon rises on the mountain, that 'Ain Jalud under the northern cliffs is possibly the well of Harod, and that the old name may echo in Jelbun, a village on the western slope.{iGi}

A. J. Brawer and S. Gilboa, in the Encyclopaedia Judaica, describe a ridge branching off to the northeast from the Samarian hills, an upfaulted block that drops steeply to the Beth-shean Valley in the east and the Harod Valley in the northeast and more gradually to the southern Jezreel Valley in the west, with some of the most plentiful natural springs in Israel along the fault lines at its foot. They give the ridge a length of 10½ miles (about 17 km) and the summit a height of 479 m, 1¼ miles south of a village that gave the mountain its Arabic name, Jebel Faqu'a. The entry says the ancient name is preserved in the village of Jelbun, which Eusebius mentions as Gelbous. The remainder of the Judaica entry covers the modern period: the founding of the kibbutz of En-harod at the foot of the mountain in 1921, the use of the ridge as a military position in the 1930s and in 1948, the armistice line of 1949 that gave each side part of it, the settlements established on and around it from the 1950s, and a Jewish National Fund forest of over 3,000,000 trees and a nature reserve protecting plants found only on Gilboa.{jGi}

## Heights and the old name

The two works agree on the name Jebel Faqu'a; Ewing says the old name is perhaps echoed in Jelbun, while the Judaica entry says the ancient name is preserved there; they give the height differently, Ewing putting the highest point at 1,696 feet (about 517 m) and the Judaica entry giving the summit as 479 m.{iGi}{jGi}
"""

es=f"""**Eshtaol** was a town in the Judean lowland, listed beside Zorah, between which and Eshtaol lay the place where Samson was first stirred and the tomb where he was buried; the Danites set out from Zorah and Eshtaol on their march to Laish.«mt:Joshua 15:33»«mt:Judges 13:25»«mt:Judges 16:31»«mt:Judges 18:11»{iEs}{jEs}

## In the Bible

Judah's list for the lowland includes "Eshtaol, and Zorah, and Ashnah",«mt:Joshua 15:33» and in the Danite list "the border of their inheritance was Zorah, and Eshtaol, and Ir-shemesh".«mt:Joshua 19:41» Samson was first stirred by the spirit of Jehovah "between Zorah and Eshtaol",«mt:Judges 13:25» and was buried "between Zorah and Eshtaol in the tomb of Manoah his father."«mt:Judges 16:31» Of the Danite expedition, "from Zorah and from Eshtaol, six hundred men set out, girded with weapons of war."«mt:Judges 18:11»

## Eshtaol in the reference works

The International Standard Bible Encyclopedia entry (unsigned) describes a town in the Shephelah of Judah named next to Zorah, between which and Eshtaol lay the camp of the Danites, and says it is probably represented by the modern Ashu'a, about a mile and a half east of Zorah, the modern Car'ah.{iEs}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Eshtaol a biblical town in the Judean Shephelah, in the Danite territory, usually mentioned with nearby Zorah, and says the tombs of Samson and his father Manoah lay somewhere between the two. Avi-Yonah adds that the aggadah describes the two towns as mountains facing each other, that Eusebius in the fourth century mentions a village called Eshtaol in the Eleutheropolis (Bet Guvrin) district, 10 miles (16 km) north of the city, whose location is not clear, and that the first to identify Eshtaol with a village north of Zorah and 16½ miles (27 km) west of Jerusalem was Estori in the fourteenth century.{jEs}

The Judaica entry continues, under the signature of E. Orni, with the modern settlement: a moshav named Eshtaol, founded by newcomers from Yemen at the site north of Beth-shemesh, whose settlers first worked at reclaiming the land for farming, with a Jewish National Fund tree nursery nearby and a crossroads named Samson Junction.{jEs}

## Location

The two works place the town in the Judean lowland near Zorah, but differ on its relation to the neighboring village: the International Standard Bible Encyclopedia puts Ashu'a east of Zorah, while Avi-Yonah, reporting the medieval identification, puts the village north of Zorah.{iEs}{jEs}
"""

re_=f"""**Rephidim** was a stopping place of the Israelites on the way from Egypt to Sinai, where the people found no water, Moses brought water from a rock, and Israel fought Amalek.«mt:Exodus 17:1»«mt:Exodus 17:8»«mt:Numbers 33:14»{iRe}{jRe}

## In the Bible

Israel "set out from the wilderness of Sin, by their stages," and "camped in Rephidim"; "there was no water for the people to drink."«mt:Exodus 17:1» Moses is told to strike "the rock at Horeb," and water comes out of it.«mt:Exodus 17:6» There "Amalek came and fought with Israel at Rephidim."«mt:Exodus 17:8» Afterward Moses built an altar and called its name "Jehovah is my banner".«mt:Exodus 17:15» The itinerary of Numbers places the camp after Alush: they "journeyed from Alush, and camped in Rephidim",«mt:Numbers 33:14» and they later "set out from Rephidim, and came to the wilderness of Sinai".«mt:Exodus 19:2»

## Rephidim in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, gives the Hebrew *rephidhim* the meaning "rests" and describes a station between the wilderness of Sin and the wilderness of Sinai. Ewing says that Palmer states cogent reasons for identifying Rephidim with Wady Feiran, the most fertile part of the peninsula, well watered, with a palm grove stretching for miles along the valley; that the Amalekites would naturally wish to keep such a place against an invading people; and that, if the identification is correct, Jebel Tachuneh, north of the valley, may have been the hill from which Moses, with Aaron and Hur, watched the battle.{iRe}

The Encyclopaedia Judaica entry (unsigned) says the lack of water led the people to find fault with Moses, that Moses struck a rock and water gushed forth, that the place came to be called Massah and Meribah, and that in a parallel account the place is said to be Kadesh. The entry says the defeat of the Amalekites came through the force Joshua mustered while Moses kept his hands raised, and that an altar commemorated the event. It says that no definite evidence has been put forward for the exact site, which depends on the location of Mount Sinai: most scholars who identify Sinai with Jebel Musa locate Rephidim in Wadi Feiran, while Abel proposed Wadi Rafayd or Jebel Rafayd, about 22 miles (36 km) southeast of el-Arish.{jRe}

## Identification

The Judaica entry says the site depends on where Mount Sinai is placed. Ewing argues for Wady Feiran; the Judaica entry reports that as the common view among scholars who accept Jebel Musa and adds Abel's different proposal.{iRe}{jRe}
"""

ga=f"""**Gath-hepher** was a town on the boundary of Zebulun, named in the biblical record as the birthplace of the prophet Jonah; a village with a tomb traditionally shown as his stands near the proposed site.«mt:Joshua 19:13»{iGa}{jGa}

## In the Bible

In the description of Zebulun's boundary, the border "passed along eastward, toward the sunrise, to Gath-hepher, to Eth-kazin".«mt:Joshua 19:13» Both reference works add that the book of Kings names the town as the birthplace of the prophet Jonah.

## Gath-hepher in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, gives the Hebrew *gath ha-chepher* as "winepress of the pit" and notes that the King James Version has the form Gittah-hapher in error. Ewing cites Jerome, who speaks of Geth as an inconsiderable village about 2 miles from Sepphoris on the Tiberias road, where the tomb of Jonah was shown, and Benjamin of Tudela, who places the burial "in the mountain" near Sepphoris. These indications, Ewing says, agree with the local tradition that identifies Gath-hepher with el-Meshhed, a village with ancient ruins on a height north of the road to Tiberias, about 2 miles from Nazareth.{iGa}

M. Avi-Yonah, in the Encyclopaedia Judaica, places the town between Japhia and Eth-kazin and identifies the biblical site with a tell, now called Tel Gath Hepher, near the village of Mashhad, 2½ miles (4 km) southeast of Sepphoris, where ancient pottery was found on the surface. The entry says a tomb in the village traditionally held to be Jonah's attests a local tradition already noted by Jerome in the preface to his commentary on Jonah.{jGa}

## Identification

Both works connect the town with the village of Mashhad (el-Meshhed) and the tomb of Jonah. Ewing identifies the town with the village itself, while Avi-Yonah identifies it with a tell near the village; both cite the tradition mentioned by Jerome. They measure the distance from different towns: Ewing gives about 2 miles from Nazareth, and Avi-Yonah gives 2½ miles from Sepphoris.{iGa}{jGa}
"""

ta=f"""**Mount Tabor** is the isolated, rounded mountain at the northeastern edge of the plain of Jezreel, a landmark on the boundary of the tribes and the place where Barak gathered his forces against Sisera.{P("Judges",4)}«mt:Joshua 19:22»{iTa}{jTa}

## In the Bible

Issachar's border "reached to Tabor, and Shahazimah, and Beth-shemesh".«mt:Joshua 19:22» Deborah summons Barak: "Go, draw toward Mount Tabor, and take with you ten thousand men of the sons of Naphtali and of Zebulun."{P("Judges",4)} When the moment comes, "Barak came down from Mount Tabor, with ten thousand men after him."{P("Judges",4)} Gideon asks Zebah and Zalmunna about "the men you killed at Tabor".«mt:Judges 8:18» The blessing of Moses says of the tribes that "shall call peoples to the mountain; there they shall offer sacrifices of righteousness",«mt:Deuteronomy 33:19» which both reference works consider possibly to refer to Tabor. The reference works also name the mountain in the Psalms, Hosea and Jeremiah. The traditional site of the Transfiguration is placed here by later Christian tradition; the Gospel account says only that Jesus "brought them up onto a high mountain by themselves."«mt:Matthew 17:1»

## Mount Tabor in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says the mountain can be no other than Jebel et-Tur, an isolated and shapely height at the northeast corner of the plain of Esdraelon, about 5 miles from Nazareth, and reasons that, standing on the boundary between tribes, it carried a sanctuary on its summit that made it a place of pilgrimage. Ewing says that Deborah and Barak gathered their forces on the summit and slopes and swept down to battle with Sisera. Ewing gives its height as 1,843 feet above the sea. Ewing adds that a fortress, named Atabyrion, stood there when Antiochus the Great took it in 218 BC, that Josephus built a wall round the summit, that Placidus, the Roman general, drew the defenders into the plain and defeated them, and that a tradition traceable to the fourth century places the Transfiguration on the mountain, with a succession of churches and monasteries built there. Ewing concludes from careful observation, after spending some weeks on the mountain, that the scene of the Transfiguration cannot be laid here, since the place seems to have been occupied at that time.{iTa}

M. Avi-Yonah and A. J. Brawer, in the Encyclopaedia Judaica, describe a dome-shaped mountain in the northeastern part of the Jezreel Valley, rising 563 m above sea level and about 500 m above the plain, once covered by an oak forest of which only parts remain. They say the name appears to be derived from Phoenician and recalls the Semitic god known in Greek as Zeus Atabyrios, that a cave near the top may have been the original sanctuary of this god, and that the sanctuary was revived in Israelite times, calling forth the anger of the prophet Hosea. They add that the Greek name of the mountain was Itabyrion, that it served as a Hellenistic fortress and probably the capital of Galilee, was taken by Antiochus III in 218 BC, and was fortified by Josephus in AD 66 and later captured by Vespasian. Cyril of Jerusalem, according to the entry, began the Christian tradition that located the Transfiguration on Tabor, and a basilica was built there in the Byzantine period; a Benedictine community settled there in 1100, the Arabs later built a fortress that was dismantled in 1218, and the Franciscans began to rebuild the basilica in 1873, consecrating the church in 1924, near a Greek Orthodox monastery.{jTa}

## Dates and the Transfiguration

Both works record Antiochus taking the fortress in 218 BC and a Christian tradition that places the Transfiguration here, which Ewing traces to the fourth century and the Judaica entry to Cyril of Jerusalem. The Judaica height of 563 m is about the 1,843 feet Ewing gives for the summit. They differ on the tradition: Ewing rejects the identification, while the Judaica entry reports it without judgment.{iTa}{jTa}
"""

pub([("gilboa","Mount Gilboa","The ridge where Saul and his sons fell",gi,[]),
("eshtaol","Eshtaol","The lowland town near the tomb of Samson",es,[]),
("rephidim","Rephidim","The wilderness camp of the water from the rock",re_,[]),
("gath-hepher","Gath-hepher","The Zebulun border town of the prophet Jonah",ga,[]),
("tabor","Mount Tabor","The dome of the Jezreel Valley where Barak gathered his forces",ta,[])])
