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
iAn=isb('A/anathoth','Anathoth','W. Ewing'); jAn=ej('anathoth','Anathoth','M. Avi-Yonah and S. Gilboa')
iAo=isb('A/aroer','Aroer','W. Ewing'); jAo=ej('aroer','Aroer','M. Avi-Yonah')
iAc=isb('A/achbor','Achbor','W. J. Beecher'); jAc=ej('achbor','Achbor'); jNa=ej('nabateans','Nabateans','M. S. Joukowsky')
iAr=isb('A/aretas','Aretas','H. E. Dosker')
iAd=isb('A/andronicus','Andronicus','H. E. Jacobs')
Je1=P("Jeremiah",1); Co11=P("2 Corinthians",11)

ana=f"""**Anathoth** was a Levitical town in the territory of Benjamin, a short distance from Jerusalem, and the home of the priest Abiathar and of the prophet Jeremiah.«mt:Joshua 21:18»«mt:1 Kings 2:26»{Je1}{iAn}{jAn}

## In the Bible

Among the cities given to the Levites: "Anathoth with its pasture-land, and Almon with its pasture-land; four cities."«mt:Joshua 21:18» One of David's warriors is named as "Abiezer the Anathothite."«mt:2 Samuel 23:27» Of the priest Abiathar: "Solomon drove Abiathar out from being priest to Jehovah,"«mt:1 Kings 2:27» and the king told him: "Go to Anathoth, to your fields."«mt:1 Kings 2:26» The book of Jeremiah opens: "The words of Jeremiah son of Hilkiah, of the priests who were in Anathoth, in the land of Benjamin."{Je1}

## Anathoth in the reference works

W. Ewing says Anathoth lay between Michmash and Jerusalem, in the territory of Benjamin and assigned to the Levites, that it was the native place of Abiathar and of Jeremiah, and that Jeremiah purchased there a field under remarkable circumstances. Ewing says two of David's distinguished soldiers also came from Anathoth, that Benjamites occupied it again after the exile, and that it is identified with Anata, two and a quarter miles northeast of Jerusalem, a small village with remains of ancient walls and a wide outlook over the Jordan valley toward the Dead Sea and the mountains of Moab.{iAn}

M. Avi-Yonah and S. Gilboa say Abiathar owned an estate at Anathoth, to which Solomon banished him, that Jeremiah "probably moved to Jerusalem only when his townsmen became dangerously hostile to him," and that during the Babylonian siege of Jerusalem in 588–587 BC he bought land at Anathoth from his uncle to preserve the family patrimony, thus demonstrating his faith in the eventual return of the Judeans to their land. They say 128 "men of Anathoth" were among those who returned under Cyrus, that Josephus puts the town about two and a half miles from Jerusalem and Eusebius about three miles north of it, and that the name is preserved in the village of Anata, with ancient remains on a hill southwest of the village.{jAn}
"""

aro=f"""**Aroer** is the name of three biblical towns: a city on the northern edge of the Arnon valley, a city in Gilead before Rabbah, and a city in the south of Judah.«mt:Deuteronomy 2:36»«mt:1 Samuel 30:28»{iAo}{jAo}

## In the Bible

Moses recalls the land taken from Sihon: "From Aroer, which is on the edge of the brook Arnon, and the city that is in the valley, as far as Gilead, there was not a city too high for us; Jehovah our God gave all of them to us."«mt:Deuteronomy 2:36» Of the tribe of Gad: "And the children of Gad built Dibon, and Ataroth, and Aroer."«mt:Numbers 32:34» When the king of Ammon claimed the land from the Arnon to the Jabbok, Jephthah's answer, as the book gives it, speaks of Israel living "in Aroer and its villages, and in all the cities along the Arnon, three hundred years."«mt:Judges 11:26» In the account of the census, "they crossed the Jordan and camped at Aroer."«mt:2 Samuel 24:5» Joshua gives the border of the land east of the Jordan as "as far as Aroer that is before Rabbah."«mt:Joshua 13:25» David's gifts from the spoil of Amalek went to the towns of Judah, among them "those in Aroer."«mt:1 Samuel 30:28»

## Aroer in the reference works

W. Ewing distinguishes three places. The first is a city of the Amorites on the northern edge of the Arnon (Deuteronomy 2:36), taken by Israel and, when last named (Jeremiah 48:19), again in the hands of Moab; it was within the territory allotted to Reuben, though its building or fortification is attributed to Gad, and Ewing says it is one of the cities Mesha claims to have built. The second is a city in Gilead described as "before Rabbah," on the boundary between Gad and the Ammonites (Joshua 13:25), whose site is not recovered. The third is a city of Judah named only in 1 Samuel 30:28, perhaps the same as a place Ewing suggests reading in Joshua 15:22, which may be identical with Arara, southeast of Beersheba.{iAo}

M. Avi-Yonah says the first Aroer belonged to the domain of Sihon the Amorite, was allotted either to Reuben or to Gad, and was the southernmost city in Israel's territory east of the Jordan and the starting point of David's census. Avi-Yonah says Hazael captured it during the reign of Jehu, that Tiglath-Pileser III annexed it in 733 BC, and that it is the present-day Khirbet Arair, where excavations have uncovered a strong fortress. Avi-Yonah identifies the third Aroer, in the Negev, with Khirbet Arara, 12½ miles southeast of Beersheba, a prominent tell overlooking an important well.{jAo}
"""

ach=f"""**Achbor** is the name of two biblical men: the son of Micaiah whom King Josiah sent to consult the prophetess Huldah, and the father of a king of Edom.«mt:2 Kings 22:12»«mt:Genesis 36:38»{iAc}{jAc}

## In the Bible

"And the king commanded Hilkiah the priest, and Ahikam son of Shaphan, and Achbor son of Micaiah, and Shaphan the scribe, and Asaiah the king's servant, saying:"«mt:2 Kings 22:12» "Go, inquire of Jehovah for me, and for the people, and for all Judah, concerning the words of this book that has been found."«mt:2 Kings 22:13» "Hilkiah the priest, and Ahikam, and Achbor, and Shaphan, and Asaiah went to Huldah the prophetess, wife of Shallum son of Tikvah son of Harhas, keeper of the garments — she was dwelling in Jerusalem, in the Second Quarter — and they spoke with her."«mt:2 Kings 22:14» In the list of the kings of Edom, after Shaul died, the son of Achbor "reigned in his place."«mt:Genesis 36:38»

## Achbor in the reference works

W. J. Beecher says the Hebrew name means "mouse," lists the Edomite Achbor, father of a king who was the seventh of the eight kings who reigned in Edom before there were kings in Israel, and lists the son of Micaiah, called in Chronicles Abdon the son of Micah, who went with Hilkiah the priest and other high officials at the command of Josiah to consult Huldah.{iAc}

The Encyclopaedia Judaica says that some scholars hold the Edomite father's name to be a duplication of Beor (Genesis 36:32), but that there is no doubt the name existed, and that it can denote a mouse, as biblical persons often bore animal names. It says the discovery of sacrificial mice suggests a possible cultic connotation for the name, and reports a seal reading "Hananyahu ben Akhbor" found in Jerusalem. For the son of Micaiah, it says that in 2 Chronicles 34:20 he is called Abdon, probably a corruption of Achbor, and that he is believed to have represented the pro-Egyptian families influential in the last days of the kingdom of Judah, that his son Elnathan was one of the ministers in the time of Jehoiakim, and that an army officer named in a Lachish ostracon may have been his grandson.{jAc}
"""

are=f"""**Aretas** is the Arabian king whose ethnarch was guarding Damascus when the apostle Paul escaped from the city, according to Paul's second letter to the Corinthians.{Co11}{iAr}

## In the New Testament

Paul writes: "In Damascus the ethnarch of King Aretas was guarding the city of the Damascenes to seize me,"{Co11} and "through a window, in a basket, I was let down through the wall, and escaped his hands."{Co11}

## Aretas in the reference works

H. E. Dosker says the name was common among Arabian princes and signifies "virtuous or pleasing," and distinguishes several Arabian rulers of the name. The first, in 2 Maccabees 5:8, was a contemporary of Antiochus Epiphanes about 170 BC, before whom Jason the high priest was accused. Another Aretas, surnamed Obodas in Josephus, took part with Hyrcanus in the war against Aristobulus, and was forced to make an ignominious peace with the Roman general Scaurus at the price of three hundred talents.{iAr}

Dosker identifies the king of the New Testament as the successor of Obodas, apparently surnamed Aeneas, and the father-in-law of Herod Antipas, who divorced his wife to marry Herodias. Dosker says Josephus narrates a bitter war between the two princes arising from this and from a boundary dispute, in which Antipas was overwhelmed, and that the emperor Tiberius ordered Vitellius to make war on Aretas, which stopped when news came of the death of Tiberius on March 16, 37 AD. On Paul's escape, Dosker finds it inconceivable that Aretas took Damascus by force in the face of Roman power, thinks the emperor Caligula probably gave the city to Aretas, and concludes that Paul's conversion lies between 34 and 36 AD, a date Dosker says is further fixed by a Damascus coin bearing the image of King Aretas and the date 101, which, "if that date points to the Pompeian era," equals 37 AD and makes the conversion 34 AD.{iAr}

The Encyclopaedia Judaica identifies the Aretas of 2 Maccabees 5:8 as Aretas I of the Nabateans, ruling about 170–160 BC, protector of the high priest Jason, who asked for asylum in Petra. Its chart of Nabatean kings, by M. S. Joukowsky, lists three later kings of the name, Aretas II, Aretas III and Aretas IV, the last called "Lover of his People" and dated 9 BC–40 AD. Dosker names none of these numbers.{jNa}
"""

and_=f"""**Andronicus** was a relative of the apostle Paul who is greeted in the letter to the Romans as "outstanding among the apostles," and who was in Christ before Paul.«mt:Romans 16:7»{iAd}

## In the letter to the Romans

Paul writes: "Greet Andronicus and Junia, my relatives and my fellow prisoners, who are outstanding among the apostles, and who were in Christ before me."«mt:Romans 16:7»

## Andronicus in the reference works

H. E. Jacobs says the kinsman of Paul resided at Rome, had been converted before Paul, and had, like Paul, suffered imprisonment, although when and where can only be surmised. Jacobs says Andronicus is named with Junias, "another kinsman of Paul," and that when they are called "of note among the apostles," this may be read either as the high esteem in which the Twelve held them or as counting them among the apostles; on the second reading, with "apostle" in the more general sense used of Barnabas in Acts 14:14, of Titus in 2 Corinthians 8:23 and of Epaphroditus in Philippians 2:25, Andronicus was one of the most prominent and successful of the traveling missionaries of the early church.{iAd}

Jacobs also lists an earlier man of the same name: a deputy of Antiochus Epiphanes who, ruling at Antioch, excited the Jews by the murder of Onias and was executed by his superior on their formal complaint (2 Maccabees 4:32–38), and who is generally distinguished from another officer of the same name under Antiochus (2 Maccabees 5:23).{iAd}
"""

pub([("anathoth","Anathoth","The Levitical town of Abiathar and Jeremiah",ana,[]),
("aroer","Aroer","Three towns of the name",aro,[]),
("achbor","Achbor","Two men of the name",ach,[]),
("aretas","Aretas (Arabian king)","The king whose ethnarch guarded Damascus",are,[]),
("andronicus","Andronicus (relative of Paul)","The relative of Paul in Romans 16",and_,[])])
