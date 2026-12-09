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
iT=isb('T/tabeel','Tabeel','F. C. Eiselen'); iM=isb('M/manoah','Manoah','C. E. Schenk'); iZ=isb('Z/ziklag','Ziklag','E. W. G. Masterman'); iE=isb('E/elhanan','Elhanan','John Richard Sampey'); iJ=isb('J/jochebed','Jochebed')
jZ=ej('ziklag','Ziklag','Michael Avi-Yonah'); jE=ej('elhanan','Elhanan'); jJ=ej('jochebed','Jochebed','Nahum M. Sarna and S. David Sperling'); jJa=ej('jochebed','Jochebed')
I7=P("Isaiah",7); J13=P("Judges",13); J14=P("Judges",14); J16=P("Judges",16); S27=P("1 Samuel",27); S30=P("1 Samuel",30); S2a=P("2 Samuel",1); S21=P("2 Samuel",21); S23=P("2 Samuel",23); E6=P("Exodus",6); N26=P("Numbers",26)

tab=f"""**The son of Tabeel** is a man named only by his father, whom, according to the speech Isaiah is told to bring to King Ahaz, Aram and Ephraim planned to set up as king in Judah.{I7}{iT}

## In Isaiah

In the days of Ahaz, Rezin king of Aram and Pekah son of Remaliah, king of Israel, went up to Jerusalem to make war on it and could not. Jehovah sent Isaiah to Ahaz with the message that Aram and Ephraim had planned evil against him, saying: "Let us go up against Judah and terrorize it, and break it open for ourselves, and set up a king in the middle of it: the son of Tabeel." Jehovah's answer was: "It shall not stand, and it shall not be."«mt:Isaiah 7:1»«mt:Isaiah 7:5»«mt:Isaiah 7:6»«mt:Isaiah 7:7»

## The name

F. C. Eiselen says the name means "good is God," that the form Tabhe'el suggests a Syrian father, and that the son was evidently a tool of Rezin of Damascus. He adds that the Hebrew is vowelled to read Tebeal (Tabhe'al), which might be read as "good for nothing," a change slight in Hebrew that was probably made to express contempt, though some explain it as a pausal form with the ordinary meaning.{iT}

## Another Tabeel

Eiselen lists a second Tabeel: a Persian official in Samaria who joined other officials in a letter to Artaxerxes to hinder the rebuilding of the walls of Jerusalem.{iT}
"""

man=f"""**Manoah** was a man of Zorah, of the clan of the Danites, the father of Samson.{J13}

## The angel's visit

"There was a certain man of Zorah, of the clan of the Danites, whose name was Manoah; and his wife was barren and had borne no children." The angel of Jehovah appeared to the woman and told her she would bear a son who was to be a Nazirite of God from the womb and would begin to save Israel from the Philistines.«mt:Judges 13:2»«mt:Judges 13:3»«mt:Judges 13:5» She told her husband.{J13}

## Manoah's prayer

Manoah entreated Jehovah: "Please, Lord, let the man of God whom you sent come to us again, and teach us what we should do for the boy who will be born."«mt:Judges 13:8» God listened, but the angel came again to the woman while Manoah was not with her; she ran to tell him, and Manoah went after her and asked the man if he was the one who had spoken to her.«mt:Judges 13:9»«mt:Judges 13:10»«mt:Judges 13:11» He asked about the boy's rule and work, and was told to let the woman keep all that she had been commanded.«mt:Judges 13:12»«mt:Judges 13:13» C. E. Schenk takes Manoah to have been a devout man.{iM}

## The offering

Manoah offered to prepare a young goat. The angel said that even if kept he would not eat of Manoah's bread, but that if he prepared a burnt offering he should offer it to Jehovah, "for Manoah did not know that he was the angel of Jehovah." Asked his name, the angel said, "Why is it that you ask my name? It is wonderful." As the flame went up from the altar the angel went up in it, and Manoah and his wife fell on their faces.«mt:Judges 13:15»«mt:Judges 13:16»«mt:Judges 13:18»«mt:Judges 13:20» Then Manoah knew; he said, "We will surely die, for we have seen God," and his wife answered that if Jehovah had wanted to kill them he would not have accepted the offering or shown them these things.«mt:Judges 13:21»«mt:Judges 13:22»«mt:Judges 13:23» The woman bore a son and called him Samson.«mt:Judges 13:24»

## Later

When Samson asked his father and mother to get him a Philistine woman of Timnah, they objected, and they went down with him to Timnah.{J14} Samson's brothers and all his father's house buried him "between Zorah and Eshtaol in the tomb of Manoah his father."{J16} C. E. Schenk adds that Josephus embellishes the story and that Milton, in "Samson Agonistes," has Manoah survive Samson and attend his burial.{iM}

## The name

Schenk gives the meaning of Manoah as "rest."{iM}
"""

zik=f"""**Ziklag** was a town given to David by Achish, a Philistine king, and the place where David was staying when Saul died.{S27}{S2a} E. W. G. Masterman places it in the Negev and calls Achish the king of Gath.{iZ}

## David's town

When David asked for a place in one of the towns of the country, "Achish gave him Ziklag on that day; therefore Ziklag has belonged to the kings of Judah to this day." David stayed in the country of the Philistines a year and four months.«mt:1 Samuel 27:5»«mt:1 Samuel 27:6»«mt:1 Samuel 27:7» Michael Avi-Yonah says that at the time it must have lain within Philistine power and that it was David's base until the battle of Gilboa.{jZ}

## The Amalekite raid

When David and his men reached Ziklag on the third day, the Amalekites had raided the Negev and Ziklag, struck it and burned it with fire, and taken the women captive, among them David's two wives. David and his people wept until they had no strength left, the people spoke of stoning him, "but David strengthened himself in Jehovah his God."«mt:1 Samuel 30:1»«mt:1 Samuel 30:2»«mt:1 Samuel 30:4»«mt:1 Samuel 30:5»«mt:1 Samuel 30:6» Michael Avi-Yonah says that David pursued and destroyed the Amalekites;{jZ} he came to Ziklag and sent some of the spoil to the elders of Judah.«mt:1 Samuel 30:26»

## The news of Saul's death

After the death of Saul, David stayed in Ziklag two days, and on the third a man came from the camp of Israel with his clothes torn and told him that Saul and Jonathan were dead. The man said he was the son of a sojourner, an Amalekite. David asked him how he was not afraid to stretch out his hand to destroy the one Jehovah had chosen as king, and had one of the young men strike him down, saying, "Your blood be on your own head, for your own mouth has testified against you."{S2a} Michael Avi-Yonah says David went from Ziklag to claim the kingship of Judah.{jZ} The text says that David inquired of Jehovah whether to go up to one of the cities of Judah, and was told to go to Hebron.«mt:2 Samuel 2:1»

## Other mentions

Michael Avi-Yonah notes that Ziklag was apportioned to the tribe of Simeon and is also listed as a city of Judah, and that it was among the places inhabited again after the return from exile.{jZ} E. W. G. Masterman adds that Joshua names it among the cities of the Negev of Judah, "toward the border of Edom."{iZ}

## The site

The site is not settled. Avi-Yonah says that most scholars, following A. Alt, have identified Ziklag with a prominent tell about 20 miles southwest of Hebron, in a pass on the fringe of the Judean mountains, but that Press and Aharoni, noting that this site does not seem to fall within the area of Philistine domination, have suggested Tell al-Shari'a farther west, which others identify with Gerar.{jZ} Masterman mentions the proposals of Conder (Zucheilika, a ruin 11 miles south-southeast of Gaza) and of Rowland ('Asluj, south of Beersheba) and finds neither entirely satisfactory.{iZ}
"""

elh=f"""**Elhanan son of Jaare-oregim** was a Bethlehemite who, in the war at Gob, "struck down Goliath the Gittite," according to the Second Book of Samuel; the verse is discussed because the Book of Chronicles and the story of David and Goliath tell it differently.{S21}{iE}{jE}

## In Samuel

"And there was war again at Gob with the Philistines; and Elhanan son of Jaare-oregim the Bethlehemite struck down Goliath the Gittite; and the shaft of his spear was like a weavers' beam."«mt:2 Samuel 21:19» The verse stands among the stories of four men born to the Rapha in Gath who fell by the hand of David and his servants.«mt:2 Samuel 21:18»«mt:2 Samuel 21:22»

## The discrepancy

John Richard Sampey says that the Book of Chronicles has "Elhanan the son of Jair slew Lahmi the brother of Goliath the Gittite," and that most modern critics prefer an original reading that has Elhanan the son of Jair the Bethlehemite slaying Goliath, with the Chronicler adjusting the text to agree with the account of David and Goliath in First Samuel. He says there is almost unanimous agreement that "Jaare-oregim" is a corrupt reading and that "Jair" in Chronicles is to be preferred.{iE} The Encyclopaedia Judaica adds that some scholars believe the Hebrew words for "Goliath" in Samuel were changed to "the brother of Goliath" in Chronicles to cover up the contradiction.{jE}

## Proposed solutions

Sampey notes that from Jerome onward some scholars have identified Elhanan with David, and that Ewald argued that the name Goliath was inserted into the First Samuel narratives, Elhanan being the real victor.{iE} The Encyclopaedia Judaica reports B. Mazar's proposal that Elhanan was David's true name before he took the throne and that Jaare is a corruption of Jesse, and that the aggadah also identifies Elhanan with David and explains the word for weavers in Second Samuel as referring to those who weave the curtains of the Temple.{jE}

## The other Elhanan

Elhanan is also the name of a son of Dodo of Bethlehem, in the list of David's thirty: "Asahel, brother of Joab, was among the thirty; Elhanan son of Dodo of Bethlehem."«mt:2 Samuel 23:24» Sampey says that some moderns think there was only one Elhanan, the son of Dodo of the clan of Jair,{iE} while the Encyclopaedia Judaica lists the son of Dodo and the son of Jaare-oregim as two characters.{jE}
"""

joc=f"""**Jochebed** was the wife of Amram and the mother of Aaron, Moses and Miriam, a daughter of Levi born in Egypt.{N26}

## In the genealogies

In the count of the Levites: "the name of Amram's wife was Jochebed daughter of Levi, who was born to Levi in Egypt; and she bore to Amram Aaron and Moses, and Miriam their sister."«mt:Numbers 26:59» In the list of Levi's family: "Amram took Jochebed his father's sister as his wife, and she bore him Aaron and Moses."«mt:Exodus 6:20» The International Standard Bible Encyclopedia gives the meaning of her name as "Yahweh is glory."{iJ}

## Not named in the story of Moses' birth

Nahum M. Sarna and S. David Sperling note that Exodus 2, which describes the birth of Moses, does not name her, or the father or sister of Moses. They say that Exodus 6:20 makes her Amram's paternal aunt, that such a marriage violates Leviticus 18:12, and that it belongs with other biblical traditions tracing the ancestry of important figures to relations the law forbids. They also call the meaning of the name problematic, and say that no personal name formed with the element "yo" is otherwise attested before the time of Moses.{jJ}

## In the aggadah

The Encyclopaedia Judaica reports the aggadic tradition that she was called Jochebed because her face was like the "splendor of glory," that she was born during the journey to Egypt and was 130 when she bore Moses, and that she is to be identified with the midwife Shiphrah.{jJa}
"""
pub([("tabeel","The son of Tabeel","The man Aram and Israel planned to make king of Judah",tab,[]),
("manoah","Manoah","The father of Samson, of Zorah",man,[]),
("ziklag","Ziklag","The Negev town that Achish gave to David",zik,[]),
("elhanan","Elhanan son of Jaare-oregim","The Bethlehemite credited in Second Samuel with striking down Goliath",elh,[]),
("jochebed","Jochebed","The mother of Moses, Aaron and Miriam",joc,[])])
