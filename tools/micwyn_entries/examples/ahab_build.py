import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Ahab, son of Omri, was king of the northern kingdom of Israel for twenty-two years, ruling from Samaria in the ninth century BCE.«mt:1 Kings 16:29»«ej» The book of Kings condemns him above all earlier kings of Israel.«mt:1 Kings 16:30» Other evidence shows him to have been a considerable military power.«ej»«je»

## Alliances and Baal worship

Ahab kept his father's friendly relations with Judah and Phoenicia.«ej» He married Jezebel, daughter of Ethbaal king of the Sidonians, served Baal, and built him an altar and a house in Samaria.«mt:1 Kings 16:31»«mt:1 Kings 16:32» The alliance brought trade and wealth.«je» Kings mentions the "house of ivory" that he built.«mt:1 Kings 22:39»

[[picture 1]]

## Elijah

The prophet Elijah told him that there would be no dew or rain except by his word.«mt:1 Kings 17:1» Jezebel meanwhile cut off Jehovah's prophets.«mt:1 Kings 18:4» When the two met again Ahab called him "troubler of Israel," and Elijah returned the charge.«mt:1 Kings 18:17»«mt:1 Kings 18:18» The contest on Mount Carmel followed, ending in the killing of the prophets of Baal and in heavy rain.«mt:1 Kings 18:19»«mt:1 Kings 18:40»«mt:1 Kings 18:45»

## Naboth's vineyard

Naboth refused to give up his ancestral vineyard beside the king's house.«mt:1 Kings 21:2»«mt:1 Kings 21:3» Jezebel had him condemned on false testimony and stoned, and Ahab went to take the vineyard.«mt:1 Kings 21:7»«mt:1 Kings 21:13»«je»«mt:1 Kings 21:16» Elijah confronted him: "Have you murdered, and also taken possession?"«mt:1 Kings 21:18»«mt:1 Kings 21:19» Ahab put on sackcloth and fasted, and the disaster on his house was put off to his son's days.«mt:1 Kings 21:27»«mt:1 Kings 21:29»

## Wars

Ben-hadad of Aram besieged Samaria and was beaten.«mt:1 Kings 20:1»«mt:1 Kings 20:21» After a second victory Ahab spared him and made a covenant that returned cities and gave Israel trading quarters in Damascus.«mt:1 Kings 20:34»«ej»

## Ahab outside the Bible

[[picture 2]]

The Assyrian king Shalmaneser III records that Ahab joined a coalition that fought him at Karkar in 853 BCE,«ej» bringing 2,000 chariots and 10,000 foot soldiers.«ej»«je» The Assyrian claimed victory. The *Jewish Encyclopedia* accepted that he won,«je» while the *Encyclopaedia Judaica* concludes that the battle ended at best in a stalemate for him.«ej»

## Death

With Jehoshaphat of Judah, Ahab tried to recover Ramoth-gilead.«ej» He went into battle in disguise, was struck by an arrow shot by a man "in his innocence," and died at evening.«mt:1 Kings 22:4»«mt:1 Kings 22:30»«mt:1 Kings 22:34»«mt:1 Kings 22:35» He was buried in Samaria, and dogs licked the blood washed from his chariot.«mt:1 Kings 22:37»«mt:1 Kings 22:38» Kings says that Mesha of Moab, who had paid tribute to Israel, rebelled when Ahab died,«mt:2 Kings 3:4»«mt:2 Kings 3:5» though it is not certain whether Moab broke free before or after that.«ej»

## Reputation

Micah later spoke of "the work of the house of Ahab" as a reproach.«mt:Micah 6:16» Rabbinic tradition lists him among the wicked kings who have no share in the world to come, yet also credits him with honoring scholars and with real repentance.«je»
'''+CREDIT
fixed={'ej':'"Ahab," Bustanay Oded, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'ahab-0',
'je':'"Ahab," J. Frederic McCurdy and Kaufmann Kohler, *The Jewish Encyclopedia* (1906): '+JE+'955-ahab'}
build(head,fixed,"","Ahab (king of Israel)","The king of Israel who married Jezebel","ahab",pictures=[{'search': 'Samaria ivory', 'caption': 'Ivory carving from Samaria.'}, {'search': 'Kurkh Monolith Shalmaneser III', 'caption': 'A carving of Shalmaneser III with cuneiform writing.'}])
