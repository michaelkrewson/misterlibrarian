# -*- coding: utf-8 -*-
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
iEu=isb('E/euodia','Euodia','John Rutherfurd'); iNa=isb('N/nadab','Nadab','John A. Lees'); iMa=isb('M/magi-the','Magi, The','W. St. Clair Tisdall'); iCa=isb('C/carmel','Carmel','W. Ewing'); iSy=isb('S/syntyche','Syntyche','John Rutherfurd'); iEl=isb('E/eleazar','Eleazar','S. F. Hunter'); iEp=isb('E/ephes-dammim','Ephes-dammim','E. W. G. Masterman')

eu=f"""**Euodia and Syntyche** were two women of the church at Philippi whom Paul urged to be of the same mind in the Lord.«mt:Philippians 4:2»{iEu}

## In the Bible

Paul writes: "I urge Euodia, and I urge Syntyche, to be of the same mind in the Lord."«mt:Philippians 4:2» He asks a "genuine yokefellow" to "help them, for they contended alongside me in the good news".«mt:Philippians 4:3»

## Euodia and Syntyche in the reference work

The International Standard Bible Encyclopedia article on Euodia, by Rutherfurd, calls them members of the church at Philippi, persons of note and prominent in its work, between whom differences had arisen on a subject unknown to us.{iEu} Rutherfurd notes that the King James Version turned the name into Euodias, which is a man's name, and that the Revised Version corrected it.{iEu} Rutherfurd reports that Lightfoot suggests they may have been deaconesses, and takes the dispute to have become chronic, with news of it carried to Paul in his captivity in Rome.{iEu}

On the true yokefellow, Rutherfurd says the meaning is uncertain: it may be Epaphroditus, who carried the letter, while Luke, Silas and Timothy have also been proposed, as has Syzygus as a proper name, while the idea that Paul meant his own wife is untenable because Paul was unmarried or a widower.{iEu} Rutherfurd sees the plea as one for reconciliation, in which Clement and the other fellow workers are also asked to help, and doubts that Paul pleaded in vain.{iEu} The article on Syntyche, also by Rutherfurd, explains that name as meaning fortunate and says the two women were among the first converts at Philippi, that the word for labored signifies joining with Paul in his struggle in critical times of danger and suffering, and that Paul's request was doubtless heeded.{iSy}
"""

na=f"""**Nadab** was the son of Jeroboam, who reigned over Israel for two years and was killed by Baasha while besieging Gibbethon.«mt:1 Kings 15:25»{iNa}

## In the Bible

Jeroboam reigned twenty-two years, "and he lay down with his fathers, and Nadab his son reigned in his place."«mt:1 Kings 14:20» "Nadab son of Jeroboam reigned over Israel in the second year of Asa king of Judah, and he reigned over Israel two years."«mt:1 Kings 15:25» Then "Baasha son of Ahijah, of the house of Issachar, conspired against him, and Baasha struck him at Gibbethon, which belonged to the Philistines".«mt:1 Kings 15:27»

## Nadab in the reference work

The International Standard Bible Encyclopedia article on Nadab, by Lees, says that while Nadab was investing Gibbethon, a Philistine stronghold, Baasha, who probably was an officer in the army, as throne-robbers usually were, conspired against him, slew him and seized the throne.{iNa} Lees adds that with the assassination the dynasty of Jeroboam was extirpated, as the prophet Ahijah had foretold, and takes the event as typical of the history of the Northern Kingdom, marked by revolutions and counter-revolutions.{iNa} The same article first treats Aaron's son Nadab, who died for offering unauthorized fire, and two other men of the name.{iNa}
"""

ma=f"""**The Magi** were the men from the east who came to Jerusalem looking for the child born king of the Jews, after seeing his star.«mt:Matthew 2:1»{iMa}

## In the Bible

Matthew says that "magi from the east arrived in Jerusalem".«mt:Matthew 2:1» They said: "we saw his star at its rising, and we came to bow down before him."«mt:Matthew 2:2» Herod, "seeing that he had been outwitted by the magi", killed the boys of Bethlehem "from two years old and under".«mt:Matthew 2:16»

## The Magi in the reference work

The International Standard Bible Encyclopedia article by Tisdall says the Magi were originally a Median tribe, as Herodotus reports, that their later priestly functions may be due to Zoroaster having belonged to that tribe, as is said, and that they guarded the sacred fire, recited hymns at dawn and offered sacrifices.{iMa} Tisdall says that even in Herodotus's time they had a reputation for magic (compare Acts 13:6, 13:8) and that they studied astrology and astronomy, partly learned from Babylon, which Tisdall takes to explain why a star led them to Bethlehem.{iMa}

On the country they came from, Tisdall says no reliable tradition exists: some Fathers held Arabia, Origen held Chaldea, which Tisdall thinks possible, and others, probably rightly, Persia.{iMa} Tisdall argues that Median astronomers could have known Balaam's prophecy of a star out of Jacob, and cites Jewish expectation of a star as a sign of the Messiah and, from Tacitus and Suetonius, a widespread expectation in the East that men starting from Judea would become masters of things.{iMa}
"""

ca=f"""**Carmel** in Judah was a town in the southern hill country, named with Maon and Ziph in the list of Judah's towns.«mt:Joshua 15:55»{iCa}

## In the Bible

Judah's list in the hill country has "Maon, Carmel, and Ziph, and Juttah".«mt:Joshua 15:55» Samuel was told, "Saul came to Carmel, and look — he is setting up a monument for himself".«mt:1 Samuel 15:12» Another passage speaks of "a man in Maon, and his business was in Carmel".«mt:1 Samuel 25:2»

## Carmel in the reference work

The International Standard Bible Encyclopedia article by Ewing deals first with the mountain range of that name, and then (the second item) with a city of Judah in the uplands near Hebron, named with Maon and Ziph (Joshua 15:55).{iCa} Ewing says Saul set up a monument there, that it was the home of Nabal, whose widow Abigail David married, and of Hezro, one of David's mighty men (2 Samuel 23:35; 1 Chronicles 11:37).{iCa} Ewing identifies it with the modern el-Karmil, about 10 miles southeast of Hebron, where there are considerable ruins, a square tower dating from the twelfth century, caves, tombs and a large reservoir.{iCa}
"""

el=f"""**Eleazar son of Dodo** was the second of David's three mighty men, who stood with David against the Philistines until his hand clung to the sword.«mt:2 Samuel 23:9»{iEl}

## In the Bible

The text says: "after him was Eleazar son of Dodo son of an Ahohite, among the three mighty men with David, when they taunted the Philistines gathered there for the battle, and the men of Israel went up."«mt:2 Samuel 23:9» He "arose and struck the Philistines until his hand was weary and his hand clung to the sword; and Jehovah worked a great salvation that day".«mt:2 Samuel 23:10»

## Eleazar son of Dodo in the reference work

The International Standard Bible Encyclopedia article on Eleazar, by Hunter, names this man as the son of Dodai, one of David's three mighty men, credited with a famous feat of arms with David at Ephes-dammim (2 Samuel 23:9-10; 1 Chronicles 11:12-13, where he is called the son of Dodo).{iEl} The article on Ephes-dammim, by Masterman, places that spot somewhere between Socoh and Azekah, where the Philistines were encamped (1 Samuel 17:1), and says the name may mean the boundary of blood, possibly from the deep red of the newly plowed earth.{iEp}
"""

pub([("euodia-syntyche","Euodia and Syntyche","The two women of Philippi whom Paul urged to agree",eu,[]),
("nadab-son-of-jeroboam","Nadab (son of Jeroboam)","The king of Israel killed by Baasha at Gibbethon",na,[]),
("magi","Magi","The men from the east who followed the star",ma,[]),
("carmel-judah","Carmel (in Judah)","The hill-country town near Hebron, home of Nabal",ca,[]),
("eleazar-son-of-dodo","Eleazar son of Dodo","The second of David's three mighty men",el,[])])
