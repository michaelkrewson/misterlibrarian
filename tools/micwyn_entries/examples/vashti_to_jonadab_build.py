import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'

def P(book,ch): return f"«src:{book} {ch}, Mister Translation|https://mistertranslation.com/{book.lower().replace(' ','-')}-{ch}.html»"
def cite(t,url): return f"«src:{t}|{url}»"
NA='https://www.newadvent.org/cathen/'
def pub(E):
    for n,t,s,body,pics in E:
        build(body+CREDIT,{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iVa=isb('V/vashti','Vashti','J. Urquhart'); iXe=isb('X/xerxes','Xerxes','B. S. Easton'); iHi=isb('H/hiram','Hiram','J. L. Cotton'); iJo=isb('J/jehonadab','Jehonadab','D. F. Roberts'); iTa=isb('T/tahpenes','Tahpenes')
jVa=ej('vashti','Vashti','Y. M. Grintz'); jVaA=ej('vashti','Vashti'); jAh=ej('ahasuerus','Ahasuerus','J. Gutmann'); jAhx=ej('ahasuerus-xerxes','Ahasuerus-Xerxes','I. Gafni and H. L. Ginsberg'); jHi=ej('hiram','Hiram','H. J. Katzenstein')
Es1=P("Esther",1)

vas=f"""**Vashti** was the queen of King Ahasuerus who refused to come when he summoned her to his banquet, and who was deposed for it.{Es1}{iVa}{jVa}

## In the book of Esther

The book says: "Vashti the queen also made a banquet for the women, in the royal house that belonged to King Ahasuerus."{Es1} On the seventh day, when the king's heart was merry with wine, he told the seven eunuchs who served before him "to bring Vashti the queen before the king with the royal crown, to show the peoples and the princes her beauty; for she was lovely to look at."{Es1} "But Vashti the queen refused to come at the king's word that was by the hand of the eunuchs. And the king was very angry, and his fury burned in him."{Es1}

The king asked: "According to the law, what is to be done with Queen Vashti, since she has not done what King Ahasuerus commanded by the hand of the eunuchs?"{Es1} Memucan answered that she had done wrong "against all the princes and against all the peoples who are in all the provinces of King Ahasuerus."{Es1} Memucan proposed a royal decree "written among the laws of Persia and Media so that it cannot pass away: that Vashti shall not come before King Ahasuerus, and let the king give her royal position to another, better than she."{Es1} The text says: "the king did according to the word of Memucan."{Es1}

## Vashti in the reference works

J. Urquhart says Vashti was the former queen of Xerxes, whom he divorced, and that the reason sometimes assigned for her refusal, that no man but the king was permitted to look upon the queen, is without foundation. Urquhart says there is no known reference to Vashti outside Esther, that the suggestion she was an inferior wife or a concubine has nothing to support it, and that she is always named "queen" except in Esther 1:19, where the decree is proposed to degrade her.{iVa}

Urquhart glosses the name as Old Persian "beautiful woman"; Y. M. Grintz says the name perhaps means "beauty" in Persian. Grintz identifies her as the wife of Ahasuerus (Xerxes, 485–465 BC), says that attempts to identify Vashti with known historical figures have not been persuasive, and that as a proper name Vashti has survived in inscriptions.{jVa} The Encyclopaedia Judaica reports that in the aggadah Vashti was the granddaughter of Nebuchadnezzar (Megillah 10a), and that her refusal is explained either by leprosy or by fear for Ahasuerus' life (Megillah 12a and Esther Rabbah 3:14).{jVaA}
"""

aha=f"""**Ahasuerus** is the king of Persia in the book of Esther, whom the reference works identify with Xerxes I of Persia.{Es1}{iXe}{jAhx}

## In the book of Esther

The book opens: "And it happened in the days of Ahasuerus — that Ahasuerus who reigned from India to Cush, over a hundred and twenty-seven provinces."{Es1} It places him "on the throne of his kingdom, which was in Susa the citadel,"{Es1} and says that "in the third year of his reign he made a banquet for all his princes and his servants."{Es1} The text says he displayed "the riches of the glory of his kingdom and the splendor of the beauty of his greatness — many days, a hundred and eighty days."{Es1}

When Queen Vashti refused his summons, "the king was very angry, and his fury burned in him."{Es1} He asked for a ruling on her, and "the king did according to the word of Memucan."{Es1} He then "sent letters to all the provinces of the king, to every province in its own script and to every people in its own language."{Es1}

## Ahasuerus in the reference works

I. Gafni and H. L. Ginsberg say the Persian king the Greeks called Xerxes I (486–465 BC) was the son of Darius I, that the consonantal Hebrew text is a close approximation of his name, and that the life of self-indulgence at court in the Scroll of Esther agrees with the Greek authors' account of him. They add that Daniel 9:1 makes Ahasuerus the father of Darius the Mede, and that one recension of Tobit has him allied with Nebuchadnezzar at the capture of Nineveh, a confusion they think later generations made with Cyaxares of Media.{jAhx} B. S. Easton says the name Xerxes is the Greek transliteration of the Persian Khshayarsha, that the same word in unpointed Hebrew was later wrongly vocalized so as to produce Ahasuerus, and that Xerxes was king of Persia in 485-465 BC. Easton says the first part of his reign was marked by the campaign into Greece beginning in 483, and that after the defeat at Salamis in 480 Xerxes himself withdrew. Easton says that during the rest of his reign Xerxes seems to have spent a listless existence, absorbed in intrigues of the harem, that Xerxes was murdered by his vizier, and that he left an unenviable reputation for caprice and cruelty.{iXe}

The Encyclopaedia Judaica gives the identification as Ahasuerus-Xerxes; J. Gutmann says that in the aggadah Ahasuerus is generally portrayed as vacillating, lacking in character, and easily swayed, but that positive aspects of his personality are also emphasized, and that he is depicted as one of the few kings in history who ruled the whole world.{jAh}
"""

hir=f"""**Hiram** was the king of Tyre who sent messengers, cedar trees and craftsmen to David, and who made a covenant with Solomon.«mt:2 Samuel 5:11»«mt:1 Kings 5:12»{iHi}{jHi}

## In the books of Samuel and Kings

"And Hiram king of Tyre sent messengers to David, and cedar trees, and craftsmen in wood and craftsmen in stone for the wall; and they built a house for David."«mt:2 Samuel 5:11» "And Hiram king of Tyre sent his servants to Solomon."«mt:1 Kings 5:1» When Hiram heard Solomon's words he rejoiced greatly and said: "Blessed be Jehovah this day, who has given to David a wise son over this great people."«mt:1 Kings 5:7» "And Jehovah gave wisdom to Solomon, as he spoke to him; and there was peace between Hiram and Solomon, and the two of them made a covenant."«mt:1 Kings 5:12»

"Hiram king of Tyre had supplied Solomon with cedar trees and cypress trees," and "King Solomon gave Hiram twenty cities in the land of Galilee."«mt:1 Kings 9:11» "And Hiram went out from Tyre to see the cities that Solomon had given him; and they were not right in his eyes."«mt:1 Kings 9:12»

## Hiram in the reference works

J. L. Cotton says Hiram was a king of Tyre on friendly terms with both David and Solomon, that Hiram furnished Solomon with skilled workmen and cedar, fir and algum trees from Lebanon for the Temple, and that Solomon gave Hiram wheat and oil each year. Cotton says Hiram contemptuously called the twenty cities in Galilee "Cabul," and that Josephus, citing the historians Dius and Menander, says Hiram was the son of Abibal, had a reign of 34 years, and died at the age of 53. Cotton adds that Phoenician historians relate that Hiram gave his daughter to Solomon in marriage, and describes a second Hiram, a skillful worker in brass and other substances, whose mother was, in Cotton's words, a woman of the tribe of Naphtali (1 Kings 7:14) and "a woman of the daughters of Dan" (2 Chronicles 2:14).{iHi}

H. J. Katzenstein says that according to Dius and Menander, preserved by Josephus, Hiram was 19 years old when he ascended the throne and reigned 34 years, about 969 to 936 BC, and that under his rule Tyre became the leading city on the Phoenician coast. Katzenstein says Hiram enlarged the island city, built new temples to Heracles (Melqart) and Astarte, and left the throne to his son, and says the date of the founding of the Temple at Jerusalem that Josephus gives from the Tyrian chronicles should be rejected and applied to the temples Hiram rebuilt in Tyre. Katzenstein also names a second Hiram, king in Tyre at the time of Tiglath-Pileser III, who is listed among the kings paying tribute to the Assyrian king and whose title "King of the Zidonians" appears on a bowl found near Limassol in Cyprus. Katzenstein describes the craftsman Hiram as a half-Phoenician, half-Israelite metal craftsman who cast the metal objects for the Temple.{jHi}
"""

jon=f"""**Jonadab son of Shimeah** was David's nephew and the friend of Amnon, a very wise man who advised Amnon and who later told David that only Amnon was dead.«mt:2 Samuel 13:3»«mt:2 Samuel 13:35»{iJo}

## In the second book of Samuel

"And Amnon had a friend, whose name was Jonadab, son of Shimeah, David's brother; and Jonadab was a very wise man."«mt:2 Samuel 13:3» Jonadab said to Amnon: "Lie down on your bed, and make yourself ill."«mt:2 Samuel 13:5»

When the report came to David that "Absalom has struck down all the king's sons,"«mt:2 Samuel 13:30» "Jonadab son of Shimeah, David's brother, answered and said":«mt:2 Samuel 13:32» "Let not my lord say that they have put to death all the young men, the king's sons; for Amnon alone is dead."«mt:2 Samuel 13:32» Jonadab "said to the king":«mt:2 Samuel 13:35» "Look, the king's sons have come; as your servant said, so it is."«mt:2 Samuel 13:35»

## Jonadab in the reference works

D. F. Roberts says Jonadab, whom the Hebrew of 2 Samuel 13:5 calls Jehonadab, was the son of Shimeah, King David's brother, and a friend and cousin of Amnon, called "a very shrewd" or "subtle" man, who planned to get Tamar to wait upon Amnon. Roberts says that two years later, when David heard that all the king's sons were assassinated, Jonadab assured him that only Amnon was killed, and that he possibly knew of Absalom's intentions. Roberts says the Septuagint, Lucian, has "Jonathan" in 2 Samuel 13:3 ff, and that 2 Samuel 21:21 mentions a son of Shimei (equated with "Shimca" and "Shammah") whose name is Jonathan. Roberts treats Jonadab son of Rechab, an ally of Jehu, as a second man of the name.{iJo}
"""

pub([("vashti","Vashti","The queen who refused the king's summons",vas,[]),
("ahasuerus","Ahasuerus","The king of Persia in the book of Esther",aha,[]),
("hiram","Hiram (king of Tyre)","The friend of David and Solomon",hir,[]),
("jonadab-shimeah","Jonadab son of Shimeah","David's nephew and Amnon's friend",jon,[])])
