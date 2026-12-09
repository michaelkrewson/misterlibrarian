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
iGi=isb('G/gilead-%281%29','Gilead (1)','W. Ewing'); jGi=ej('gilead','Gilead','Y. Aharoni')
iSa=isb('S/samaria-city-of','Samaria, City of','W. Ewing'); jSa=ej('samaria','Samaria','N. Franklin')
iAc=isb('A/achor','Achor','W. J. Beecher')
iSe=isb('S/seba','Seba','T. G. Pinches')
iMh=isb('M/moreh-hill-of','Moreh, Hill of','W. Ewing'); iMo=isb('M/moreh-oak-of','Moreh, Oak of','W. Ewing')
J7=P("Judges",7)

gil=f"""**Gilead** is the hill country east of the Jordan River, a region whose exact limits the reference works draw differently, and which the Bible names in the stories of Laban and Jacob, Jephthah and Elijah.«mt:Genesis 31:25»«mt:Judges 11:29»«mt:1 Kings 17:1»{iGi}{jGi}

## In the Bible

When Laban caught up with Jacob, "Laban with his kinsmen pitched in the hill country of Gilead."«mt:Genesis 31:25» Jacob told his kinsmen to gather stones, and "they took stones and made a heap."«mt:Genesis 31:46» The text says: "Laban called it Jegar-sahadutha, but Jacob called it Galeed."«mt:Genesis 31:47» Laban said: "This heap is a witness between me and you today."«mt:Genesis 31:48» The reference works trace the name Gilead to this passage.{iGi}{jGi}

A caravan "coming from Gilead" carried goods down to Egypt in the story of Joseph.«mt:Genesis 37:25» In Moses' review of the land taken east of the Jordan: "from Aroer, which is by the brook Arnon, and half the hill country of Gilead, with its cities, I gave to the Reubenites and the Gadites."«mt:Deuteronomy 3:12» When the spirit of Jehovah came on Jephthah, he "passed through Gilead and Manasseh, passed through Mizpeh of Gilead."«mt:Judges 11:29» The prophet is introduced as "Elijah the Tishbite, of the settlers of Gilead."«mt:1 Kings 17:1»

## Gilead in the reference works

Y. Aharoni describes Gilead as the central region east of the Jordan, approximately between the Yarmuk River in the north and the northern end of the Dead Sea in the south. W. Ewing describes the mountain mass between the Yarmuk on the north and Wady Chesban on the south, bounded on the west by the Jordan and on the east by the desert.{jGi}{iGi}

Aharoni says the name is explained in the Bible as coming from Gal-ed (Genesis 31:47), and that some scholars relate it to the Arabic word for "harsh" or "rude," because of the rocky mountains. Ewing gives the same two explanations, from Hebrew *gal*, "a cairn," and *ed*, "witness," and from Arabic *jilead*, "rough" or "rugged."{jGi}{iGi}

Aharoni says Israelite Transjordan was divided in the Bible into the plain, Gilead and Bashan, and that in its broad sense Gilead covered central Transjordan on both sides of the Jabbok River. Aharoni says other passages use the name for a smaller area, and that some scholars conclude that the name originally covered a more limited area and broadened as Israelite settlement continued. R. Smend, in Aharoni's account, placed the original Gilead between the Jabbok and the Yarmuk, while R. de Vaux and M. Noth preferred a more southerly location because of present-day place names that preserve the name.{jGi} Ewing lists further uses: a city named in Hosea 6:8 and 12:11, possibly a ruin about five miles north of es-Salt, and a mountain in Judges 7:3 where Ewing suggests the text may mean Gilboa.{iGi}

Aharoni says the Bible describes Gilead as pasture land and the region as known for its spices, and that archaeological research shows a first great settlement around the 24th–21st centuries BC, a decline in the 20th century BC, and heavy settlement again from about the 13th century BC. Ewing describes oak woods and, in the higher reaches, pines, and says Gilead was famed from old time for its balm.{jGi}{iGi} Ewing, quoting Conder, says the hard limestone gave Gilead its name by its ruggedness, and that western Gilead is a fertile country with perennial brooks while eastern Gilead is a wilderness.{iGi}

For the history of the region the two works give overlapping lists. Aharoni notes Jephthah's war with the Ammonites and the conflict with the Ephraimites, Saul's rescue of Jabesh-Gilead, the refuge Israelite kings sought at Mahanaim and Penuel, and Elijah the Gileadite. Aharoni says Hazael of Damascus conquered Gilead from Israel around 814 BC, that it was restored in the early eighth century BC, and that Tiglath-Pileser III conquered it in 733 BC and exiled many of its inhabitants.{jGi} Ewing adds that Absalom died in a forest of Gilead, that Ahab received his death wound at Ramoth-gilead, that Judas Maccabeus invaded the country on behalf of its Jewish residents, and that the Roman period, especially the second and third centuries AD, brought prosperity and such cities as Gadara and Gerasa.{iGi}
"""

sam=f"""**Samaria** is the city that Omri bought and built as the capital of the northern kingdom of Israel, on a hill that gave its name to the surrounding region.«mt:1 Kings 16:24»{iSa}{jSa}

## In the Bible

Omri "bought the hill Samaria from Shemer," and "he called the name of the city that he built after the name of Shemer, the lord of the hill: Samaria."«mt:1 Kings 16:24» Of Omri it says he "was buried in Samaria; and Ahab his son reigned in his place."«mt:1 Kings 16:28» Ahab "raised an altar for Baal in the house of Baal which he built in Samaria."«mt:1 Kings 16:32» A later passage says: "there was a great famine in Samaria; and look, they were besieging it."«mt:2 Kings 6:25» In the book of Micah the speaker says: "I will make Samaria a heap of ruins in the field, a place for planting vineyards; I will pour her stones down into the valley and lay bare her foundations."{P("Micah",1)} In the New Testament, "Philip, going down to the city of Samaria, was proclaiming the Christ to them."«mt:Acts 8:5»

## Samaria in the reference works

N. Franklin says Samaria was established as the capital of the northern kingdom during the reign of Omri, about 884 BC, on a site that had been the center of an extensive wine and oil production area, and that the name apparently comes from Shemer, the owner of the land Omri purchased. Franklin says the site was excavated by the Harvard Expedition in 1908–1910 and the Joint Expedition in 1931–1935, that the excavators recognized the Omride palace on a rock-cut platform, that two rock-cut tomb chambers have recently been attributed to Omri and Ahab, and that an administrative building called the "Ostraca House" yielded 63 ostraca on oil and wine supplies, possibly from the period of Jeroboam II, about 785–749 BC. Franklin adds that the excavators presumed a cache of Phoenician ivories came from the "Ivory House" that Ahab built for Jezebel (1 Kings 22:39).{jSa}

W. Ewing says Shechem was the first capital of the Northern Kingdom and that Jeroboam seems later to have moved the royal residence to Tirzah, and that Omri, after six years at Tirzah, purchased the hill of Samaria. Ewing says there is "nothing intrinsically improbable" in the account of the name from Shemer, and that the name might naturally be derived from the Hebrew *shamar*, in the sense of "outlook," which "would fitly apply to a city in such a commanding position." Ewing says the hill rises over 300 feet from a broad hollow, and that the position was remarkably strong, so that besiegers relied on famine. Ewing says the kings of Israel were buried in Samaria, that Ahab's altar for Baal made it a center of idolatrous worship under Jezebel's influence, and that Jehu killed the 70 sons of Ahab there.{iSa}

For the fall of the city, Ewing says the siege was begun by Shalmaneser in the seventh year of Hoshea and the city was taken by Sargon II at the end of three years, 722 BC, and that colonists were brought in from other places. Franklin gives the Assyrian conquest as 722/721 BC, initially under Shalmaneser V and finally under Sargon II, says the inhabitants were deported according to Sargon's inscriptions, and says the city and neighboring highland became known as Samerina under an Assyrian governor.{iSa}{jSa}

For the later city the two works give different dates. Ewing says Alexander the Great took the city in 331 BC; Franklin says Samaria became a Hellenistic town in 332 BC, when Macedonian soldiers were settled there after a revolt. Ewing says John Hyrcanus took the city after a year's siege in 120 BC; Franklin says the fortifications were breached in the destruction of the city by John Hyrcanus in 108 BC. Both say Herod rebuilt the city and renamed it Sebaste, Greek for Augustus, in honor of the emperor, and both say Septimius Severus later made it a Roman colony. Franklin says Samaria has been associated with the burial place of John the Baptist, with a tomb beneath a Crusader cathedral that later became the village mosque. Ewing says it is commonly thought that this was the city of Philip's preaching in Acts 8, but that the absence of the definite article in Acts 8:5 makes this doubtful.{iSa}{jSa}
"""

ach=f"""**The Valley of Achor** is the place where Achan was put to death in the time of Joshua, and whose name, "Valley of Trouble," recurs in later prophecy.«mt:Joshua 7:26»{iAc}

## In the Bible

After the judgment on Achan, Joshua and all Israel "brought them up to the Valley of Achor."«mt:Joshua 7:24» Joshua said: "Why have you troubled us? Jehovah will trouble you this day."«mt:Joshua 7:25» The account says: "they raised over him a great heap of stones, which is there until this day; and Jehovah turned from his burning anger. Therefore the name of that place is called the Valley of Achor — the Valley of Trouble — until this day."«mt:Joshua 7:26» In describing the boundary of Judah, the book of Joshua says: "the border went up to Debir from the Valley of Achor, and turned northward toward Gilgal."«mt:Joshua 15:7»

## The Valley of Achor in the reference works

W. J. Beecher says the Hebrew name means "trouble," the idea being trouble that is serious and extreme, and that in all five places where the name appears it is described as the *emek*, the arable valley of Achor. Beecher says there is no ground in the record for the current idea that the valley must have had horrid and dismal physical features. Beecher places it on a higher level than the camp of Israel in the Jordan valley, north of Beth-arabah and south of Debir, and says many identify it with the Wady Kelt, which runs south of the modern Jericho, while the name may have been applied to a region of considerable extent.{iAc}

Beecher notes that in Isaiah 65:10 it is a region on the east side of the mountain ridge, balanced with Sharon on the west, the picture being of rich agricultural lands recovered from desolation and good for cattle and sheep. Beecher says Hosea 2:15 recognizes the comforting aspect of the affair in the valley of Achor, as a doorway of hope to pardoned Israel.{iAc}
"""

seb=f"""**Seba** is the first-named son of Cush in Genesis, and the name of a southern people that Isaiah places beside Egypt and Cush.«mt:Genesis 10:7»«mt:Isaiah 43:3»{iSe}

## In the Bible

Genesis lists: "The sons of Cush: Seba, Havilah, Sabtah, Raamah, and Sabteca."«mt:Genesis 10:7» In Isaiah, Jehovah says to Israel: "I have given Egypt as your ransom, Cush and Seba in your place."«mt:Isaiah 43:3»

## Seba in the reference works

T. G. Pinches says Seba was the first son of Cush, his brothers being Havilah, Sabtah, Raamah and Sabtecha. Pinches says Psalm 72:10 and Isaiah 43:3 mention Seba with Egypt and Ethiopia, so that it must have been a southern people, and that Isaiah 45:14 uses the gentilic form, "Sabaeans," described as "men of stature," who were to come over to Cyrus in chains.{iSe}

For the position of the nation, Pinches says its country is regarded as most likely the district of Saba, north of Adulis on the west coast of the Red Sea, and that there is just a possibility that the Sabi River, which Pinches describes as stretching from the coast to the Zambesi and the Limpopo, may contain a trace of the name. Pinches adds that Dillmann suggested, on Genesis 10:7, that the people of Seba were another branch of the Cushites, east of Napatha by the Arabian Sea, about whom Strabo and Ptolemy give information.{iSe}
"""

mor=f"""**Moreh** is the name of two places in the Bible: a hill in the valley of Jezreel where the Midianites camped before Gideon's attack, and the great tree or trees of Moreh near Shechem.«mt:Genesis 12:6»«mt:Deuteronomy 11:30»{J7}{iMh}{iMo}

## In the Bible

In the story of Abram, he "passed through the land as far as the place of Shechem, to the great tree of Moreh."«mt:Genesis 12:6» Deuteronomy places the land of the Canaanite across the Jordan, "beside the great trees of Moreh."«mt:Deuteronomy 11:30» Before Gideon's attack: "The camp of Midian was north of them, by the hill of Moreh, in the valley."{J7}

## Moreh in the reference works

W. Ewing says the Hebrew *moreh* is derived from the verb *yarah*, "to teach" or "to direct," and indicates one who directs or gives oracular answers, so that the hill of Moreh may be read as "hill of the teacher," the height being associated with such a person who had his seat there. Ewing says the hill is named only in Judges 7:1, that the Hebrew text there has probably suffered some corruption, and that the hill can hardly have been other than Jebel ed-Duchy, often called Little Hermon, which rises from the northern edge of the vale of Jezreel with Shunem at its western foot. Ewing notes that Moore would place the scene near Shechem, but sees no good reason to doubt the tradition that places it at the eastern end of the plain of Esdraelon.{iMh}

Ewing says the place called the oak, or terebinth, of Moreh ("terebinth of the teacher") is probably the same as the "terebinths of Moreh" of Deuteronomy 11:30, that both are defined as near Shechem, and that the position cannot be identified today. Ewing gives the King James Version of Genesis 12:6 as "plain of Moreh," and for Deuteronomy 11:30 notes the King James Version "plains," the Revised Version "oaks," and the Revised Version margin "terebinths." Ewing says the tree or trees were evidently a place of resort for those who wished to consult a *moreh*, and that to this day in Palestine trees are often regarded with a religious awe as the habitation of spirits.{iMo}
"""

pub([("gilead","Gilead (region)","The hill country east of the Jordan",gil,[]),
("samaria","Samaria (city)","The capital of the northern kingdom",sam,[]),
("achor","Valley of Achor","The Valley of Trouble",ach,[]),
("seba","Seba","A son of Cush and a southern people",seb,[]),
("moreh","Moreh (the hill and the great trees)","Two places named Moreh",mor,[])])
