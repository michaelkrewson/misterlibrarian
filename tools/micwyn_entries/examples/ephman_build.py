import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''Ephraim and Manasseh were the two sons of Joseph, born in Egypt, whom Jacob adopted as his own, so that each became the ancestor of a tribe of Israel. Manasseh was the elder; Ephraim became the greater.«ejE»«ejM»

[[picture 1]]

## Birth and names

Their mother was "Asenath the daughter of Potiphera priest of On."«mt:Genesis 41:50» Joseph named the firstborn Manasseh, "for God has made me forget all my toil, and all my father's house," and the second Ephraim, "for God has made me fruitful in the land of my affliction."«mt:Genesis 41:51»«mt:Genesis 41:52» Most scholars accept that Ephraim comes from the root for being fruitful, and take it to have been first the name of a district, meaning something like "fertile land."«ejE» Chronicles preserves a different tradition, in which Ephraim and his family live in Canaan, with nothing about a birth in Egypt.«ejE»

## The crossed hands

Jacob claims both boys: "Ephraim and Manasseh, like Reuben and Simeon, shall be mine."«mt:Genesis 48:5» In blessing them "he crossed his hands knowingly," laying his right hand on the younger.«mt:Genesis 48:14» Joseph tries to move it, and Jacob refuses: Manasseh also will be great, "but truly his younger brother will be greater than he."«mt:Genesis 48:19» "And he set Ephraim before Manasseh."«mt:Genesis 48:20» The blessing, "God make you like Ephraim and like Manasseh," is still said by Jewish parents over their sons on the eve of the Sabbath and holy days.«mt:Genesis 48:20»«jeM»

Both encyclopedias read the scene as an explanation, told as a family story, of why the younger tribe came to dominate the elder.«ejE»«jeE»

## One house or two tribes

Some texts treat the two as a single "house of Joseph." The sons of Joseph complain to Joshua that they have been given only "one lot," though they are "a numerous people," and are told to clear ground in the forest.«mt:Joshua 17:14»«mt:Joshua 17:15» Jacob's last blessing names Joseph alone, while the blessing of Moses speaks of "the ten thousands of Ephraim" and "the thousands of Manasseh."«mt:Genesis 49:22»«mt:Deuteronomy 33:17»

The lists of the twelve tribes come in two forms, one counting Joseph and Levi, the other counting Ephraim and Manasseh and leaving Levi out. It is commonly held that the first is older, though Norman Gottwald, writing in the Encyclopaedia Judaica, notes that the opposite can be argued. He adds that some scholars think the two tribes were of separate origin and entered the land separately.«ejM»

## The land

Together they held the central hill country, with Manasseh to the north of Ephraim, from near Bethel up to the plain of Jezreel, the region later called Samaria.«ejM» Ephraim's hills were among the most fertile in the country and held Shechem and the sanctuary at Shiloh.«ejE»«jeE» The exact borders are uncertain, and the biblical data do not fully agree.«jeE»«ejE»

Manasseh alone had land on both sides of the Jordan. "The children of Machir son of Manasseh went to Gilead and captured it," and Jair took the region of Argob.«mt:Numbers 32:39»«mt:Deuteronomy 3:14» In the west, "the sons of Manasseh could not drive out the inhabitants" of certain cities.«mt:Joshua 17:12»

The census figures in Numbers show the two changing places: at the end of the wilderness years Manasseh counts 52,700 and Ephraim 32,500.«mt:Numbers 26:34»«mt:Numbers 26:37»

## The daughters of Zelophehad

A law of inheritance comes from a family of Manasseh. Five sisters whose father left no son ask for a share, and Jehovah answers that they "speak rightly."«mt:Numbers 27:1»«mt:Numbers 27:7»

## Leaders and quarrels

Joshua was an Ephraimite and was buried "in the hill country of Ephraim."«mt:Joshua 24:30»«ejE» Gideon, from Manasseh, soothes an angry Ephraim with a proverb: "Is not the gleaning of Ephraim better than the vintage of Abiezer?"«mt:Judges 8:2» A later quarrel, with Jephthah's men of Gilead, ends at the fords of the Jordan, where fugitives who could only say "Sibboleth" for "Shibboleth" were killed, and "there fell at that time, of Ephraim, forty-two thousand."«mt:Judges 12:6»

## Ephraim and the northern kingdom

The man who split the kingdom of David and Solomon was "Jeroboam son of Nebat, an Ephraimite," who then built up Shechem in the hill country of Ephraim.«mt:1 Kings 11:26»«mt:1 Kings 12:25» From then on Ephraim was the leading tribe of the north, and from about 745 BCE its name served as another name for the northern kingdom itself.«ejE»«jeE» The prophets use it so. In Jeremiah, Jehovah says, "Ephraim is my firstborn," and "Is Ephraim a precious son to me? … therefore my heart yearns for him."«mt:Jeremiah 31:9»«mt:Jeremiah 31:20»

Manasseh, the Jewish Encyclopedia says, gradually lost prominence and finally its identity, being absorbed into the people of the land.«jeM»

## In rabbinic legend

The rabbis explained the preference for Ephraim by his modesty, and listed the ways it held afterward: Joshua came before Gideon, and Jeroboam before Jehu.«jeE»«ejE» One legend says the Ephraimites left Egypt thirty years too early and were cut down by the Philistines, and that theirs were the dry bones Ezekiel saw come to life.«ejE» One of two expected Messiahs was to come from Ephraim, preparing the way for the son of David.«ejE» Manasseh appears as his father's right hand: the interpreter between Joseph and his brothers, the steward of his house, and strong enough to seize Simeon.«ejM»

## A note on names

King Manasseh of Judah, who reigned centuries later, is a different person. So is the town called Ephraim to which Jesus withdrew.«jeM»«mt:John 11:54»
'''
fixed={'ejE':'"Ephraim," *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ephraim-1',
'ejM':'"Manasseh," Norman K. Gottwald, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/manasseh',
'jeE':'"Ephraim," Emil G. Hirsch, Eduard König, Solomon Schechter and Isaac Broydé, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/5793-ephraim',
'jeM':'"Manasseh," Joseph Jacobs, William Rosenau, Frank Knight Sanders and others, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/10343-manasseh'}
build(head,fixed,"","Ephraim and Manasseh","Joseph's two sons and the two tribes named for them: the crossed hands, the central hill country, and how Ephraim's name came to stand for the north","ephman",pictures=[{"search":"Rembrandt Jacob blessing the sons of Joseph","caption":"Provisional."}])
