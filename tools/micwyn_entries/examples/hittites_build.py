import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''"Hittites" names two things that should be kept apart: an ancient people of Anatolia, in what is now Turkey, who built an empire in the second millennium BCE, and a people the Bible places among the inhabitants of Canaan. The Encyclopaedia Judaica concludes that the Anatolian empire seems to have left no trace in the Hebrew Bible.«ej»

[[picture 1]]

## In the Bible: a people of Canaan

Genesis traces them to Heth, a son of Canaan.«mt:Genesis 10:15» They stand in the lists of the peoples whose land is promised to Israel, as in "the Canaanite and the Hittite and the Amorite and the Perizzite and the Hivite and the Jebusite."«mt:Genesis 15:20»«mt:Exodus 3:8» Deuteronomy names them first among "seven nations greater and mightier than you," to be devoted to destruction.«mt:Deuteronomy 7:1»«mt:Deuteronomy 20:17» The scouts report that "the Hittite and the Jebusite and the Amorite dwell in the hill country."«mt:Numbers 13:29»

## The cave at Machpelah

The fullest scene is Abraham's purchase of a grave. He tells the sons of Heth, "I am a resident alien and a settler among you," and buys from Ephron the Hittite a field and its cave for "four hundred shekels of silver."«mt:Genesis 23:4»«mt:Genesis 23:10»«mt:Genesis 23:16» Abraham is buried there, and Jacob asks to be laid in the same cave.«mt:Genesis 25:9»«mt:Genesis 49:29» Esau, for his part, married two Hittite women.«mt:Genesis 26:34»

## In the days of the kings

David has a companion called Ahimelech the Hittite, and Bathsheba is the "wife of Uriah the Hittite."«mt:1 Samuel 26:6»«mt:2 Samuel 11:3» Solomon puts the remaining Hittites and others to forced labor, and also takes Hittite women among his wives.«mt:1 Kings 9:20»«mt:1 Kings 9:21»«mt:1 Kings 11:1» In a later story an Aramean army flees, believing that Israel has hired "the kings of the Hittites and the kings of Egypt" against them.«mt:2 Kings 7:6»

## The empire in Anatolia

The name comes from Hatti, the land inside the great bend of the Halys river, with its capital at the site now called Boghazköy, about 100 miles east of Ankara. The rulers spoke an Indo-European language, which they themselves called Nesian. They had come in among an older people, the Hattians, and took over much of their culture and religion.«ej»

Their early king Mursili I raided Babylon, ending its first dynasty (1595 BCE in the middle chronology). The empire reached its height under Suppiluliuma I in the fourteenth century, who broke the kingdom of Mitanni and took much of Syria. So great was his standing that the widow of Tutankhamun wrote asking for one of his sons as husband and king of Egypt; the prince was killed on arrival.«ej»

At Kadesh on the Orontes King Muwatalli fought Ramesses II, and both sides claimed victory. Hattusili III later made peace with Ramesses and gave him a daughter in marriage. Not long after 1200 BCE the empire was destroyed. Burnt layers mark the end, but how it happened and by whom is not known; Egyptian records speak of an attack by the "Peoples of the Sea."«ej»

## The later Hittite states

Small kingdoms in southern Anatolia and Syria carried on the name, writing in a pictorial script. Their inscriptions are in Luwian, a language related to Hittite but distinct, and the script was read only from the 1930s, helped later by a bilingual Hittite and Phoenician inscription found at Karatepe. Some of these states passed to Aramean rulers; Carchemish held out until Assyria made it a province in 717 BCE.«ej» The biblical passages about kings of the Hittites and about Solomon's time clearly refer to these later states.«ej»

## Why does the Bible put Hittites in Canaan?

The Anatolian empire never included Palestine. The Encyclopaedia Judaica reviews attempts to explain the mention of early Hittites there, through a type of pottery or a record of a Hittite migration to "Egypt," and finds neither convincing. Its own view is that the biblical writers used "Hittite" and "Canaanite," mostly in a disparaging way, for the earlier inhabitants of the country. It also notes that Assyrian usage had by the eighth century stretched "Hatti land" to cover everything from the Euphrates to the Mediterranean.«ej»

## An older view

The Jewish Encyclopedia of 1906 was written before the Hittite writings could be read. It treated the biblical Hittites and the people of the monuments as one race and judged the language still an open problem, listing theories that ran from Georgian to Armenian kinship.«je» Much of that article has been overtaken, and it is useful now mainly as a picture of what was known then.
'''
fixed={'ej':'"Hittites," Hans G. Güterbock, S. David Sperling and Ignace J. Gelb, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/hittites',
'je':'"Hittites," Richard Gottheil and Louis H. Gray, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/7774-hittites'}
build(head,fixed,"","Hittites","The Bible's Hittites of Canaan and the empire of Anatolia: what connects them and what does not","hittites",pictures=[{"search":"Lion Gate Hattusa","caption":"Provisional."}])
