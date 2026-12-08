import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''The Sadducees were a Jewish party of the later Second Temple period, associated with the priesthood, the Temple and the wealthier families. The *Encyclopaedia Judaica* dates their formation to about 200 BCE and says that they ceased to exist after the Temple was destroyed in 70 CE.«ej» No statement of their beliefs from their own side has survived. What is known comes from Josephus, rabbinic literature and the New Testament, much of it written by opponents.«ej»«je»

[[picture 1]]

## Name

The name is most often explained from Zadok, the priest of the time of David and Solomon, whose descendants ran the Temple down to the second century BCE.«ej»«je» A rabbinic story instead traces it to a later Zadok, a disciple of Antigonus of Soko, who concluded from his teacher's words that there is no reward after death. The *Jewish Encyclopedia* considers that story unhistorical.«je»

## Teaching

Their chief difference with the Pharisees concerned authority. Both held the Torah supreme, but the Sadducees would not accept as binding the oral traditions that the Pharisees set beside it.«ej» They denied the resurrection.«mt:Matthew 22:23» Acts states that they "say there is no resurrection, neither angel nor spirit."«mt:Acts 23:8» Josephus reports that they rejected fate and held that people's actions are in their own power.«ej»

They were strict judges, reading "eye for eye" literally where the Pharisees took it to mean payment.«ej»«je» They also differed from the Pharisees on many points of Temple practice, including the date of Pentecost, which they held should always fall on the first day of the week.«je»

## In the New Testament

John the Baptist saw many Pharisees and Sadducees coming to his baptism and called them a "brood of vipers."«mt:Matthew 3:7» Jesus warned his disciples against "the leaven of the Pharisees and Sadducees."«mt:Matthew 16:6» Some Sadducees put to him a case of a woman married in turn to seven brothers, asking whose wife she would be in the resurrection.«mt:Matthew 22:28» He answered that they knew neither the Scriptures nor the power of God, and argued the resurrection from God's words about Abraham, Isaac and Jacob.«mt:Matthew 22:29»«mt:Matthew 22:32»

[[picture 2]]

In Acts they are among those who arrest the apostles,«mt:Acts 4:1»«mt:Acts 4:3» and the high priest's circle is identified as "the party of the Sadducees."«mt:Acts 5:17» Before the Sanhedrin, Paul declared himself a Pharisee on trial over the resurrection, and the council split between the two parties.«mt:Acts 23:6»«mt:Acts 23:7»

## Standing and end

Josephus says that only the rich were on their side.«je» They were on good terms with the Roman rulers and unpopular with ordinary people.«ej» Josephus and the Talmud both say that in later days the ruling priests had to give way to Pharisaic teachers, whom the public held in far higher esteem.«je» With their power bound up with the Temple, the party did not outlast it.«ej»«je»
'''+CREDIT
fixed={'ej':'"Sadducees," Menahem Mansoor, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'sadducees',
'je':'"Sadducees," Kaufmann Kohler, *The Jewish Encyclopedia* (1906): '+JE+'12989-sadducees'}
build(head,fixed,"","Sadducees","The priestly party that denied the resurrection","sadducees",pictures=[{'search': 'Second Temple model Jerusalem', 'caption': 'A modern model of the Second Temple in Jerusalem.'}, {'search': 'Tissot Pharisees and Sadducees come to tempt Jesus', 'caption': "James Tissot's picture of the Pharisees and Sadducees with Jesus."}])
