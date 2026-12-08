import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
G2='«src:Galatians 2, Mister Translation|https://mistertranslation.com/galatians-2.html»'
C9='«src:1 Corinthians 9, Mister Translation|https://mistertranslation.com/1-corinthians-9.html»'
head='''Barnabas was a Levite from Cyprus who became one of the leading figures of the early Christian congregation and Paul's companion on his early missionary travel. His given name was Joseph. Acts says that the apostles surnamed him Barnabas, which it translates as "son of encouragement."«mt:Acts 4:36» The original meaning of the name is disputed.«cath»«je»

[[picture 1]]

## Jerusalem and Antioch

He first appears selling a field and laying the money "at the feet of the apostles."«mt:Acts 4:37» When Saul came to Jerusalem after his conversion, Barnabas took hold of him, brought him to the apostles and told them how Saul had seen the Lord.«mt:Acts 9:27»

Later the Jerusalem congregation sent Barnabas to Antioch,«mt:Acts 11:22» where preachers from Cyprus and Cyrene had been winning Greek converts.«nce» Acts calls him "a good man, and full of Holy Spirit and of faith."«mt:Acts 11:24» He went to Tarsus to look for Saul and brought him back,«mt:Acts 11:25»«mt:Acts 11:26» and the two taught there for a whole year. The two also carried the Antioch disciples' help to the elders for the brothers in Judea.«mt:Acts 11:29»«mt:Acts 11:30»

## Travel with Paul

Barnabas heads the list of prophets and teachers at Antioch.«mt:Acts 13:1» From there he and Saul were set apart for a new work,«mt:Acts 13:2»«mt:Acts 13:3» which took them to Cyprus and into Asia Minor and is now usually called Paul's first missionary journey.«nce» At Lystra the crowds took them for gods, "calling Barnabas Zeus, and Paul Hermes."«mt:Acts 14:12»«cath» Both men tore their garments and leaped into the crowd to stop the sacrifice.«mt:Acts 14:14»

[[picture 2]]

When a dispute arose over what should be required of converts from the nations, the two went up to Jerusalem about it,«mt:Acts 15:2» and the assembly there listened to their account of what God had done among the nations.«mt:Acts 15:12» Paul's own letter says that James, Cephas and John gave him and Barnabas "right hands of partnership."'''+G2+'''

## Disagreements

Paul also records that at Antioch, when Cephas drew back from eating with people of the nations, "even Barnabas was carried away by their hypocrisy."'''+G2+''' Acts tells of a different quarrel. Barnabas wanted to take John Mark along again, and Paul refused because Mark had left them in Pamphylia.«mt:Acts 15:37»«mt:Acts 15:38» They parted, and Barnabas sailed with Mark to Cyprus.«mt:Acts 15:39» Colossians calls Mark the cousin of Barnabas.«mt:Colossians 4:10» Some see the quarrel over eating as the real cause of the split, but that is speculation.«nce»

Acts says nothing more of him. Paul mentions him once more, in First Corinthians, as someone who, like himself, worked for his living.'''+C9+'''«je»

## Later traditions

Later traditions have him preaching in Rome and Alexandria and dying a martyr in Cyprus.«nce» The *Catholic Encyclopedia* judges these traditions late and untrustworthy.«cath» Tertullian and others credited him with the Letter to the Hebrews. A work called the Epistle of Barnabas also circulated under his name and was treated as scripture by Clement of Alexandria and Origen.«je» It adds nothing to what is known of the man himself.«nce»
'''+CREDIT
fixed={'nce':'"Barnabas, St.," J. N. Rhodes, *New Catholic Encyclopedia*, via Encyclopedia.com: '+EJ+'barnabas-st',
'cath':'"Barnabas," *The Catholic Encyclopedia* (1907): https://www.newadvent.org/cathen/02300a.htm',
'je':'"Barnabas, Joses," Crawford Howell Toy and Kaufmann Kohler, *The Jewish Encyclopedia* (1906): '+JE+'2533-barnabas-joses'}
build(head,fixed,"","Barnabas (companion of Paul)","The Levite from Cyprus who brought Paul into the work","barnabas",pictures=[{'search': 'Salamis Cyprus ancient ruins', 'caption': "Ruins of Salamis in Cyprus, Barnabas's home island."}, {'search': 'Paul and Barnabas at Lystra painting', 'caption': "An artist's picture of Paul and Barnabas at Lystra."}])
