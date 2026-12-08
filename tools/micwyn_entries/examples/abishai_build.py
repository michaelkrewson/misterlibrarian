import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Abishai was a nephew of King David and one of his foremost soldiers, the son of Zeruiah and the brother of Joab and Asahel.«ej»

[[picture 1]]

## In Saul's camp

While David is a fugitive, he asks who will go down with him by night into Saul's camp, and Abishai volunteers.«mt:1 Samuel 26:6» Finding the king asleep, Abishai asks to pin him to the ground with his own spear: "once; and I will not do it to him twice." David forbids him to harm "Jehovah's anointed," and they leave with the spear and the water jug.«mt:1 Samuel 26:8»«mt:1 Samuel 26:9»«mt:1 Samuel 26:12»

## Abner

After Abner, the commander of Saul's army, killed Asahel in battle, "Joab and Abishai his brother killed Abner."«mt:2 Samuel 3:30» The ancient Greek translation reads the verse differently, saying that the brothers lay in wait for Abner, but David evidently held them guilty.«ej»«mt:2 Samuel 3:39»

## Commander

Against the Ammonites and Aramaeans, Joab puts Abishai in charge of part of the army, and the Ammonites flee before him.«mt:2 Samuel 10:10»«mt:2 Samuel 10:14» In Absalom's revolt he commands a third of David's forces.«mt:2 Samuel 18:2» He is sent to pursue the rebel Sheba son of Bichri.«mt:2 Samuel 20:6» In a war with the Philistines, when David grows faint and the giant Ishbi-benob means to kill him, Abishai strikes the Philistine down; David's men then swear that the king shall not go out to battle with them again.«mt:2 Samuel 21:15»«mt:2 Samuel 21:16»«mt:2 Samuel 21:17»

[[picture 2]]

## Among the warriors

He "brandished his spear over three hundred slain" and had a name among David's elite, as the most honored of a group of three and their captain, although he did not reach the rank of "the three."«mt:2 Samuel 23:18»«mt:2 Samuel 23:19»

## Character

Abishai was quick to propose killing. When Shimei cursed David, he twice urged putting him to death, and David rebuked the "sons of Zeruiah."«mt:2 Samuel 16:9»«mt:2 Samuel 16:10»«mt:2 Samuel 19:21»«mt:2 Samuel 19:22» The Jewish Encyclopedia of 1906 described him as relentless toward enemies and loyal to family and king, a type of the soldiers of fortune whose devotion made David master of the land.«je»

## In rabbinic legend

The rescue from Ishbi-benob grew into a long story. Satan lures David across the Philistine border, where the giant, a brother of Goliath, seizes him. Abishai learns of the danger by a miracle, and the earth contracts to speed him there. The giant throws David into the air to fall on a planted spear, but Abishai speaks the divine name and David hangs suspended until he can come down safely.«ej»
'''+CREDIT
fixed={'ej':'"Abishai," *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'abishai',
'je':'"Abishai," Charles Foster Kent and Louis Ginzberg, *The Jewish Encyclopedia* (1906): '+JE+'328-abishai'}
build(head,fixed,"","Abishai","David's nephew, a fierce and loyal commander","abishai",pictures=[{'search': 'David Abishai water painting', 'caption': 'Abishai kneeling before David, in a painting by Konrad Witz.'}, {'search': 'Joab Abner', 'caption': 'A roundel showing Joab killing Abner, the death in which Abishai shared.'}])
