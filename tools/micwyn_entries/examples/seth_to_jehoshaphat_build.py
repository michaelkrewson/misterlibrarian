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
iSe=isb('S/seth-sheth','Seth; Sheth','S. F. Hunter'); iAj=isb('A/abijam','Abijam','Willis J. Beecher'); iAs=isb('A/asa','Asa','W. W. Davies'); iBt=isb('B/bartimaeus','Bartimaeus','T. Rees'); iJh=isb('J/jehoshaphat-%282%29','Jehoshaphat (2)','S. K. Mosiman')
jSe=ej('seth','Seth'); jSeH=ej('seth','Seth','H. Z. Hirschberg'); jJh=ej('jehoshaphat','Jehoshaphat','J. Liver and B. Oded')
G4=P("Genesis",4); K15=P("1 Kings",15); K22=P("1 Kings",22); Mk10=P("Mark",10)

seth=f"""**Seth** was the son of Adam born after Abel's death, the father of Enosh, and an ancestor in Luke's genealogy of Jesus.{G4}{iSe}{jSe}

## Birth and descendants

Adam knew his wife again, and she "bore a son and named him Seth, saying," "God has appointed me another offspring in place of Abel, since Cain killed him."«mt:Genesis 4:25» "To Seth as well a son was born, and he named him Enosh. It was then that people began to call on the name of Jehovah."«mt:Genesis 4:26»

The genealogy of Adam says: "When Adam had lived 130 years, he fathered a son in his own likeness, after his image, and named him Seth."«mt:Genesis 5:3» "When Seth had lived 105 years, he fathered Enosh."«mt:Genesis 5:6» "After he fathered Enosh, Seth lived 807 years, and he fathered sons and daughters."«mt:Genesis 5:7» "All the days of Seth came to 912 years — and he died."«mt:Genesis 5:8» Luke's list reads, "of Enosh, of Seth, of Adam, of God."«mt:Luke 3:38»

## The two accounts

The Encyclopaedia Judaica says the Bible preserves two traditions about Seth: in one he is the third son, born after Abel's murder, and his name is said to come from the fact that God "provided" another son in Abel's place; in the genealogy of Adam, Cain and Abel are not mentioned, which some exegetes take to imply that Seth was Adam's first son.{jSe} S. F. Hunter notes the derivation of the name given in Genesis 4:25, and lists a second Sheth, the name in the King James Version of a race in Balaam's parable, which the Revised Version renders "the sons of tumult."{iSe}

## In the aggadah

The Encyclopaedia Judaica reports that in the aggadah Seth was born circumcised and inherited the garments God himself made for Adam, and that he is associated with the messianic era: the future generations of the righteous will be his descendants, and he will be one of the "seven shepherds" who counsel the Messiah after the resurrection.{jSe}

## In Islam

H. Z. Hirschberg says Seth is not mentioned in the Koran but appears in later literature, where the name is explained as "a present from Allah."{jSeH}
"""

abj=f"""**Abijam** is the name given in the Book of Kings to the son of Rehoboam who reigned three years over Judah.{K15}{iAj}

## In the Book of Kings

Rehoboam was buried in the city of David, "and Abijam his son reigned in his place."«mt:1 Kings 14:31» He began to reign in the eighteenth year of King Jeroboam son of Nebat; he reigned three years in Jerusalem, and "his mother's name was Maacah daughter of Abishalom."«mt:1 Kings 15:1»«mt:1 Kings 15:2»

"And he walked in all the sins of his father which he had done before him; and his heart was not whole with Jehovah his God, like the heart of David his father."«mt:1 Kings 15:3» "But for David's sake Jehovah his God gave him a lamp in Jerusalem, to raise up his son after him and to establish Jerusalem."«mt:1 Kings 15:4» "And there was war between Abijam and Jeroboam."«mt:1 Kings 15:7» He was buried in the city of David, and Asa his son reigned in his place.«mt:1 Kings 15:8»

## The name

Willis J. Beecher says the name has puzzled scholars. Beecher gives the meaning as "father of sea" or "father of west," records the proposal that it is an error for Abijah, which Beecher says seems at present the prevailing view, and notes that the name occurs five times in the passage in Kings, which makes a scribe's repeating one error less likely. Beecher suggests that "father of the west" would have suited the boy Rehoboam hoped would inherit the kingdom of Solomon and David, and that the secession of the ten tribes made the name a burlesque, so that it was superseded by Abijah, a name Beecher explains as meaning that his father is Jehovah.{iAj}
"""

asa=f"""**Asa** was a king of Judah who reigned forty-one years in Jerusalem, removed idols from the land, and deposed his mother Maacah as queen mother.{K15}{iAs}

## In the Book of Kings

"And in the twentieth year of Jeroboam king of Israel, Asa king of Judah reigned."«mt:1 Kings 15:9» "And forty-one years he reigned in Jerusalem; and his mother's name was Maacah daughter of Abishalom."«mt:1 Kings 15:10» "And Asa did what was right in the eyes of Jehovah, like David his father."«mt:1 Kings 15:11» "And he put the consecrated men out of the land, and removed all the idols that his fathers had made."«mt:1 Kings 15:12» "And even Maacah his mother: he removed her from being queen mother, because she had made a horror for the Asherah; and Asa cut down her horror and burned it at the brook Kidron."«mt:1 Kings 15:13» "But the high places were not removed; only the heart of Asa was whole with Jehovah all his days."«mt:1 Kings 15:14»

## War with Baasha

"And there was war between Asa and Baasha king of Israel all their days."«mt:1 Kings 15:16» Baasha built Ramah so as to let no one go out or come in to Asa. Asa took the silver and gold left in the treasures of the house of Jehovah and of the king's house and sent them to Ben-hadad king of Aram in Damascus with the message: "Look, I have sent you a bribe of silver and gold. Go, break your covenant with Baasha king of Israel, that he may go up from me."«mt:1 Kings 15:17»«mt:1 Kings 15:18»«mt:1 Kings 15:19» Ben-hadad struck cities of Israel, Baasha stopped building Ramah, and Asa carried away its stones and timber and built Geba of Benjamin and Mizpah.«mt:1 Kings 15:20»«mt:1 Kings 15:21»«mt:1 Kings 15:22» "Only, in the time of his old age, he fell sick in his feet."«mt:1 Kings 15:23» He was buried in the city of David, and Jehoshaphat his son reigned in his place.«mt:1 Kings 15:24»

## In Chronicles

W. W. Davies, drawing on Chronicles as well as Kings, says Asa's first ten years were prosperous and peaceful, that Asa repelled an attack by Zerah the Ethiopian at Mareshah, renewed the covenant with Jehovah, and that the prophet Hanani rebuked his alliance with Ben-hadad, after which Asa put Hanani in prison. Davies says that three years later he was attacked by a disease of the feet, and is accused of seeking the physicians rather than Jehovah, and that, though a zealous reformer, he became less faithful as the years went on. Davies calls Maacah his grandmother rather than his mother.{iAs}

## Another Asa

Davies also lists an Asa, a Levite who lived in one of the villages of the Netophathites.{iAs}
"""

bar=f"""**Bartimaeus** was a blind beggar at Jericho whose sight Jesus restored as he left the city on his last journey to Jerusalem.{Mk10}{iBt}

## In the Gospel of Mark

"And they come to Jericho. And as he was going out from Jericho with his disciples and a sizable crowd, the son of Timaeus, Bartimaeus — a blind beggar — was sitting beside the road."«mt:Mark 10:46» Hearing that it was Jesus the Nazarene, he began to cry out: "Son of David, Jesus, have mercy on me!" Many rebuked him, telling him to be quiet, "but he cried out all the more."«mt:Mark 10:47»«mt:Mark 10:48» Jesus stopped and said, "Call him." Throwing off his cloak, he sprang up and came.«mt:Mark 10:49»«mt:Mark 10:50» Asked what he wanted, he said, "Rabbouni — that I may see again." Jesus said, "Go — your faith has saved you." "And immediately he saw again, and he followed him on the road."«mt:Mark 10:51»«mt:Mark 10:52»

## The parallel accounts

Luke's account gives no name: "As he drew near Jericho, a blind man was sitting beside the road begging."«mt:Luke 18:35» Matthew places the scene as they were going out from Jericho and has two blind men: "Lord, have mercy on us, Son of David!"«mt:Matthew 20:29»«mt:Matthew 20:30» T. T. Rees says the three accounts are so similar that Rees regards them as the same event, the differences in place and number having arisen as the story passed from mouth to mouth, and that on purely historical grounds the miracle cannot be denied. Rees adds that it is only a most mechanical theory of inspiration that would demand harmonizing them, while allowing that two or even three events are not absolutely impossible.{iBt}

## The name

Rees says the name is a hybrid of the Aramaic "bar," son, and the Greek "timaios," honorable, and that the derivation from a word meaning "son of the unclean" is improbable. Mark himself gives the man as the son of Timaeus.«mt:Mark 10:46»
"""

jeh=f"""**Jehoshaphat** was a king of Judah, son of Asa, who reigned twenty-five years, made peace with Israel, and marched with Ahab and with Jehoram of Israel.{K22}{iJh}{jJh}

## The reign

"And Jehoshaphat son of Asa reigned over Judah in the fourth year of Ahab king of Israel."«mt:1 Kings 22:41» "Jehoshaphat was thirty-five years old when he reigned, and he reigned twenty-five years in Jerusalem; and his mother's name was Azubah daughter of Shilhi."«mt:1 Kings 22:42» "And he walked in all the way of Asa his father; he did not turn aside from it, doing what was right in the eyes of Jehovah. Only, the high places were not removed."«mt:1 Kings 22:43» "And Jehoshaphat made peace with the king of Israel."«mt:1 Kings 22:44» He burned the rest of the consecrated men out of the land, and "there was no king in Edom; an officer was king."«mt:1 Kings 22:46»«mt:1 Kings 22:47» "Jehoshaphat made ships of Tarshish to go to Ophir for gold, and they did not go, for the ships were broken at Ezion-geber."«mt:1 Kings 22:48» Ahaziah son of Ahab offered his servants for the ships, "and Jehoshaphat was not willing."«mt:1 Kings 22:49» He was buried in the city of David, and Jehoram his son reigned in his place.«mt:1 Kings 22:50»

## With Ahab at Ramoth-gilead

In the third year, Jehoshaphat went down to the king of Israel, who asked: "Will you go with me to the war at Ramoth-gilead?" Jehoshaphat answered: "I am as you are, my people as your people, my horses as your horses."«mt:1 Kings 22:1»«mt:1 Kings 22:2»«mt:1 Kings 22:4» He asked to inquire for the word of Jehovah, and when about four hundred prophets said to go up, he asked: "Is there not here a prophet of Jehovah still?" The king of Israel named Micaiah son of Imlah, whom he hated, and Jehoshaphat said: "Let not the king say so."«mt:1 Kings 22:5»«mt:1 Kings 22:6»«mt:1 Kings 22:7»«mt:1 Kings 22:8» In the battle the king of Israel disguised himself and told Jehoshaphat to put on his robes; the king of Aram had ordered his chariot commanders to fight only the king of Israel;«mt:1 Kings 22:31» they turned on Jehoshaphat, "and Jehoshaphat cried out," and when they saw that he was not the king of Israel they turned back.«mt:1 Kings 22:30»«mt:1 Kings 22:32»«mt:1 Kings 22:33»

## With Jehoram against Moab

Jehoram of Israel sent to Jehoshaphat: "The king of Moab has rebelled against me. Will you go with me to Moab, to the war?" and Jehoshaphat answered: "I will go up."«mt:2 Kings 3:7» S. K. Mosiman says Jehoshaphat was ready with the same set speech of acceptance as in the case of Ahab.{iJh} When the army, after a seven days' journey, was without water for the camp,«mt:2 Kings 3:9» Jehoshaphat asked for a prophet of Jehovah, and said of Elisha: "The word of Jehovah is with him."«mt:2 Kings 3:11»«mt:2 Kings 3:12» Elisha told the king of Israel that were it not for Jehoshaphat king of Judah, "I would not look at you or see you."«mt:2 Kings 3:14»

## In Chronicles

S. K. S. K. Mosiman, drawing on Chronicles, says Jehoshaphat introduced a system of public instruction, appointed judges in the fortified cities and two courts of appeal at Jerusalem, built defenses, and won a victory over Moabites and Ammonites; Mosiman considers that account to bear the stamp of probability. The Encyclopaedia Judaica says the account of an invasion of Judah by Ammon, Moab and Mount Seir is historically improbable, and that the account of teaching delegations and judges may be a midrash based on the name Jehoshaphat, which it explains as meaning that Jehovah judges.{iJh}{jJh} Mosiman also says that, on the fleet, Kings and Chronicles are quite different, and that the Chronicler, whom Mosiman thinks may be right about an alliance, misunderstood the term "ships of Tarshish."{iJh}

## The alliance with the house of Omri

The Encyclopaedia Judaica says Jehoshaphat's alliance with Israel departed from his predecessors' policy, and was reinforced by the marriage of Athaliah to his son Jehoram.{jJh} Mosiman says the final outcome of the alliance was disastrous for Judah, since Baalism entered Judah and in the succeeding reigns indirectly led to the almost total extinction of the royal family.{iJh} The Encyclopaedia Judaica takes a different view of the religious effect: it says the alliance did not adversely affect Judah's religious practices, and that the Phoenician cult established in Samaria only attained some importance in Jerusalem during the reign of Athaliah, after Jehoshaphat's death.{jJh}
"""
pub([("seth","Seth (son of Adam)","The son born to Adam after Abel's death",seth,[]),
("abijam","Abijam","The son of Rehoboam who reigned three years over Judah",abj,[]),
("asa","Asa (king of Judah)","The reforming king of Judah who reigned forty-one years",asa,[]),
("bartimaeus","Bartimaeus","The blind beggar of Jericho",bar,[]),
("jehoshaphat-king-of-judah","Jehoshaphat (king of Judah)","The king of Judah allied with the house of Omri",jeh,[])])
