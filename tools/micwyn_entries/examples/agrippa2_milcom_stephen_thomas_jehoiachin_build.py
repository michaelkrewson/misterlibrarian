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

ejG=cite('Encyclopaedia Judaica (2007), "Agrippa II" (A. Schalit)',EJ+'agrippa-ii')
jeG=cite('The Jewish Encyclopedia (1906), "Agrippa II" (M. Brann)',JE+'913-agrippa-ii')
agr=f"""**Herod Agrippa II** (born 28 CE) was the son of Agrippa I and the last king of the Herodian line.{ejG} He is the "King Agrippa" before whom Paul made his defence.«mt:Acts 26:2»

[[picture 1]]

## A small kingdom

He was in Rome when his father died. Judea went back to Roman governors. In 50 he received the little kingdom of Chalcis, with oversight of the Temple in Jerusalem and the right to appoint the high priest. Chalcis was later exchanged for lands that included Batanea, Trachonitis and Gaulanitis, and Nero added parts of Galilee and Transjordan. He was never king of Judea as his father had been.{ejG}{jeG}

## Paul

Agrippa came to Caesarea with Berenice, his sister, to greet the governor Festus, and asked to hear Paul.«mt:Acts 25:13»«mt:Acts 25:22»{ejG} Near the close of his defence Paul asked whether he believed the prophets, and Agrippa answered, "In a little time you are persuading me to make a Christian."«mt:Acts 26:27»«mt:Acts 26:28» The Jewish Encyclopedia takes the remark as a jest.{jeG} He told Festus that the prisoner could have been released had he not appealed to Caesar.«mt:Acts 26:32»

## The revolt

When the revolt against Rome broke out in 66, he tried to persuade the people that resistance was hopeless. Failing, he took the Roman side and served in the war.{ejG}{jeG} Vespasian rewarded him with more territory.{ejG}

[[picture 2]]

## Reputation

Rumours of incest with Berenice circulated in Rome; the Encyclopaedia Judaica notes that they may have been no more than gossip, arising because she lived for some years in his house.{ejG} The Jewish Encyclopedia judges him harshly, saying that the people hated him for his arbitrary treatment of the high priesthood and for the pagan emblems on his coins.{jeG} The year of his death is uncertain: the Encyclopaedia Judaica gives 92, while the Jewish Encyclopedia reports, as not uncontradicted, that he died in the year 100.{ejG}{jeG}
"""
jeM=cite('The Jewish Encyclopedia (1906), "Moloch (Molech)" (I. Singer and G. A. Barton)',JE+'10937-moloch-molech')
ceA=cite('The Catholic Encyclopedia (1907), "Ammonites" (J. F. Fenlon)',NA+'01431b.htm')
mil=f"""**Milcom** was the god of the Ammonites, Israel's neighbours east of the Jordan.«mt:1 Kings 11:33»{ceA}

[[picture 1]]

## Solomon's shrine

In his old age Solomon's wives turned his heart to other gods, and he went after Milcom, "the detestable thing of the Ammonites," along with other foreign gods.«mt:1 Kings 11:4»«mt:1 Kings 11:5» The text goes on to say that he built a high place on the mountain facing Jerusalem for Chemosh of Moab and for Molech of the Ammonites.«mt:1 Kings 11:7»

## Milcom and Molech

Milcom is often taken to be another form of the name Moloch, or Molech.{ceA} Zephaniah condemns people who swear by Jehovah and also swear by Milcom.{P('Zephaniah',1)}

## Molech and child sacrifice

The law forbids giving any child to Molech, on pain of death.«mt:Leviticus 18:21»«mt:Leviticus 20:2» The Jewish Encyclopedia holds that the phrase about passing children through the fire means that they were killed and burned. The place of this rite was in the valley of Hinnom, outside Jerusalem.{jeM}

[[picture 2]]

## A disputed connection

Whether the Molech of the child sacrifices is the same as the Ammonite god is debated. Because Kings calls Molech the abomination of the Ammonites, it was once assumed that the rite came from them. The Jewish Encyclopedia's article argues that too little is known of Ammonite religion to say so, and that the sacrifices of the last years of Judah were offered to Jehovah under the title of King, the vowels of that title being later altered to Molech to express disgust. Others have looked to Phoenicia for the origin of the practice.{jeM}
"""
nceS=cite('New Catholic Encyclopedia, "Stephen (Protomartyr), St." (S. J. Hartdegen)',EJ+'stephen-protomartyr-st')
ste=f"""**Stephen** was a leader of the first Christians in Jerusalem and the first of them to die for his faith. He was stoned to death; his story fills chapters 6 and 7 of Acts.{P('Acts',6)}{P('Acts',7)}{nceS}

[[picture 1]]

## One of the Seven

When the Greek-speaking believers complained that their widows were being overlooked in the daily distribution, seven men were chosen to see to it. Stephen, "a man full of faith and Holy Spirit," heads the list.«mt:Acts 6:1»«mt:Acts 6:5» The apostles laid their hands on them.«mt:Acts 6:6»

## The charge

He worked wonders among the people, and his opponents in debate could not withstand him.«mt:Acts 6:8»«mt:Acts 6:10» They brought him before the Sanhedrin, where false witnesses accused him of speaking against the holy place and the law.«mt:Acts 6:12»«mt:Acts 6:13»

## The speech

His reply retells Israel's history from Abraham. It argues that "the Most High does not dwell in things made with hands" and ends by accusing his hearers of resisting the Holy Spirit as their ancestors had done.«mt:Acts 7:2»«mt:Acts 7:48»«mt:Acts 7:51»

## Death

He declared that he saw the Son of Man standing at God's right hand. They rushed on him, threw him out of the city and stoned him.«mt:Acts 7:56»«mt:Acts 7:58» He died asking, "Lord, do not set this sin against them."«mt:Acts 7:60» The witnesses had laid their garments at the feet of a young man called Saul, the later Paul, who approved of the killing.«mt:Acts 7:58»«mt:Acts 8:1»

[[picture 2]]

## Veneration

In 415 a priest named Lucian reported finding Stephen's remains, and devotion to him spread widely, with churches in his honour in Jerusalem, Constantinople, Rome and elsewhere. His feast is 26 December in the West and 27 December in the East.{nceS}

## About the sources

The reference work cited here is Catholic.
"""
nceT=cite('New Catholic Encyclopedia, "Thomas, Apostle, St." (C. McMahon)',EJ+'thomas-apostle-st')
ceT=cite('The Catholic Encyclopedia (1912), "St. Thomas the Apostle" (H. Thurston)',NA+'14658b.htm')
tho=f"""**Thomas** was one of the twelve apostles. His name comes from an Aramaic word for "twin," and the Gospel of John calls him Didymus, the Greek for the same.«mt:John 11:16»{nceT} He is remembered as the doubter.

[[picture 1]]

## In the Gospels

Matthew, Mark and Luke do little more than list him among the Twelve; nearly all that is known of his character comes from John.«mt:Matthew 10:3»{nceT} When Jesus announced that he was going back to Judea, Thomas said, "Let us also go, that we may die with him."«mt:John 11:16»{ceT} On a later occasion he asked, "Lord, we do not know where you are going. How can we know the way?" and was told, "I am the way and the truth and the life."«mt:John 14:5»«mt:John 14:6»

## Doubt and confession

He was absent when the risen Jesus first came to the disciples, and said that unless he saw and touched the wounds he would never believe.«mt:John 20:24»«mt:John 20:25» Eight days later Jesus invited him to do so, and Thomas answered, "My Lord and my God!" Jesus replied that those are happy who have not seen and yet have believed.«mt:John 20:26»«mt:John 20:28»«mt:John 20:29»

[[picture 2]]

## Later traditions

The silence about the other twin invited stories. The *Acts of Thomas*, a work of the third century with Gnostic features, makes him the twin of Jesus himself and sends him as a missionary to India, where he builds, or fails to build, a palace for a king Gundafor and dies by the spear.{nceT}{ceT} Coins and an inscription show that a king of that name did reign in north-western India in the first century, which has led some to think the legend holds a germ of truth. Against this it has been argued that the author may simply have borrowed historical names to make his story convincing, and the Catholic Encyclopedia finds little to support the belief that Thomas died near Madras, strong as that tradition is locally.{ceT} Christians of India have kept the tradition of his mission for centuries.{nceT}

## About the sources

The reference works cited here are Catholic.
"""
ejJ=cite('Encyclopaedia Judaica (2007), "Jehoiachin"',EJ+'jehoiachin')
jeh=f"""**Jehoiachin**, also called Jeconiah and Coniah, was the king of Judah who reigned for three months and was carried to Babylon in 597 BCE. He was the son of Jehoiakim, and eighteen when he came to the throne.«mt:Jeremiah 22:24»{ejJ}

[[picture 1]]

## Surrender and exile

He took the throne during a rebellion against Babylon. A Babylonian chronicle records that Jerusalem was taken and that he surrendered soon after the attack. Nebuchadnezzar deported him with his mother, his household, his officers and thousands of others, and put Zedekiah in his place. The surrender saved the country from destruction, though many disapproved of it.{ejJ}

## Jeremiah's verdict

Jeremiah declared that even if Coniah were a signet ring on God's right hand he would be torn off, and that he should be written down "as childless," since none of his descendants would sit on the throne of David.«mt:Jeremiah 22:24»«mt:Jeremiah 22:30»

[[picture 2]]

## The ration tablets

Lists of food rations found in Nebuchadnezzar's palace in Babylon name him, call him king of Judah and mention his five sons. They suggest that he was held as a captive ruler, perhaps a hostage.{ejJ} The prophet Ezekiel dates his vision by the years of Jehoiachin's exile.{P('Ezekiel',1)}

## Release

According to the biblical account, after Nebuchadnezzar's death his successor Evil-merodach, in the thirty-seventh year of the exile, freed Jehoiachin, gave him new clothes and a seat of honour at his table.{ejJ}

## Descendants

His family kept the leadership of the exiles.{ejJ} Matthew's genealogy of Jesus runs through him, as Jechoniah, to Shealtiel and Zerubbabel.{P('Matthew',1)} In Jewish legend he was faithful to the law in prison, was forgiven his sins, and the sentence against his line was lifted.{ejJ}
"""
pub([
("agr2","Herod Agrippa II","The last Herodian king, who heard Paul",agr,[("Herod Agrippa II coin","A coin of Agrippa II with the head of Titus, from an old engraving."),("Paul before Agrippa painting","Paul makes his defence before Agrippa.")]),
("mil","Milcom (god of the Ammonites)","The god Solomon honoured near Jerusalem",mil,[("Amman Citadel ruins","Ruins on the citadel of Amman, in Jordan."),("Valley of Hinnom Jerusalem","The valley of Hinnom in Jerusalem.")]),
("ste","Stephen (first Christian martyr)","One of the Seven, stoned in Jerusalem",ste,[("Saint Stephen deacon painting","Stephen is consecrated deacon, by Vittore Carpaccio."),("Stoning of Saint Stephen painting","The stoning of Stephen.")]),
("tho","Thomas the Apostle","The disciple called the Twin",tho,[("Saint Thomas apostle painting","The apostle Thomas."),("The Incredulity of Saint Thomas Caravaggio","Thomas touches the wound of the risen Jesus.")]),
("jeh","Jehoiachin","The king of Judah taken to Babylon",jeh,[("Jehoiachin king of Judah","An imagined portrait of Jehoiachin, from an old book of medallion heads."),("Jehoiachin ration tablet Babylon","A Babylonian ration tablet naming Jehoiachin.")]),
])
