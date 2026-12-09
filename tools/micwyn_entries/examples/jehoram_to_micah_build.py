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
iJ=isb('J/jehoram-joram','Jehoram; Joram','S. K. Mosiman'); iA=isb('A/ahaziah','Ahaziah','S. K. Mosiman'); iR=isb('R/rechab-rechabites','Rechab; Rechabites','Edward Mack')
iP=isb('P/palti','Palti'); iM=isb('M/micah-%281%29','Micah (1)','John A. Lees')
jJ=ej('jehoram','Jehoram','Hayim Tadmor'); jA=ej('ahaziah','Ahaziah'); jR=ej('rechab-and-baanah','Rechab and Baanah'); jP=ej('palti','Palti')
K8=P("2 Kings",8); K9=P("2 Kings",9); S4=P("2 Samuel",4); S3=P("2 Samuel",3); J17=P("Judges",17); J18=P("Judges",18)

jeh=f"""**Jehoram of Judah** was the son of Jehoshaphat, who reigned eight years over Judah, married a daughter of Ahab, and lost control of Edom.{K8}

## Reign

He began to reign at thirty-two years old and reigned eight years in Jerusalem.«mt:2 Kings 8:16»«mt:2 Kings 8:17» "He walked in the way of the kings of Israel, as the house of Ahab had done, for the daughter of Ahab was his wife; and he did what was evil in the eyes of Jehovah."«mt:2 Kings 8:18» S. K. Mosiman says the marriage of Athaliah, a daughter of Ahab and Jezebel, to Jehoram sealed an alliance between Israel and Judah.{iJ} The Book of Kings adds that Jehovah "was not willing to destroy Judah, for the sake of David his servant."«mt:2 Kings 8:19»

## Edom and Libnah

"In his days Edom rebelled from under the hand of Judah and made a king over themselves." Jehoram crossed to Zair with all his chariotry, rose by night and struck Edom, who were surrounding him, and the people fled to their tents; "so Edom has been in rebellion from under the hand of Judah to this day." Libnah rebelled at the same time.«mt:2 Kings 8:20»«mt:2 Kings 8:21»«mt:2 Kings 8:22» S. K. Mosiman, who calls the revolt of Edom the only event of the reign that Kings records, reads the accounts in Kings and Chronicles as agreeing that the expedition against Edom ended in failure.{iJ}

## What the Chronicles add

S. K. Mosiman says that in the Second Book of Chronicles the Philistines and Arabians sack the palace and leave Jehoram only his youngest son, Jehoahaz, whom he identifies with Ahaziah. He says Jehoram began his reign by murdering his brothers and other princes, and in his last days was afflicted with a frightful disease of the bowels, so that his death was unregretted and his burial without honor.{iJ}

## Death

"Jehoram slept with his fathers and was buried with his fathers in the city of David; and Ahaziah his son reigned in his place."«mt:2 Kings 8:24» S. K. Mosiman sets this against the Chronicles account of the burial and marks the contrast.{iJ}

## Dating

Hayim Tadmor notes that the Book of Kings dates the start of the reign of Jehoram of Israel both to the eighteenth year of Jehoshaphat and to the second year of Jehoram son of Jehoshaphat. He says the contradiction is removed if Jehoram son of Jehoshaphat was co-regent with his father at the end of Jehoshaphat's reign, or that the beginning of Jehoram's reign is calculated according to Jehoshaphat's years as sole ruler.{jJ} S. K. Mosiman instead says the statement in Second Kings 1:17 follows a system of chronology common to the Lucian group of manuscripts.{iJ}

## Not Jehoram of Israel

Jehoram of Judah shared his name with the ninth king of Israel, a son of Ahab and Jezebel who succeeded his brother Ahaziah and is also called Joram. S. K. Mosiman treats the two men in one article.{iJ}
"""

ahz=f"""**Ahaziah of Judah** was the son of Jehoram and Athaliah, who reigned for one year over Judah and was killed when Jehu conspired against Joram of Israel.{K8}{K9}

## Reign

Ahaziah was twenty-two when he began to reign and reigned one year in Jerusalem; "his mother's name was Athaliah, daughter of Omri king of Israel."«mt:2 Kings 8:26» He "walked in the way of the house of Ahab" and "was a son-in-law of the house of Ahab."«mt:2 Kings 8:27» The Encyclopaedia Judaica calls Athaliah a daughter or sister of Ahab.{jA}

## At Ramoth-gilead and Jezreel

He went with Joram son of Ahab to war against Hazael king of Aram at Ramoth-gilead, where the Arameans struck Joram. Joram returned to Jezreel to be healed, and Ahaziah went down to see him there.«mt:2 Kings 8:28»«mt:2 Kings 8:29»

## Death

When Jehu came to Jezreel, Joram and Ahaziah each went out in his own chariot to meet him. Jehu struck Joram, and Ahaziah "fled by the way of the garden house." Jehu said, "Him also! Strike him in the chariot," at the ascent of Gur by Ibleam; Ahaziah fled to Megiddo and died there. His servants took him to Jerusalem and buried him in his tomb with his fathers in the city of David.«mt:2 Kings 9:21»«mt:2 Kings 9:24»«mt:2 Kings 9:27»«mt:2 Kings 9:28» S. K. Mosiman says that the Second Book of Chronicles tells the death differently, with Ahaziah found hiding in Samaria, brought to Jehu and put to death, and that Josephus gives yet another version, in which Ahaziah leaves his chariot and flees to Megiddo on horseback.{iA}

## Dating and names

Kings gives the start of his reign as the twelfth year of Joram of Israel in one place and the eleventh in another;«mt:2 Kings 8:25»«mt:2 Kings 9:29» S. K. Mosiman thinks the first is the Hebrew way of counting and the second the Greek.{iA} In Chronicles he is called Jehoahaz and once Azariah; Mosiman calls the first a transposition of the two parts of the name and the second an error, while the Encyclopaedia Judaica says both are misspellings.{iA}{jA}

## Not Ahaziah of Israel

An earlier Ahaziah, a son of Ahab and Jezebel, was king of Israel for two years. Both reference works treat him in the same article as the king of Judah.{iA}{jA}
"""

rec=f"""**Rechab and Baanah** were brothers, sons of Rimmon the Beerothite and chiefs of raiding bands under Ish-bosheth, who murdered him and were put to death by David.{S4}

## Chiefs of raiding bands

Ish-bosheth "had two men, chiefs of raiding bands," Baanah and Rechab, sons of Rimmon the Beerothite, "of the sons of Benjamin — for Beeroth also is reckoned to Benjamin." The text adds that the Beerothites fled to Gittaim and have been sojourners there to this day.«mt:2 Samuel 4:2»«mt:2 Samuel 4:3» The Encyclopaedia Judaica says Beeroth was one of four cities of the Gibeonite league and has been identified with el-Bire, northwest of Jerusalem, just outside the territory of Benjamin.{jR}

## The murder

They came to Ish-bosheth's house in the heat of the day, while he was lying down for the midday rest. The text tells the deed twice: they came into the midst of the house "as fetchers of wheat" and struck him in the belly; and they came into the house where he lay on his bed in his bedchamber, struck him, put him to death and removed his head. They went all night by the way of the Arabah, brought the head to David at Hebron, and said that Jehovah had given the king vengeance on Saul and his seed.«mt:2 Samuel 4:5»«mt:2 Samuel 4:6»«mt:2 Samuel 4:7»«mt:2 Samuel 4:8»

## David's answer

David reminded them that when a man told him that Saul was dead, thinking himself a bringer of good news, he took hold of him and killed him at Ziklag instead of rewarding him, and asked how much more he should require the blood of "a righteous man in his own house, upon his bed." He commanded the young men, who killed them, cut off their hands and feet and hanged them by the pool in Hebron; the head of Ish-bosheth was buried in the grave of Abner at Hebron.«mt:2 Samuel 4:10»«mt:2 Samuel 4:11»«mt:2 Samuel 4:12»

## Their motives

The Encyclopaedia Judaica lists several possible motives: hope of reward from David, a wish to carry out Abner's plan for a single kingdom of all Israel under David by removing his most dangerous opponent, and revenge for Saul's conquest of the Hivite confederacy, which it says would explain why the Beerothites fled to Gittaim.{jR} Edward Mack, who says that the Beerothites left their town "for some reason," writes that the brothers expected reward and honor from David for the deed.{iR}

## Another Rechab

The ancestor of the Rechabites, a Kenite, bore the same name; Edward Mack treats him as a different man in the same article.{iR}
"""

pal=f"""**Palti son of Laish** was a man of Gallim to whom Saul gave his daughter Michal, David's wife, and from whom she was later taken back.«mt:1 Samuel 25:44»{S3}

## Saul's gift

"Saul had given Michal his daughter, David's wife, to Palti son of Laish, who was from Gallim."«mt:1 Samuel 25:44» The Encyclopaedia Judaica places Gallim in Benjamin and says the gift was made when David incurred Saul's jealousy and had to flee the court.{jP}

## Taken from him

Abner sent messengers to David, offering to turn all Israel to him, and David agreed on one condition: that Abner first bring Michal. David then sent to Ish-bosheth, "Give me my wife Michal, whom I betrothed to myself for a hundred foreskins of the Philistines." Ish-bosheth "sent, and took her from a man, from Paltiel son of Laish." Her husband went with her, "going and weeping behind her, as far as Bahurim," until Abner told him to go back, and he returned.«mt:2 Samuel 3:12»«mt:2 Samuel 3:13»«mt:2 Samuel 3:14»«mt:2 Samuel 3:15»«mt:2 Samuel 3:16» The Encyclopaedia Judaica thinks it probable that Ish-bosheth acted under the pressure of Abner.{jP}

## The name

In the Second Book of Samuel the man is called Paltiel.«mt:2 Samuel 3:15» The Encyclopaedia Judaica reads Palti as a shortened form of a name like Paltiel, "God is [my] deliverance."{jP} The International Standard Bible Encyclopedia gives it as "Yah delivers" and lists a different Palti, one of the searchers of Canaan sent by Moses.{iP}
"""

mic=f"""**Micah of Ephraim** was a man of the hill country of Ephraim whose private shrine, with its carved image, ephod and teraphim, and its hired Levite priest, was taken by the tribe of Dan on its way to Laish.{J17}{J18}

## The silver and the image

His name is given as Micayehu at the start and as Micah later;{J17} John A. Lees says it is a contraction of Mikhayahu, "who is like Yah?"{iM} He told his mother he had taken her eleven hundred pieces of silver, over which she had uttered a curse; she blessed him and dedicated the silver to Jehovah to make a carved and cast image. Two hundred pieces went to a silversmith, and the image stood in the house of Micayehu.{J17} The man Micah had a house of God, made an ephod and teraphim, and filled the hand of one of his sons, who became his priest. The text says that in those days there was no king in Israel and each man did what was right in his own eyes.{J17}

## The Levite

A young Levite from Bethlehem in Judah, sojourning wherever he could find a place, came to Micah's house. Micah said, "Stay with me, and be a father and a priest to me," and offered ten pieces of silver a year, a set of clothes and his keep. When the Levite became his priest, Micah said, "Now I know that Jehovah will do me good, because the Levite has become my priest."{J17}

## The Danites

The tribe of Dan, which had no inheritance among the tribes, sent five men from Zorah and Eshtaol to spy out the land. They lodged at Micah's house, recognized the Levite's voice, and asked him to ask of God whether their way would succeed; he answered, "Go in peace. The way you are going is before Jehovah." The five found Laish, a people "quiet and secure," and came back for six hundred armed men.{J18} On the way the six hundred went to Micah's house; the five men took the carved image, the ephod, the teraphim and the cast image, and the priest agreed to go with them when they asked whether it was better to be priest to one man's house or to a tribe and clan in Israel.{J18}

Micah called out his neighbors and caught up. "My gods that I made you have taken, and the priest, and gone away; what more do I have?" The Danites warned him that bitter men would fall on him and his household, and he, seeing that they were stronger, turned back.{J18} They struck Laish with the sword, burned it, rebuilt it and named it Dan, and set up the carved image there; Jonathan son of Gershom, son of Manasseh, and his sons were priests to the tribe.{J18}

## How it has been read

John A. Lees reads the story as accounting for the origin of the Danite shrine and priesthood. He says that some critics, among them Moore and Budde, regard the narrative as composite, that Wellhausen thinks its peculiarities are editorial, and that most authorities hold it nearly contemporary with the events and of the highest value for the study of Israelite worship. He calls the Levite Jonathan a grandson of Moses, noting that the King James Version reads "Manasseh."{iM}
"""
pub([("jehoram-judah","Jehoram of Judah","The son of Jehoshaphat who married Ahab's daughter and lost Edom",jeh,[]),
("ahaziah-judah","Ahaziah of Judah","The king of Judah killed when Jehu conspired against Joram",ahz,[]),
("rechab-baanah","Rechab and Baanah","The brothers who murdered Ish-bosheth and were executed by David",rec,[]),
("palti","Palti son of Laish","The man of Gallim to whom Saul gave Michal",pal,[]),
("micah-of-ephraim","Micah of Ephraim","A man of the hill country of Ephraim whose shrine and priest were taken by the Danites",mic,[])])
