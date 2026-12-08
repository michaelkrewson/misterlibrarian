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

ejA=cite('Encyclopaedia Judaica (2007), "Ahimelech" (Y. Kamrat and others)',EJ+'ahimelech')
ejA2=cite('Encyclopaedia Judaica (2007), "Ahimelech"',EJ+'ahimelech')
ahi=f"""**Ahimelech** son of Ahitub was the priest of Nob in the time of King Saul, who had him put to death for helping David.«mt:1 Samuel 22:9»«mt:1 Samuel 22:16»

[[picture 1]]

## David at Nob

When David arrived alone, Ahimelech came trembling to meet him.«mt:1 Samuel 21:1» Having no common bread, he gave him the holy bread of the presence,«mt:1 Samuel 21:4»«mt:1 Samuel 21:6» and let him take the sword of Goliath, which was kept wrapped in a cloak behind the ephod.«mt:1 Samuel 21:9»

[[picture 2]]

## The massacre

Doeg the Edomite told Saul what he had seen, adding that the priest had inquired of Jehovah for David.«mt:1 Samuel 22:9»«mt:1 Samuel 22:10» Saul summoned the priests and condemned them.«mt:1 Samuel 22:11» His servants would not strike them, so Doeg did, killing eighty-five men who carried the linen ephod, and the town of Nob was put to the sword.«mt:1 Samuel 22:16»«mt:1 Samuel 22:17»«mt:1 Samuel 22:18»«mt:1 Samuel 22:19» One son, Abiathar, escaped to David.«mt:1 Samuel 22:20» Jesus later cited David's eating of the loaves; Mark's account places it "in the time of Abiathar the high priest."«mt:Mark 2:25»«mt:Mark 2:26»

## Identity

Ahimelech was of the priestly family of Eli. He has been identified with Ahijah son of Ahitub, who served as priest in Saul's war with the Philistines.{ejA}

## In Jewish tradition

The Talmud says that he refused David the holy bread until David pleaded that he was in danger of starving.{ejA2}

## Others of the name

Ahimelech son of Abiathar, probably his grandson, appears among David's officials, and another man, Ahimelech the Hittite, was one of David's followers.{ejA}
"""
jeF=cite('The Jewish Encyclopedia (1906), "Festus, Porcius" (R. Gottheil and S. Krauss)',JE+'6100-festus-porcius')
fes=f"""**Porcius Festus** was the Roman procurator of Judea from about 60 to 62 CE, successor to Felix. He heard the case of the apostle Paul and sent him to Rome.«mt:Acts 24:27»{jeF}

[[picture 1]]

## Paul's case

Felix left Paul in custody for him.«mt:Acts 24:27» Soon after arriving, Festus was asked to send Paul to Jerusalem, his accusers planning an ambush to kill him on the way, but he told them to bring their charges at Caesarea.«mt:Acts 25:1»«mt:Acts 25:3»«mt:Acts 25:4»«mt:Acts 25:5» Then, wishing to please them, he asked Paul whether he would be tried in Jerusalem. Paul answered, "I appeal to Caesar," and Festus replied, "to Caesar you shall go."«mt:Acts 25:9»«mt:Acts 25:11»«mt:Acts 25:12»

## Before Agrippa

When King Agrippa and Berenice came to greet him, Festus told Agrippa that he had found nothing in Paul worthy of death.«mt:Acts 25:13»«mt:Acts 25:25» During Paul's speech he broke in: "You are out of your mind, Paul!"«mt:Acts 26:24» Agrippa remarked to him that the man could have been released had he not appealed.«mt:Acts 26:32»

[[picture 2]]

## His government

According to the Jewish Encyclopedia, which draws on Josephus, he was more just than Felix but could not calm the bitterness among the Jews. He pursued the Sicarii with horse and foot. When the Jews built a wall to block King Agrippa's view into the temple court, Festus ordered it down, but let the Jews appeal to Nero, who decided in their favour. He died after a short term and was followed by Albinus.{jeF}
"""
ejR=cite('Encyclopaedia Judaica (2007), "Rehoboam" (B. Oded)',EJ+'rehoboam')
ejR2=cite('Encyclopaedia Judaica (2007), "Rehoboam"',EJ+'rehoboam')
reh=f"""**Rehoboam** was the son of Solomon and his successor, in whose time the kingdom of David split in two. He then ruled Judah alone.«mt:1 Kings 11:43»«mt:1 Kings 12:20» His mother was Naamah the Ammonite; he came to the throne at forty-one and reigned seventeen years.«mt:1 Kings 14:21»

[[picture 1]]

## The division

At Shechem the Israelites offered to serve him if he would lighten the heavy yoke his father had laid on them.«mt:1 Kings 12:1»«mt:1 Kings 12:4» He rejected the advice of the old men for that of the young men who had grown up with him, and answered, "my father disciplined you with whips, and I will discipline you with scorpions."«mt:1 Kings 12:8»«mt:1 Kings 12:14» The people replied, "What portion do we have in David?" and made Jeroboam king; only Judah stayed with the house of David.«mt:1 Kings 12:16»«mt:1 Kings 12:20»

[[picture 2]]

## Shishak's invasion

In his fifth year Shishak king of Egypt came against Jerusalem and took the treasures of the temple and the palace, including Solomon's gold shields.«mt:1 Kings 14:25»«mt:1 Kings 14:26» Shishak's own list of captured towns shows that the campaign struck the northern kingdom as well, and Jerusalem does not appear in the surviving parts of it.{ejR}

## Defences

Chronicles records that Rehoboam ringed his kingdom with forts, work that most scholars date after the Egyptian campaign.{ejR} He was buried in the city of David and was succeeded by his son Abijam.«mt:1 Kings 14:31»

## In Jewish tradition

The rabbis drew from his failure the lesson that a king is the servant of the people and not their master.{ejR2}
"""
ejS=cite('Encyclopaedia Judaica (2007), "Queen of Sheba" (Y. Tobi and others)',EJ+'queen-sheba')
she=f"""The **queen of Sheba** was a ruler, whom the account does not name, who travelled to Jerusalem to test the wisdom of Solomon.«mt:1 Kings 10:1»

[[picture 1]]

## The visit

Hearing of his fame, she came to test him with riddles, with camels carrying spices, gold and precious stones. Solomon answered everything she asked.«mt:1 Kings 10:1»«mt:1 Kings 10:2»«mt:1 Kings 10:3» "The half was not told me," she said, and she blessed his God.«mt:1 Kings 10:7»«mt:1 Kings 10:9» She gave him a hundred and twenty talents of gold and an unmatched store of spices, received gifts in return, and went home.«mt:1 Kings 10:10»«mt:1 Kings 10:13»

In the Gospel of Matthew Jesus speaks of "the queen of the south," who came from the ends of the earth to hear Solomon's wisdom.«mt:Matthew 12:39»«mt:Matthew 12:42»

[[picture 2]]

## The kingdom of Sheba

Sheba, or Saba, was the leading kingdom of ancient southern Arabia, with its capital at Marib. It was well known in the classical world for the frankincense and spices it exported. Its oldest stone inscriptions go back to the eighth century BCE. No source outside the biblical tradition attests the visit, and no trace of the queen has been found in its many inscriptions.{ejS}

## Later legend

Jewish legend tells how a hoopoe carried Solomon's summons to her, and how she mistook his shining floor for water and lifted her hem. In Muslim sources she is called Bilqis. The Ethiopian Church holds that the kings of Ethiopia descended from Solomon and the queen.{ejS}
"""
ejG=cite('Encyclopaedia Judaica (2007), "Goliath" (B. Oded and others)',EJ+'goliath')
gol=f"""**Goliath** of Gath was the Philistine champion killed by David with a sling.«mt:1 Samuel 17:4»«mt:1 Samuel 17:50»

[[picture 1]]

## The champion

His height was six cubits and a span. He wore a bronze helmet, a coat of scale armour and bronze greaves, and carried a javelin and a spear whose shaft was "like a weavers' beam."«mt:1 Samuel 17:4»«mt:1 Samuel 17:5»«mt:1 Samuel 17:6»«mt:1 Samuel 17:7» He challenged Israel to send one man to fight him, the losing side to serve the other.«mt:1 Samuel 17:8»«mt:1 Samuel 17:9»

## The duel

David came with his staff, his sling and five smooth stones, "in the name of Jehovah of armies."«mt:1 Samuel 17:40»«mt:1 Samuel 17:45» A stone struck the Philistine in the forehead; David cut off his head with Goliath's own sword, and the Philistines fled.«mt:1 Samuel 17:49»«mt:1 Samuel 17:51» The sword was later kept at Nob, where the priest gave it back to David.«mt:1 Samuel 21:1»«mt:1 Samuel 21:9»{ejG}

[[picture 2]]

## Questions

Another passage says that Elhanan of Bethlehem struck down Goliath the Gittite.«mt:2 Samuel 21:19» Chronicles makes Elhanan's victim the brother of Goliath. Some scholars hold that Elhanan was David's original name; the Encyclopaedia Judaica thinks it more likely that Elhanan's exploit was in time transferred to the more famous David. It also notes that the armour does not match what Aegean warriors typically carried, and that the single combat has its best-known parallel in the duel of Paris and Menelaus in the Iliad.{ejG}

## In later tradition

Jewish legend makes him a descendant of Orpah, Ruth's sister-in-law. The Quran tells of his death at David's hand under the name Jalut.{ejG}
"""
pub([
("ahi","Ahimelech","Priest of Nob",ahi,[("David and Ahimelech sword of Goliath painting","Ahimelech gives David the sword."),("Doeg slays the priests of Nob","The slaughter of the priests of Nob.")]),
("fes","Porcius Festus","Roman governor of Judea who sent Paul to Caesar",fes,[("Paul before Festus Agrippa painting","Paul before Festus and Agrippa."),("Caesarea Maritima palace ruins","Ruins at Caesarea.")]),
("reh","Rehoboam","Solomon's son, king of Judah",reh,[("Rehoboam Holbein","Hans Holbein's picture of Rehoboam."),("Shishak relief Karnak Bubastite Portal","Shishak's relief at Karnak.")]),
("she","Queen of Sheba","Royal visitor to Solomon",she,[("Queen of Sheba Solomon painting","The queen of Sheba before Solomon."),("Marib Awwam temple Sabaean","The Awwam temple, near Marib.")]),
("gol","Goliath","Philistine champion of Gath",gol,[("Dore David slays Goliath","David and Goliath."),("Caravaggio David head of Goliath Vienna","David with the head of Goliath.")]),
])
