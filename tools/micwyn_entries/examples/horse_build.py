import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
fixed={
'jer':'"Jerusalem, 2," E. W. G. Masterman, *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'J/jerusalem-2.html',
'jer31':'Jeremiah 31, Mister Translation: https://mistertranslation.com/jeremiah-31.html',
}
head='''**The Horse Gate** was a gate in the wall of ancient Jerusalem on the east side of the city, close to the entrance of the king's house. It is named in two places in the Bible: in Jeremiah's promise of a rebuilt city and in Nehemiah's list of the families who repaired the wall. A third passage, the death of the queen Athaliah, is tied to it by the International Standard Bible Encyclopedia (ISBE), though the text itself speaks of "the way of the horses' entrance."

[[picture 1]]

## Where the Bible names it

**Jeremiah.** Jeremiah 31 promises that the city will be "rebuilt for Jehovah, from the Tower of Hananel to the Corner Gate," and that "the measuring line will stretch out further, straight ahead to the hill of Gareb, then turn toward Goah."«mt:Jeremiah 31:38»«mt:Jeremiah 31:39» The last verse closes the circuit: "And the whole valley — the corpses, the ashes, and all the terraced fields as far as the Kidron Valley, to the corner of the Horse Gate eastward — will be holy to Jehovah; it will never again be uprooted or torn down, forever."«jer31» In that passage the Horse Gate marks the eastern corner of the restored city.

**Nehemiah.** In the list of builders: "Above the Horse Gate the priests repaired, each opposite his own house."«mt:Nehemiah 3:28» The sentence is short, and it carries three facts. The priests did the work. Each worked in front of his own house, so priestly houses stood along this stretch. And the work was "above" the gate. ISBE says that wording "may imply that the gate itself may have been uninjured; it may have been a kind of rock-cut passage or tunnel."«jer»

## Where it stood in the wall

Nehemiah's list moves along the eastern wall. Just before the Horse Gate, "the Nethinim were living on Ophel, as far as opposite the Water Gate toward the east, and the tower that stands out," and the Tekoites repaired "from opposite the great tower that stands out, as far as the wall of Ophel."«mt:Nehemiah 3:26»«mt:Nehemiah 3:27» See [The Water Gate](/t/7375), [Ophel](/t/7409), [The Nethinim](/t/7453).

Just after the priests, "Zadok son of Immer repaired opposite his house; and after him Shemaiah son of Shecaniah repaired, keeper of the East Gate."«mt:Nehemiah 3:29» Then, in ISBE's order, the next gate is the Gate of Hammiphkad, the ascent or "upper chamber" of the corner, and finally the Sheep Gate, where the circuit of repairs begins and ends.«jer» Mister Translation's version of the same list has "Malchijah, of the goldsmiths, repaired as far as the house of the Nethinim and of the merchants, opposite the Muster Gate, and as far as the upper room of the corner."«mt:Nehemiah 3:31» See [The Muster Gate](/t/7376), [The Sheep Gate](/t/7369).

ISBE says the Horse Gate "cannot have been far from the present southeastern angle of the city" and that, proceeding north along the east wall, one comes to it after the Water Gate.«jer»

## The horses' entrance and Athaliah

ISBE ties the Horse Gate to "the entry to the king's house," and cites 2 Kings 11:16, 2 Chronicles 23:15 and Jeremiah 31:40.«jer» The first of those is the end of Athaliah. Jehoiada the priest had called the captains of the hundreds and the guard into the house of Jehovah, made a covenant with them, and "showed them the king's son."«mt:2 Kings 11:4» When Athaliah came, Jehoiada ordered: "Bring her out from within the ranks, and whoever follows her is to fall by the sword," because "She is not to be killed in the house of Jehovah."«mt:2 Kings 11:15» Then: "So they put hands to her, and she went by the way of the horses' entrance to the king's house; and there she was put to death."«mt:2 Kings 11:16» The king, the boy Joash, was then escorted down out of the house of Jehovah and entered "the king's house by the runners' gate" and took his seat on the throne.«mt:2 Kings 11:19»

So the setting is the foot of the royal precinct, between the temple and the palace. Mister Translation's rendering of 2 Kings does not use the words "Horse Gate" there; it says "the horses' entrance," and ISBE connects that with the gate that Jeremiah and Nehemiah name. Mister Translation's page for 2 Chronicles 23 is not yet translated, so this entry does not quote that parallel.

## What the sources do not give

ISBE is the only encyclopedia source used here. It does not give the gate's size, its builder or the date of its first construction, and none of the Bible passages above say why it carried the name. Excavations are not reported in the sources I read; ISBE's guess that the gate was "a kind of rock-cut passage or tunnel" is a guess from the wording of Nehemiah 3:28, and the source says "may."«jer»

## Where the sources disagree

- **The horses' entrance and the Horse Gate.** ISBE treats the entrance in 2 Kings 11:16 as the same place as the Horse Gate in Jeremiah and Nehemiah. The passage in Kings has a different name, "the horses' entrance."«jer»«mt:2 Kings 11:16» The identification is ISBE's, not the text's.
- **"Above" the gate.** ISBE reads the phrase as meaning the gate was not damaged; it also allows that it was a passage cut in rock. These are offered tentatively.«jer»
- **The next gate.** ISBE names it Hammiphkad; Mister Translation's rendering of Nehemiah 3:31 calls it the Muster Gate.«jer»«mt:Nehemiah 3:31»
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","The Horse Gate","A gate on the east side of Jerusalem, near the king's house","horse",
      pictures=[{"search":"Temple Mount eastern wall Jerusalem","caption":"The eastern wall of the Temple Mount in Jerusalem."}])
