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
jTe=ej('chebar','Chebar','Shalom M. Paul')
iGe=isb('G/gebal','Gebal','H. Porter'); iTH=isb('T/timnath-heres','Timnath-heres','W. Ewing'); iTi=isb('T/timnath-serah','Timnath-serah','W. Ewing'); iJe=isb('J/jeshimon','Jeshimon','E. W. G. Masterman'); iTe=isb('T/tel-abib','Tel-abib','T. G. Pinches'); iSe=isb('S/secu','Secu','W. Ewing')

ge=f"""**Gebal** (Greek Byblos) was an ancient Phoenician seaport on the Lebanon coast, whose people, the Gebalites, worked on Solomon's temple.«mt:1 Kings 5:18»{iGe}

## In the Bible

Joshua's list of the land still unconquered includes "the land of the Gebalites, and all Lebanon".«mt:Joshua 13:5» "Solomon's builders and Hiram's builders and the Gebalites cut them".«mt:1 Kings 5:18» Ezekiel says of Tyre, "The elders of Gebal and her wise men were in you, repairing your damage".«mt:Ezekiel 27:9»

## Gebal in the reference work

H. Porter, in the International Standard Bible Encyclopedia, places Gebal on a bluff of the Lebanon foothills overlooking the Mediterranean, about four miles north of the river Adonis, with a small but good harbor. Porter says the ancients held it a holy city, that Philo mentions the tradition that Kronos founded it, and that it was sacred to Beltis and later to Adonis. Porter notes it was the center of a coastal district some sixty or seventy miles long, and that in the Tell el-Amarna letters of the fourteenth century BC over sixty letters from its governor Ribaddi describe the city's attackers and his expulsion. Porter adds that its kings are named in Assyrian records, one paying tribute to Ashurnazir-pal and another to Sennacherib, and that the city submitted to Alexander without opposition and supplied a fleet for the siege of Tyre. Porter also lists a second Gebal, a hilly district southeast of the Dead Sea named in Psalm 83:7 among the peoples allied against Israel, which Josephus calls Gebalitis and which includes Shobek and Tolfieh.{iGe}
"""

ti=f"""**Timnath-serah** was the town in the hill country of Ephraim that Joshua asked for as his inheritance and where he was buried.«mt:Joshua 19:50»{iTi}

## In the Bible

The text says that "by the mouth of Jehovah they gave him the city that he asked for, Timnath-serah in the hill country of Ephraim".«mt:Joshua 19:50» At his death, "they buried him in the border of his inheritance at Timnath-serah, which is in the hill country of Ephraim, north of the mountain of Gaash."«mt:Joshua 24:30» In Judges the burial is "at Timnath-heres in the hill country of Ephraim, north of Mount Gaash."{P("Judges",2)}

## Timnath-serah in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the mountain of Gaash cannot be identified, notes that Josephus has Joshua buried at Thamna, and that Eusebius placed Joshua's tomb on the road from Diospolis (Lydda) to Jerusalem. Ewing takes the site to be Tibneh, in the uplands twelve miles northeast of Lydda, where rock-hewn tombs lie south of the village, the largest with fourteen loculi, beside a giant oak, with Kefr Ishua, village of Joshua, three miles to the east, and says this identification is now generally accepted. Ewing adds that Samaritan tradition points instead to Kefr Charis, nine miles south of Nablus, with two shrines, one named for a prophet of division or portion and the other identified with Caleb. Ewing observes elsewhere that Serah simply reverses the letters of Heres and that Jews and Samaritans hold Heres to be the original.{iTH}{iTi}
"""

je=f"""**Jeshimon** ("the wasteland") is the dry, desolate country north of the Dead Sea seen from Pisgah and Peor, and a stretch of desert near which David hid from Saul.«mt:Numbers 23:28»{iJe}

## In the Bible

Israel's route came to "the valley that is in the field of Moab, at the top of Pisgah, which looks down over the wasteland."«mt:Numbers 21:20» Balaam is taken "to the top of Peor, that looks out over the face of the Jeshimon."«mt:Numbers 23:28» When Saul pursued David, "David and his men were in the wilderness of Maon, in the Arabah, south of the Jeshimon."«mt:1 Samuel 23:24» Saul "camped on the hill of Hachilah, which faces the Jeshimon, by the road."«mt:1 Samuel 26:3»

## Jeshimon in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, holds that two districts are meant: the bare, salt-saturated land on each side of the Jordan north of the Dead Sea, seen from Pisgah, and the waterless plateau of chalky hills west of the cliffs along the western shore, where the hill of Hachilah stood on its edge and the Arabah lay to its south. Masterman notes that the word is also a common noun for the desert of Sinai, and that, though it appears in poetry beside the word for wilderness, it means a more hopeless place, since animals can be pastured in a wilderness but a yeshimon is a desolate waste.{iJe}
"""

te=f"""**Tel-abib** was the settlement of Judean exiles by the river Chebar where Ezekiel came and sat among them.«mt:Ezekiel 3:15»{iTe}

## In the Bible

Ezekiel writes, "I came to the exiles at Tel-abib, who were dwelling by the river Chebar".«mt:Ezekiel 3:15» He adds that he sat there among them seven days, stunned.«mt:Ezekiel 3:15»

## Tel-abib in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, gives the Hebrew name as hill of barley-ears and mentions Delitzsch's suggestion that it stands for a Babylonian Mound of the Flood, which Pinches calls uncertain, since the captives themselves, if they named it, would more likely have used Hebrew. Pinches says that if the Chebar is the canal Kabari, as Hilprecht proposed, Tel-abib lay near Niffer, the city identified with Calneh of Genesis 10:10, where a tablet shows grain being shipped by boat in the twenty-first year of Artaxerxes I, so that the waterway was probably a good trading center.{iTe}

## Where the works differ

The Encyclopaedia Judaica (Paul), in its article on Chebar, describes the river as a canal in Mesopotamia whose Akkadian name means the very thick, or wide, canal, perhaps the same as the Euphrates canal of Nippur, and places the colony of Ezekiel's fellow exiles in the village of Tel-abib near its banks. Shalom M. Paul concludes that the canal is most likely the modern silted-up Shatt el-Nil, which almost divides Nippur. Pinches, who calls the settlement's site only a place near Niffer, does not name that channel.{iTe}{jTe}
"""

se=f"""**Secu** was a place with a great cistern on the road between Gibeah and Ramah, where Saul inquired after Samuel and David.«mt:1 Samuel 19:22»{iSe}

## In the Bible

Saul "came to the great cistern that is in Secu";«mt:1 Samuel 19:22» there he asked where Samuel and David were, and was told they were at Naioth in Ramah.«mt:1 Samuel 19:22»

## Secu in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says that the name occurs only in this passage, that Secu evidently lay between Saul's residence at Gibeah and Ramah, and that no sure conclusion about its site is possible. Ewing mentions Conder's identification with Khirbet Suweikeh, south of Bireh, and also the reading of the Septuagint's Codex Vaticanus, a cistern of the threshing-floor on the bare hill, which Ewing thinks might have been a place within Ramah itself, since threshing-floors stood on high ground and often fed rainwater to cisterns.{iSe}
"""
pub([("gebal","Gebal","Phoenician seaport of Byblos",ge,[]),("timnath-serah","Timnath-serah","Joshua's town and burial place",ti,[]),("jeshimon","Jeshimon","The wasteland by the Dead Sea",je,[]),("tel-abib","Tel-abib","Exiles' settlement by the Chebar",te,[]),("secu","Secu","Place of the great cistern near Ramah",se,[])])
