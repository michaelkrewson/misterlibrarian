import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''Sihon was an Amorite king whose capital was Heshbon, east of the Jordan, where ruins are found at the modern Hasban.«jeH» In the Bible he refuses to let Israel cross his land, fights them at Jahaz and is defeated, and Israel takes his kingdom.«ej»«je»«mt:Numbers 21:23»«mt:Numbers 21:24»

[[picture 1]]

## His kingdom

The usual borders are the brook Arnon in the south, the Jabbok in the north, the desert in the east and the Jordan in the west.«mt:Judges 11:22» The book of Joshua adds the Arabah valley up to the sea of Chinneroth, the Sea of Galilee.«mt:Joshua 12:2»«mt:Joshua 12:3» Joshua also names five princes of Midian as his vassals.«mt:Joshua 13:21»«je»

Part of this land had been Moab's. Heshbon "was the city of Sihon," who had fought the former king of Moab and taken all his land as far as the Arnon.«mt:Numbers 21:26»

## The war with Israel

Israel sends messengers asking to pass through. They will not turn aside into field or vineyard or drink well water, but will keep to the king's road.«mt:Numbers 21:21»«mt:Numbers 21:22» Sihon refuses, gathers all his people and attacks at Jahaz. Israel takes his land from the Arnon to the Jabbok and settles in Heshbon and its surrounding towns.«mt:Numbers 21:23»«mt:Numbers 21:24»«mt:Numbers 21:25»

Deuteronomy retells the story as Moses' memory of it. God has already given Sihon into Israel's hand, although Moses sends "words of peace";«mt:Deuteronomy 2:24»«mt:Deuteronomy 2:26» the king refuses because "Jehovah your God had made his spirit stubborn and strengthened his heart."«mt:Deuteronomy 2:30» The victory is total: every city is "devoted … to destruction," men, women and children, with no survivor.«mt:Deuteronomy 2:34»

## The song of Heshbon

Numbers quotes an old poem of the "ballad-makers": "Come to Heshbon! Let the city of Sihon be built and established!" A fire goes out from the town of Sihon and devours Ar of Moab. Woe is pronounced on the people of the god Chemosh, who has made his sons fugitives and his daughters captives to "Sihon king of the Amorite."«mt:Numbers 21:27»«mt:Numbers 21:28»«mt:Numbers 21:29» The Encyclopaedia Judaica calls the poem an echo of the conquest preserved by ballad singers.«ej»

## Memory

Sihon is usually named together with Og, king of Bashan, whom Israel defeats next.«mt:Numbers 21:33»«mt:Numbers 21:34» The two become the example of what God will do again,«mt:Deuteronomy 31:4» and Rahab in Jericho says that her people have heard of their end.«mt:Joshua 2:10» The book of Judges retells the war to argue that Israel took this land from the Amorites.«mt:Judges 11:19»«mt:Judges 11:23» Psalm 136 also remembers him as a mighty king struck down.«je»

## History

Scholars differ about how much Sihon ruled. M. Noth argued that he held only the district around Heshbon, and that the wide borders given in passages such as Judges 11:22 reflect the later Israelite occupation of the region. Others hold that he had power over several Amorite and Midianite principalities in southern Gilead.«ej»

## In rabbinic legend

The rabbis made Sihon the brother of Og, both of them grandsons of the fallen angel Shamhazai, and his equal in size and courage. They explained his name by comparing him to the swift foals of the desert and identified him with the Canaanite king of Arad. In one telling God led him to gather his whole army into one place, because Israel could hardly have taken his towns one by one; in another he could be beaten only after his guardian angel had been put under Moses.«je»

Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).
'''
fixed={'jeH':'"Heshbon," Emil G. Hirsch and Max Schloessinger, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/7642-heshbon',
'ej':'"Sihon," *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/sihon',
'je':'"Sihon," Emil G. Hirsch, Jacob Zallel Lauterbach and Wilhelm Bacher, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/13655-sihon'}
build(head,fixed,"","Sihon","The Amorite king of Heshbon who barred Israel's way and lost his kingdom","sihon",pictures=[{"search":"Tell Hisban Heshbon Jordan ruins","caption":"Ruins at Hisban in Jordan, the place identified with ancient Heshbon."}])
