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

jeH=cite('The Jewish Encyclopedia (1906), "Hadadezer" (Emil G. Hirsch and M. Seligsohn)',JE+'7001-hadadezer')
jeD=cite('The Jewish Encyclopedia (1906), "Darius I." (Richard Gottheil and Eduard Meyer)',JE+'4902-darius-i')
ejD=cite('Encyclopaedia Judaica (2007), "Darius" (Jonas C. Greenfield)',EJ+'darius')
ejJ=cite('Encyclopaedia Judaica (2007), "Jehu" (Bustanay Oded)',EJ+'jehu')
jeN=cite('The Jewish Encyclopedia (1906), "Nicodemus" (Schulim Ochser and Kaufmann Kohler)',JE+'11525-nicodemus')
ejG=cite('Encyclopaedia Judaica (2007), "Dagon" (Pinhas Artzi)',EJ+'dagon')
H1=P("Haggai",1); Z1=P("Zechariah",1)

had=f"""**Hadadezer** son of Rehob was king of the Aramean state of Zobah and an opponent of David, who defeated him.«mt:2 Samuel 8:3»

[[picture 1]]

## Defeat by David

David struck Hadadezer as he went to turn back his hand at the river Euphrates, capturing horsemen and foot soldiers and hamstringing the chariot horses.«mt:2 Samuel 8:3»«mt:2 Samuel 8:4» When Arameans of Damascus came to help, David struck them too, put garrisons among them and made them pay tribute.«mt:2 Samuel 8:5»«mt:2 Samuel 8:6»

## Spoil

David carried the gold shields of Hadadezer's servants to Jerusalem and took a great quantity of bronze from his cities.«mt:2 Samuel 8:7»«mt:2 Samuel 8:8» Toi, king of Hamath, who had been at war with Hadadezer, sent his son with vessels of silver, gold and bronze to congratulate David.«mt:2 Samuel 8:9»«mt:2 Samuel 8:10»

## The Ammonite war

The Ammonites hired Aramean troops from Zobah and elsewhere against David.«mt:2 Samuel 10:6» After a first defeat Hadadezer brought out Arameans from beyond the River under his commander Shobach. At Helam David routed them and Shobach was killed. The kings who served Hadadezer then made peace with Israel.«mt:2 Samuel 10:15»«mt:2 Samuel 10:16»«mt:2 Samuel 10:17»«mt:2 Samuel 10:18»«mt:2 Samuel 10:19»

## Rezon

Rezon son of Eliada, who had fled from Hadadezer, later gathered a band, came to reign in Damascus and was an adversary to Israel all the days of Solomon.«mt:1 Kings 11:23»«mt:1 Kings 11:24»«mt:1 Kings 11:25»

## The name

The name also appears in the form Hadarezer.{jeH}
"""

dar=f"""**Darius I** was king of Persia from 522 to 486 BC.{ejD} It was in his reign that the Temple in Jerusalem was rebuilt.{ejD}{jeD}

[[picture 1]]

## Accession

A member of a side branch of the Achaemenid royal family, he came to the throne after the turmoil that followed Cambyses, son of Cyrus. He overthrew Gaumata, who claimed to be Cambyses' brother, and put down revolts across the empire. His own account of the struggle is the trilingual inscription at Behistun.{ejD}

## The empire

Darius pushed the frontiers as far as India, organized the empire into provinces under satraps, set up roads and a postal system and consolidated administration and taxation. His attempt to conquer Greece ended in defeat at Marathon in 490 BC.{ejD} He also introduced and regulated an imperial coinage, whose standard gold piece was the daric.{jeD}

## The Temple

The prophets Haggai and Zechariah date messages to his second year.{H1}{Z1} In that year Zerubbabel the governor, Joshua the high priest and the people began work on the house of Jehovah.{H1} When the governor of the Persian province of Syria questioned the work, the elders appealed to the order of Cyrus; Darius upheld them and had the cost met from the tribute of Syria. According to The Jewish Encyclopedia, the building was finished in his sixth year;{jeD} the Encyclopaedia Judaica puts the completion in his second.{ejD}

## Other kings of the name

Two later Persian kings were also called Darius, the last of whom was defeated by Alexander the Great.{ejD}
"""

jeh=f"""**Jehu** son of Jehoshaphat son of Nimshi was an army commander who was anointed king of Israel and destroyed the ruling house of Ahab.«mt:2 Kings 9:2»«mt:2 Kings 9:6»{ejJ} The Encyclopaedia Judaica dates his twenty-eight year reign to about 842–814 BC.{ejJ}

[[picture 1]]

## Anointing

Elijah had been told to anoint Jehu king.«mt:1 Kings 19:13»«mt:1 Kings 19:16» It was Elisha who sent one of the sons of the prophets to Ramoth-gilead with a flask of oil.«mt:2 Kings 9:1»«mt:2 Kings 9:4» The young man poured it on Jehu's head and charged him to strike the house of Ahab and so avenge the blood of the prophets on Jezebel.«mt:2 Kings 9:6»«mt:2 Kings 9:7» When Jehu's fellow commanders learned what had happened, they spread their garments under him, blew the horn and proclaimed him king.«mt:2 Kings 9:12»«mt:2 Kings 9:13»

## The seizure of power

Joram, wounded in war with the Arameans, was recovering at Jezreel, where Ahaziah king of Judah had come to see him. A watchman on the tower there saw Jehu's company approach and knew the leader by his driving, "for he drives in madness."«mt:2 Kings 9:15»«mt:2 Kings 9:16»«mt:2 Kings 9:17»«mt:2 Kings 9:20» The two kings drove out to meet him. Jehu shot Joram through the heart and had Ahaziah pursued and struck, and Ahaziah died at Megiddo.«mt:2 Kings 9:21»«mt:2 Kings 9:24»«mt:2 Kings 9:27» At Jezreel he had Jezebel thrown down from her window.«mt:2 Kings 9:30»«mt:2 Kings 9:33» He went on to kill the rest of Ahab's house and the prophets of the Tyrian Baal, and destroyed Baal's temple. He did not remove the golden calves at Dan and Bethel.{ejJ}

## Assyria and Aram

Jehu paid tribute to Shalmaneser III of Assyria in 841 BC. The Black Obelisk shows "Jehu son of Omri," or his messenger, kneeling before the Assyrian king. Later Hazael of Aram overran Israel's land east of the Jordan.{ejJ}

## Assessment

Bustanay Oded traces support for the coup to the prophetic movement, the army and the poorer classes. In his analysis the coup also loosened Israel's alliance with Tyre and Judah and left the kingdom isolated. The slaughter was remembered with horror long afterward, according to the usual reading of Hosea.{ejJ}
"""

nic=f"""**Nicodemus** was a Pharisee and "a ruler of the Jews" who came to Jesus by night, later objected to condemning him unheard and helped to bury him.«mt:John 3:1»«mt:John 3:2»«mt:John 7:51»«mt:John 19:39» He appears in the Gospel of John.{jeN}

[[picture 1]]

## The night visit

Nicodemus greeted Jesus as a teacher come from God. Jesus told him that no one can see the kingdom of God unless he is born from above, and Nicodemus asked how a man could be born when he is old.«mt:John 3:2»«mt:John 3:3»«mt:John 3:4» Jesus spoke of being born of water and spirit, and asked how "the teacher of Israel" could fail to know these things.«mt:John 3:5»«mt:John 3:10»

## Before the Pharisees

Later, when the Pharisees rebuked officers who had not arrested Jesus, Nicodemus, one of their own number, asked, "Does our law judge a man without first hearing from him and learning what he is doing?" He was answered with the taunt whether he too was from Galilee.«mt:John 7:45»«mt:John 7:47»«mt:John 7:50»«mt:John 7:51»«mt:John 7:52»

## The burial

After the crucifixion Nicodemus brought about a hundred Roman pounds of myrrh and aloes. He and Joseph of Arimathea wrapped the body with the spices in linen and laid it in a new tomb in a garden.«mt:John 19:38»«mt:John 19:39»«mt:John 19:40»«mt:John 19:41»«mt:John 19:42»

## Later identifications and writings

The Jewish Encyclopedia judges it probable that he is the Nicodemus ben Gorion of the Talmud, a popular saint noted for miraculous powers. The Gospel of Nicodemus, an account of the trial, death and resurrection of Jesus that bears his name, is dated there to the third century.{jeN}
"""

dag=f"""**Dagon** was a god of ancient Syria and Mesopotamia who appears in the Bible as a god of the Philistines.«mt:Judges 16:23»{ejG}

## An old Near Eastern god

Dagon is already an important deity in documents of the dynasty of Akkad, in the twenty-third century BC, with his chief seat on the middle and upper Euphrates; he had temples at Mari and Terqa. In Syria and Canaan his name points to a god of grain, matching the Ugaritic and Hebrew words for grain. In the texts of Ugarit, where he had a major temple, Baal is called "Son of Dagon."{ejG}

## Samson

The lords of the Philistines gathered to offer a great sacrifice to Dagon, praising him for delivering Samson into their hands.«mt:Judges 16:23»«mt:Judges 16:24» Samson pushed apart the two middle pillars, and the house fell on all who were in it.«mt:Judges 16:29»«mt:Judges 16:30»

## The ark at Ashdod

When the Philistines set the captured ark of God beside Dagon in his house at Ashdod, they found the god fallen on his face before it the next morning. On the second morning his head and hands lay broken off on the threshold. That is given as the reason why his priests and worshippers did not tread on the threshold.«mt:1 Samuel 5:1»«mt:1 Samuel 5:2»«mt:1 Samuel 5:3»«mt:1 Samuel 5:4»«mt:1 Samuel 5:5»

## Later

The temple of Dagon at Ashdod was destroyed by the Hasmonean leader Jonathan.{ejG}
"""

pub([("hadadezer","Hadadezer","The king of Zobah whom David defeated",had,[("David defeats Hadadezer king of Zobah","David's war with the Arameans.")]),
("darius","Darius I","King of Persia when the Temple was rebuilt",dar,[("Persepolis Apadana stairs relief","Stairway reliefs at Persepolis.")]),
("jehu","Jehu son of Nimshi","The commander who became king of Israel",jeh,[("Black Obelisk of Shalmaneser III","The Black Obelisk of Shalmaneser III, which shows tribute from Jehu.")]),
("nicodemus","Nicodemus","The Pharisee who came by night",nic,[("Henry Ossawa Tanner Nicodemus visiting Jesus","Nicodemus visiting Jesus by night.")]),
("dagon","Dagon (god)","The god of the Philistines' temples",dag,[])])
