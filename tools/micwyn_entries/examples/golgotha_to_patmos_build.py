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
iGo=isb('G/golgotha','Golgotha','E. W. G. Masterman'); iHa=isb('H/hamath','Hamath','W. M. Christie'); iKi=isb('K/kir','Kir','T. G. Pinches'); iZo=isb('Z/zobah','Zobah','W. M. Christie'); iPa=isb('P/patmos','Patmos','J. E. Harry')

go=f"""**Golgotha** was the place outside Jerusalem where Jesus was crucified, whose name the Gospels give as Golgotha, "Place of a Skull".«mt:Matthew 27:33»«mt:Mark 15:22»{iGo}

## In the Bible

Matthew writes: "And coming to a place called Golgotha, which is called Place of a Skull".«mt:Matthew 27:33» Mark says that "they bring him to the place Golgotha, which translated is, Place of a Skull."«mt:Mark 15:22» John says he "went out to the place called the Place of a Skull, which is called in Hebrew, Golgotha",«mt:John 19:17» and Luke calls it "the place called The Skull",«mt:Luke 23:33» where they crucified him. The place was "near the city",«mt:John 19:20» and Hebrews says Jesus "suffered outside the gate."«mt:Hebrews 13:12» Simon of Cyrene was pressed into service as he was "coming in from the field".«mt:Mark 15:21»

## Golgotha in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gathers from the New Testament that the place was outside the city but close to it, near a public thoroughfare, and visible from some distance. Masterman sets out four reasons suggested for the name. The first is a place where skulls lay about, a public place of execution, which Masterman answers by noting that there is no evidence of a special place for Jewish executions in the first century and that the bodies would have been buried. The second is a skull-like hill, which Masterman calls a modern popular view, citing Epiphanius that nothing on the site resembled the name and finding no evidence in the Gospels that the crucifixion was on a raised place. The third is an ancient tradition, from Origen, that the skull of Adam was found there, which Masterman calls the most ancient explanation (first mentioned by Origen) and, despite the absurdity of the tradition, probably the true one. The fourth, that the Capitolium of Aelia Capitolina gave the name, Masterman dismisses as incompatible with history.{iGo}

On the site, Masterman says the New Testament gives no indication, and that two views hold the field. One is the church of the Holy Sepulcher, for which Masterman cites the improbability that so sacred a spot was forgotten, Eusebius's account of the discovery under Constantine and the unbroken veneration since, while citing Sir Charles Wilson's own admission that the earlier evidence is unsatisfactory. The other is "Skull Hill" or "Green Hill" above the Grotto of Jeremiah northeast of the Damascus Gate, advocated by Conder and Merrill, which Masterman argues rests on a skull-like appearance that is not ancient, conditions of walls and roads that differ from New Testament times, and a worthless tradition of a place of stoning. Masterman's conclusion is "not proven" for both, with perhaps a stronger case for the traditional spot.{iGo}
"""

ha=f"""**Hamath** was a major city on the Orontes in Syria, whose name marks the northern limit of the border.«mt:Numbers 34:8»{iHa}

## In the Bible

Among the sons of Canaan are "the Hamathites".«mt:Genesis 10:18» The northern border is marked "to the entrance of Hamath".«mt:Numbers 34:8» When "Toi king of Hamath heard that David had struck all the army of Hadadezer",«mt:2 Samuel 8:9» he sent his son to greet David. At the feast of dedication, Solomon held a great assembly "from Lebo-hamath to the Brook of Egypt".«mt:1 Kings 8:65» Isaiah foresees a day when the Lord will gather his people "from Hamath".«mt:Isaiah 11:11»

## Hamath in the reference work

W. M. Christie, in the International Standard Bible Encyclopedia, takes the Hebrew name to mean a defense or citadel and calls Hamath the chief royal city of the Hittites, on a great mound beside the Orontes between Carchemish and Kadesh. Christie follows its history: friendly relations between David and its king Toi, who sent his son to David with greetings and gifts,«mt:2 Samuel 8:10» store cities built by Solomon in its land (2 Chronicles 8:4), its king's place in the alliance against Shalmaneser II broken at the battle of Qarqar in 854 BC, and its subjection to Assyria, with Jeroboam II's brief hold on it (2 Kings 14:28), its king's tribute to Tiglath-pileser in 730 BC and Sargon's conquest in 720 BC. Christie adds that Hamathites were among the colonists settled in Samaria (2 Kings 17:24), that the Seleucids renamed the city Epiphaneia, and that in Christie's time it was Hama, with a population of at least 80,000, noted for its irrigating wheels.{iHa}

On the entrance of Hamath, the border term, Christie notes that it has been sought in the Orontes valley and at Wady Nahr el-Barid, but judges that from Palestine it must be part of the Coele-Syrian valley, and suggests the name should be read as a place, "Libo of Hamath", the modern Leboue about 14 miles north-northeast of Baalbek.{iHa}
"""

ki=f"""**Kir** was the place to which the people of Aram were to be carried into exile; its location is unknown, and the name may mean only an enclosure.{P("Amos",1)}{iKi}

## In the Bible

Amos says, "the people of Aram will go into exile to Kir, says Jehovah."{P("Amos",1)} The reference work lists the other places that name Kir: Tiglath-pileser carried the captives of Damascus there (2 Kings 16:9), Amos 9:7 says the Lord brought the Arameans from it, and Isaiah 22:6 names Kir with Elam.{iKi}

## Kir in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, gives the meaning as "inclosure" or "walled place" and doubts that it is a place-name in the full sense. Pinches notes that the Septuagint never renders it as a place-name, except in one manuscript where it appears as Cyrene in 2 Kings 16:9, and that the Assyrian-Babylonian word kiru, "wall" or "inclosure", suggests a place set apart for exiled captives, with Kir of Moab and Kir-heres as parallels. Pinches thinks there were probably several such places for deported peoples, likely east of the Tigris and Euphrates, and discusses a proposed reading in Isaiah 22:5, and the mention of soldiers of Elam and Kir in Isaiah 22:6, which Pinches takes to show soldiers from those places serving as mercenaries in Assyrian armies.{iKi}
"""

zo=f"""**Zobah** was an Aramean kingdom whose kings fought Saul and David, between Hamath and Damascus on the eastern slopes of the Anti-Lebanon.«mt:1 Samuel 14:47»{iZo}

## In the Bible

Saul "fought round about against all his enemies, against Moab and against the sons of Ammon and against Edom and against the kings of Zobah and against the Philistines".«mt:1 Samuel 14:47» David "struck Hadadezer son of Rehob, king of Zobah, as he went to turn back his hand at the river Euphrates."«mt:2 Samuel 8:3» When the Ammonites saw that they had become a stench to David, they "hired Aram of Beth-rehob and Aram of Zobah, twenty thousand on foot".«mt:2 Samuel 10:6» Later an adversary arose against Solomon: Rezon son of Eliada, "who had fled from Hadadezer king of Zobah, his lord."«mt:1 Kings 11:23»

## Zobah in the reference work

W. M. Christie, in the International Standard Bible Encyclopedia, tells of David's two wars against Zobah. In the first, David took many prisoners, Damascus came to the rescue and was routed, and Toi of Hamath sent his son with gifts; in the second, in the Ammonite war, Hadadezer's army under Shobach was met by David at Helam, and Rezon then broke away and took Damascus. Christie reports a derivation from a word for "bright yellow" brass and a counter-suggestion of cornfields set against white Lebanon, and says the Assyrian name lists put Subiti between Kui and Zemar, implying a position between Hamath and Damascus along the eastern slopes of the Anti-Lebanon and perhaps including Emesa. Christie adds that Winckler would identify it with a Cubiti in the Hauran.{iZo}
"""

pa=f"""**Patmos** is a small rocky island of the Aegean, off the coast of Asia Minor, where John says he was when he received the book of Revelation.{P("Revelation",1)}{iPa}

## In the Bible

John writes: "I, John — your brother, and companion in the affliction and kingdom and endurance in Jesus — came to be on the island called Patmos, because of the word of God and the testimony of Jesus."{P("Revelation",1)} It is the only mention of the island in the Bible.

## Patmos in the reference work

J. E. Harry, in the International Standard Bible Encyclopedia, describes Patmos as about ten miles long and six broad along the north coast, for the most part rocky and treeless, with Mount Elias rising over 800 feet, a good harbor near the town, and, at the time of writing, a population of about 3,000, almost entirely Greek. Harry notes the ancient capital with its great walls on an isthmus, and that in Roman times the island was one of the places to which exiles were banished. Harry reports the tradition preserved by Irenaeus, Eusebius and Jerome that John was exiled there in 95 AD in the fourteenth year of Domitian and returned to Ephesus under Nerva, and the cave in which John is said to have seen his visions is still pointed out. Harry also records the monastery of Christodulos, founded in 1088, and the purchase there in 1814 of the Clarkianus manuscript of Plato, now in the Bodleian Library.{iPa}
"""
pub([("golgotha","Golgotha","The place of a skull",go,[]),("hamath","Hamath","City on the Orontes",ha,[]),("kir","Kir","Place of exile for Aram",ki,[]),("zobah","Zobah","Aramean kingdom of Hadadezer",zo,[]),("patmos","Patmos","Island of John's exile",pa,[])])
