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
iSe=isb('P/paulus-sergius','Paulus, Sergius','C. M. Kerr'); iMa=isb('M/manaen','Manaen','J. Orr'); iLu=isb('L/lucius-%282%29','Lucius (2)','S. F. Hunter'); iPh=isb('P/philetus','Philetus','J. Rutherfurd'); iMi=isb('M/mica','Mica','J. A. Lees'); jMi=ej('mica','Mica')
Mk=P("Acts",13)

ser=f"""**Sergius Paulus** was the proconsul on Cyprus with whom Bar-Jesus was found at Paphos, a man of understanding who sought to hear the word of God from Barnabas and Saul.«mt:Acts 13:7»{iSe}

## In the book of Acts

The missionaries went "through the whole island as far as Paphos" and found a magician, a false prophet, a Jew named Bar-Jesus,«mt:Acts 13:6» "who was with the proconsul Sergius Paulus, a man of understanding."«mt:Acts 13:7» Of the proconsul it says: "This man, summoning Barnabas and Saul, earnestly sought to hear the word of God."«mt:Acts 13:7» "But Elymas the magician — for so his name is translated — was opposing them, seeking to twist the proconsul away from the faith."«mt:Acts 13:8» The hand of Jehovah was announced against Elymas: "you will be blind" for a time.«mt:Acts 13:11» "Then the proconsul, seeing what had happened, believed, being astonished at the teaching of the Lord."«mt:Acts 13:12»

## Sergius Paulus in the reference works

C. M. Kerr says the title of proconsul is accurately given in Acts, since Cyprus was transferred by Augustus to the Senate in 22 BC and so placed under proconsuls, as extant Cyprian coins of the period attest.{iSe} Kerr calls the magician "Bar-Jesus, or Elymas," says he sought to turn the proconsul aside from the faith but was struck with blindness, and, citing Bengel, says the narrative indicates that not only the miracle but also the attention with which Sergius Paulus listened conduced to his conversion. Kerr says that attempts have been made to trace a connection between the name Sergius Paulus and the fact that Saul is first called Paul in Acts 13:9, but that the joint occurrence of the two names is probably to be set down as a coincidence.{iSe}
"""

man=f"""**Manaen** was one of the prophets and teachers in the congregation at Antioch, described as having been brought up with Herod the tetrarch.«mt:Acts 13:1»{iMa}

## In the book of Acts

"Now there were in Antioch, in the congregation that was there, prophets and teachers," among them Manaen, "who had been brought up with Herod the tetrarch."«mt:Acts 13:1» "And as they were ministering to the Lord and fasting, the Holy Spirit said," and the words that followed were: "Set apart, then, for me Barnabas and Saul for the work to which I have called them."«mt:Acts 13:2»

## Manaen in the reference works

J. Orr says Manaen is the Greek form of the Hebrew name Menahem, meaning "consoler," and that the Greek word used of him in Acts 13:1 means foster-brother of Herod the tetrarch, that is Herod Antipas. Orr says Manaen was probably brought up and educated with this Herod and his brother Archelaus, that an earlier glimpse of Christian influence in Herod's court is given by Joanna, the wife of Herod's steward Chuza, and that his position in the church at Antioch was evidently an influential one, whether he ranked among the prophets or perhaps only among the teachers.{iMa} Orr adds that Manaen may have been related to the older Manaen the Essene, who, Josephus tells us, foretold the greatness of Herod the Great.{iMa}
"""

luc=f"""**Lucius of Cyrene** was one of the prophets and teachers in the congregation at Antioch, named in the book of Acts as "Lucius the Cyrenian."«mt:Acts 13:1»{iLu}

## In the New Testament

"Now there were in Antioch, in the congregation that was there, prophets and teachers," among them "Lucius the Cyrenian."«mt:Acts 13:1» Earlier, those scattered by the distress that came over Stephen went through as far as Phoenicia and Cyprus and Antioch,«mt:Acts 11:19» and "there were some of them, Cypriot and Cyrenian men, who, coming to Antioch, spoke also to the Hellenists, bringing the good news of the Lord Jesus."«mt:Acts 11:20»

In the letter to the Romans: "Timothy, my fellow worker, greets you, and so do Lucius, Jason, and Sosipater, my relatives."«mt:Romans 16:21»

## Lucius in the reference works

S. F. Hunter says Lucius of Cyrene was probably one of the men of Cyprus and Cyrene who spoke to the Greeks at Antioch in Acts 11:20. Hunter says it has been suggested that he is the same as Luke, but that this is merely conjecture. Hunter says the Lucius of Romans 16:21 may have been the same person, but that, with no more information about either, it cannot be determined, and that by "kinsmen" Paul means Jews.{iLu}
"""

phi=f"""**Philetus** is a man named in the second letter to Timothy, with Hymenaeus, among those whose word will spread like gangrene.«mt:2 Timothy 2:17»{iPh}

## In the second letter to Timothy

"But stand clear of profane empty chatter, for they will make further progress in ungodliness."«mt:2 Timothy 2:16» "And their word will spread like gangrene. Among them are Hymenaeus and Philetus."«mt:2 Timothy 2:17» They are described as men "who have missed the mark concerning the truth, saying that the resurrection has already happened, and they are overturning the faith of some."«mt:2 Timothy 2:18»

## Philetus in the reference works

J. Rutherfurd says Paul warns Timothy against Philetus and his associate Hymenaeus as men who were doing serious injury to the church, and that the specific error of these men was to deny that there would be any bodily resurrection, spiritualizing all Scriptural references to it and holding that the resurrection was a thing of the past. Rutherfurd says that Paul compares the teaching to a gangrene which eats away Christian faith, and that it leads to ungodliness.{iPh}
"""

mic=f"""**Mica** was the young son of Mephibosheth, named in the second book of Samuel.«mt:2 Samuel 9:12»{iMi}{jMi}

## In the second book of Samuel

David asked: "Is there anyone still left of the house of Saul, that I may do kindness with him for Jonathan's sake?"«mt:2 Samuel 9:1» Mephibosheth son of Jonathan son of Saul came to David and fell on his face.«mt:2 Samuel 9:6» "And Mephibosheth had a young son, whose name was Mica. And all who lived in the house of Ziba were servants to Mephibosheth."«mt:2 Samuel 9:12»

## Mica in the reference works

J. A. Lees says Mica is a variant of the name Micah, and probably like it a contracted form of Micaiah, and says that in 1 Chronicles 8:34 the son of Mephibosheth is called Micah. Lees lists two other men named Mica: the son of Zichri, and one of the signatories of the covenant.{iMi} The Encyclopaedia Judaica gives the meaning "who is like [El]," says the son of Mephibosheth is called Micah in the genealogical list of the tribe of Benjamin, and says that, thanks to Jonathan, his grandfather, and Mephibosheth, his father, Mica no doubt benefited from David's generosity.{jMi}
"""
pub([("sergius-paulus","Sergius Paulus","The proconsul of Cyprus at Paphos",ser,[]),
("manaen","Manaen","One of the prophets and teachers at Antioch",man,[]),
("lucius-of-cyrene","Lucius of Cyrene","One of the prophets and teachers at Antioch",luc,[]),
("philetus","Philetus","The man named with Hymenaeus in 2 Timothy",phi,[]),
("mica","Mica (son of Mephibosheth)","The young son of Mephibosheth",mic,[])])
