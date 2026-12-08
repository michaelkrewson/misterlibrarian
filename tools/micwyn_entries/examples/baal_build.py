import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
J='«src:Judges 2, Mister Translation|https://mistertranslation.com/judges-2.html»'
head='''Baal was a storm and rain god of the Canaanites, the most popular figure of their pantheon, and in the Hebrew Bible the god whose worship the prophets oppose again and again.«nce»«ej» The word is an ordinary Semitic noun for "owner," "master" or "husband."«ej»«je»

[[picture 1]]

## The word and the name

In Hebrew a "baal" can be the owner of a house, of land or of an animal, or a husband; a "baal of dreams" is a dreamer and a "baal of wings" a bird. Applied to a divinity it meant the one who possessed or controlled a place or a thing.«je» By the 15th or 14th century BCE it was used almost entirely as the proper name of one god, also known as Hadad.«nce»«ej»

## One god or many

The Bible speaks of "the Baals,"'''+J+''' and of local forms such as Baal-peor.«mt:Numbers 25:3» Scholars have explained this differently. The Jewish Encyclopedia held that many places had each their own "owner" of the soil, which is why so many place names begin with Baal, and that there was no single Baal common to all Canaan.«je» The New Catholic Encyclopedia holds that the plural reflects one god worshiped at many sanctuaries.«nce» The Encyclopaedia Judaica finds that, whatever lesser baals there were, the tablets of Ugarit show the word to have been the usual name of the great weather god of Syria and Palestine before Israel.«ej»

## Titles and home

He is "Mighty Baal," "Prince, Lord of Earth" and "Cloud Rider," a title with a close parallel in Psalm 68.«ej» His voice was the thunder.«nce» The Ugaritic texts call him both son of Dagon and son of El, head of the gods.«ej» His home was a mountain north of Ugarit, the later Mount Casius.«ej»

## The myths of Ugarit

Baal defeats the sea god Yamm with weapons made by the craftsman god and so wins kingship among the gods. A palace is built for him, and when at last a window is cut in it he sends out his voice, shaking the earth and scattering his enemies. Then he faces Mot, Death. He submits and goes down to the underworld; El and the goddess Anath mourn him; Anath, his sister and consort, destroys Mot; and El learns in a dream that Baal lives, because the skies rain oil and the valleys flow with honey. Later the two fight again, and neither is finally destroyed.«ej»

The myths follow the needs of a land watered by rain rather than by great rivers: Baal stands for the life-giving rains, Mot for drought, barrenness and death.«ej»

[[picture 2]]

## In Israel

The Jewish Encyclopedia held that the Israelites, formerly nomads, took up the cult from Canaanite farmers when they settled, along with the festivals of the agricultural year, and that the God of Israel himself came to be worshiped with rites belonging to Baal.«je» "Baal," meaning lord, could be used of Israel's God, and names such as Ish-baal and Meribbaal occur in Saul's family. Later scribes often replaced the element with *bosheth*, "shame," giving forms such as Mephibosheth.«nce»«je»

Judges tells of Israel forsaking Jehovah to serve Baal and the goddesses called Ashtaroth.'''+J+''' King Ahab marries Jezebel of Sidon, serves Baal and builds him an altar and a temple in Samaria.«mt:1 Kings 16:31»«mt:1 Kings 16:32» The Jewish Encyclopedia took the god of this official cult to be Melkart, the chief god of the Phoenicians.«je»

The great confrontation is on Mount Carmel. Elijah asks, "How long will you go limping on the two opinions?"«mt:1 Kings 18:21» Baal's prophets call on him from morning until noon, limping around the altar and gashing themselves, while Elijah mocks that perhaps their god is asleep. No one answers.«mt:1 Kings 18:26»«mt:1 Kings 18:27»«mt:1 Kings 18:28» Then fire falls on Elijah's offering, and the people cry, "Jehovah, he is God!"«mt:1 Kings 18:38»«mt:1 Kings 18:39»

## Purges and return

According to the books of Kings and Chronicles, Jehu massacred Baal's worshipers in the north, yet the cult returned. In Judah it was promoted by Athaliah, Ahab's daughter, and later by Ahaz and Manasseh; Hezekiah tried to remove it, and Josiah cleared the temple of the vessels made for Baal.«ej»«nce» Jeremiah denounces high places where children were burned to Baal.«mt:Jeremiah 19:5» The Jewish Encyclopedia doubted that child sacrifice really belonged to the inland worship of Baal and argued that the verse should be corrected from the Greek translation.«je»

## The rites

Offerings of crops and firstborn animals are known; much else about the popular cult is not.«je» The prophets accuse it of sexual excess, and some modern writers have taken it to have been a fertility cult with such practices.«ej»«nce»«je»

## Baal and the God of Israel

The prophets insist that it is Jehovah, not Baal, who gives and withholds the rain. Titles and portions of poetry belonging to Baal were applied to Israel's God, and biblical pictures of God's victory over the sea echo Baal's. The borrowing required deep change: a dry summer could not mean that God had died.«ej»

## Later echoes

Baal's title "Prince" (zbl) is preserved in the name behind Baal-zebub of Ekron, and in the New Testament Beelzebul or Beelzeboul, "the ruler of the demons."«ej»«mt:Matthew 12:24» In the Qur'an the word usually means "husband"; in one passage (37:125) Elijah reproaches his people for invoking a "baal," which an early interpreter read as "lord" and most later Muslims as the name of a golden idol.«je»
'''+CREDIT
fixed={'ej':'"Baal Worship," Marvin H. Pope, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'baal-worship',
'je':'"Ba\'al and Ba\'al-Worship," Morris Jastrow Jr., J. Frederic McCurdy and Duncan B. McDonald, *The Jewish Encyclopedia* (1906): '+JE+'2236-baal-and-baal-worship',
'nce':'"Baal," H. Mueller, *New Catholic Encyclopedia*, via Encyclopedia.com: '+EJ+'baal'}
build(head,fixed,"","Baal","The storm god of Canaan: his myths, his worship and his long contest in the Bible","baal",pictures=[{"search":"Baal bronze figurine Ugarit Louvre","caption":"A small bronze figure of Baal."},{"search":"Lucas Cranach Elijah and the Priests of Baal","caption":"Cranach's painting of Elijah and the priests of Baal on Mount Carmel."}])
