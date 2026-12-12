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
iBi=isb('B/bidkar','Bidkar'); iJe=isb('J/jehu','Jehu','W. Shaw Caldecott'); iBt=isb('B/betonim','Betonim'); iSt=isb('S/stoics','Stoics','T. Rees'); iPh=isb('P/philippi','Philippi','M. N. Tod')

bi=f"""**Bidkar** was the officer of Jehu to whom Jehu gave the order concerning the body of Joram.«mt:2 Kings 9:25»{iBi}

## In the Bible

Jehu "said to Bidkar his officer" to throw the body of Joram into the plot of the field of Naboth the Jezreelite.«mt:2 Kings 9:25» He told Bidkar to "throw him in the plot, according to the word of Jehovah".«mt:2 Kings 9:26»

## Bidkar in the reference work

The International Standard Bible Encyclopedia article (unsigned) describes Bidkar as a captain in the service of Jehu, formerly his fellow-officer, and explains the Hebrew name tentatively as meaning son of Deker.{iBi} The article on Jehu, by Caldecott, adds that Jehu appears first as an officer in Ahab's bodyguard, present at the murder of Naboth, and that Jehu reminded Bidkar, his captain (literally the third man in the chariot), of the doom pronounced on Ahab and his house, in fulfillment of which Jehu ordered the body of Jehoram thrown into the enclosure that had been Naboth's.{iJe}
"""

bt=f"""**Betonim** is a town in the territory of Gad, east of the Jordan.«mt:Joshua 13:26»{iBt}

## In the Bible

The description of Gad's land includes the stretch "from Heshbon as far as Ramath-mizpeh, and Betonim".«mt:Joshua 13:26»

## Betonim in the reference work

The International Standard Bible Encyclopedia article (unsigned) places Betonim in the territory of Gad east of the Jordan and says it may be identical with Batneh, about 3 miles southwest of es-Salt.{iBt}
"""

st=f"""**The Stoics** were followers of a Greek school of philosophy; with the Epicureans they met Paul at Athens.«mt:Acts 17:18»{iSt}

## In the Bible

In Athens, "some of the Epicurean and Stoic philosophers engaged him".«mt:Acts 17:18» Paul, speaking there, said that "some of the poets among you have said" that we are the offspring of God.«mt:Acts 17:28» Of the response, "some began to jeer, but others said" they would hear him again.«mt:Acts 17:32»

## The Stoics in the reference work

The International Standard Bible Encyclopedia article by Rees says the school took its name from the painted porch at Athens where its founders first lectured, and was founded about 294 BC by Zeno, a native of Citium in Cyprus.{iSt} Rees notes that Zeno's early successors came from Asia Minor, Cleanthes from Assos and Chrysippus from Soli in Cilicia, that it flourished in cities such as Tarsus and Sidon, and that it reached Rome in the second century BC through Panaetius of Rhodes and spread widely among the upper classes, counting among its adherents Seneca, Marcus Aurelius and the freedman Epictetus.{iSt} Rees adds that the system became a formative factor in the jurisprudence of imperial Rome.{iSt}

On doctrine, Rees explains that the Stoics defined the law of Nature as reason, at once the intelligence in man and the divine reason in the world, giving a materialistic pantheism; they rejected the forms and rites of popular religion but defended belief in God and piety toward him.{iSt} Their ethics, which Rees calls the crown of the system, taught that to follow Nature is to follow reason, with the ideal of the wise man who has calm mastery of all emotions and independence of circumstances.{iSt}

On Acts 17, Rees thinks it no improbable inference that the Epicureans mocked and the Stoics wished to hear more, since the Stoics would find much in Paul's teaching that harmonized with their own.{iSt} Rees identifies the poet Paul quoted as the Stoic poet Aratus of Soli in Cilicia, suggests that Paul may have learned much from the Stoic school at Tarsus, and says later Christian thought owed much to Stoicism, especially in the Logos doctrine and in ethics.{iSt}
"""

ph=f"""**Philippi** was a city of eastern Macedonia, refounded by Philip II of Macedon and later a Roman colony, where Paul and his companions preached on the second journey.«mt:Acts 16:12»{iPh}

## In the Bible

Paul's party went "to Philippi, which is the first city of the district of Macedonia, a colony".«mt:Acts 16:12» On the sabbath they went "outside the gate by a river, where we supposed there was a place of prayer", and began "speaking to the women who had come together".«mt:Acts 16:13» The magistrates were told that the men were "greatly disturbing our city",«mt:Acts 16:20» and Paul protested that the officers had beaten "men who are Romans".«mt:Acts 16:37» Paul later wrote to the Christians "who are in Philippi",{P("Philippians",1)} and recalled that when he went out from Macedonia "no congregation shared with me in an account of giving and receiving except you alone".«mt:Philippians 4:15»

## Philippi in the reference work

The International Standard Bible Encyclopedia article by Tod places Philippi in a plain on the Egnatian Road, 9 miles inland from its seaport Neapolis, and says its older name was Crenides, from the springs that feed the river and marsh.{iPh} Tod reports that Philip II of Macedon, father of Alexander the Great, seized the site in 358 BC, enlarged and fortified it and renamed it, mainly for the mines of the district, which yielded more than 1,000 talents a year.{iPh} Tod adds that Macedonia passed to Rome after Pydna in 168 BC, that the mines were nearly exhausted, so that Strabo calls Philippi a small settlement by the time of Caesar, and that in the autumn of 42 BC Philippi saw the final defeat of Brutus and Cassius by Octavian and Antony, after which it became a Roman colony, reinforced after Actium, with the privilege of exemption from taxation.{iPh}

Tod follows Acts 16 through Paul's first visit: the landing at Neapolis, the prayer meeting by the river, a seller of purple from Thyatira who accepted the message, the slave girl with the oracular spirit, the arrest and scourging, the earthquake and the jailer's baptism, and Paul's assertion of Roman citizenship.{iPh} Tod notes the very small part played by Jews, since there was no synagogue, and the prominence of the Roman element, with the forum, the lictors, and magistrates called praetors in Acts though the supreme magistrates of a colony were duumviri; Tod's explanation is that these officials assumed or were commonly given the title of praetor.{iPh}

Tod also follows Paul's later contacts: a probable visit on the third journey, when Paul spent the days of unleavened bread there before sailing for Troas, the gifts the Philippians sent more than once, the gift carried by Epaphroditus to Paul in Rome, and the letter of thanks.{iPh} Tod adds that early in the second century the church welcomed Ignatius on his way to Rome, and that Polycarp then wrote to the Philippians.{iPh}
"""

pub([("bidkar","Bidkar","Jehu's officer in the plot of Naboth",bi,[]),
("betonim","Betonim","A town in the territory of Gad, east of the Jordan",bt,[]),
("stoics","Stoics","The Greek school met by Paul at Athens",st,[]),
("philippi","Philippi (Macedonia)","The Macedonian city where Paul preached on his second journey",ph,[])])
