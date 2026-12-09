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

def isb(w,t,who): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'" ('+who+')','https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iNa=isb('N/naaman','Naaman','John A. Lees'); iNb=isb('N/naboth','Naboth','Henry Wallace'); iD=isb('D/doeg','Doeg','Nathan Isaacs'); iM=isb('M/merab','Merab','Henry Wallace'); iR=isb('R/rezon','Rezon','T. Nicol')
jNa=ej('naaman','Naaman'); jNb=ej('naboth','Naboth','Hanoch Reviv'); jNbA=ej('naboth','Naboth: In the Aggadah'); jD=ej('doeg','Doeg','Josef Segal'); jDA=ej('doeg','Doeg: In the Aggadah'); jM=ej('merab','Merab')

naa=f"""**Naaman** the Syrian was the commander of the army of the king of Aram who was healed of a skin disease at the word of the prophet Elisha.«mt:2 Kings 5:1»«mt:2 Kings 5:14»

[[picture 1]]

## The girl's advice

He was great before his lord and a mighty man of valor, but had a scaly disease, traditionally called leprosy.{iNa} A girl taken captive from Israel, who waited on his wife, said that the prophet in Samaria could cure him, and the king of Aram sent him with a letter to the king of Israel.«mt:2 Kings 5:1»«mt:2 Kings 5:2»«mt:2 Kings 5:3»«mt:2 Kings 5:5» The king of Israel tore his clothes, suspecting a pretext for a quarrel, until Elisha asked for the man to be sent to him.«mt:2 Kings 5:7»«mt:2 Kings 5:8»

## The Jordan

Elisha sent a messenger telling him to wash seven times in the Jordan. Naaman went away angry, asking whether the rivers of Damascus were not better than all the waters of Israel. His servants persuaded him, and his flesh became like a little boy's.«mt:2 Kings 5:10»«mt:2 Kings 5:12»«mt:2 Kings 5:13»«mt:2 Kings 5:14»

## His confession

He declared that there was no God anywhere but in Israel. Elisha refused his gift. Naaman asked for two mules' load of soil, saying that he would sacrifice to no god but Jehovah, and asked pardon for bowing in the house of Rimmon when his master leaned on his hand there. Elisha told him to go in peace.«mt:2 Kings 5:15»«mt:2 Kings 5:16»«mt:2 Kings 5:17»«mt:2 Kings 5:18»«mt:2 Kings 5:19» Elisha's attendant Gehazi then got silver and garments from him by a false story, and Naaman's disease passed to Gehazi.«mt:2 Kings 5:22»«mt:2 Kings 5:23»«mt:2 Kings 5:27»

## Later references

Jesus said that of the many lepers in Israel in Elisha's time none was cleansed, only Naaman.«mt:Luke 4:27» Josephus identifies him with the archer who gave Ahab his death wound.{iNa} The Encyclopaedia Judaica suggests that, as neither Naaman nor Gehazi was cut off from society, the disease was not what is now known as leprosy.{jNa}
"""

nab=f"""**Naboth** the Jezreelite was the owner of a vineyard beside the palace of Ahab, king of Samaria, who refused to give it up and was put to death on a false charge.«mt:1 Kings 21:1»«mt:1 Kings 21:13»{iNb}

[[picture 1]]

## The refusal

Ahab offered a better vineyard or its price in silver, wanting the ground for a vegetable garden. Naboth answered: "Far be it from me, by Jehovah, that I should give you the inheritance of my fathers."«mt:1 Kings 21:2»«mt:1 Kings 21:3»

## The trial

Jezebel, Ahab's wife, wrote letters in the king's name to the elders and nobles of the city. A fast was proclaimed, Naboth was seated at the head of the people, two men testified that he had "blessed" God and the king, and he was stoned outside the city.«mt:1 Kings 21:8»«mt:1 Kings 21:9»«mt:1 Kings 21:10»«mt:1 Kings 21:13» The charge meant is one of blasphemy.{jNb}

## Aftermath

Elijah was sent to meet Ahab in the vineyard with Jehovah's words: "Have you murdered, and also taken possession?"«mt:1 Kings 21:18»«mt:1 Kings 21:19» When Ahab humbled himself, the disaster on his house was put off to his son's days.«mt:1 Kings 21:29» Jehu later killed Ahab's son Jehoram, whose body was thrown into Naboth's plot in requital for the blood of Naboth and of his sons.«mt:2 Kings 9:25»«mt:2 Kings 9:26»{iNb}

## Interpretation

Hanoch Reviv writes that the story shows the Israelite's close attachment to family land and the limits of royal authority, so that Jezebel had to represent Naboth as a rebel.{jNb} In rabbinic legend Naboth was Ahab's cousin, and a great singer.{jNbA}
"""

doe=f"""**Doeg** the Edomite was an officer of King Saul who informed against the priest Ahimelech and killed the priests of Nob.«mt:1 Samuel 22:9»«mt:1 Samuel 22:18»

## At Nob

He was detained before Jehovah at Nob on the day David came there, and is called the mightiest of Saul's shepherds.«mt:1 Samuel 21:7»«mt:1 Samuel 22:9»

## The informer

When Saul accused his servants of conspiring against him, Doeg reported that he had seen David come to Ahimelech, who inquired of Jehovah for him and gave him provisions and the sword of Goliath.«mt:1 Samuel 22:8»«mt:1 Samuel 22:9»«mt:1 Samuel 22:10»

## The massacre

Saul ordered his runners to kill the priests, and they would not. Doeg then did it, killing eighty-five men who carried a linen ephod, and he struck the town of Nob, people and animals. Abiathar, a son of Ahimelech, escaped to David, who said he had known that Doeg would tell Saul.«mt:1 Samuel 22:17»«mt:1 Samuel 22:18»«mt:1 Samuel 22:19»«mt:1 Samuel 22:20»«mt:1 Samuel 22:22»

## Later tradition

The traditional title of Psalm 52 connects that psalm with these events.{iD} Josef Segal suggests that Doeg's being a foreigner among Saul's servants explains his unswerving loyalty to the king.{jD} Rabbinic legend makes him a man of great learning who turned it to base ends.{jDA}
"""

mer=f"""**Merab** was the elder daughter of King Saul, promised to David but married to Adriel the Meholathite.«mt:1 Samuel 14:49»«mt:1 Samuel 18:19»

## The promise

Saul offered her to David if he would be valiant and fight the battles of Jehovah, intending that David should fall by the hand of the Philistines. David asked who he was to become the king's son-in-law. When the time came, she was given to Adriel instead.«mt:1 Samuel 18:17»«mt:1 Samuel 18:18»«mt:1 Samuel 18:19» Her sister Michal loved David, and Saul offered her next.«mt:1 Samuel 18:20»«mt:1 Samuel 18:21»

## Her sons

The Hebrew text speaks of five sons of Michal whom she bore to Adriel, who were handed over to the Gibeonites and hanged.«mt:2 Samuel 21:8»«mt:2 Samuel 21:9» Henry Wallace holds that Michal's name there is doubtless an error for Merab's, though the Greek version, Josephus and the Hebrew text all have it, and also records the suggestion that Michal brought up her dead sister's children.{iM} The Encyclopaedia Judaica likewise reads Merab, citing the Lucianic text of the Septuagint, the Peshitta and two masoretic texts.{jM}
"""

rez=f"""**Rezon** son of Eliada was a king at Damascus who opposed Israel in the reign of Solomon.«mt:1 Kings 11:23»«mt:1 Kings 11:25»

## From raider to king

He fled from his lord Hadadezer, king of Zobah, gathered men and led a raiding band. They went to Damascus, settled there and ruled it.«mt:1 Kings 11:23»«mt:1 Kings 11:24» Nicol places his break with Hadadezer at David's conquest of Zobah.{iR}

## Adversary of Solomon

He was an adversary to Israel all the days of Solomon, in addition to the harm done by Hadad; he loathed Israel and reigned over Aram.«mt:1 Kings 11:25»

## Rezon and Hezion

A later king of Aram, Ben-hadad, is called the son of Tabrimmon son of Hezion.«mt:1 Kings 15:18» T. Nicol reports the view of many scholars that Hezion is Rezon; if so, Rezon founded that line of kings.{iR}
"""

pub([("naaman","Naaman the Syrian","The commander healed in the Jordan",naa,[("Elisha refusing the gifts of Naaman painting","Elisha refuses Naaman's gifts.")]),
("naboth","Naboth the Jezreelite","The owner of the vineyard Ahab wanted",nab,[("Naboth vineyard Ahab Jezebel painting","Ahab, Jezebel and Naboth's vineyard.")]),
("doeg","Doeg the Edomite","Saul's officer at Nob",doe,[]),
("merab","Merab (daughter of Saul)","Saul's elder daughter",mer,[]),
("rezon","Rezon","The adversary at Damascus",rez,[])])
