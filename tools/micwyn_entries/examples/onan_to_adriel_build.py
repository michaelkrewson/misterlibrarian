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
iO=isb('O/onan','Onan'); iB=isb('B/beth-aven','Beth-aven'); iT=isb('T/tamar-(1)','Tamar (1)','James Orr'); iA=isb('A/amnon','Amnon'); iD=isb('A/adriel','Adriel')
jO=ej('onan','Onan'); jA=ej('amnon','Amnon'); jD=ej('adriel','Adriel')

ona=f"""**Onan** was the second son of Judah, who refused the duty of raising offspring for his dead brother.«mt:Genesis 38:8»«mt:Genesis 38:9»{jO}

## The duty

Judah's firstborn, Er, had married Tamar and died. Judah told Onan to do the duty of a brother-in-law to her and raise up offspring for his brother.«mt:Genesis 38:6»«mt:Genesis 38:7»«mt:Genesis 38:8» The son of such a marriage was counted to the dead man.{jO}

## His refusal and death

Knowing that the offspring would not be his, Onan, whenever he went in to her, ruined it on the ground. What he did was evil in the eyes of Jehovah, who put him to death.«mt:Genesis 38:9»«mt:Genesis 38:10»

## Interpretation

The Encyclopaedia Judaica understands the act as presumably withdrawal before completion, noting that the word "onanism" can be applied to masturbation, and allows that the story may preserve a memory of the extinction of two clans of Judah.{jO}
"""

bet=f"""**Beth-aven** was a place in the territory of Benjamin, near Ai and east of Bethel.«mt:Joshua 7:2»{{iB}}

## In the Bible

Joshua's spies were sent to Ai, "which is beside Beth-aven, east of Bethel".«mt:Joshua 7:2» The northern border of Benjamin ended at the wilderness of Beth-aven.«mt:Joshua 18:12»{{iB}} The Philistines camped at Michmash, east of Beth-aven, and the battle in which Israel was saved passed over to Beth-aven.«mt:1 Samuel 13:5»«mt:1 Samuel 14:23»

## The name

It is explained as "house of vanity", that is, idolatry, though it may possibly stand for an original name meaning "house of wealth". Hosea uses it as a mocking name for Bethel.{{iB}}

## Location

Wilson suggested Khirbet An, west of Michmash.{{iB}}
""".replace('{iB}',iB)

tam=f"""**Tamar**, daughter of David and sister of Absalom, was violated by her half-brother Amnon, an act that led to his killing.«mt:2 Samuel 13:14»«mt:2 Samuel 13:32»{iT}

## The crime

Amnon, who loved her, followed the advice of his friend Jonadab: he feigned illness and asked the king to send her to prepare food for him. When she brought it to him in the chamber he seized her. She refused him, calling it an outrage not done in Israel, but he was stronger and violated her.«mt:2 Samuel 13:1»«mt:2 Samuel 13:3»«mt:2 Samuel 13:5»«mt:2 Samuel 13:6»«mt:2 Samuel 13:10»«mt:2 Samuel 13:11»«mt:2 Samuel 13:12»«mt:2 Samuel 13:14»

## Cast out

His love turned to hatred, and he had her put out and the door bolted. She put ashes on her head, tore the long ornamented tunic worn by the king's virgin daughters, and went away crying out. She stayed, desolate, in Absalom's house.«mt:2 Samuel 13:15»«mt:2 Samuel 13:17»«mt:2 Samuel 13:18»«mt:2 Samuel 13:19»«mt:2 Samuel 13:20»

## Aftermath

David was very angry; Absalom hated Amnon and later had him killed.«mt:2 Samuel 13:21»«mt:2 Samuel 13:22»«mt:2 Samuel 13:28»«mt:2 Samuel 13:29» Absalom's own daughter was also named Tamar.«mt:2 Samuel 14:27»
"""

amn=f"""**Amnon** was the firstborn son of David, born at Hebron to Ahinoam the Jezreelitess.«mt:2 Samuel 3:2»

## Tamar

Infatuated with his half-sister Tamar, he used a ruse proposed by Jonadab, son of David's brother Shimeah, pretending to be ill, and when she came with food he violated her. He then hated her and sent her away.{jA}«mt:2 Samuel 13:3»«mt:2 Samuel 13:5»«mt:2 Samuel 13:14»«mt:2 Samuel 13:15»«mt:2 Samuel 13:17» David was very angry,«mt:2 Samuel 13:21» but the king did not punish him.{jA}

## His death

Absalom, Tamar's brother, ordered his servants to strike Amnon when his heart was merry with wine, and they did so.«mt:2 Samuel 13:28»«mt:2 Samuel 13:29» Jonadab afterwards told David that Absalom had intended it from the day his sister was violated.«mt:2 Samuel 13:32» As eldest son Amnon had been heir presumptive to the throne.{iA}

## Later judgments

The tractate Avot cites the affair as the model of selfish love prompted by lust, and the Mishnah excludes the story from public reading in the synagogue.{jA}
"""

adr=f"""**Adriel** son of Barzillai the Meholathite was the husband of Saul's daughter Merab.«mt:1 Samuel 18:19»{jD}

## The marriage

Merab was given to him at the time when she should have been given to David.«mt:1 Samuel 18:19»

## His sons

David handed over to the Gibeonites five sons whom a daughter of Saul had borne to Adriel.«mt:2 Samuel 21:8»{iD} The Hebrew text names the mother as Michal.«mt:2 Samuel 21:8» This is generally explained as an error for Merab: the older Bible encyclopedia calls it a textual error, and the Encyclopaedia Judaica notes that the Lucianic text of the Septuagint and the Peshitta read Merab.{iD}{jD}

## The name

It means "God is my help", and appears to be the Aramaic equivalent of the Hebrew Azriel.{iD}{jD}
""".replace("This is generally explained as an error for Merab: the older Bible encyclopedia calls","Critics have suggested that this is an error for Merab: the International Standard Bible Encyclopedia calls")

pub([("onan","Onan","Judah's second son",ona,[]),
("beth-aven","Beth-aven","A place near Ai and Bethel",bet,[]),
("tamar","Tamar (daughter of David)","Absalom's sister",tam,[]),
("amnon","Amnon (son of David)","David's firstborn",amn,[]),
("adriel","Adriel (husband of Merab)","The husband of Merab",adr,[])])
