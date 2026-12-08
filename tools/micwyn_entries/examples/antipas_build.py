import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Herod Antipas, a son of Herod the Great, ruled Galilee and Perea as tetrarch from 4 BCE to 39 CE. He is the "Herod" of the Gospel accounts of John the Baptist and of the ministry and trial of Jesus.«nce»«je»

[[picture 1]]

## Name and family

He was the younger son of Herod and his Samaritan wife Malthace, and was educated in Rome. "Antipas" is a short form of "Antipater."«je» The New Testament never uses it for him and calls him simply Herod.«je» Archelaus, who received Judea, was his older brother.«nce»

## Tetrarch

Herod's final will gave Antipas Galilee and Perea. He went to Rome to claim the kingship under an earlier will, but Augustus confirmed the last one.«je» Matthew and Luke call him "the tetrarch,"«mt:Matthew 14:1»«mt:Luke 3:1» while Mark also calls him king.«mt:Mark 6:14»

He was a builder. He rebuilt Sepphoris in Galilee and Betharamphtha across the Jordan, and in the 20s CE founded Tiberias on the lake, named for the emperor Tiberius, which became his capital.«je»«nce»

[[picture 2]]

## Herodias

Antipas was married to a daughter of Aretas, king of the Nabataeans. He then took Herodias, his niece and the wife of his half-brother.«nce» The Gospels call that brother Philip;«mt:Matthew 14:3» the Encyclopaedia Judaica, following Josephus, identifies her first husband as another Herod, son of Herod the Great by Mariamne daughter of Simeon son of Boethus.«ejH» The divorce made Aretas his enemy, and Aretas later defeated his army.«je»

## John the Baptist

John told him, "It is not lawful for you to have your brother's wife," and Antipas had him imprisoned.«mt:Mark 6:17»«mt:Mark 6:18» In Mark's account Herodias wants John dead, but Antipas fears him as "a righteous and holy man" and listens to him gladly.«mt:Mark 6:19»«mt:Mark 6:20» At a birthday feast he promises Herodias's daughter whatever she asks; prompted by her mother, she asks for John's head, and he gives it.«mt:Matthew 14:6»«mt:Matthew 14:8»«mt:Matthew 14:10» The Jewish Encyclopedia of 1906 judged the story of the head on a platter probably an exaggeration.«je»

## Jesus

Hearing of Jesus, Antipas is perplexed, since some say that John has been raised.«mt:Luke 9:7»«mt:Luke 9:9» Some Pharisees warn Jesus that Herod wants to kill him, and Jesus replies, "Go and tell that fox."«mt:Luke 13:31»«mt:Luke 13:32» In Luke's account Pilate, learning that Jesus was a Galilean subject, sends him to Antipas, who was in Jerusalem. Jesus gives him no answer; Antipas and his soldiers mock him and send him back, and the two rulers become friends that day.«mt:Luke 23:7»«mt:Luke 23:9»«mt:Luke 23:11»«mt:Luke 23:12»

## Downfall

After Caligula made Herodias's brother Agrippa a king, Herodias urged Antipas to seek the same title. Agrippa accused him of plotting against Rome, and in 39 CE Caligula deposed him, gave his lands to Agrippa and banished him to Gaul, where Herodias followed him.«je»«nce» Josephus also says that he died in Spain, and exactly where he ended is uncertain.«je»
'''+CREDIT
fixed={'nce':'"Herod Antipas," J. P. M. Walsh, *New Catholic Encyclopedia*, via Encyclopedia.com: '+EJ+'herod-antipas',
'je':'"Antipas (Herod Antipas)," William Milwitzky, *The Jewish Encyclopedia* (1906): '+JE+'1597-antipas-herod-antipas',
'ejH':'"Herod," Edna Elazary, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'herod'}
build(head,fixed,"","Herod Antipas","Ruler of Galilee in the time of John the Baptist and Jesus","antipas",pictures=[{'search': 'Herod Antipas coin', 'caption': 'A drawing of a copper coin of Herod Antipas, with the name of Tiberias.'}, {'search': 'Tiberias Sea of Galilee', 'caption': 'The Sea of Galilee from above. Antipas built his capital, Tiberias, on this lake.'}])
