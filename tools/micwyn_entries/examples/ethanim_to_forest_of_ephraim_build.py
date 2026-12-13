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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')



iCa=isb('C/calendar','Calendar','H. Porter')
et=f"""**Ethanim** is the old name of the seventh month of the Hebrew year, the month in which the men of Israel gathered to Solomon when the ark was to be brought up to the Temple.«mt:1 Kings 8:1»«mt:1 Kings 8:2»{iCa}

## In the Bible

"All the men of Israel were assembled to King Solomon at the feast, in the month of Ethanim — it is the seventh month."«mt:1 Kings 8:2»

## Meaning

H. Porter explains that the name means *perennial*, probably with reference to springs that flow all year.{iCa} The month corresponded to Tishri of the later calendar.{iCa}

## The older month names

Only four month names survive from before the exile, and they are Phoenician: Abib, Ziv, Ethanim and Bul.{iCa} Each refers to the season: Abib to grain in the ear, Ziv to the splendor of spring flowers, and Bul to the rains.{iCa} The Temple narrative itself uses Ziv, the second month, and Bul, the eighth.«mt:1 Kings 6:1»«mt:1 Kings 6:38» After the exile the months were given names derived from the Babylonian calendar.{iCa}
"""

iDe=isb('D/deacon-deaconess','Deacon; Deaconess','William Arthur Heidel'); nDe=na('04647c','Deacons','Herbert Thurston')
sv=f"""**The Seven** were the men chosen by the church in Jerusalem to take charge of the daily service when its widows were being overlooked.«mt:Acts 6:3»

## In the book of Acts

The Hellenists complained against the Hebrews that their widows were being overlooked.«mt:Acts 6:1» The Twelve said that it was not pleasing for them to leave the word of God to serve tables, and asked for "seven men of good testimony, full of Spirit and wisdom".«mt:Acts 6:2»«mt:Acts 6:3» The multitude chose Stephen, Philip, Prochorus, Nicanor, Timon, Parmenas and Nicolaus, a proselyte of Antioch, and the apostles prayed and laid their hands on them.«mt:Acts 6:5»«mt:Acts 6:6» Later Philip is called "the evangelist, who was one of the Seven".«mt:Acts 21:8»

## Were they the first deacons?

Many of the church Fathers saw in the Seven the origin of the office of deacon.{iDe} Herbert Thurston defends that view: the witness of the Fathers is early and unanimous, Irenaeus calling Stephen the first deacon, and the work of the Seven who served the tables resembles that of the later deacons.{nDe} Thurston notes that at Rome ancient tradition limited the number of deacons to seven.{nDe}

William Arthur Heidel points out on the other side that the Seven are not called deacons, that the qualifications asked of them are not those of the First Letter to Timothy, and that Stephen and Philip appear chiefly as preacher and evangelist.{iDe} Heidel concludes that they may be called the first deacons only in the sense that they were the earliest recorded helpers of the Twelve.{iDe}
"""

iMy=isb('M/mary','Mary','Louis Matthews Sweet'); nMM=na('09761a','St. Mary Magdalen','Hugh Pope')
ws=f"""**The woman who was a sinner** is the unnamed woman who put perfumed oil on the feet of Jesus in the house of Simon the Pharisee.«mt:Luke 7:37»«mt:Luke 7:38»

## In the Gospel of Luke

Jesus was reclining at table in a Pharisee's house when a woman known in the town as a sinner came with an alabaster jar of perfumed oil. Standing behind him at his feet and weeping, she wet them with her tears, wiped them with her hair, kissed them and put the perfumed oil on them.«mt:Luke 7:37»«mt:Luke 7:38» To his host, Simon, Jesus told of two debtors forgiven unequal sums, and said of the woman that "her sins, many as they are, have been forgiven — for she loved much".«mt:Luke 7:41»«mt:Luke 7:47» He sent her away with the words "Your faith has saved you; go in peace."«mt:Luke 7:50»

## Was she Mary Magdalene?

Luke goes on, a few verses later, to name Mary called Magdalene, from whom seven demons had gone out.«mt:Luke 8:2» Hugh Pope reports that the Greek Fathers as a whole distinguished the sinner, Mary the sister of Martha and Mary Magdalene, while most of the Latin Fathers held the three to be one.{nMM} Pope argues for the identification.{nMM}

Louis Matthews Sweet rejects it as impossible. The new section of Luke introduces Mary by a mark of identification that points away from the earlier story, Jesus is nowhere said to have cast a demon out of the sinful woman, and possession by demons carried in the New Testament none of the implications of an evil life.{iMy}
"""

iRe=isb('R/recorder','Recorder'); iSh=isb('S/shavsha','Shavsha','Horace J. Wolf'); iJ1=isb('J/jehoshaphat-%281%29','Jehoshaphat (1)','David Francis Roberts')
do=f"""**David's recorder and scribe** were two of the chief officers of the kingdom, named in the lists of David's government beside the commander of the army and the priests.«mt:2 Samuel 8:16»«mt:2 Samuel 8:17»

## In the lists

In the first list Jehoshaphat son of Ahilud is recorder and Seraiah is scribe.«mt:2 Samuel 8:16»«mt:2 Samuel 8:17» A later list again has Jehoshaphat as recorder, with Sheva as scribe.«mt:2 Samuel 20:24»«mt:2 Samuel 20:25»

## The recorder

The recorder (Hebrew *mazkir*, *chronicler* in a margin of the Revised Version) was a high official of the court. Part of the duty seems to have been to chronicle the events of the reign, but the office also answered to that of the modern vizier.{iRe} Jehoshaphat served under David and went on serving under Solomon.{iJ1}

## The scribe

Seraiah, Sheva and the Shavsha of 1 Chronicles 18:16 are taken to be one secretary of state.{iSh} Horace J. Wolf writes that the office was created by David, and finds it significant that the father of this officer is left out of an otherwise very exact list: together with the foreign sound of the name, it suggests that he was not an Israelite by origin, chosen perhaps because the secretary handled correspondence with other countries.{iSh} Two sons of Shavsha held the office under Solomon.{iSh}
"""

iEf=isb('E/ephraim-forest-of','Ephraim, Forest of')
fe=f"""**The forest of Ephraim** was the place east of the Jordan where the army of David defeated that of Absalom, and where Absalom was killed.«mt:2 Samuel 18:6»{iEf}

## The battle

"The battle was in the forest of Ephraim."«mt:2 Samuel 18:6» Twenty thousand fell, the fighting spread over all the land, "and the forest devoured more of the people than the sword devoured that day".«mt:2 Samuel 18:7»«mt:2 Samuel 18:8» Absalom's head was caught in the branches of a great terebinth as his mule passed under it.«mt:2 Samuel 18:9» His body was thrown into a great pit in the forest and covered with a very great heap of stones.«mt:2 Samuel 18:17»

## What kind of forest

The Hebrew *ya'ar* probably agrees with the Arabic *wa'r*, which means rough country abounding in rocks, stones and scrub with occasional trees, not a forest in the English sense.{iEf}

## Where it was

The place must be looked for east of the Jordan, in the neighborhood of Mahanaim, but it has not been identified.{iEf}
"""
pub([('month-of-ethanim','Ethanim','The seventh month, when Solomon brought up the ark',et,[]),
('the-seven','The Seven (of Jerusalem)','The men chosen to serve the widows',sv,[]),
('woman-who-was-a-sinner','The Woman Who Was a Sinner',"The woman with the alabaster jar",ws,[]),
('davids-officials',"David's Recorder and Scribe",'Two officers of the royal government',do,[]),
('forest-of-ephraim','The Forest of Ephraim','Where Absalom was defeated and died',fe,[])])
