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
iZ=isb('Z/zimri-(2)','Zimri (2)','S. K. Mosiman'); iE=isb('E/epaphroditus','Epaphroditus','S. F. Hunter'); iS=isb('S/sanballat','Sanballat','R. Dick Wilson'); iT=isb('T/tobiah','Tobiah','R. Dick Wilson'); iR=isb('R/rizpah','Rizpah','Henry Wallace')
jT=ej('tobiads','Tobiads','Stephen G. Rosenberg'); jS=ej('sanballat','Sanballat','Bezalel Porten'); jR=ej('rizpah','Rizpah')

zim=f"""**Zimri** was a king of Israel who seized the throne by assassination and held it for seven days.«mt:1 Kings 16:10»«mt:1 Kings 16:15»

## The conspiracy

He commanded half the chariots of King Elah.{iZ} While Elah was drinking himself drunk at Tirzah in the house of Arza, who was over his household, Zimri struck him down and reigned in his place, in the twenty-seventh year of Asa of Judah. He then destroyed all the house of Baasha, Elah's father.«mt:1 Kings 16:9»«mt:1 Kings 16:10»«mt:1 Kings 16:11»«mt:1 Kings 16:13»

## Seven days

The army, camped against Gibbethon, made its commander Omri king the same day. When Omri besieged Tirzah and Zimri saw that the city was taken, he went into the citadel of the king's house, burned it over himself and died.«mt:1 Kings 16:15»«mt:1 Kings 16:16»«mt:1 Kings 16:17»«mt:1 Kings 16:18»

## Jezebel's taunt

When Jehu came to Jezreel, Jezebel greeted him with the words "Is it peace, Zimri, murderer of his master?"«mt:2 Kings 9:30»«mt:2 Kings 9:31»
"""

epa=f"""**Epaphroditus** was a messenger sent by the Christians of Philippi with their gift to Paul.«mt:Philippians 2:25»«mt:Philippians 4:18»{iE}

## The mission

Paul calls him "my brother and fellow worker and fellow soldier, and your messenger and servant for my need", and says that he has received from him what the Philippians sent.«mt:Philippians 2:25»«mt:Philippians 4:18» S. F. Hunter places the visit during Paul's first imprisonment at Rome.{iE}

## Illness and return

He fell sick, close to death, and was distressed that the Philippians had heard of it. Paul sent him back, asking them to welcome him with joy and to honor such people, because he had come near to death for the work of Christ.«mt:Philippians 2:26»«mt:Philippians 2:27»«mt:Philippians 2:28»«mt:Philippians 2:29»«mt:Philippians 2:30»

## The name

Hunter notes that it was very common in the Roman period.{iE}
"""

san=f"""**Sanballat** the Horonite was a leading opponent of Nehemiah's rebuilding of the walls of Jerusalem.«mt:Nehemiah 2:10»{iS}

## Against the wall

With Tobiah the Ammonite he took it as a great evil that someone had come to seek the good of Israel, and with Geshem the Arab he mocked the work and asked whether the builders were rebelling.«mt:Nehemiah 2:10»«mt:Nehemiah 2:19» As the wall rose he grew angry, and he and his allies conspired to fight against Jerusalem.«mt:Nehemiah 4:1»«mt:Nehemiah 4:7»«mt:Nehemiah 4:8» Later attempts to dispose of Nehemiah or compromise him also failed. A member of the high priest's family married Sanballat's daughter, and Nehemiah expelled him.{jS}

## Outside the Bible

Aramaic papyri from Elephantine in Egypt name Sanballat as governor of Samaria and mention his sons Delaiah and Shelemiah.{iS} Bezalel Porten observes that their names, formed with the name of Israel's God, suggest that Sanballat considered himself a worshiper of that God.{jS}

## Origin and namesakes

The meaning of "Horonite" is uncertain; scholars connect it with Beth-horon, with a village south of Shechem or with Horonaim in Moab.{jS} Porten distinguishes three governors of Samaria of this name, the third known from Josephus.{jS}
"""

tob=f"""**Tobiah** the Ammonite was an opponent of Nehemiah during the restoration of Jerusalem.«mt:Nehemiah 2:10»

## With Sanballat

He is called "the servant, the Ammonite". With Sanballat he was displeased at Nehemiah's coming and joined in mocking the work; of the new wall he said that a fox going up on it would break it down.«mt:Nehemiah 2:10»«mt:Nehemiah 2:19»«mt:Nehemiah 4:3» R. Dick Wilson takes the title to mean that he was a slave, probably Sanballat's.{iT} Stephen G. Rosenberg writes that it is generally taken to be a rank implying service to the Persians in Ammon, though it could also be a slur on his pedigree.{jT}

## The Tobiads

He is the earliest described in some detail of the Tobiads, a family of political importance for many generations, whose estate in Transjordan lies at the site now called Iraq al-Amir. Rosenberg thinks it likely that the opposition of Tobiah and his allies, all large landowners, was mainly due to Nehemiah's land reforms.{jT}

## Ties in Jerusalem

Both he and his son had married into Jewish families. Nobles of Judah corresponded with him, and he sent letters to frighten Nehemiah.{iT}

## The chamber in the temple

Wilson writes that the high priest Eliashib, who was allied with him, prepared for him a room of the temple formerly used to store offerings. On a later visit Nehemiah threw out Tobiah's goods, cleansed the chambers and restored them to their use.{iT}
"""

riz=f"""**Rizpah** daughter of Aiah was a concubine of King Saul, remembered for her watch over the bodies of her sons.«mt:2 Samuel 3:7»«mt:2 Samuel 21:10»

## Abner

After Saul's death{jR} Ish-bosheth demanded of Abner why he had gone in to his father's concubine, and Abner answered in great anger.«mt:2 Samuel 3:7»«mt:2 Samuel 3:8» Henry Wallace calls the charge a coarse slander,{iR} while the Encyclopaedia Judaica takes the act to have happened and to have been regarded as a step toward the throne.{jR}

## The vigil

Her two sons, Armoni and Mephibosheth, were among seven descendants of Saul given to the Gibeonites and hanged.«mt:2 Samuel 21:8»«mt:2 Samuel 21:9» Rizpah spread sackcloth on the rock and from the beginning of harvest until rain fell she kept the birds from them by day and the beasts by night.«mt:2 Samuel 21:10»

## Burial

When David was told, he recovered the bones of Saul and Jonathan from Jabesh-gilead; the bones of the hanged men were gathered, and Saul and Jonathan were buried in the family grave. "After that God was entreated for the land."«mt:2 Samuel 21:11»«mt:2 Samuel 21:12»«mt:2 Samuel 21:13»«mt:2 Samuel 21:14»
"""

pub([("zimri","Zimri (king of Israel)","A reign of seven days",zim,[]),
("epaphroditus","Epaphroditus (of Philippi)","The Philippians' messenger to Paul",epa,[]),
("sanballat","Sanballat","Nehemiah's opponent",san,[]),
("tobiah","Tobiah the Ammonite","An opponent with friends in Jerusalem",tob,[]),
("rizpah","Rizpah (concubine of Saul)","The mother who kept watch",riz,[])])
