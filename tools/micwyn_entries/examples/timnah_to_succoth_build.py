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
iTi=isb('T/timnah','Timnah','E. W. G. Masterman'); jTi=ej('timnah','Timnah','M. Avi-Yonah')
iRa=isb('R/rabbah','Rabbah','W. Ewing'); jRa=ej('rabbah','Rabbah','M. Avi-Yonah'); jRb=ej('rabbath-ammon','Rabbath-Ammon','M. Avi-Yonah and S. Gibson')
iPe=isb('P/peniel','Peniel','W. Ewing'); jPe=ej('penuel','Penuel','M. Avi-Yonah')
iOp=isb('O/ophrah','Ophrah','W. Ewing'); jOp=ej('ophrah','Ophrah','M. Avi-Yonah')
iS1=isb('S/succoth-%281%29','Succoth (1)','W. Ewing'); iS2=isb('S/succoth-%282%29','Succoth (2)','C. R. Conder'); jSu=ej('succoth','Succoth','M. Avi-Yonah')

ti=f"""**Timnah** (Hebrew *Timnah*) is the name of several places in Judah, Dan and Edom, the best known being a town on the border of Judah and Dan in the Sorek Valley, where Samson found a Philistine wife; it is debated whether it or another Timnah was the town of Judah's sheepshearing and Tamar.«mt:Genesis 38:12»«mt:Judges 14:1»{iTi}{jTi}

## In the Bible

"Judah was comforted, and he went up to his sheepshearers — he and his friend Hirah the Adullamite — to Timnah."«mt:Genesis 38:12» Tamar was told, "your father-in-law is going up to Timnah to shear his sheep,"«mt:Genesis 38:13» and she sat "at the entrance of Enaim, which is on the way to Timnah."«mt:Genesis 38:14» Judah's northern border "went down to Beth-shemesh, and passed along by Timnah,"«mt:Joshua 15:10» and Dan's list includes "Elon, and Timnah, and Ekron."«mt:Joshua 19:43» Another Timnah appears in Judah's hill-country list: "Kain, Gibeah, and Timnah."«mt:Joshua 15:57»

"Samson went down to Timnah, and he saw a woman in Timnah, of the daughters of the Philistines."«mt:Judges 14:1» He told his parents, "I have seen a woman in Timnah,"«mt:Judges 14:2» and on the way to the vineyards of Timnah met a young lion.«mt:Judges 14:5» The Philistines later spoke of "Samson, the son-in-law of the Timnite."«mt:Judges 15:6» Second Chronicles 28:18 names Timnah in connection with Ahaz's reign and the Philistines; the two reference works below read the verse in opposite directions.{iTi}{jTi}

## Timnah in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, distinguishes four places. (1) A town in the southern hill country of Judah (Joshua 15:57), where Conder's proposed Tibna, 8 miles west of Bethlehem, seems too far north; Masterman says it is possible this is the Timnah of Genesis 38. (2) A town on Judah's northern border between Beth-shemesh and Ekron, probably the Timnah Judah visited and certainly the scene of Samson's adventures; Masterman notes it was clearly Philistine in Judges 14 though reckoned to Dan in Joshua 19:43, probably changed hands several times on the frontier, was captured from the Philistines by Ahaz according to 2 Chronicles 28:18, and, from Assyrian evidence, was taken by Sennacherib (as a Tamna) before he besieged Ekron. The site is, in Masterman's words, "undoubted": the deserted ruin Tibneh on the southern slopes of the Wady es Surar (Valley of Sorek), about 2 miles west of Beth-shemesh. (3) A probable Timna in Edom. (4) The "Thamnatha" of 1 Maccabees 9:50, probably another Timnah, probably the extensive ruin Tibneh 10 miles northwest of Bethel.{iTi}

M. Avi-Yonah, in the Encyclopaedia Judaica, lists three. Avi-Yonah writes that the Danite Timnah apparently belonged to the Philistines in Samson's day and probably became Israelite in David's time, as shown by its place among the cities the Philistines seized in the time of Ahaz (2 Chronicles 28:18); that Sennacherib conquered it after the battle of Eltekeh in 701 BC; and that it is now identified with a mound in the Sorek Valley west of Beth-shemesh with traces of pottery and fortifications, though Eusebius mistakenly confused it with the second. The second is a Judean city fortified by Bacchides (1 Maccabees 9:50), which may be the Timnah of Genesis 38, though some locate that event at the first; Avi-Yonah identifies it with a ruin near Beit Nattif. The third is an unidentified city in the southeastern hill country of Judah (Joshua 15:57).{jTi}
"""

ra=f"""**Rabbah** (Hebrew *Rabbah*) most often denotes Rabbah of the Ammonites, the royal city of Ammon, the modern Amman, which David's army besieged; the name also belongs to a town in Judah and to a town in Moab.«mt:2 Samuel 12:26»«mt:Deuteronomy 3:11»{iRa}{jRa}

## In the Bible

The bed of Og king of Bashan is placed in Rabbah: "Is it not in Rabbah of the sons of Ammon?"«mt:Deuteronomy 3:11» Gad's border ran "as far as Aroer that is before Rabbah."«mt:Joshua 13:25» In David's wars, "David sent Joab and his servants with him and all Israel; and they ruined the sons of Ammon, and laid siege to Rabbah. And David was dwelling in Jerusalem."«mt:2 Samuel 11:1» During the siege, when the men of the city came out and fought with Joab, "Uriah the Hittite also died."«mt:2 Samuel 11:17» Joab "fought against Rabbah of the sons of Ammon, and took the royal city,"«mt:2 Samuel 12:26» sent word, "I have also taken the city of waters,"«mt:2 Samuel 12:27» and summoned David to complete the capture: "David gathered all the people, and went to Rabbah, and fought against it, and took it."«mt:2 Samuel 12:29»

Later prophecy names the city. Ezekiel pictures a way set "for the sword to come to Rabbah of the sons of Ammon, and to Judah in fortified Jerusalem,"«mt:Ezekiel 21:20» and the same prophet says, "I will make Rabbah a dwelling for camels."«mt:Ezekiel 25:5» Amos says, "I will kindle a fire in the wall of Rabbah."{P("Amos",1)} W. Ewing also cites Jeremiah 49:2-3 as an oracle against it, and the Encyclopaedia Judaica names Amos, Jeremiah and Ezekiel as denouncing the city.{iRa}{jRb}

## Rabbah in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, calls Rabbah the only Ammonite city named in Scripture, and so probably the most important, lying east of Gad's territory. Ewing tells the war with Hanun and his Aramean allies, Joab's capture of the "city of waters" (perhaps a seizure of the water supply) and David's taking of the crown of the Ammonite god Melcom, and says the prophets' oracles make Rabbah stand for the whole people. Ewing adds that Ptolemy Philadelphus (285-247 BC) captured it and called it Philadelphia, that it joined the league of ten cities, that Antiochus the Great took it by treachery, that in the fourth century AD it ranked with Bostra and Gerasa among the great fortified cities of Coele-Syria, and that Abulfeda says it lay in ruins at the Muslim conquest. Ewing identifies it with 'Amman, about 14 miles northeast of Heshbon, on the northern bank of the Wady 'Amman, a tributary of the upper Jabbok, noting that the ancient city may have stood on the citadel hill, that it is impossible to say that anything Ammonite is now above ground, and, quoting Conder, that the visible remains are mostly Roman, with later churches and Muslim buildings. Ewing also lists a second Rabbah, an unidentified city of Judah named with Kiriath-jearim (Joshua 15:60).{iRa}

M. Avi-Yonah, in the Encyclopaedia Judaica, lists three under "Rabbah": Rabbath-Ammon, treated under its own heading; a town of Judah in the hill country with Kiriath-jearim, probably the "Rbt" near Gezer in Thutmose III's list, possibly mentioned in a cuneiform letter from Taanach, and, in two el-Amarna letters, the Rubutu captured by Milkilu of Gezer and Shuwardata; it appears last in Shishak's list after Gezer and before Aijalon; and Rabbath-Moab, now Khirbat al-Rabba, 14 miles (about 22 km) south of the Arnon. For Moab's Rabbah, Avi-Yonah says Alexander Yannai conquered it and Hyrcanus II restored it to the Nabateans, that Eusebius called it Areopolis, that it was a district capital in one of the Babatha letters, that a synagogue there was destroyed in the fifth century by the monk Bar-Sauma, and that in 1321 it was a village in the district of Karak.{jRa}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica entry "Rabbath-Ammon," describe the Ammonite capital as occupied from the Chalcolithic period to the end of the Early Bronze Age (about 2200 BC) around a sacred rock on the acropolis, then resettled with the rise of the Ammonite kingdom, whose strong fortifications kept the Israelites from taking it (Joshua 13:25). They read Joab's "royal city" and "city of waters" as probably the acropolis and the water installations in the valley below, and say Shobi son of Nahash of Rabbath-Ammon helped David when he fled before Absalom (2 Samuel 17:27-29). They report that tombs and temples with figurines and seals inscribed in Ammonite have been found, the main temple over the sacred rock; that in the Hellenistic period it was called Philadelphia in honor of Ptolemy II and his wife Arsinoe; that Antiochus III took it in 218 BC by a stratagem; and that it successfully resisted Alexander Yannai, became a city of the Decapolis, and fell to the Arabs in 635.{jRb}
"""

pe=f"""**Penuel** (also Peniel; "face of God" in the International Standard Bible Encyclopedia) was a place by the Jabbok where Jacob wrestled, later a town that refused Gideon food and was built or fortified by Jeroboam.«mt:Genesis 32:30»«mt:Judges 8:8»«mt:1 Kings 12:25»{iPe}{jPe}

## In the Bible

Jacob "named the place Peniel,"«mt:Genesis 32:30» and gave as the reason: "I have seen God face to face, and my life was delivered."«mt:Genesis 32:30» The next verse says that "the sun rose upon him as he passed Penuel, and he was limping on his thigh."«mt:Genesis 32:31»

In Gideon's pursuit of the Midianites, "he went up from there to Penuel and spoke to them in the same way; and the men of Penuel answered him as the men of Succoth had answered."«mt:Judges 8:8» He promised, "When I come back in peace, I will break down this tower,"«mt:Judges 8:9» and on his return "he broke down the tower of Penuel and killed the men of the city."«mt:Judges 8:17»{iPe}{jPe} Later, "Jeroboam built Shechem in the hill country of Ephraim and lived in it; and he went out from there and built Penuel."«mt:1 Kings 12:25»

## Penuel in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says that Genesis 32:30 gives the form Peniel and that the place was a height evidently close by the stream; some have thought it a prominent cliff resembling a human face, like one south of Tripoli that Strabo calls "face of God." Ewing notes that a city with a strong tower later stood there, in the line of Gideon's pursuit and near Succoth, and was one of the towns built or fortified by Jeroboam (1 Kings 12:25). Ewing reports Merrill's identification with Telul edh-Dhahab, two ruined hills south of the Jabbok about 10 miles east of the Jordan, sees a difficulty that seems fatal to this, since the banks of the Jabbok there are precipitous and impassable, mentions Conder's suggestion of Jebel 'Osha, and concludes that no certainty is yet possible.{iPe}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Penuel a fortified city near the ford of the Jabbok, and notes that Shishak captured it in the fifth year of Rehoboam together with Succoth and Mahanaim (no. 53 of his list). Avi-Yonah says it is now usually identified with the eastern mound of Telul edh-Dhahab, on the southern side of a bend in the Jabbok, where pottery extends from the Late Bronze Age to the Byzantine period; some scholars would place Penuel on both mounds, while others identify the western mound, north of the Jabbok, with Mahanaim.{jPe}
"""

op=f"""**Ophrah** (Hebrew *'Ophrah*) is the name of at least two towns: one in Benjamin near Bethel, and the hometown of Gideon in Manasseh, where he built an altar, set up an ephod, and was buried.«mt:Joshua 18:23»«mt:Judges 8:27»{iOp}{jOp}

## In the Bible

Benjamin's list names "Avvim, and Parah, and Ophrah."«mt:Joshua 18:23» Before the battle at Michmash, Philistine raiders came out in three companies, "one company turned toward the road to Ophrah, to the land of Shual."«mt:1 Samuel 13:17»

The angel of Jehovah "came and sat under the terebinth that was in Ophrah, which belonged to Joash the Abiezrite; and his son Gideon was beating out wheat in the winepress, to hide it from the Midianites."{P("Judges",6)} Gideon "built an altar there to Jehovah and called it Jehovah-shalom; to this day it is still in Ophrah of the Abiezrites."{P("Judges",6)} After his victory Gideon made an ephod "and set it up in his city, Ophrah; and all Israel went astray after it there, and it became a snare to Gideon and to his house."«mt:Judges 8:27» He "was buried in the tomb of his father Joash, at Ophrah of the Abiezrites."«mt:Judges 8:32» Afterward Abimelech, Gideon's son, went to his father's house at Ophrah and "killed his brothers, the seventy sons of Jerubbaal, on one stone; but Jotham the youngest son of Jerubbaal was left."«mt:Judges 9:5»{iOp}{jOp}

## Ophrah in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, distinguishes three. The Benjamite Ophrah (Joshua 18:23; 1 Samuel 13:17) is placed by Eusebius 5 Roman miles east of Bethel, and Ewing suggests eT-Taiyebeh, about 5 miles northeast of Beitin, possibly the "Ephron" of 2 Chronicles 13:19 and the "Ephraim" of John 11:54. The Manassite Ophrah is Gideon's native place, family property of Joash the Abiezrite, apparently not far from the plain of Esdraelon; Ewing says no quite satisfactory identification has been suggested, noting that Conder quotes the Samaritan Chronicle's identification of Ferata, 6 miles west of Nablus, with an ancient Ophra, which seems to Ewing too far south. The third is a man of Judah, a son of Meonothai (1 Chronicles 4:14).{iOp}

M. Avi-Yonah, in the Encyclopaedia Judaica, lists two places. Avi-Yonah says the northern Benjamite Ophrah was attacked by Philistine raiders, was captured with Bethel by Abijah of Judah (as Ephrain, 2 Chronicles 13:19), became in 145 BC the capital of a district ceded by Samaria to Judea under the name Aphaerema, appears as Ephraim in John 11:54 and as Ephron in Eusebius and on the Madaba Map, and is identified with a village 4 miles (6.4 km) northeast of Bethel. For Gideon's Ophrah, Avi-Yonah says the identification is uncertain, that most scholars look near Mount Tabor and the Jezreel Valley, and that suggested sites are a village northeast of the hill of Moreh (the Crusader Effraon or Forbelet) or the tell of Affuleh with Canaanite and Israelite traces.{jOp}
"""

su=f"""**Succoth** (Hebrew *cukkoth*, "booths") is the name of two places: a town in the Jordan Valley east of the river, where Jacob made booths for his livestock, which Gideon later punished and which lay near the place where Solomon's Temple furnishings were cast; and an early station of the Israelites after leaving Rameses.«mt:Genesis 33:17»«mt:Exodus 12:37»{iS1}{iS2}{jSu}

## In the Bible

"Jacob journeyed to Succoth, and built himself a house, and made booths for his livestock; therefore the place is named Succoth."«mt:Genesis 33:17» The valley towns of the old kingdom of Sihon include "in the valley, Beth-haram, and Beth-nimrah, and Succoth, and Zaphon."«mt:Joshua 13:27»

Gideon, pursuing Zebah and Zalmunna, "said to the men of Succoth: Give, please, loaves of bread to the people who follow me, for they are faint."«mt:Judges 8:5» The princes of Succoth answered, "Are the hands of Zebah and Zalmunna now in your power, that we should give bread to your army?"«mt:Judges 8:6» Gideon answered with a threat of punishment "with the thorns of the wilderness and with briers,"«mt:Judges 8:7» and on his return a young man of Succoth wrote down "the princes of Succoth and its elders, seventy-seven men,"«mt:Judges 8:14» and Gideon "took the elders of the city, and the thorns of the wilderness and the briers, and with them he taught the men of Succoth."«mt:Judges 8:16» The Temple furnishings Solomon had made were cast "in the plain of the Jordan," "between Succoth and Zarethan."«mt:1 Kings 7:46»

On the way out of Egypt, "the sons of Israel journeyed from Raamses to Succoth,"«mt:Exodus 12:37» then "journeyed from Succoth and camped at Etham, at the edge of the wilderness."«mt:Exodus 13:20» The station list reads: "the children of Israel journeyed from Rameses, and camped in Succoth."«mt:Numbers 33:5»{iS1}{iS2}{jSu}

## Succoth in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, concludes from the data that the Jordan Valley Succoth lay east of the Jordan and north of the Jabbok, and infers from Psalms 60:6 and 108:7 that it was close to the Jordan Valley. Ewing notes Jerome's statement, on Genesis 33:17, that it was then a city beyond the Jordan in the district of Scythopolis, reports that Merrill and others compare its Talmudic name Tar'ala with Tell Deir 'Alla, a mound about a mile north of the Jabbok, and says a Sakut west of the Jordan proposed by some cannot be right since Succoth lay east of the river.{iS1}

C. R. Conder, in a second International Standard Bible Encyclopedia entry, treats the Exodus Succoth, which Conder calls the first station of the Hebrews on leaving Rameses (Avi-Yonah counts it the second), whose distance from Etham suggests the lower part of the Wady Tumeilat, though the exact position is unknown; Conder notes that Brugsch and others derived the name from the Egyptian T-K-u but calls this very doubtful.{iS2}

M. Avi-Yonah, in the Encyclopaedia Judaica, writes that the Jordan Valley Succoth belonged to the kingdom of Sihon before Gad, that the Talmud equates it with Ter'ela, the present Tell Deir 'Alla, and that a Dutch expedition under H. J. Franken found a settlement from about the fifteenth century BC to the monarchy, with a Late Bronze Age sanctuary destroyed in the early twelfth century (dated by an Egyptian cartouche), undeciphered clay tablets, and traces of metalworking. Avi-Yonah adds Y. Yadin's proposal that "Succoth" be read in place of "booths" in passages of 2 Samuel and in 1 Kings 20:12 and 16. For the Exodus station, Avi-Yonah says the Egyptian name is t-k-w and that the favored identification is a border fortress in the eastern part of the Wady Tumeilat.{jSu}
"""

pub([("timnah","Timnah","Where Samson found a wife and Judah went to shear",ti,[]),
("rabbah","Rabbah","The royal city of Ammon, modern Amman",ra,[]),
("penuel","Penuel","The Jabbok place where Jacob wrestled",pe,[]),
("ophrah","Ophrah","Gideon's hometown and a town of Benjamin",op,[]),
("succoth","Succoth","The Jordan Valley booths and the Exodus station",su,[])])
