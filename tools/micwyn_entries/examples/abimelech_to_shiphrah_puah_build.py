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
iAb=isb('A/abimelech','Abimelech','E. Mack'); iZe=isb('Z/zedekiah-%281%29','Zedekiah (1)','J. A. Lees'); iAd=isb('A/adoni-zedek','Adoni-zedek','E. Mack'); iHa=isb('H/hadad','Hadad','G. R. Hovey'); iSh=isb('S/shiphrah','Shiphrah'); iEd=isb('E/edom-edomites','Edom; Edomites','W. Ewing'); jEd=ej('edom','Edom','I. Avishur')
jAb=ej('abimelech','Abimelech','H. Reviv'); jMi=ej('micaiah','Micaiah'); jAd=ej('adoni-zedek','Adoni-zedek'); jSP=ej('shiphrah-and-puah','Shiphrah and Puah')
Ex1=P("Exodus",1)

abi=f"""**Abimelech** was the son of Jerubbaal, that is Gideon, by his concubine in Shechem, whom the men of Shechem made king and who was prince over Israel three years.«mt:Judges 8:31»«mt:Judges 9:6»«mt:Judges 9:22»{iAb}{jAb}

## In the book of Judges

"His concubine who was in Shechem also bore him a son, and he named him Abimelech."«mt:Judges 8:31» The text speaks of "the house of Jerubbaal, that is Gideon."«mt:Judges 8:35» Abimelech son of Jerubbaal went to Shechem, to his mother's brothers, and spoke to them,«mt:Judges 9:1» asking them to say in the hearing of the men of Shechem: "Which is better for you, that all seventy sons of Jerubbaal rule over you, or that one man rules over you?"«mt:Judges 9:2» "He went to his father's house at Ophrah and killed his brothers, the seventy sons of Jerubbaal, on one stone; but Jotham the youngest son of Jerubbaal was left, for he hid himself."«mt:Judges 9:5»

"All the men of Shechem and all Beth-millo gathered and went and made Abimelech king, by the terebinth of the pillar that is in Shechem."«mt:Judges 9:6» "Abimelech was prince over Israel three years."«mt:Judges 9:22» "God sent an evil spirit between Abimelech and the men of Shechem, and the men of Shechem dealt treacherously with Abimelech."«mt:Judges 9:23»

"A certain woman threw an upper millstone on Abimelech's head and cracked his skull."«mt:Judges 9:53» He called his armor-bearer: "Draw your sword and kill me, so that men will not say of me, A woman killed him."«mt:Judges 9:54» "So God repaid the wickedness of Abimelech, which he did to his father by killing his seventy brothers."«mt:Judges 9:56» "And all the wickedness of the men of Shechem God repaid on their heads, and the curse of Jotham son of Jerubbaal came upon them."«mt:Judges 9:57»

## Abimelech in the reference works

E. Mack lists five men named Abimelech in the Old Testament and says the son of Gideon aspired to be king after his father's death and ruled three years, won the support of his mother's family, and was made ruler by an assembly at Shechem. Mack says that during an insurrection led by Gaal son of Ebed, Abimelech captured Shechem and was wounded to death at the citadel of Thebez, and that his treatment of the Shechemites was a just judgment for their acquiescence in his crimes.{iAb}

H. Reviv says Abimelech became ruler of Shechem through the support of his mother's family and "the lords of Shechem," who financed the hiring of a regiment. Reviv says the Bible does not count Abimelech among the judges and does not credit him with saving Israel, and that he "ruled," not "judged," over Israel three years. Reviv says the title "king" was used for lack of a more appropriate term for the type of ruler that existed in various cities, and that it appears Abimelech wished to increase his power at the expense of the local oligarchy, which conspired with Gaal. Reviv says Abimelech destroyed the city and sowed it with salt before besieging Thebez, and that his story represents a shift in Israelite attitudes leading to the establishment of the monarchy.{jAb}
"""

zed=f"""**Zedekiah son of Chenaanah** was a prophet who made himself horns and told the king of Israel that Aram would be gored, and who struck Micaiah on the cheek.«mt:1 Kings 22:11»«mt:1 Kings 22:24»{iZe}

## In the first book of Kings

Zedekiah son of Chenaanah "made himself horns" and said: "Thus says Jehovah: With these you shall gore Aram until they are finished."«mt:1 Kings 22:11» The prophets were all prophesying so, saying: "Go up to Ramoth-gilead and prosper, and Jehovah will give into the hand of the king."«mt:1 Kings 22:12»

Zedekiah "came near and struck Micaiah on the cheek,"«mt:1 Kings 22:24» and asked: "Which way did the spirit of Jehovah pass from me to speak with you?"«mt:1 Kings 22:24» Micaiah answered: "Look — you will see on that day, when you go chamber within chamber to hide."«mt:1 Kings 22:25»

## Zedekiah in the reference works

J. A. Lees says Zedekiah was apparently the leader and spokesman of the four hundred prophets attached to the court in Samaria, that he produced horns and told Ahab, "With these shalt thou push the Syrians," and that he asked Micaiah ironically which way the Spirit had gone from him. Lees says Josephus rearranges the narrative so that Zedekiah argues that Micaiah, by contradicting Elijah's prediction of the place of Ahab's death, must be a false prophet, and then smites Micaiah and prays that his own right hand might wither if he is in the wrong. Lees lists other men named Zedekiah, among them the son of Maaseiah, a false prophet among the exiles in Babylon, and the last king of Judah.{iZe}

The Encyclopaedia Judaica reports that in the aggadah Zedekiah son of Chenaanah challenged Micaiah's prophecy by claiming that Elijah had foretold that the dogs would lick Ahab's blood in Naboth's field, so that Ahab could not be slain in battle three days' journey away.{jMi}
"""

ado=f"""**Adoni-zedek** was the king of Jerusalem who, in the book of Joshua, gathered with four other Amorite kings against Gibeon after it made peace with Joshua.«mt:Joshua 10:1»«mt:Joshua 10:5»{iAd}{jAd}

## In the book of Joshua

The book says that when Adoni-zedek king of Jerusalem heard "that Joshua had captured Ai and devoted it to destruction," and that the inhabitants of Gibeon had made peace with Israel, he sent to the other kings.«mt:Joshua 10:1» "So Adoni-zedek king of Jerusalem sent to Hoham king of Hebron, and to Piram king of Jarmuth, and to Japhia king of Lachish."«mt:Joshua 10:3» His message was: "Come up to me and help me, and let us strike Gibeon; for it has made peace with Joshua and with the sons of Israel."«mt:Joshua 10:4»

"And the five kings of the Amorites gathered and went up — the king of Jerusalem, the king of Hebron, the king of Jarmuth, the king of Lachish, the king of Eglon."«mt:Joshua 10:5» "And these five kings fled, and hid themselves in the cave at Makkedah."«mt:Joshua 10:16» "And afterward Joshua struck them and put them to death, and hanged them on five trees."«mt:Joshua 10:26»

## Adoni-zedek in the reference works

E. Mack gives the name as meaning "lord of righteousness" and says it is almost the equivalent of Melchizedek, "king of righteousness," who was ruler of Jerusalem in the time of Abraham.{iAd} The Encyclopaedia Judaica gives the meaning as the god Zedek is lord, or my Lord is righteousness, says Adoni-zedek is unknown from other sources, and says that some identify him with Adoni-bezek of Judges 1:5-7 because the Septuagint reads Adoni-bezek in place of the Masoretic Adoni-zedek. The Encyclopaedia Judaica also says nothing is said about the capture of Jerusalem though its king had lost his life.{jAd}
"""

had=f"""**Hadad the Edomite** was a member of the royal family of Edom whom Jehovah raised up as an adversary against Solomon.«mt:1 Kings 11:14»{iHa}

## In the first book of Kings

"And Jehovah raised up an adversary against Solomon, Hadad the Edomite; he was of the king's seed in Edom."«mt:1 Kings 11:14» The text says of an earlier time: "when David was in Edom, when Joab the commander of the army went up to bury the slain, that he struck every male in Edom."«mt:1 Kings 11:15» The verse, which spells the name Adad in its first clause, says: "And Adad fled, he and Edomite men of his father's servants with him, to go to Egypt; and Hadad was a small boy."«mt:1 Kings 11:17»

"And Hadad found great favor in the eyes of Pharaoh, and he gave him as wife the sister of his own wife, the sister of Tahpenes the queen."«mt:1 Kings 11:19» Hadad heard in Egypt "that David had lain down with his fathers, and that Joab the commander of the army was dead," and said to Pharaoh: "Send me away, that I may go to my land."«mt:1 Kings 11:21» Pharaoh answered: "But what do you lack with me, that, look, you are seeking to go to your land?" And he said: "Nothing; only, send me away."«mt:1 Kings 11:22»

## Hadad in the reference works

G. R. Hovey lists five uses of the name Hadad, among them a son of Ishmael, two kings of Edom, and the supreme god of Syria. Hovey describes the fourth as a member of the royal family of Edom in David's time, who as a child escaped Joab's slaughter of the Edomites and fled to Egypt, and who on David's death returned to Edom, where he made trouble for Solomon by stirring up the Edomites against the rule of Israel.{iHa} W. Ewing, in the article on Edom, says Hadad of the blood royal of Edom escaped to Egypt and later became a source of trouble to Solomon.{iEd}

I. Avishur, in the Encyclopaedia Judaica article on Edom, calls Hadad a descendant of the last Edomite king, says it is difficult to determine whether he was that king's son or grandson, and says he fled to Egypt during the conquest of Edom, received personal aid and political support there, and returned to Edom after David's death. Avishur reports that according to the Septuagint what 1 Kings 11:25 says about Aram refers to Edom, so that this Hadad rebelled at the beginning of Solomon's reign and ruled Edom, and says it is difficult to accept this version.{jEd}
"""

shi=f"""**Shiphrah and Puah** were the two Hebrew midwives whom the king of Egypt ordered to put to death the sons born to the Hebrew women, an order they did not carry out.{Ex1}{iSh}{jSP}

## In the book of Exodus

"And the king of Egypt said to the Hebrew midwives — the name of the one was Shiphrah, and the name of the second, Puah"; he said: "When you deliver the Hebrew women, look on the two stones: if it is a son, put him to death; but if it is a daughter, she shall live."{Ex1} "But the midwives feared God, and did not do as the king of Egypt had spoken to them; and they let the boys live."{Ex1} The king of Egypt called the midwives and asked: "Why have you done this thing, and let the boys live?"{Ex1}

The midwives said to Pharaoh: "Because the Hebrew women are not like the Egyptian; for they are vigorous — before the midwife comes to them, they have given birth."{Ex1} "And God dealt well with the midwives; and the people multiplied and grew very mighty."{Ex1} "And so it was, because the midwives feared God, that he made them households."{Ex1}

## Shiphrah and Puah in the reference works

The International Standard Bible Encyclopedia gives the meaning of Shiphrah as "fairness" or "beauty," and notes that the Septuagint form of the name is also the rendering of Zipporah.{iSh} The Encyclopaedia Judaica says Shiphrah and Puah, being God-fearing, disobeyed Pharaoh under the pretext that the vigorous Hebrew women did not need a midwife, and that "established households" probably means that they became matriarchs of enduring families in Israel. It says Shiphrah probably means "fair one" and appears in an Egyptian list of slaves, and that Puah may be related to a Ugaritic word meaning "girl." It reports that Sotah 11b identifies Shiphrah with Jochebed, the mother of Moses.{jSP}
"""
pub([("abimelech","Abimelech (son of Gideon)","Gideon's son, made king by the men of Shechem",abi,[]),
("zedekiah","Zedekiah son of Chenaanah","The prophet who struck Micaiah",zed,[]),
("adoni-zedek","Adoni-zedek","The king of Jerusalem in Joshua 10",ado,[]),
("hadad","Hadad the Edomite","The Edomite prince who became Solomon's adversary",had,[]),
("shiphrah-puah","Shiphrah and Puah","The two Hebrew midwives of Exodus 1",shi,[])])
