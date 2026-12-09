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
iBz=isb('B/bezalel','Bezalel','F. K. Farr'); iSh=isb('S/shimei','Shimei','Edward Mack'); iAb=isb('A/abishag','Abishag','Willis J. Beecher'); iMs=isb('M/mesha','Mesha','W. Ewing'); iOb=isb('O/obed-edom','Obed-edom','David Francis Roberts')
jSh=ej('shimei','Shimei','G. Bacon'); jShA=ej('shimei','Shimei'); jMs=ej('mesha','Mesha','Bustanay Oded'); jOb=ej('obed-edom','Obed-edom')
S19=P("2 Samuel",19); K1=P("1 Kings",1); K3=P("2 Kings",3); S6=P("2 Samuel",6)

bez=f"""**Bezalel** was the master craftsman of the tabernacle, a man of the tribe of Judah, son of Uri, son of Hur, whom Jehovah called by name and filled with the spirit of God for the work.«mt:Exodus 31:2»«mt:Exodus 31:3»{iBz}

## The call

Jehovah told Moses that he had "called by name Bezalel the son of Uri, the son of Hur, of the tribe of Judah."«mt:Exodus 31:2» He had "filled him with the spirit of God, in wisdom, and in understanding, and in knowledge, and in all manner of workmanship,"«mt:Exodus 31:3» "to devise skillful works, to work in gold, and in silver, and in bronze,"«mt:Exodus 31:4» "and in cutting stones for setting, and in carving wood."«mt:Exodus 31:5» With him Jehovah appointed Oholiab the son of Ahisamach, of the tribe of Dan.«mt:Exodus 31:6» Moses repeated the call to the children of Israel, adding that Jehovah "has put it in his heart to teach, both he and Oholiab."«mt:Exodus 35:30»«mt:Exodus 35:34»

## The work

Bezalel and Oholiab were to work with every man who was wise of heart, "in whom Jehovah has put wisdom and understanding to know how to do all the work for the service of the sanctuary."«mt:Exodus 36:1» Moses called them, and everyone whose heart stirred him to come to the work.«mt:Exodus 36:2» "And Bezalel made the ark of acacia wood," two and a half cubits long and a cubit and a half wide and high.«mt:Exodus 37:1» Elsewhere it is said that Bezalel "made everything that Jehovah commanded Moses," and that Oholiab was with him as a craftsman and an embroiderer in blue, purple, scarlet yarn and fine linen.«mt:Exodus 38:22»«mt:Exodus 38:23»

## The name

F. K. Farr explains the name as meaning "in the shadow (protection) of 'El (God)," and says Bezalel was to superintend, with the help of Oholiab, the making of the tabernacle and its furniture.{iBz}

## Another Bezalel

Farr lists a second Bezalel, an Israelite of the time of Ezra who put away a foreign wife.{iBz}
"""

shi=f"""**Shimei son of Gera** was a Benjamite of the family of Saul, from Bahurim, who cursed David as he fled from Absalom and was put to death by Solomon's order.«mt:2 Samuel 16:5»{iSh}{jSh}

## The cursing

As David came to Bahurim, "a man was coming out from the clan of the house of Saul, and his name was Shimei son of Gera, coming out and coming out, and cursing." He threw stones at David and at all his servants, and all the people and the mighty men were at David's right and left, and he called David "man of bloods, and man of worthlessness," saying that Jehovah had turned back upon him all the bloods of the house of Saul, in whose place he had reigned.«mt:2 Samuel 16:5»«mt:2 Samuel 16:6»«mt:2 Samuel 16:7»«mt:2 Samuel 16:8» Abishai son of Zeruiah asked leave to cross over and take off his head. David answered: "Leave him, and let him curse, for Jehovah has said to him."«mt:2 Samuel 16:9»«mt:2 Samuel 16:11» He added: "Perhaps Jehovah will look upon my eye, and Jehovah will turn back to me good in place of his cursing this day."«mt:2 Samuel 16:12» Shimei went along the side of the hill opposite him, throwing stones and dusting with dust.«mt:2 Samuel 16:13»

Edward Mack says the hatred of David, who had displaced Saul, had smouldered long, and broke out when the king fled before his own son.{iSh} G. Bacon says David restrained Abishai and endured the humiliation as a form of self-mortification, by which men seek to appease God in times of affliction.{jSh}

## The crossing of the Jordan

When David returned, Shimei "hurried and came down with the man of Judah to meet King David," with a thousand men of Benjamin and Ziba of the house of Saul.«mt:2 Samuel 19:16»«mt:2 Samuel 19:17» He fell down before the king at the Jordan and said: "Let not my lord count iniquity against me."«mt:2 Samuel 19:18»«mt:2 Samuel 19:19» He said: "your servant knows that I have sinned; and look, I have come today, the first of all the house of Joseph."«mt:2 Samuel 19:20» Abishai asked whether Shimei should not be put to death for the curse, but David said, "Shall a man be put to death today in Israel?" and swore to Shimei: "You shall not die."«mt:2 Samuel 19:21»«mt:2 Samuel 19:22»«mt:2 Samuel 19:23» G. Bacon records two explanations given for the clemency: Rashi says David took Shimei's change of heart as a sign of renewed divine favor, and Metzudat David says David believed a vindictive policy would prevent the firm reestablishment of his reign.{jSh}

## David's charge and Solomon's order

Before his death David told Solomon that Shimei had cursed him "with a grievous curse on the day I went to Mahanaim," and that he had sworn to Shimei by Jehovah, "I will not put you to death with the sword." David added: "do not leave him unpunished, for you are a wise man; and you will know what you should do to him."«mt:1 Kings 2:8»«mt:1 Kings 2:9»

Solomon told Shimei to build a house in Jerusalem and not go out from it, on pain of death if he crossed the brook Kidron. Shimei said, "The word is good," and lived in Jerusalem many days.«mt:1 Kings 2:36»«mt:1 Kings 2:37»«mt:1 Kings 2:38» At the end of three years two of his servants ran away to Achish king of Gath; Shimei saddled his donkey, went to Gath, and brought them back.«mt:1 Kings 2:39»«mt:1 Kings 2:40» Solomon called him, asked why he had not kept the oath of Jehovah, and said: "Jehovah will return your evil on your head." Then he commanded Benaiah son of Jehoiada, "and he went out and struck him down, and he died."«mt:1 Kings 2:42»«mt:1 Kings 2:43»«mt:1 Kings 2:44»«mt:1 Kings 2:46»

## In the aggadah

The Encyclopaedia Judaica reports that "the first of the house of Joseph" is read in the Midrash as part of his plea: one view is that David should follow the example of Joseph, who forgave his brothers, and another is that "Joseph" stands for the house of Israel, so that Shimei was saying all Israel waited on David's mercy toward him. It adds that he failed to persuade David, that the word David used for his curse is said to be a mnemonic that Shimei was an adulterer, a Moabite, a murderer and an abomination, and that his one recorded virtue is that, while he lived, Solomon did not marry Pharaoh's daughter.{jShA}

## Other men named Shimei

Mack distinguishes this Shimei from many others of the name, among them Levites, a Benjamite officer faithful to David in the rebellion of Adonijah, an ancestor of Mordecai, and a brother of David.{iSh}
"""

abi=f"""**Abishag the Shunammite** was the young woman brought to wait on the aged King David, and later the subject of Adonijah's request that cost him his life.{K1}{iAb}

## David's attendant

King David was old and was not warm though they covered him with clothes. His servants proposed seeking a young woman, a virgin, to stand before him and lie in his bosom. They sought "a beautiful young woman throughout all the territory of Israel, and they found Abishag the Shunammite." She "became the king's attendant and served him, but the king did not know her." When Bathsheba came in to David, "Abishag the Shunammite was serving the king."{K1}

Willis J. Beecher says she was chosen with great care for youth, beauty and vigor, that she waited on the king as personal attendant and nurse, and that the treatment was recommended by the king's servants and was not wholly unsuccessful.{iAb}

## Adonijah's request

Adonijah son of Haggith came to Bathsheba and said that the kingdom had been his but had become his brother's, "for it was his from Jehovah." He asked her to speak to Solomon "that he give me Abishag the Shunammite as a wife."«mt:1 Kings 2:13»«mt:1 Kings 2:15»«mt:1 Kings 2:17» Bathsheba took the request to the king, and said: "Let Abishag the Shunammite be given to Adonijah your brother as a wife."«mt:1 Kings 2:19»«mt:1 Kings 2:21» Solomon answered: "And why are you asking Abishag the Shunammite for Adonijah? Ask for him the kingdom also — for he is my elder brother." He swore that Adonijah had spoken this word against his own life, and sent Benaiah son of Jehoiada, who struck him down, and he died.«mt:1 Kings 2:22»«mt:1 Kings 2:23»«mt:1 Kings 2:24»«mt:1 Kings 2:25»

## Beecher's reading

Beecher holds that Abishag had an intimate knowledge of David's condition and was present at the interview of Bathsheba with David that led to Solomon's succession, so that she would have been an important witness had the succession been questioned, and by her personal charms "might become a strong helper to any rival of Solomon who should intrigue to supplant him." He says Adonijah sought Abishag in marriage, and that on that basis, and on such other evidence as Solomon may have had, Solomon put Adonijah to death as an intriguer.{iAb}
"""

mes=f"""**Mesha** was a king of Moab in the ninth century BC, a sheep-breeder who paid tribute to Israel and rebelled after the death of Ahab.{K3}{iMs}{jMs}

[[picture 1]]

## In the Book of Kings

"Mesha king of Moab was a sheep-breeder, and he used to pay the king of Israel a hundred thousand lambs and a hundred thousand rams in the wool."«mt:2 Kings 3:4» "And it happened, when Ahab died, that the king of Moab rebelled against the king of Israel."«mt:2 Kings 3:5» W. Ewing says Jehoram of Israel, Jehoshaphat of Judah and the king of Edom joined forces against him.{iMs} All Moab was called out, from all who could gird on a belt and upward, and they stood at the border. When they rose early, "Moab saw the water opposite, red as blood," took it for the blood of the kings destroying one another, and went to the spoil, but Israel rose and struck Moab, who fled.«mt:2 Kings 3:21»«mt:2 Kings 3:22»«mt:2 Kings 3:23»«mt:2 Kings 3:24» The invaders tore down the cities and stopped up every spring of water, "until they left its stones in Kir-hareseth; and the slingers went around and struck it."«mt:2 Kings 3:25»

"And the king of Moab saw that the war was too strong for him, and he took with him seven hundred men who drew the sword, to break through to the king of Edom; and they could not."«mt:2 Kings 3:26» "And he took his firstborn son, who would reign in his place, and brought him up as a burnt offering on the wall. And there was great fury against Israel; and they pulled away from him and returned to the land."«mt:2 Kings 3:27»

## The inscription

Bustanay Oded says most of the information about Mesha is contained in the stele he erected at Dibon. Its first lines say that his father Chemoshyat, known also from a stele found at Kerak, ruled Moab for 30 years and that Mesha succeeded him, and it calls Mesha "King of Moab, the Dibonite"; it says Omri subjugated Moab "his days and a part of the days of his son, forty years." Oded reports that the stele records Mesha's fortification of Aroer and Dibon and his road across the Arnon, and that he destroyed Nebo, killing 7,000, "because I consecrated it to Ashtar-Chemosh."{jMs}

W. Ewing notes that the inscription says nothing of his defeat by Jehoram and his allies, and that its 40 years of subjection cannot be reconciled with biblical chronology, since Omri and Ahab together reigned only 34 years, or 23 if half of Ahab's reign is deducted. He calls Mesha a patriot with some military capacity and a deeply religious man.{iMs}

Oded says the most acceptable explanation of the discrepancy is that 40 is the conventional length of a generation and that Mesha revolted twice, once in Ahab's reign, as the stele relates, and once after Ahab's death, as the Bible states. He connects the capture of Horonaim, told at the end of the inscription, with the campaign of Jehoram.{jMs}

## Others named Mesha

Ewing distinguishes this king from a firstborn son of Caleb, a Benjamite born in Moab, and a place that appears to mark the western boundary of the land of the descendants of Joktan.{iMs}
"""

obe=f"""**Obed-edom** was the Gittite in whose house the ark of Jehovah stayed three months after the death of Uzzah.{S6}{iOb}{jOb}

## The ark in his house

When Uzzah put out his hand to the ark and died, David "was not willing to remove the ark of Jehovah to himself, into the city of David; and David turned it aside to the house of Obed-edom the Gittite."«mt:2 Samuel 6:6»«mt:2 Samuel 6:7»«mt:2 Samuel 6:10» "And the ark of Jehovah stayed in the house of Obed-edom the Gittite three months; and Jehovah blessed Obed-edom and all his house."«mt:2 Samuel 6:11» When David was told this, he "went and brought up the ark of God from the house of Obed-edom into the city of David with joy."«mt:2 Samuel 6:12»

## Chronicles

David Francis Roberts calls him a Philistine of Gath and a servant of David, and says he is probably the same as the Levite of that name in Chronicles: a singer, a doorkeeper, a Korahite doorkeeper to whose house fell the oversight of a storehouse, and a minister before the ark, perhaps of the guild of Jeduthun.{iOb} The Encyclopaedia Judaica lists him as a gatekeeper for the ark among the Levites, with his descendants, and mentions a second Obed-edom, a descendant, in charge of the gold, the silver and the vessels in the Temple in the days of Amaziah.{jOb}

## Who he was

The Encyclopaedia Judaica renders the name as the servant of Adam, with a query whether Adam is a deity, and says the house was apparently between Kiriath-jearim and Jerusalem.{jOb} Roberts, who gives the name as "servant of (god) Edom" and notes that others explain it as "servant of man," holds that he is an illustration of the service rendered to Hebrew religion by foreigners, and that the Chronicler, who wished to think only Levites could do such duties, made him a Levite.{iOb}
"""
pub([("bezalel","Bezalel","The master craftsman of the tabernacle",bez,[]),
("shimei","Shimei son of Gera","The Benjamite who cursed David on the road from Jerusalem",shi,[]),
("abishag","Abishag the Shunammite","The young woman who attended King David",abi,[]),
("mesha","Mesha (king of Moab)","The Moabite king who rebelled against Israel",mes,[("Mesha Stele Louvre","The Mesha Stele, the inscription of the king of Moab")]),
("obed-edom","Obed-edom","The Gittite who kept the ark three months",obe,[])])
