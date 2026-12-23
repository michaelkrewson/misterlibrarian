import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
fixed={
'du':'"Dumah," Thomas Hunter Weir, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'D/dumah.html',
'te':'"Tema," W. Ewing, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'T/tema.html',
'ded':'"Dedan; Dedanites," James Orr, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'D/dedan-dedanites.html',
'jd':'"Dedanim," Kaufmann Kohler and Bernhard Pick, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/5039-dedanim',
'tem':'"Teman," W. Ewing, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'T/teman.html',
}
head='''Dumah, Dedan and Tema are three names from the part of Isaiah 21 that is headed "the burden of Dumah" and "the burden on Arabia." Each belongs both to a descendant of a patriarch and to a place in the north Arabian desert, where the caravan roads between the Persian Gulf and the Gulf of Aqaba run. For the country as a whole see [Arabia](/t/5805/arabia), for its tribes [Kedar](/t/5226/kedar), and for the land the oracle's voice calls from, [Edom](/t/4858/edom) and [Seir](/t/5416/seir).

[[picture 1]]

## The oracles

Isaiah 21:11–17 gives two short oracles. The first reads, in full: "The burden of Dumah. Someone is calling to me from Seir: 'Watchman, what of the night? Watchman, what of the night?' The watchman says: 'Morning is coming, and also night. If you would ask, ask; come back again.'"«mt:Isaiah 21:11»«mt:Isaiah 21:12» The second begins: "The burden on Arabia. In the thickets of Arabia you will lodge, you caravans of Dedanites. Bring water to meet the thirsty! The people who live in the land of Tema have gone with bread to meet the one who flees."«mt:Isaiah 21:13»«mt:Isaiah 21:14» It continues: "For they have fled from the swords, from the drawn sword, from the bent bow and from the weight of war," and "Within a year, as the years of a hired man, all the glory of Kedar will come to an end."«mt:Isaiah 21:15»«mt:Isaiah 21:16»

## Dumah

Thomas Hunter Weir's ISBE article lists four uses of the word: the land of silence, the grave (Psalms 94:17 and 115:17); a town in the highlands of Judah between Hebron and Beersheba, now ed-Daume (Joshua 15:52); an emblematic name for Edom in "the obscure oracle" of Isaiah 21:11–12; and an Ishmaelite tribe in Arabia, listed among the sons of Ishmael: "Mishma, Dumah, Massa."«mt:Genesis 25:14»«du» The name means "silence."«du»

According to the Arabic geographies, this son of Ishmael founded the town of Dumat el-Jandal, "the stone-built Dumah," so called to tell it from another Dumah near the Euphrates. It now bears the name of the Jauf, "belly," a depression halfway between the head of the Persian Gulf and the head of the Gulf of Aqaba, with a great well from which palms and crops were irrigated. In Muhammad's day its people were Christians of the tribe of Kelb. Weir says it is possible that the oracle concerns this place.«du»

## Dedan

The Dedanites are an Arabian people, and the Bible gives them two ancestries. Genesis 10:7 makes Dedan a son of Raamah and a descendant of Cush, and Genesis 25:3 makes him a son of Jokshan: "And Jokshan fathered Sheba and Dedan."«mt:Genesis 10:7»«mt:Genesis 25:3» James Orr's ISBE article takes this to mean that they were, like Sheba, of mixed race. The *Jewish Encyclopedia* gives the same explanation: the Keturean Dedan of northwest Arabia intermarried with the Cushite branch, and in both lists Dedan's brother is Sheba.«ded»«jd»

Isaiah addresses them as travelers: "In the thickets of Arabia you will lodge, you caravans of Dedanites."«mt:Isaiah 21:13» Ezekiel says that "Dedan was your trader in saddlecloths for riding," in his lament on Tyre.«mt:Ezekiel 27:20» The *Jewish Encyclopedia* says that this reference points to south Arabia, and ISBE says Ezekiel 27:15 should probably read "Rodan," the Rhodians, as in the Septuagint.«jd»«ded» Dedan also turns up in prophecies against Edom: "Flee, turn back, dwell in the depths, inhabitants of Dedan," and "I will make it a ruin from Teman, and as far as Dedan they will fall by the sword."«mt:Jeremiah 49:8»«mt:Ezekiel 25:13» The *Jewish Encyclopedia* thinks the first of these may refer to Edomite settlers, and W. Ewing, in the ISBE article on Teman, reasons that since Dedan was in the south, Teman must be sought in the north of Edom.«jd»«tem» Jeremiah also names "Dedan, and Tema, and Buz."«mt:Jeremiah 25:23»

ISBE adds that the name still seems to linger in the island of Dadan on the border of the Persian Gulf and appears in Minaean and Sabaean inscriptions.«ded»

## Tema

W. Ewing says the name, "south country," belongs to a son of Ishmael, to the tribe descended from him, and to the place where they lived, an oasis in Arabia that probably corresponds to modern Tayma.«te» Genesis lists him with Hadad, Jetur, Naphish and Kedemah: "Hadad, Tema, Jetur, Naphish, and Kedemah."«mt:Genesis 25:15» The oasis lies about 200 miles north of Medina and some 40 miles south of Dumat el-Jandal, on the ancient caravan road connecting the Persian Gulf with the Gulf of Aqaba, and its people presumably took a share in the carrying trade. Job says, "The caravans of Tema looked; the convoys of Sheba hoped for them."«mt:Job 6:19»«te» The wells that still draw wanderers from the desert are those of Isaiah's verse: "Bring water to meet the thirsty!"«mt:Isaiah 21:14»«te» Doughty described the ruins of the old city wall, some three miles around. An Aramaic stele of the sixth century BC found there, and the mention of the place in Assyrian inscriptions, are noted by Ewing.«te»
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","Dumah, Dedan and Tema","Three north Arabian names in Isaiah 21","arabia",
      pictures=[{"search":"Dumat al-Jandal","caption":"A stone-walled lane in the old town of Dumat al-Jandal in Saudi Arabia."}])
