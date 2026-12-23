import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
fixed={
'bel':'"Bel," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'B/bel.html',
'neb':'"Nebo (1)," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'N/nebo-(1).html',
'mer':'"Merodach," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'M/merodach.html',
'rel':'"Babylonia and Assyria, Religion of," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'B/babylonia-and-assyria-religion-of.html',
'je':'"Nebo, Mount," George A. Barton and the Editorial Board, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/11405-nebo-mount',
}
head='''**Bel** and **Nebo** are two Babylonian gods whom the prophets name when they announce the fall of Babylon: Bel, "lord," the title by which the city's chief god, Marduk, came to be known, and Nebo, Nabu, the god of Borsippa and of literature and science. They stand together in Isaiah 46:1 as the idols that must be carried into captivity. The same name, Nebo, also belongs to the mountain where Moses died and to two towns; see [Nebo (mountain and towns)](/t/7382/nebo-mountain-and-towns).

[[picture 1]]

## In the prophets

Isaiah 46:1–2 mocks the gods being taken away: "Bel crouches, Nebo stoops; their idols are on the beast and on the cattle; the things you bear are loaded up, a burden for the weary animal. They stoop, they crouch together; they could not rescue the burden, and they themselves have gone into captivity."«mt:Isaiah 46:1»«mt:Isaiah 46:2» Jeremiah has the same pair of names in his oracle on Babylon: "Babylon is captured; Bel is put to shame, Merodach is dismayed; her images are put to shame, her idols are dismayed." Later, in the same long oracle, Jehovah says: "I will bring a visitation upon Bel in Babylon, and I will bring out of his mouth what he has swallowed; and the nations shall no more stream to him; even the wall of Babylon has fallen."«mt:Jeremiah 50:2»«mt:Jeremiah 51:44» See [Babylon](/t/5012/babylon).

## Bel

ISBE calls Bel an "appellative name of a Baal god," identified in the Old Testament and the Apocrypha with Marduk or Merodach, the tutelary deity of Babylon, and cites Isaiah 46:1, Jeremiah 51:44 and Baruch 6:41.«bel» The ISBE article on Babylonian religion explains how a title came to be a name. Marduk was the city-god of Babylon, with the temple E-sagila ("lofty house") and the tower E-temenanki; his wife was Sarpanitu, his father Ea, and in later days Nabu was thought of as his son. Babylon was insignificant in the earliest periods compared with Nippur and Eridu, but after Hammurabi made it the chief city of Babylonia its god rose until he absorbed the attributes of the older gods and displaced them in the great myths. The speculative thinkers of the neo-Babylonian period went so far as to identify all the earlier gods with him, "elevating his worship into a sort of henotheism." His proper name was gradually displaced by the title Belu, "lord," so that finally he was commonly called Bel, and his consort Belit.«rel»

The same article notes that Bel had an older holder. In the earliest times the greatest of the gods was Enlil, god of Nippur, "the Lord of the World and the King of the Land," and in the Semitic pantheon of later times he was identified with Bel and "it is as Bel he has been chiefly known"; Marduk of Babylon later took over his honors.«rel» ISBE's short article on Merodach calls him "the supreme deity of the Babylonians" and names Jeremiah 50:2 and the Nimrod of Genesis 10:8–12 as references; it adds that among the constellations he is Orion.«mer» The Assyrian lists show Bel (Marduk) among the few gods an Assyrian king would usually name: Sennacherib mentions only eight, among them "Bel (that is, Marduk), Nabu," and Ishtar of Nineveh and of Arbela.«rel»

## Nebo

ISBE's article describes Nebo (Assyrian Nabu) as "the Babylonian god of literature and science." In Babylonian mythology he is the son and interpreter of Bel-Merodach, his special shrine was at Borsippa, and his planet was Mercury; Bel and Nebo in Isaiah 46:1 "represent Babylon."«neb» The article on the religion adds that Nabu's name is Semitic and means "speaker" or "announcer," that in earlier times he seems to have been a more important god than Marduk and was worshipped as a god of vegetation, and that his temple at Borsippa was named E-zida ("perpetual house") with the tower E-uriminanki.«rel»

His name entered Babylonian personal names, among them Nebuchadnezzar and, ISBE says, perhaps Abed-nego, for "Abed-nebo, servant of Nebo."«neb» See [Nebuchadnezzar](/t/4261/nebuchadnezzar). The *Jewish Encyclopedia* says that "Nebo" is the Hebrew form of the name Nabu, and that it was attached to the mountain in Moab at a time when Babylonian civilization dominated Syria and Palestine.«je»
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","Bel and Nebo (Babylonian gods)","The two Babylonian gods carried off in Isaiah 46","bel",
      pictures=[{"search":"Ishtar Gate dragon","caption":"Dragons and bulls in glazed brick from the Ishtar Gate of Babylon."}])
