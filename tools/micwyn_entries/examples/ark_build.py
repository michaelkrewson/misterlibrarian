import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''The Ark of the Covenant was the gold-covered chest that held the tablets of the covenant and stood in the innermost room of Israel's sanctuary, the Holy of Holies. It was regarded as the place where God's presence was made known. It disappears from history, and what became of it is not known.«ej»«mt:Exodus 25:22»

[[picture 1]]

## Names

The Hebrew word is *aron*, a chest. The Bible calls it the ark of the testimony, the ark of the covenant of Jehovah, the ark of God, the holy ark and other names.«ej» Critical scholars note that the older narratives call it simply the ark, or the ark of Jehovah or of God; Deuteronomy and writers influenced by it say "the ark of the covenant"; and the priestly passages say "the ark of the testimony."«je»

## Description

It was made of acacia wood, two and a half cubits long and a cubit and a half wide and high (about 4 feet 2 inches by 30 inches), and overlaid inside and out with pure gold, with a golden molding around it.«mt:Exodus 25:10»«mt:Exodus 25:11»«ej» It was carried by poles set through golden rings. On top lay a cover of solid gold with two cherubim of hammered work, one at each end, and from between them God says, "I will meet with you."«ej»«mt:Exodus 25:18»«mt:Exodus 25:22»

Exodus has the craftsman Bezalel make it.«mt:Exodus 37:1» Deuteronomy tells it differently: Moses says that he made the ark himself and put the second pair of tablets in it.«je»«mt:Deuteronomy 10:5» The tribe of Levi was set apart to carry it,«mt:Deuteronomy 10:8» and the bearers were not to touch the holy things, "lest they die."«mt:Numbers 4:15»

## What was in it

The testimony, that is the tablets, was to go inside.«mt:Exodus 25:16» At the dedication of Solomon's temple "there was nothing in the ark but the two tablets of stone."«mt:1 Kings 8:9» The letter to the Hebrews also places in it a golden jar of manna and Aaron's rod that budded.«mt:Hebrews 9:4»

## In the wilderness and the conquest

The ark went ahead of the march to seek a resting place, and as it set out Moses said, "Rise up, Jehovah, and let your enemies be scattered."«mt:Numbers 10:33»«mt:Numbers 10:35» The Encyclopaedia Judaica takes this to be an early battle song sung as the ark was carried to war.«ej» When the feet of the priests who bore it touched the Jordan, the water stood up in a heap and the people crossed.«mt:Joshua 3:15»«mt:Joshua 3:16» At Jericho seven priests with ram's horns went before it round the city until the wall fell.«mt:Joshua 6:4»«mt:Joshua 6:20»

## Captured by the Philistines

Defeated by the Philistines, Israel's elders had the ark fetched from Shiloh to save them. They lost again, the ark was taken, and the two sons of the priest Eli died.«mt:1 Samuel 4:3»«mt:1 Samuel 4:11» Set up in the temple of the god Dagon at Ashdod, it was found next morning with Dagon fallen on his face before it, and the morning after with his head and hands broken off.«mt:1 Samuel 5:3»«mt:1 Samuel 5:4» Plagues followed the ark from city to city, and after seven months the Philistines sent it home on a cart with golden offerings.«je» The cows went straight to Beth-shemesh.«mt:1 Samuel 6:12» There men who gazed at the ark were struck down,«mt:1 Samuel 6:19» and it was moved to Kiriath-jearim, to the house of Abinadab.«mt:1 Samuel 7:1»

[[picture 2]]

## To Jerusalem

David set out to bring it to his new capital. On the way the oxen let it slip, Uzzah put out his hand to it, and "God struck him down there."«mt:2 Samuel 6:6»«mt:2 Samuel 6:7» The ark waited three months in the house of Obed-edom and was then brought up, with David "whirling with all his might before Jehovah."«je»«mt:2 Samuel 6:14» It still went out with the army,«mt:2 Samuel 11:11» but when David fled from his son Absalom he sent it back to the city.«mt:2 Samuel 15:25» Solomon placed it in the Holy of Holies of the temple, and a cloud filled the house.«mt:1 Kings 8:9»«mt:1 Kings 8:11» After that there is no record of its being carried out again.«ej»

## What became of it

It is not listed among the temple vessels taken to Babylon or among those brought back. Jeremiah (3:16) speaks of a time when the ark will no longer be needed, and from his words it may be inferred that it was already gone before the first temple fell; it was certainly not in the second temple.«ej» A scholar cited in 1906, Couard, proposed that the Egyptian king Shishak carried it off in the reign of Rehoboam.«je»

Tradition supplied other answers. A story in 2 Maccabees says that Jeremiah hid it in a cave on the mountain from which Moses saw the land.«ej» Rabbis variously held that it was taken to Babylon, that it was buried under the floor of the temple's woodshed, or that King Josiah hid it so that it could not be taken.«ej»

## In rabbinic legend

Two jets of fire from between the cherubim cleared snakes, scorpions and thorns from Israel's path. The cows that drew it home from the Philistines broke into song. It took up no room at all in the Holy of Holies, and it stood at the very center of the world. Some said there were two arks, one for the Torah and one for the broken first tablets; others that whole and broken tablets lay together, which teaches that a scholar who has forgotten his learning is still owed respect.«ej»

## In the Qur'an and Muslim tradition

The Qur'an names the ark (*tabut*) as the sign of Saul's kingship: it would return carried by angels, bringing *sakinah*, tranquillity, and relics of the families of Moses and Aaron. Later writers said that it had come down from paradise with Adam, and one early authority that it lies in the Lake of Tiberias until the last day.«je»

## Critical scholarship

Sacred chests are known among other peoples. The Jewish Encyclopedia reported the view of Wellhausen and other critics that the ark began as a movable sanctuary, perhaps of the Joseph tribes, and may first have held a sacred stone rather than written tablets.«je» The Encyclopaedia Judaica judges that the proposed Arabian parallels do not really resemble it. It points instead to the ancient custom of laying treaties at the feet of a god, as an explanation for keeping the tablets of the covenant in a chest that was thought of as God's footstool.«ej»

Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).
'''
fixed={'ej':'"Ark of the Covenant," Yehoshua M. Grintz and Harry Freedman, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/ark-covenant',
'je':'"Ark of the Covenant," Morris Jastrow Jr., George A. Barton and others, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/1777-ark-of-the-covenant'}
build(head,fixed,"","Ark of the Covenant","The gold-covered chest of the tablets: how it is described, where it went, and the question of what became of it","ark",pictures=[{"search":"James Tissot The Ark Passes Over the Jordan","caption":"James Tissot's painting of priests carrying the ark across the Jordan."},{"search":"Nicolas Poussin The Plague of Ashdod","caption":"The Plague at Ashdod, a copy after Poussin: the Philistine city struck while it held the ark."}])
