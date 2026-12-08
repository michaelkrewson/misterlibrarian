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

# Ahaz
ejA=cite('Encyclopaedia Judaica (2007), "Ahaz"',EJ+'ahaz')
jeA=cite('The Jewish Encyclopedia (1906), "Ahaz" (J. F. McCurdy and K. Kohler)',JE+'971-ahaz')
ahz=f"""**Ahaz** was king of Judah in the later eighth century BCE, the son of Jotham and father of Hezekiah. Under him Judah became a vassal of Assyria.{ejA}{jeA} The Encyclopaedia Judaica dates his reign to 743–727 BCE, the Jewish Encyclopedia to 735–719.{ejA}{jeA}

[[picture 1]]

## War with Israel and Damascus

Rezin of Aram and Pekah of Israel marched on Jerusalem, and the king's heart "shook, and the heart of his people, as the trees of the forest shake before the wind."«mt:Isaiah 7:1»«mt:Isaiah 7:2» The two apparently wanted to force Judah into an alliance against Assyria.{ejA}{jeA}

## Isaiah's sign

Isaiah met him and told him, "Take care, and keep quiet. Do not be afraid."«mt:Isaiah 7:3»«mt:Isaiah 7:4» Invited to ask God for a sign, Ahaz answered that he would not put Jehovah to the test. The prophet gave him one nonetheless: a young woman with child would bear a son called Immanuel.«mt:Isaiah 7:11»«mt:Isaiah 7:12»«mt:Isaiah 7:14»

## The appeal to Assyria

Ahaz asked Tiglath-pileser III for help. The Assyrians crushed his enemies, but from then on claimed lordship over his kingdom. Isaiah had opposed the appeal.{jeA} The king raided the Temple treasury and his own, and melted down vessels to pay the tribute.{ejA}

[[picture 2]]

## Religious changes

On a visit to Damascus to pay homage he saw an altar and had a copy made for the Temple in Jerusalem.{ejA}{jeA} The book of Kings counts him among the bad kings and accuses him of passing his son through fire.{ejA}{jeA}

## The seal and the name

Assyrian records call him by a longer form of his name, Jehoahaz.{jeA} A seal impression reading "belonging to Ahaz (son of) Yehotam, King of Judah" has been published.{ejA}
"""
# Rahab
ejR=cite('Encyclopaedia Judaica (2007), "Rahab"',EJ+'rahab')
rah=f"""**Rahab** was a prostitute of Jericho who hid the two spies Joshua sent into the city, and was spared with her family when it fell.«mt:Joshua 2:1»«mt:Joshua 6:25»

[[picture 1]]

## The spies

When the king of Jericho demanded the men, she told him they had already gone, though she had hidden them among stalks of flax on her roof.«mt:Joshua 2:5»«mt:Joshua 2:6» She told them that dread of Israel had fallen on the land and confessed that "Jehovah your God, he is God in the heavens above and on the earth below."«mt:Joshua 2:9»«mt:Joshua 2:11»

## The scarlet cord

Her house was in the city wall, and she let the men down by a rope through the window. They told her to tie a scarlet cord in that window and to gather her family indoors.«mt:Joshua 2:15»«mt:Joshua 2:18» When Jericho was destroyed, she and all her relatives were brought out alive, and she lived "in the midst of Israel to this day."«mt:Joshua 6:23»«mt:Joshua 6:25»

[[picture 2]]

## In the New Testament

Matthew's genealogy of Jesus names a Rahab as the mother of Boaz.{P('Matthew',1)} The letter to the Hebrews gives her as an example of faith,«mt:Hebrews 11:31» and the letter of James as one justified by what she did.«mt:James 2:25»

## In Jewish tradition

Some Jewish interpreters explained that she was an innkeeper, not a prostitute. The Encyclopaedia Judaica argues that this misreads the old Aramaic translation, which uses "innkeeper" for the same Hebrew word elsewhere where only a prostitute can be meant.{ejR} Another tradition held that she became a convert, married Joshua and was the ancestor of prophets, among them Jeremiah and Huldah, as a proof of what repentance can do.{ejR}
"""
# James
nceJ=cite('New Catholic Encyclopedia, "James (Son of Zebedee), St." (J. A. Lefrançois)',EJ+'james-son-zebedee-st')
jam=f"""**James, son of Zebedee**, was one of the twelve apostles of Jesus, the brother of John, and the first of the Twelve to be put to death.{nceJ}

[[picture 1]]

## The call

He was a fisherman of Galilee. Jesus found him with John in their father's boat, mending nets, and they left at once to follow him.«mt:Matthew 4:21»«mt:Matthew 4:22» Mark's mention of hired men suggests a family of some means.{P('Mark',1)}{nceJ}

## One of three

With Peter and John he formed an inner group, present at the raising of Jairus's daughter,«mt:Mark 5:37» at the transfiguration«mt:Mark 9:2» and in Gethsemane.«mt:Mark 14:33»

## Sons of Thunder

Jesus gave the brothers the name Boanerges, "Sons of Thunder."«mt:Mark 3:17» When a Samaritan village would not receive Jesus, they asked whether they should call down fire from heaven, and were rebuked.«mt:Luke 9:52»«mt:Luke 9:53»«mt:Luke 9:54»«mt:Luke 9:55» They also asked for the places at Jesus' right and left in his glory, and were told that they would share his cup.«mt:Mark 10:37»«mt:Mark 10:39» In Matthew it is their mother who makes the request.«mt:Matthew 20:20»

## Death

"Herod the king," Herod Agrippa I, had him killed with the sword.«mt:Acts 12:1»«mt:Acts 12:2»{nceJ}

[[picture 2]]

## Spain and Compostela

Tradition says that James preached in Spain, and his shrine at Santiago de Compostela became famous. The New Catholic Encyclopedia holds that Paul's words in Romans tell against such a visit, and that the genuineness of the relics is seriously disputed. His feast is 25 July in the Roman rite.{nceJ}

## About the sources

The reference work cited here is Catholic.
"""
# Ananias
jeN=cite('The Jewish Encyclopedia (1906), "Ananias, Son of Nebedeus" (A. Büchler)',JE+'1469-ananias-son-of-nebedeus')
ana=f"""**Ananias son of Nebedeus** was high priest in Jerusalem from about 47 to 59 CE. He is the high priest before whom Paul appeared in the book of Acts.{jeN}

[[picture 1]]

## Office

He was appointed by Herod of Chalcis. After fighting between Judeans and Samaritans, the governor of Syria sent him to Rome in 52 to answer before the emperor Claudius; through the influence of Agrippa II he was acquitted and returned to office.{jeN}

## Paul's hearing

When Paul stood before the council, Ananias ordered those near him to strike him on the mouth. Paul retorted, "God is going to strike you, you whitewashed wall!"«mt:Acts 23:2»«mt:Acts 23:3» Told that he was reviling the high priest, he replied that he had not known it.«mt:Acts 23:4»«mt:Acts 23:5» Paul was then sent under guard to the governor Felix at Caesarea. Five days later Ananias came down with some elders and an orator, Tertullus, to lay charges against him.«mt:Acts 23:23»«mt:Acts 23:24»«mt:Acts 24:1»

[[picture 2]]

## Wealth and death

Agrippa II removed him, but he kept his influence. He grew richer through gifts and by violently seizing tithes meant for the ordinary priests. His dealings with the governor Albinus earned him the hatred of the Sicarii, and when the revolt against Rome broke out the insurgents burned his palace and killed him and his brother.{jeN}

## Others of the name

He is not the Ananias who died after holding back part of the price of a field,«mt:Acts 5:1»«mt:Acts 5:5» nor the disciple of Damascus who laid his hands on Paul to restore his sight.«mt:Acts 9:10»«mt:Acts 9:17»
"""
# Agrippa I
ejG=cite('Encyclopaedia Judaica (2007), "Agrippa I" (E. Elazary)',EJ+'agrippa-i')
agr=f"""**Herod Agrippa I** (10 BCE – 44 CE) was a grandson of Herod the Great who came to rule as king over all his grandfather's lands. Acts calls him simply "Herod the king."«mt:Acts 12:1»{ejG}

[[picture 1]]

## Debts and prison

His mother was Berenice, and through his father Aristobulus he descended from Herod's Hasmonean wife Mariamne. Brought up in Rome, he ran heavily into debt, held a minor post in Tiberias under Herod Antipas, and returned to Rome, where he befriended Caligula. An unguarded wish that Caligula were emperor landed him in prison.{ejG}

## King

Caligula, on becoming emperor, freed him and made him king over territories north-east of Galilee, adding Galilee and Perea in 39. He pleaded with Caligula against the order to set up the emperor's statue in the Temple. He then supported Claudius, who in 41 added Judea and Samaria, so that Agrippa ruled the whole of his grandfather's kingdom.{ejG}

[[picture 2]]

## His rule

In Judea he was remembered as a friend of the Jews. He lived in Jerusalem, kept the law carefully, favoured the Pharisees and remitted a tax on houses. The Mishnah tells how a king Agrippa, apparently this one, wept on reading that a foreigner might not be king, and the sages cried, "Agrippa, you are our brother!"{ejG}

## In Acts

Acts shows another side. He killed James the brother of John and arrested Peter.«mt:Acts 12:2»«mt:Acts 12:3» Later, at Caesarea, as the crowd hailed his speech as a god's voice, he was struck down and died.«mt:Acts 12:21»«mt:Acts 12:22»«mt:Acts 12:23»

## Death

He died suddenly at Caesarea; the Encyclopaedia Judaica suggests that Romans who feared his popularity may have poisoned him. After him Judea returned to rule by Roman procurators.{ejG}
"""
pub([
("ahz","Ahaz (king of Judah)","The king who made Judah a vassal of Assyria",ahz,[("Ahaz king of Judah","An imagined portrait of Ahaz, from an old book of medallion heads."),("Tiglath-Pileser III relief","Tiglath-pileser III of Assyria on a stone relief.")]),
("rah","Rahab (woman of Jericho)","The woman of Jericho who hid Joshua's spies",rah,[("Rahab and the spies","Rahab keeps watch at the door while the spies are on the stair."),("Tell es-Sultan Jericho","Tell es-Sultan, the mound of ancient Jericho.")]),
("jam","James, son of Zebedee","The apostle, brother of John",jam,[("Saint James the Greater painting","Saint James, shown as a pilgrim."),("Santiago de Compostela Cathedral facade","The cathedral of Santiago de Compostela.")]),
("anan","Ananias son of Nebedeus","The high priest who had Paul struck",ana,[("Paul before the high priest Ananias","Paul before the council."),("Paul before Felix","Paul before the governor Felix.")]),
("agr","Herod Agrippa I","Herod's grandson, king of Judea from 41 to 44",agr,[("Coin of Agrippa I canopy","A bronze coin of Agrippa I."),("Caesarea Maritima theater","The Roman theatre at Caesarea.")]),
])
