import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''Nebuchadnezzar II, often called simply Nebuchadnezzar, was king of Babylon from 605 to 562 BCE. He made the Neo-Babylonian empire as great as it ever became, and in 586 BCE he captured Jerusalem, laid the temple waste and carried much of the people of Judah into exile.«ej»

[[picture 1]]

## Name

In Akkadian the name is Nabû-kudurri-uṣur, a prayer to the god Nabu: "O Nabu, guard my border."«ej» The Bible spells it two ways, Nebuchadnezzar and Nebuchadrezzar, and the form with r is closer to the Babylonian. The name occurs more than ninety times in the Hebrew Bible.«je» Both spellings can be found in the one book of Jeremiah.«mt:Jeremiah 25:9»«mt:Jeremiah 27:6»

## Rise to power

He was the son of Nabopolassar the Chaldean. In 605, in the last year of his father's reign, he defeated the army of Pharaoh Neco at Carchemish on the Euphrates, which ended Egypt's attempt to control Syria and Palestine. His father's death called him home to take the throne.«ej» The Jewish Encyclopedia of 1906 counts the reign slightly differently, from 604 to 561.«je»

The Babylonian Chronicle says that he then marched unopposed through the western lands and received heavy tribute. He took Ashkelon at the end of 604. Jehoiakim of Judah was apparently among the kings who paid. A hard fight with Egypt in 601 ended without a clear winner, and this may have encouraged Judah and others to revolt.«ej»

## Jerusalem

The Chronicle records that Nebuchadnezzar "encamped against the city of Judah," took it in March 597, captured its king Jehoiachin, appointed a king of his own choice, Zedekiah, and sent the tribute to Babylon.«ej»

Zedekiah later rebelled with Egyptian support. The siege of Jerusalem began in 588, and in the summer of 586 the city fell. The temple was destroyed, Zedekiah and other nobles were punished, a large part of the population was deported, and Judah became a Babylonian province.«ej» According to the biblical account, Zedekiah's sons were killed before him and he was then blinded and taken to Babylon in chains. The temple vessels went to Babylon too.«je»

Babylonian administrative records show what became of the earlier royal captive: Jehoiachin and his sons appear as receiving a regular allowance of oil from the royal stores.«ej»

## Tyre, Egypt and Babylon

After Jerusalem he turned on Tyre, in a siege that according to Josephus lasted thirteen years.«ej» Ezekiel announces the attack, calling him "king of kings,"«mt:Ezekiel 26:7» and a later oracle says that his army "made … a great service against Tyre" without wages, so that Egypt would be given to him as pay.«mt:Ezekiel 29:18»«mt:Ezekiel 29:19» He did campaign against Egypt, by the Jewish Encyclopedia's reckoning about 567,«je» though the record of that war is fragmentary.«ej»

At home he was a builder as much as a soldier. He fortified and adorned the city of Babylon with the wealth of conquest, restored old temples and extended the canals that watered the land.«ej»

[[picture 2]]

## In Jeremiah

Jeremiah gives the foreign conqueror a startling title. God says that he has given all the lands into the hand of "Nebuchadnezzar king of Babylon, my servant," and even the beasts of the field.«mt:Jeremiah 27:6» The nations are to serve the king of Babylon for seventy years,«mt:Jeremiah 25:11» after which the exiles are promised a return.«mt:Jeremiah 29:10»

## In Daniel

The book of Daniel tells a series of stories about him. He dreams of a great statue with a head of gold and feet partly of iron and partly of clay, which a stone "cut out, not by hands" breaks in pieces; Daniel tells him that he is the head of gold.«mt:Daniel 2:31»«mt:Daniel 2:34»«mt:Daniel 2:38» He sets up a golden image sixty cubits high in the plain of Dura.«mt:Daniel 3:1» Three Jews refuse to worship it, telling him that their God is able to deliver them from the furnace, "but if not," they still will not bow; after their rescue the king blesses their God.«mt:Daniel 3:17»«mt:Daniel 3:18»«mt:Daniel 3:28»

Later, as he boasts, "Is not this Babylon the great, which I myself have built as a royal house?" he is driven from human society to eat grass like an ox until he lifts his eyes to heaven and his understanding returns.«mt:Daniel 4:30»«mt:Daniel 4:33»«mt:Daniel 4:34» The next chapter calls him the father of Belshazzar, who drinks from the vessels taken from Jerusalem.«mt:Daniel 5:2»

## History and the stories

The Encyclopaedia Judaica holds that the stories in Daniel are legendary and that it is hard to draw history from them. Some scholars think the king's name there stands in the place of Nabonidus, a later ruler of Babylon, because an Aramaic text from Qumran tells a similar story about Nabonidus.«ej» The Jewish Encyclopedia, a century earlier, accepted Daniel's picture of his greatness as surely correct.«je»

## In Jewish legend

Rabbinic writers often call him "the wicked one" and tell of his cruelty to the exiles. The Encyclopaedia Judaica reads much of this as a veiled attack on Rome, with Nebuchadnezzar largely standing for the Roman emperor Titus.«ej» Legend also says that he ruled even the animals and rode a lion, and that he thought himself a god.«je» Some later sources are gentler: he takes pity on the captive Jehoiachin, and he earns his world rule by an act of respect for God's name.«ej»

## In Islam

The Qur'an (17:4–7) says, in terms the Encyclopaedia Judaica calls very vague, that the Israelites sinned twice and were twice punished. In Muslim tradition Nebuchadnezzar is one of several figures proposed as the instrument of punishment, and stories grew up about his poor youth.«ej»

## In the arts

His dreams and his madness drew medieval illuminators and sculptors, and William Blake painted him crawling on all fours. Verdi's opera *Nabucco* (1842), with its chorus of Hebrew captives, "Va, pensiero," was heard by Italians as a song about their own subjection.«ej»

Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).
'''
base='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
fixed={'ej':'"Nebuchadnezzar," Bustanay Oded, Moses Aberbach, Haïm Z\'ew Hirschberg and others, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+base+'nebuchadnezzar',
'je':'"Nebuchadnezzar," Emil G. Hirsch, Ira Maurice Price, Wilhelm Bacher and Louis Ginzberg, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/11407-nebuchadnezzar'}
build(head,fixed,"","Nebuchadnezzar","King of Babylon, builder of its glory and destroyer of Jerusalem: the records, the Bible's stories and the later legends","neb",pictures=[{"search":"Ishtar Gate Pergamon Museum Berlin","caption":"The Ishtar Gate of Babylon, as reconstructed in a Berlin museum."},{"search":"William Blake Nebuchadnezzar Tate","caption":"William Blake's Nebuchadnezzar: the king, naked and long-bearded, crawls on all fours."}])
