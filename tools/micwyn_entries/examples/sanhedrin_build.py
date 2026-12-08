import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Sanhedrin is the name of the high council and court of Jewish Jerusalem in the later Second Temple period, and of the courts described in rabbinic law. The word comes from the Greek *synedrion*, a council.«je»

[[picture 1]]

## Name and origin

The first time Josephus uses the Greek word for a Jewish body is in 57 BCE, when the Roman governor Gabinius divided the country into five districts, each with its own council; the term was probably current earlier. The body itself was older than the name. A letter of the Seleucid king Antiochus the Great in 203 BCE, quoted by Josephus, speaks of a *gerousia*, or council of elders, at the head of the people.«je» Jewish tradition traced it much further back, to the seventy elders who shared Moses' burden, but the Jewish Encyclopedia saw no sign of such an institution before the Second Temple.«je»

## In the New Testament

In the Gospels the council tries Jesus: the chief priests and "the whole Sanhedrin" look for testimony against him,«mt:Matthew 26:59» and after a morning consultation of the whole council he is handed to Pilate.«mt:Mark 15:1»«mt:Luke 22:66» In John it is convened to discuss what to do about him.«mt:John 11:47»

In Acts the apostles are brought before it.«mt:Acts 4:15»«mt:Acts 5:27» There the Pharisee Gamaliel speaks up, and the apostles are flogged and released.«mt:Acts 5:34»«mt:Acts 5:40» Stephen is brought before it,«mt:Acts 6:12» and so is Paul, who sets Pharisees and Sadducees against each other by declaring that he is on trial over the resurrection of the dead.«mt:Acts 22:30»«mt:Acts 23:6»«mt:Acts 23:7»

[[picture 2]]

## Powers

How far its authority reached varied with the times, and the sources do not allow a full picture. Under Herod and Archelaus it counted for little. Afterwards much of the country's internal government was in its hands: it applied criminal law, had its own officers who could make arrests, and judged cases, although a death sentence needed the Roman procurator's confirmation. The high priest presided. The members came from the leading priestly and noble families.«je»

## One council or two?

The sources do not describe quite the same thing. Josephus and the Gospels show a political council and criminal court. The rabbinic writings describe a "Great Sanhedrin" of scholars sitting in the Hall of Hewn Stone in the temple, deciding questions of religious law, temple service, priesthood and calendar. Adolf Büchler concluded that there were two different bodies working side by side, and the Jewish Encyclopedia's account follows him. It is a scholarly reconstruction, and older opinion had generally taken them to be one.«je»

## In rabbinic law

The Mishnah describes courts at several levels. Courts of three heard money cases; courts of twenty-three judged crimes that could carry the death penalty; the great court of seventy-one decided exceptional matters, such as the trial of a high priest. The whole subject has its own tractate, *Sanhedrin*, in the order *Nezikin*, which also treats procedure, witnesses and punishments, and opens its tenth chapter with the saying that all Israel have a portion in the world to come.«ej» The members of the great court sat in a semicircle so that they could see one another, with secretaries recording the opinions; where no member knew a received tradition on a question, they debated and voted.«je»

## After the temple

When the temple was destroyed, the academy at Jabneh took up the role of supreme religious authority, and it and its successors under the patriarchs, down to the end of the fourth century, were regarded as continuing the great court.«je»
'''+CREDIT
fixed={'je':'"Sanhedrin," Wilhelm Bacher and Jacob Zallel Lauterbach, *The Jewish Encyclopedia* (1906): '+JE+'13178-sanhedrin',
'ej':'"Sanhedrin" (the tractate), Arnost Zvi Ehrman, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'sanhedrin'}
build(head,fixed,"","Sanhedrin","The council and high court of Jerusalem, and the courts of rabbinic law","sanhedrin",pictures=[{'search': 'Sanhedrin Encyclopedia drawing', 'caption': 'An old drawing imagining the Sanhedrin in session.'}, {'search': 'Nikolai Ge The Judgment of the Sanhedrin', 'caption': "Nikolai Ge's painting of the Sanhedrin's verdict on Jesus."}])
