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

def isb(w,t,who): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'" ('+who+')','https://www.internationalstandardbible.com/'+w+'.html')
isA=isb('A/ananias-(1)','Ananias','D. M. Edwards'); isB=isb('B/bar-jesus','Bar-jesus','S. F. Hunter'); isR=isb('R/rhoda','Rhoda','S. F. Hunter'); isS=isb('S/stephanas','Stephanas','S. D. Press'); isH=isb('H/hymenaeus','Hymenaeus','J. Rutherfurd')
C1=P("1 Corinthians",1); C16=P("1 Corinthians",16); T1=P("1 Timothy",1)

ana=f"""**Ananias**, husband of Sapphira, was a member of the first Christian community at Jerusalem who died after deceiving it about a gift.«mt:Acts 5:1»«mt:Acts 5:5»{isA}

[[picture 1]]

## The gift

Owners of fields and houses were selling them and laying the proceeds at the apostles' feet for distribution to the needy.«mt:Acts 4:34»«mt:Acts 4:35» Ananias and Sapphira sold a property, and he brought part of the price, keeping back the rest with her knowledge.«mt:Acts 5:1»«mt:Acts 5:2»

## Judgment

Peter told him that the field had been his own, and the money in his authority, and that he had lied not to people but to God. Hearing this, Ananias fell down and died.«mt:Acts 5:3»«mt:Acts 5:4»«mt:Acts 5:5» About three hours later his wife, not knowing, confirmed the false price; she too fell dead and was buried beside him. Great fear came on the whole congregation.«mt:Acts 5:7»«mt:Acts 5:8»«mt:Acts 5:10»«mt:Acts 5:11»

## Interpretation

D. Miall Edwards holds that the offense lay not in keeping part but in pretending to give the whole, the sharing of goods being voluntary, and that the narrative does not imply that Peter consciously willed their deaths.{isA}
"""

ely=f"""**Elymas**, also called Bar-Jesus, was a Jewish magician at Paphos in Cyprus who opposed Barnabas and Saul.«mt:Acts 13:6»«mt:Acts 13:8»{isB}

[[picture 1]]

## At the proconsul's side

He was with the proconsul Sergius Paulus, who sent for Barnabas and Saul to hear the word of God. Elymas opposed them, trying to turn the proconsul from the faith.«mt:Acts 13:7»«mt:Acts 13:8»

## Struck blind

Saul, also called Paul, rebuked him and told him that he would be blind for a time. Mist and darkness fell on him at once, and he went about seeking someone to guide him by the hand. The proconsul, seeing it, believed.«mt:Acts 13:9»«mt:Acts 13:10»«mt:Acts 13:11»«mt:Acts 13:12»

## The names

Bar-Jesus was his Jewish name. S. F. Hunter explains Elymas as the Greek form of an Aramaic or Arabic word meaning much the same as magician.{isB}
"""

rho=f"""**Rhoda** was a servant girl in the house of Mary the mother of John Mark.«mt:Acts 12:12»«mt:Acts 12:13»

[[picture 1]]

## At the gate

After Peter's release from prison, he came to the house, where many were gathered in prayer, and knocked.{isR}«mt:Acts 12:12»«mt:Acts 12:13» Rhoda recognized his voice and, in her joy, ran in without opening the gate to announce that he was there. They told her that she was out of her mind; when she insisted, they said that it was his angel. Peter kept knocking, and when they opened they were amazed.«mt:Acts 12:14»«mt:Acts 12:15»«mt:Acts 12:16»

## The name

Her name means "rose."{isR}
"""

ste=f"""**Stephanas** was a Christian of Corinth whose household Paul baptized.{isS}{C1}

## Firstfruits of Achaia

Paul calls his household the firstfruits of Achaia, says that its members devoted themselves to ministering to the saints, and urges the others to submit to such people.{C16}

## The visit to Paul

Paul rejoiced when Stephanas, Fortunatus and Achaicus came to him, saying that they made up for the absence of the Corinthians and refreshed his spirit.{C16} They brought Paul a letter from the Corinthians, and in all probability carried back his reply, the first letter to the Corinthians.{isS}
"""

hym=f"""**Hymenaeus** was a man at odds with Paul, named in the two letters to Timothy.{isH}{T1}«mt:2 Timothy 2:17»

## Handed over

He and Alexander are named among those who had made shipwreck of their faith, whom Paul says he handed over to Satan so that they might be taught not to blaspheme.{T1}

## The resurrection

He and Philetus are said to have missed the truth by saying that the resurrection had already happened, and so to be overturning the faith of some. Their talk is compared to spreading gangrene.«mt:2 Timothy 2:16»«mt:2 Timothy 2:17»«mt:2 Timothy 2:18»

## Interpretation

John Rutherfurd takes the teaching to have been an early form of Gnosticism, which despised the body and read the resurrection as the soul's awakening from sin. What being handed over to Satan meant is much disputed: some understand it as expulsion from the church, others as bodily suffering. Rutherfurd finds both inadequate, takes it to mean being cut off from all Christian privileges, and holds that it was meant to be remedial.{isH}
"""

pub([("ananiass","Ananias (husband of Sapphira)","A gift and a deception",ana,[("Death of Ananias Raphael","The death of Ananias.")]),
("elymas","Elymas","The magician at Paphos",ely,[("Raphael conversion of the proconsul Elymas blinded","Elymas struck blind.")]),
("rhoda","Rhoda (maidservant)","The girl who left Peter at the gate",rho,[("Peter knocking at the door Rhoda painting","Rhoda and Peter at the gate.")]),
("stephanas","Stephanas","A Christian householder of Corinth",ste,[]),
("hymenaeus","Hymenaeus (opponent of Paul)","A teacher Paul opposed",hym,[])])
