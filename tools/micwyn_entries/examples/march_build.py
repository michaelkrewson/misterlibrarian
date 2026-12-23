import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
def i(slug,t): return '"%s," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): %s%s' % (t,ISBE,slug)
fixed={
'mic':i('M/michmash.html','Michmash'),
'geba':i('G/geba.html','Geba, 1'),
'gal':i('G/gallim.html','Gallim, 2'),
'lai':i('L/laishah.html','Laishah'),
'ana':i('A/anathoth.html','Anathoth'),
'mad':i('M/madmenah.html','Madmenah'),
'geb':i('G/gebim.html','Gebim'),
'nob':i('N/nob.html','Nob'),
'aia':i('A/aiath.html','Aiath'),
}
head='''Isaiah 10:28–32 follows an invader up the road to Jerusalem by naming the villages he passes. Twelve places are named in five verses, and four of them, Migron, Laishah, Madmenah and Gebim, are little more than names. The passage ends with the invader at Nob, in sight of the city.


## The passage

"He has come to Aiath; he has passed through Migron; at Michmash he stores his baggage. They have crossed the pass: 'Geba is our lodging for the night.' Ramah trembles; Gibeah of Saul has fled. Cry aloud, daughter of Gallim! Listen, Laishah! Poor Anathoth! Madmenah is in flight; the people of Gebim have run for cover. This very day he will halt at Nob; he will shake his hand at the mountain of the daughter of Zion, the hill of Jerusalem."«mt:Isaiah 10:28»«mt:Isaiah 10:29»«mt:Isaiah 10:30»«mt:Isaiah 10:31»«mt:Isaiah 10:32»

The chapter opens with Assyria as "the rod of my anger" sent "against a godless nation," though the king "does not intend it so," and it closes the march with the image of Jehovah "lopping the boughs with a terrifying crash."«mt:Isaiah 10:5»«mt:Isaiah 10:6»«mt:Isaiah 10:7»«mt:Isaiah 10:33» W. Ewing, who wrote the ISBE articles on Geba and Nob, calls the passage Isaiah's description of "the terrifying march of the Assyrians upon Jerusalem from the North" and, at Nob, his "ideal account" of it.«geba»«nob»

## The road, village by village

**Aiath.** The name is the feminine form of Ai.«aia» For the city itself, see [Ai (Canaanite city)](/t/4482/ai-canaanite-city).

**Migron.** This is the one place on the list for which the encyclopedias consulted for this entry have no article. The name occurs once more, in 1 Samuel 14:2: "And Saul was sitting at the edge of Gibeah under the pomegranate tree that is in Migron."«mt:1 Samuel 14:2» Isaiah puts it between Aiath and Michmash.

**Michmash.** The town is represented by the modern Mukhmas, about 7 miles north of Jerusalem. A valley runs down eastward from the road into the great gorge of Wady es-Suweinit, and the village stands on the north side of it. The ancient path from Ai southward goes down into the gorge by a steep, difficult track and crosses by the pass, a narrow defile with lofty crags on either side, "the only place where a crossing is practicable."«mic» That is the pass of Isaiah 10:29, and the place where Jonathan and his armor-bearer went up against the Philistines, with one crag "on the north in front of Michmash, and the other on the south in front of Geba."«mt:1 Samuel 14:5» See [Michmash](/t/5387/michmash).

**Geba.** Geba stands on the south side of the gorge, looking toward Michmash, at the modern village of Jeba, about 6 miles from Jerusalem. It was on the northern frontier of the kingdom of Judah.«geba» See [Geba](/t/5139/geba), [Ramah](/t/5586/ramah) and [Gibeah](/t/5414/gibeah) for the three towns of verse 29.

**Gallim.** ISBE takes the name for two different places. The one in Isaiah 10:30 is "not far from Laishah and Anathoth and certainly North of Jerusalem," and was the home of Palti the son of Laish.«gal» See [Gallim](/t/5442/gallim).

**Laishah.** Isaiah names it with Gallim and Anathoth, so it should apparently be sought north of Jerusalem. Conder suggested Isawiyeh, on the eastern slope north-northeast of the Mount of Olives.«lai»

**Anathoth.** The town lay between Michmash and Jerusalem, in Benjamin, and was assigned to the Levites. It was the native place of Abiathar and of the prophet Jeremiah. It is identified with Anata, two and a quarter miles northeast of Jerusalem, a small village with remains of ancient walls, from which the eye ranges over the Jordan valley toward the Dead Sea and the mountains of Moab.«ana» See [Anathoth](/t/4994/anathoth).

**Madmenah.** The place is named only in this passage, and ISBE says it is not identified.«mad»

**Gebim.** The name means "trenches." It occurs only here. Some would place it at Jebia, identifying it with the Geba of Eusebius, 5 Roman miles from Gophna on the road to Shechem, but its position in the list, after Anathoth, points to somewhere south of that village, northeast of Jerusalem.«geb»

[[picture 1]]

**Nob.** Isaiah's Assyrian halts at Nob and shakes his hand at Zion, so the place must have been clearly in sight of Jerusalem. Ewing puts it south of Anathoth and north of the city, perhaps on a small plateau just south of the ridge of Ras el-Mesharif ("the look-out"), a little more than a mile north of Jerusalem, a height that Colonel Conder identified with Mount Scopus. No name resembling Nob has been found in that district, and no site is certain.«nob» See [Nob](/t/5120/nob).

## After the exile

Several of these towns were settled again after the return: "the sons of Benjamin, from Geba: Michmash and Aija, and Bethel and its daughter-towns; Anathoth, Nob, Ananiah."«mt:Nehemiah 11:31»«mt:Nehemiah 11:32»
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","The Assyrian's March on Jerusalem (Isaiah 10:28–32)","Migron, Laishah, Madmenah, Gebim and the villages along the road to Nob","march",
      pictures=[{"search":"Mount Scopus","caption":"A view of Mount Scopus."}])
