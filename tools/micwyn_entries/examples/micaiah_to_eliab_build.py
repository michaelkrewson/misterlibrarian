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
iMi=isb('M/micaiah','Micaiah','J. A. Lees'); iAh=isb('A/ahikam','Ahikam','W. J. Beecher'); iAd=isb('A/adoniram','Adoniram','W. J. Beecher'); iZi=isb('Z/zimri-%281%29','Zimri (1)','D. F. Roberts'); iEl=isb('E/eliab','Eliab','F. K. Farr')
jMi=ej('micaiah','Micaiah','S. Abramsky'); jMiA=ej('micaiah','Micaiah'); jAh=ej('ahikam','Ahikam'); jAd=ej('adoniram','Adoniram','H. Weiner'); jZi=ej('zimri','Zimri','G. Bacon'); jZiA=ej('zimri','Zimri')
K22=P("1 Kings",22); K4=P("1 Kings",4); N25=P("Numbers",25)

mic=f"""**Micaiah son of Imlah** was the prophet whom Ahab king of Israel hated because he did not prophesy good about the king, but only evil, and who was consulted before the campaign against Ramoth-gilead.{K22}{iMi}{jMi}

## In the first book of Kings

The king of Israel said to Jehoshaphat: "There is still one man through whom to inquire of Jehovah; and I hate him, for he does not prophesy good about me, but only evil — Micaiah son of Imlah."«mt:1 Kings 22:8» The king of Israel had gathered about four hundred prophets, who said: "Go up, and the Lord will give into the hand of the king."«mt:1 Kings 22:6»

Micaiah came to the king, and said: "Go up and prosper, and Jehovah will give into the hand of the king."«mt:1 Kings 22:15» Then he said: "I saw all Israel scattered on the mountains, like sheep that have no shepherd."«mt:1 Kings 22:17» He said: "Therefore hear the word of Jehovah. I saw Jehovah sitting on his throne, and all the host of heaven standing by him, on his right and on his left."«mt:1 Kings 22:19» A spirit came out and stood before Jehovah and said: "I will entice him."«mt:1 Kings 22:21» Asked by what means, the spirit said: "I will go out and be a spirit of falsehood in the mouth of all his prophets."«mt:1 Kings 22:22»

"And Zedekiah son of Chenaanah came near and struck Micaiah on the cheek."«mt:1 Kings 22:24» The king ordered: "Put this one in the house of confinement, and feed him bread of oppression and water of oppression until I come in peace."«mt:1 Kings 22:27» Micaiah said: "If you return at all in peace, Jehovah has not spoken by me," and added: "Hear, all you peoples."«mt:1 Kings 22:28»

## Micaiah in the reference works

J. A. Lees says Ahab proposed a joint campaign against Ramoth-gilead to Jehoshaphat, who asked that Jehovah's mind be ascertained first, and that the four hundred prophets, led by Zedekiah son of Chenaanah, gave the king a favorable answer. Lees says Micaiah at first repeated their answer, but when adjured to speak the whole truth, dropped his ironical tone and described a vision of disaster, and that Micaiah then related the vision of the heavenly court in which a lying spirit is sent by Jehovah to the prophets. Lees says Micaiah appealed to the outcome as proof, and was committed to prison, and that the record ends abruptly without his vindication. Lees reads Micaiah as trying to avert disaster by weaning the king from the four hundred, and says the closing words, "Hear, ye peoples, all of you," a quotation of Micah 1:2, are an interpolation by a late scribe who confused Micaiah with the contemporary of Isaiah.{iMi}

S. Abramsky says Micaiah foretold the death of Ahab and was imprisoned for the duration of the campaign, that he appears to have been known as a prophet before this episode, that he was not one of the court prophets, and that he did not bear animosity toward the king. Abramsky says Micaiah was not a rebuking prophet, that his stand was distinguished by prophetic independence and a firm, uncompromising attitude toward all four hundred prophets, and that his prophecy resembled that of the classical prophets in his readiness to suffer for the sake of truth.{jMi}

The Encyclopaedia Judaica reports that in the aggadah Micaiah is identified with the anonymous prophet who came near to Ahab and foretold the destruction of the Aramean army.{jMiA}
"""

ahi=f"""**Ahikam son of Shaphan** was a high official of Judah in the time of Josiah, who was sent to the prophetess Huldah and whose influence protected Jeremiah.{iAh}{jAh}

## In the books of Kings and Jeremiah

Of the men sent to inquire of Jehovah, the book says "the king commanded Hilkiah the priest, and Ahikam son of Shaphan"«mt:2 Kings 22:12» and then: "And Hilkiah the priest, and Ahikam, and Achbor, and Shaphan, and Asaiah went to Huldah the prophetess."«mt:2 Kings 22:14» "Nevertheless the hand of Ahikam son of Shaphan was with Jeremiah, so that he was not given into the hand of the people to be put to death."«mt:Jeremiah 26:24»

## Ahikam in the reference works

W. J. Beecher, who gives the name as meaning "my brother has risen up," says Ahikam was a prominent man of the time of King Josiah and the following decades, that his father Shaphan very likely is the scribe Shaphan, and that Ahikam was the father of Gedaliah, whom Nebuchadnezzar made governor of the land after the capture of Jerusalem. Beecher says that under Jehoiakim Ahikam had sufficient influence to protect Jeremiah, and that Shaphan and his son, like Jeremiah, belonged to the party which held that the men of Judah were bound to keep the oath they had sworn to the king of Babylon.{iAh}

The Encyclopaedia Judaica instead gives the meaning "the divine kinsman has risen [for battle]" and describes Ahikam's family as one of the most influential pro-Babylonian families in the last days of the Judean kingdom: his father Shaphan was Josiah's scribe, his brother Elasah was one of the men Zedekiah sent to Babylon, his brother Jaazaniah is mentioned among the elders of Jerusalem in Ezekiel 8:11, and his son Gedaliah was appointed governor of Judah. The Encyclopaedia Judaica adds that a seal impression published recently appears to bear his name.{jAh}
"""

ado=f"""**Adoniram** was the official over the forced labor under Solomon, named Adoram in other passages, who was killed by the people of Israel at the accession of Rehoboam.{K4}{iAd}{jAd}

## In the books of Samuel and Kings

In David's list of officials: "and Adoram was over the forced labour."«mt:2 Samuel 20:24» In Solomon's list: "and Adoniram son of Abda was over the forced labor."«mt:1 Kings 4:6» Of the workers sent to Lebanon: "and Adoniram was over the forced labor."«mt:1 Kings 5:14»

The assembly told Rehoboam: "Your father made our yoke hard; and you, now lighten the hard service of your father and his heavy yoke that he put on us, and we will serve you."«mt:1 Kings 12:4» "And King Rehoboam sent Adoram, who was over the forced labor; and all Israel stoned him with stones, and he died."«mt:1 Kings 12:18»

## Adoniram in the reference works

W. J. Beecher says the name Adoram seems to be a contraction of Adoniram, that the same person doubtless held the office in the reigns of David, Solomon and Rehoboam, and that Hadoram is a further form of the name. Beecher says the office is variously described in the versions, that "over the tribute" is misleading and "over the levy" is correct, though obscure, and that Rehoboam's sending his veteran superintendent to confer with the people shows his lack of judgment.{iAd}

H. Weiner says Adoniram is described in a list from the later years of David's reign as minister in charge of forced labor, and continued under Solomon. Weiner reports B. Mazar's suggestion that Adoniram was of foreign origin, since forced labor was adopted from Canaanite patterns, and says that the names of Adoniram and his father support the view of Canaanite origin. Weiner says some scholars believe the lengthy tenure the Bible assigns to his office is due to chronological confusion.{jAd}
"""

zim=f"""**Zimri son of Salu** was the Simeonite chief of a father's house who was struck down with a Midianite woman at Shittim, in the account of the plague that followed Israel's turning to Baal-peor.{N25}{iZi}{jZi}

## In the book of Numbers

"And Israel settled in Shittim, and the people began to whore with the daughters of Moab."«mt:Numbers 25:1» "And look — a man of the children of Israel came and brought the Midianite woman near to his brothers, before the eyes of Moses and before the eyes of the whole congregation of the children of Israel, and they were weeping at the entrance of the tent of meeting."«mt:Numbers 25:6»

"And Phinehas son of Eleazar son of Aaron the priest saw it, and rose from the midst of the congregation, and took a spear in his hand."«mt:Numbers 25:7» Phinehas "went after the man of Israel into the chamber, and ran the two of them through — the man of Israel, and the woman."«mt:Numbers 25:8» "And the plague was checked from upon the children of Israel."«mt:Numbers 25:8» "And those who died in the plague were twenty-four thousand."«mt:Numbers 25:9»

Later the text gives the names: "And the name of the man of Israel who was struck down, who was struck down with the Midianite woman, was Zimri son of Salu, a chief of a father's house of the Simeonites."«mt:Numbers 25:14» "And the name of the woman who was struck down, the Midianite, was Cozbi daughter of Zur."«mt:Numbers 25:15»

## Zimri in the reference works

D. F. Roberts gives the name as meaning wild sheep or wild goat, and says the connection between the two paragraphs of Numbers 25 is difficult, since the first speaks of Moabite women and the second of a Midianite. Roberts says the point is that Zimri, at the very time the people mourned over a plague due to dealings with foreign women, brought a Midianite woman among them, possibly to be his wife, since he was a chief and she was the daughter of a Midianite chief. Roberts lists other men named Zimri: a king of Israel, a Judahite son of Zerah, and a Benjamite descendant of Saul.{iZi}

G. Bacon gives the name as meaning "my strength or protection [is the Deity]," and says Phinehas's act became legendary and turned away the wrath from the children of Israel.{jZi} G. Bacon reports that in the midrashic literature Zimri challenged Moses' leadership and the validity of the Torah, that Zimri became a symbol of the worst rebellion against God, and that Phinehas became a symbol of zealous action for the Lord.{jZi}
"""

eli=f"""**Eliab** was the eldest son of Jesse and the brother of David, named in the book of Samuel as the firstborn of the three sons of Jesse who followed Saul to the war.«mt:1 Samuel 17:13»{iEl}

## In the first book of Samuel

When they came, Samuel "saw Eliab."«mt:1 Samuel 16:6» Jehovah said to Samuel: "Do not look at his appearance, or at the height of his stature, for I have rejected him; for it is not as the human sees: the human sees what meets the eyes, but Jehovah sees into the heart."«mt:1 Samuel 16:7»

"And the three eldest sons of Jesse had gone; they had followed Saul to the war; and the names of his three sons who went to the war were Eliab the firstborn."«mt:1 Samuel 17:13» "And Eliab his eldest brother heard when he spoke to the men; and Eliab’s anger burned against David."«mt:1 Samuel 17:28»

## Eliab in the reference works

F. K. Farr lists seven men named Eliab and describes the eldest son of Jesse as of commanding appearance, once called Elihu in 1 Chronicles 27:18, inclined to lord it over his brother David when serving with Saul's army against the Philistines, and father of Abihail, who became a wife of Rehoboam.{iEl}
"""
pub([("micaiah","Micaiah son of Imlah","The prophet whom Ahab hated",mic,[]),
("ahikam","Ahikam son of Shaphan","The official who protected Jeremiah",ahi,[]),
("adoniram","Adoniram","The official over the forced labor under Solomon",ado,[]),
("zimri","Zimri son of Salu","The Simeonite chief struck down at Shittim",zim,[]),
("eliab","Eliab (son of Jesse)","The eldest brother of David",eli,[])])
