import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
fixed={
'isbe':'"Ophel," E. W. G. Masterman, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'O/ophel.html',
}
head='''**Ophel** is a Hebrew word that the Bible uses for a fortified rise on the eastern hill of Jerusalem, south of the temple, where the Nethinim lived and Jotham and Manasseh built walls. It is also the name of a hill or tower in Samaria, and appears on the Moabite Stone.«isbe»

[[picture 1]]

## The word

E. W. G. Masterman, who wrote the ISBE article, says opinion has been divided about the meaning. The Revised Version simply writes "Ophel," while the King James Version has margins and renderings such as "the tower," "the hill," "the forts" and "the stronghold." The same root elsewhere means "swelling": in 1 Samuel 5 and 6 it is the word for the "tumours" the Philistines suffered, and in Habakkuk 2:4 a verbal form is translated "puffed up."«isbe»«mt:1 Samuel 5:9»«mt:1 Samuel 6:5» Masterman cites Dr. Burney, who in 1911 argued strongly that as a place-name Ophel means "fortress," and quotes his suggestion that it was some "artificial swelling in a fortification, e.g. a bulging or rounded keep or enceinte."«isbe»

## Three Ophels

Masterman says three places are known to have borne the name.«isbe»

1. **Jerusalem.** A place on the east hill, south of the temple, to which all the Biblical references but one refer.
2. **Samaria.** The "Ophel," translated "hill," apparently in Samaria, where Gehazi took his ill-gotten presents from Naaman's servants: "And he came to the Ophel, and took them from their hand, and deposited them in the house."«mt:2 Kings 5:24» Masterman thinks it was probably a point in the wall of Samaria, perhaps the citadel itself, and that "tower" would suit the sense at least as well. See [Gehazi](/t/4564/gehazi) and [Naaman](/t/4681/naaman-the-syrian).
3. **Moab.** The third is not Biblical. On the Moabite Stone Mesha, a contemporary of Omri, says in ISBE's rendering: "I built Karhah, the wall of ye'arim, and the wall of Ophel, and I built its gates and I built its towers."

## The Ophel of Jerusalem

Its position, Masterman says, is "very definitely described": on the east hill, south of the temple.«isbe» Nehemiah places it near the Water Gate: "the Nethinim were living on Ophel, as far as opposite the Water Gate toward the east, and the tower that stands out," and the Tekoites repaired a section "as far as the wall of Ophel."«mt:Nehemiah 3:26»«mt:Nehemiah 3:27» Later, "the Nethinim lived on Ophel; and Ziha and Gishpa were over the Nethinim."«mt:Nehemiah 11:21» See [The Water Gate](/t/7375/the-water-gate). Masterman adds from Chronicles that King Jotham built much on the wall of Ophel (2 Chronicles 27:3), and that King Manasseh built an outer wall to the city of David, west of Gihon in the valley as far as the entrance at the Fish Gate, enclosed Ophel with it and raised it to a very great height (2 Chronicles 33:14).«isbe» See [The Fish Gate](/t/7370/the-fish-gate).

Masterman draws on Josephus, who says the eastern wall of the city ran from Siloam and reached "as far as a certain place which they called Ophlas when it was joined to the eastern cloister of the temple," and who has John of Gischala holding the temple and adjoining parts, "as also 'Ophla,'" and the valley of the Kidron. In Josephus's day, then, Ophel was a part of the hill immediately south of the temple walls. Masterman holds that the Old Testament references suit a place nearer the middle of the southeastern hill, and says "there is not the slightest ground" for applying the name to the whole southeastern hill, as has commonly been done.«isbe» See [Siloam](/t/5568/siloam).

## The prophets

Isaiah 32 has: "For the citadel is forsaken, the throng of the city abandoned; Ophel and the watchtower will be dens forever, a joy of wild donkeys, a pasture of flocks."«mt:Isaiah 32:14» Masterman notes that palace, city and watchtower are all the work of builders, and thinks the Ophel probably belongs in that category.«isbe» Micah's promise runs: "And you, Tower of the Flock, Ophel of Daughter Zion, to you it will come; the former dominion will arrive, the kingdom of Daughter Jerusalem."«mt:Micah 4:8»

## Was Ophel the old Zion?

Masterman argues that Ophel was "the fortified site which in earlier days had been known as 'Zion' or 'the City of David.'" His reasoning: the Chronicler almost never uses the name Zion, except for the Jebusite city, and "the Ophel" occurs almost alone in his works, apparently in its place; and Micah 4:8 seems to confirm it, since "Tower of the Flock" may well refer to the stronghold of David the shepherd and "Ophel of the daughter of Zion" looks like a synonym for the same place. He concludes that it was a fortified place of great importance and that its situation must have been so near that of the ancient Zion "that scarcely any other theory is possible except that it occupied the site of that ancient fortress."«isbe» See [Zion](/t/5720/zion-the-holy-hill) and [Jerusalem](/t/5808/jerusalem).
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","Ophel (fortified hill of Jerusalem)","The fortified rise south of the temple in Jerusalem, and two other places with the name","ophel",
      pictures=[{"search":"Ophel Archaeological Park Jerusalem","caption":"The Ophel archaeological area, south of the Temple Mount in Jerusalem."}])
