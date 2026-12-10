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
iHj=isb('H/havvoth-jair','Havvoth-jair','W. Ewing'); jHj=ej('havvoth-jair','Havvoth-Jair','M. Avi-Yonah')
iJb=isb('J/jachin-and-boaz','Jachin and Boaz','W. Shaw Caldecott'); jJb=ej('jachin-and-boaz','Jachin and Boaz','N. Shupak')
iPi=isb('P/pithom','Pithom','C. R. Conder'); iRa=isb('R/raamses-rameses','Raamses; Rameses','C. R. Conder'); jPi=ej('pithom','Pithom','A. R. Schulman'); jRa=ej('ramses','Ramses','I. Grumach')
iAd=isb('A/adramyttium','Adramyttium','E. J. Banks'); iAm=isb('A/amphipolis','Amphipolis','Marcus N. Tod')

hj=f"""**Havvoth-jair** ("the tent-villages of Jair") was a group of villages in Gilead, east of the Jordan, named for a man called Jair, and linked in Deuteronomy with the region of Argob in Bashan.«mt:Numbers 32:41»«mt:Deuteronomy 3:14»{iHj}{jHj}

## In the Bible

"Jair son of Manasseh went and captured their tent-villages, and called them Havvoth-jair."«mt:Numbers 32:41» Moses recalls that Jair "took all the region of Argob, as far as the border of the Geshurites and the Maacathites, and called Bashan by his own name, Havvoth-jair, to this day."«mt:Deuteronomy 3:14» Among the judges, "Jair the Gileadite, and he judged Israel twenty-two years",«mt:Judges 10:3» and he "had thirty sons who rode on thirty young donkeys, and they had thirty towns, which are called Havvoth-jair to this day, in the land of Gilead."«mt:Judges 10:4» In Solomon's administration, an officer in Ramoth-gilead had charge of the area, and "to him belonged the villages of Jair son of Manasseh, which are in Gilead".«mt:1 Kings 4:13»

## Havvoth-jair in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, notes that the Hebrew word for the encampments occurs only in this combination and is a legacy of the nomadic stage of Hebrew life. Ewing sees "evident confusion" in the sources, since Deuteronomy 3:13-14 identifies the region with Bashan and Argob, while 1 Kings 4:13 puts the towns of Jair in Gilead. Ewing takes the clue in Judges 10:5 that Kamon was Jair's burial place, links it with a Kamun taken by Antiochus III and with ruined places named Qamm and Qumeim west of Irbid, and concludes that Havvoth-jair should most likely be sought in north Gilead, between the Jordan valley and Jebel ez-Zumleh.{iHj}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it an area in northern Gilead, also ascribed to Bashan and Argob, part of the kingdom of Og. Avi-Yonah cites A. Bergman's view that the city of Ham was originally its center, and a nomadic people called Ya'uri known from Assyrian documents on the Euphrates from the thirteenth century BCE, some of whom scholars assume reached Gilead. Avi-Yonah takes the Hebrew word to mean villages of nomads' tent camps surrounded by loose stone walls, notes that Judges 10:3-5 and 1 Chronicles 2:22 give two different Jairs as the source of the name, and traces the later history: the area lost to Aram and annexed by Geshur, probably retaken for a short time by Jeroboam II, and finally conquered and depopulated by Tiglath-Pileser III.{jHj}

## Where the works differ

Ewing stresses the confusion between Gilead and Bashan and fixes the place by the burial site at Kamon. Avi-Yonah gives Gilead, Bashan and Argob as three descriptions of one area, names Jair son of Manasseh, Jair the Gileadite and Jair son of Segub of Judah as possible sources of the name, and adds the Ya'uri nomads as a possible background to the settlement.{iHj}{jHj}
"""

jb=f"""**Jachin and Boaz** were the two bronze pillars that stood at the porch of Solomon's temple in Jerusalem, one on the right and one on the left, each given a name.«mt:1 Kings 7:15»«mt:1 Kings 7:21»{iJb}{jJb}

## In the Bible

The craftsman's work included "the two pillars, of bronze: eighteen cubits the height of the one pillar".«mt:1 Kings 7:15» "And he raised up the pillars at the porch of the temple; and he raised up the right pillar and called its name Jachin, and he raised up the left pillar and called its name Boaz."«mt:1 Kings 7:21» The reference works add that the pillars are also described in Chronicles and in Jeremiah's account of the capture of Jerusalem, when they were broken up and their metal taken to Babylon.{iJb}{jJb}

## Jachin and Boaz in the reference works

W. Shaw Caldecott, in the International Standard Bible Encyclopedia, gives the names as "he shall establish" and "in it is strength", holds that the pillars did not support the building, so their appearance must have been moral and symbolic, and rejects W. R. Smith's view that they were altar pillars with hearths, preferring "pillars of witness" like the one between Jacob and Laban. Caldecott notes that Kings and Jeremiah give each pillar eighteen cubits and Chronicles thirty-five, and thinks it more probable that the Chronicler's number is corrupt than that the discrepancy can be reconciled; at the capture of Jerusalem they were broken up and the metal sent to Babylon, and in Ezekiel's ideal temple they are represented by wooden pillars.{iJb}

Nili Shupak, in the Encyclopaedia Judaica, writes that the form and nature of the pillars are uncertain and many proposals have been advanced. Shupak describes a stem eighteen cubits high and a capital of five cubits, decorated with lilywork, mesh-work and pomegranates under a bowl, and notes that the capital height is three cubits in 2 Kings 25, which Shupak attributes to a renovation in which the pillars were apparently recast, and which may also explain why Kings has them solid and Jeremiah hollow. For function, Shupak notes that few scholars hold that the pillars supported the portico roof and that most take them to be freestanding pillars, with suggestions that they were cosmic or life-tree symbols, cressets or incense lamps, symbols of God's dwelling, or imitations of obelisks. On the names, Shupak lists proposals that they translate foreign gods' names, are predicates of the God of Israel, come from a longer text, or are proper names of builders or royal household members.{jJb}

## Where the works differ

Both works take the pillars to have been mainly not structural supports, but each takes up a different difficulty. Caldecott addresses the eighteen cubits of Kings and Jeremiah against the thirty-five of Chronicles and judges the Chronicler's number corrupt, while Shupak addresses the capital's height (five cubits against three in 2 Kings 25) and solid against hollow casting, and explains both by a later recasting. They also differ on meaning: Caldecott prefers "pillars of witness" and treats the names as meaningful words, while Shupak presents a range of theories and finds proper names the most acceptable.{iJb}{jJb}
"""

pr=f"""**Pithom and Raamses** (Raamses is also written Rameses) were the two cities that the Israelites built for Pharaoh in Egypt; Pithom's Egyptian name is read as Pa-tum or Per Atum, and Raamses is connected with the land of Rameses where Joseph settled his family and from which Israel set out.{P("Exodus",1)}«mt:Genesis 47:11»{iPi}{iRa}{jPi}

## In the Bible

In the oppression described in Exodus, the Israelites built store-cities for Pharaoh, Pithom and Raamses.{P("Exodus",1)} Joseph settled his father and brothers "in the best of the land, in the land of Rameses, as Pharaoh had commanded."«mt:Genesis 47:11» At the Exodus "the sons of Israel journeyed from Raamses to Succoth".«mt:Exodus 12:37» Another account says, "they journeyed from Rameses in the first month, on the fifteenth day of the first month".«mt:Numbers 33:3»

## Pithom and Raamses in the reference works

C. R. Conder, in the International Standard Bible Encyclopedia, explains Pithom as the Egyptian Pa-tum, after the god Tum. Conder reports that in 1885 Naville found a Roman milestone showing that Heroopolis stood at Tell el Maskhutah in the Wady Tumeilat, with walls and texts of the worship of the god Tum, none older than Rameses II, and a statue naming a "Recorder of Pithom"; that Brugsch gave the old name of Heroopolis as Qes and linked the site with the Pa-Khetam of Rameses II; and that the Patoumos of Herodotus stood some thirty miles farther west, near Bubastis. Conder concludes that there were apparently several places of the name and that the popular argument dating the Exodus to the reign of Merneptah from Pithom's site is hazardous, and that Patoumos "may well have been the site".{iPi}

A. R. Schulman, in the Encyclopaedia Judaica, gives Per Atum as "House of the god Atum" and notes that the identification with Tell el-Maskhutah has been accepted for many years, though nothing shows that the town there was called Pithom earlier than the 22nd Dynasty. A 19th-Dynasty text, Papyrus Anastasi IV, names the "pools of Per-Atum of Merneptah which are in Tjeku", and Schulman says it may or may not refer to this city. Tell er-Ratabeh is an alternative site, and Schulman calls the most convincing view that Per means the lands under a god's temple, so that Per Atum could be Heliopolis.{jPi}

Conder's article on the second city explains the Hebrew word for the two cities as coming from a root meaning "to settle down", rendered "strong cities" in the Septuagint and "treasure cities" in the King James Version, and calls the Revised Version's "store-cities" incorrect; Schulman writes of "treasury cities". Conder gives the Egyptian as Ra-messu, "Ra created him", thinks it possible that a town bore the name "Ra created it" very early, so that the mention in Genesis 47:11 need not be an anachronism, and reports that Brugsch and Budge take the Old Testament city to be Zoan, renamed by Rameses II when making it his Delta capital, while Naville and others suppose the site has still to be found.{iRa}

## Where the works differ

On Pithom, both works begin from Tell el-Maskhutah, but Conder keeps open that Herodotus's Patoumos may be the site, while Schulman allows Tell er-Ratabeh and favors Heliopolis. Raamses is treated by Conder, who gives the Zoan identification and the unsettled alternative, and the Encyclopaedia Judaica's article on the pharaohs called Ramses, by I. Grumach, links the enlargement of Rameses II's residence at Tanis, renamed Per-Ramses, with the biblical building of Ramses and Pithom, making that king the probable pharaoh of the Exodus.{iPi}{jPi}{iRa}{jRa}
"""

ad=f"""**Adramyttium** was a port city of Mysia in the Roman province of Asia, whose ship Paul boarded at Caesarea on his way to Rome.«mt:Acts 27:2»{iAd}

## In the Bible

Luke records that "going aboard a ship of Adramyttium that was about to sail to the places along Asia, we set sail, Aristarchus, a Macedonian of Thessalonica, being with us".«mt:Acts 27:2» 

## Adramyttium in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, notes that this is the only reference to the city in the New Testament, and describes a city with a good harbor at the head of the Gulf of Adramyttium, facing the island of Lesbos, at the base of Mount Ida. Banks says that it grew to be a city of considerable importance when Pergamus became the capital of Asia, and the metropolis of the northwest part of the province, where the assizes were held, and that its coins, struck as late as the third century AD, show the worship of Castor and Pollux. Banks adds that the ancient city and harbor have disappeared, that the village of Edremid, on a hill farther inland, preserves the name, and that Pliny records a special ointment prepared there.{iAd}
"""

am=f"""**Amphipolis** was a Macedonian city on the Strymon, on the Roman road through Macedonia, through which Paul and his companions passed on the way from Philippi to Thessalonica.«mt:Acts 17:1»{iAm}

## In the Bible

Luke says that "having journeyed through Amphipolis and Apollonia, they came to Thessalonica, where there was a synagogue of the Jews."«mt:Acts 17:1»

## Amphipolis in the reference work

Marcus N. Tod, in the International Standard Bible Encyclopedia, places the town on the eastern bank of the Strymon, about three miles from its mouth, on a terraced hill with the river on three sides, with Eion as its harbor-town. Tod says its first name was Ennea Hodoi, "Nine Ways", that it guarded the main route from Thrace into Macedonia and later stood on the Via Egnatia, and that it was the center of a fertile district that also had mines of precious metals. Tod traces the Athenian colony of 437 BC, the town's fall to the Spartan Brasidas in 424, its capture by Philip of Macedon in 358 and its status as a free city and capital of Macedonia Prima after the Roman partition of 168 BC. Tod notes that Paul and Silas passed through it from Philippi to Thessalonica, with no long stay, and that the village of Neochori marks the site.{iAm}
"""
pub([("havvoth-jair","Havvoth-jair","Villages of Jair in Gilead",hj,[]),("jachin-and-boaz","Jachin and Boaz","Pillars of Solomon's temple",jb,[]),("pithom-raamses","Pithom and Raamses","Store-cities built in Egypt",pr,[]),("adramyttium","Adramyttium","Port of Paul's ship to Rome",ad,[]),("amphipolis","Amphipolis","Macedonian city on the Strymon",am,[])])
