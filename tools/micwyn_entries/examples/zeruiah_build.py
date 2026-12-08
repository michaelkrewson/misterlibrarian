import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Zeruiah was a kinswoman of King David, called his sister in the book of Chronicles, and the mother of three of his leading soldiers: Joab, Abishai and Asahel.«easton»«mt:2 Samuel 2:18»

[[picture 1]]

## Her family

Chronicles lists Zeruiah and Abigail as sisters of David.«jeNa» The book of Samuel adds a puzzle: it calls Abigal "the daughter of Nahash," and sister of Zeruiah, although David's father was Jesse.«mt:2 Samuel 17:25»

Several explanations have been offered. The rabbis said that Nahash was another name for Jesse. Others have suggested that Nahash was the name of David's mother, or that he was her first husband, which would make Zeruiah and Abigail David's half-sisters. Julius Wellhausen thought that "Nahash" had slipped into the verse by a copyist's mistake.«jeNa»

## Known by their mother

Her sons are regularly named after her: "Joab son of Zeruiah," "Abishai son of Zeruiah."«mt:2 Samuel 2:13»«mt:1 Samuel 26:6» Asahel was buried in the tomb "of his father" at Bethlehem.«mt:2 Samuel 2:32»

[[picture 2]]

## The sons of Zeruiah

Joab commanded David's army.«mt:2 Samuel 8:16» Abishai was a leader among David's warriors and once saved the king's life.«mt:2 Samuel 23:18»«mt:2 Samuel 21:17» Asahel, "light of foot, like one of the gazelles," was killed while pursuing Abner, the commander of Saul's army, and his brothers afterwards killed Abner in revenge.«mt:2 Samuel 2:18»«mt:2 Samuel 2:8»«jeAs»«jeAbi»

David found them hard to control. After Abner's death he says that "these men, the sons of Zeruiah, are too hard for me,"«mt:2 Samuel 3:39» and when Abishai wants to execute Shimei for cursing the king, David answers, "What to me and to you, sons of Zeruiah?"«mt:2 Samuel 16:9»«mt:2 Samuel 16:10»«mt:2 Samuel 19:22»
'''+CREDIT
fixed={'easton':'"Zeruiah," M. G. Easton, *Easton\'s Bible Dictionary* (1897), on Wikisource: https://en.wikisource.org/wiki/Easton%27s_Bible_Dictionary_(1897)/Zeruiah',
'jeAbi':'"Abishai," Charles Foster Kent and Louis Ginzberg, *The Jewish Encyclopedia* (1906): '+JE+'328-abishai',
'jeNa':'"Nahash," M. Seligsohn and others, *The Jewish Encyclopedia* (1906): '+JE+'11276-nahash',
'jeAs':'"Asahel," Morris Jastrow Jr., Louis Ginzberg and others, *The Jewish Encyclopedia* (1906): '+JE+'1872-asahel'}
build(head,fixed,"","Zeruiah","David's sister, and the mother of Joab, Abishai and Asahel","zeruiah",pictures=[{'search': 'Joab Abner', 'caption': 'Joab killing Abner, on a painted roundel in the Metropolitan Museum.'}, {'search': 'David Abishai Saul sleeping', 'caption': "An old engraving of David taking Saul's spear and water jug as Saul sleeps."}])
