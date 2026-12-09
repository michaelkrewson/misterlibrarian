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

def isb(w,t,who): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
isPh=isb('P/philip-the-evangelist','Philip, the Evangelist','S. F. Hunter'); isCl=isb('C/cleopas','Cleopas',None); isMa=isb('M/martha','Martha','C. M. Kerr'); isMy=isb('M/mary','Mary','L. M. Sweet'); isJ=isb('J/jairus-(2)','Jairus','C. M. Kerr')

phi=f"""**Philip the Evangelist** was one of the seven men appointed to serve the first Christians at Jerusalem, and afterwards a preacher in Samaria and in the cities on the way to Caesarea.«mt:Acts 6:5»«mt:Acts 21:8»

[[picture 1]]

## One of the Seven

He is named second, after Stephen, among the men whom the apostles set over a need of the community, laying their hands on them.«mt:Acts 6:3»«mt:Acts 6:5»«mt:Acts 6:6»

## Samaria

After the disciples were scattered, Philip went down to the city of Samaria and proclaimed the Christ. Many were healed, and men and women were baptized.«mt:Acts 8:4»«mt:Acts 8:5»«mt:Acts 8:7»«mt:Acts 8:12»

## The Ethiopian

On the road to Gaza he met an official of the queen of the Ethiopians who was reading Isaiah in his chariot. Philip asked, "Do you really know what you are reading?", told him the good news of Jesus, and baptized him.«mt:Acts 8:26»«mt:Acts 8:27»«mt:Acts 8:30»«mt:Acts 8:35»«mt:Acts 8:38» He was then found at Azotus, and preached in the cities until he came to Caesarea.«mt:Acts 8:40»

## At Caesarea

Years later Paul and his companions stayed in his house there. He had four daughters who prophesied.«mt:Acts 21:8»«mt:Acts 21:9»{isPh}

## Tradition

He is a different person from the apostle Philip. One tradition places him and his daughters at Hierapolis, but S. F. Hunter judges that there he has in all probability been confused with the apostle; another makes him the first bishop of Tralles.{isPh}
"""

cle=f"""**Cleopas** was one of two disciples who met the risen Jesus on the road to Emmaus.«mt:Luke 24:13»«mt:Luke 24:18»{isCl}

[[picture 1]]

## On the road

Two disciples were walking to Emmaus, about seven miles from Jerusalem, when Jesus joined them without being recognized. Cleopas asked whether he was the only one staying in Jerusalem who did not know what had happened there.«mt:Luke 24:13»«mt:Luke 24:15»«mt:Luke 24:16»«mt:Luke 24:18»

## At table

They urged the stranger to stay. When he took bread, blessed and broke it, their eyes were opened and they recognized him, and he became invisible to them. They returned to Jerusalem that very hour and told the Eleven.«mt:Luke 24:29»«mt:Luke 24:30»«mt:Luke 24:31»«mt:Luke 24:33»«mt:Luke 24:35»

## The name

The name is a shortened form of Cleopatros. The International Standard Bible Encyclopedia holds that it is not the same as Clopas in John's Gospel.{isCl}
"""

mar=f"""**Martha** of Bethany, sister of Mary and Lazarus, was a friend and host of Jesus.«mt:John 11:1»«mt:John 11:5»

[[picture 1]]

## The hostess

When Martha welcomed Jesus, she was distracted with the serving and asked him to tell her sister to help. He answered, "Martha, Martha, you are anxious and troubled about many things," and said that Mary had chosen the good portion.«mt:Luke 10:38»«mt:Luke 10:40»«mt:Luke 10:41»«mt:Luke 10:42»

Luke does not name the village. Some infer from his setting that the sisters lived in Galilee, but C. M. Kerr argues that the visit took place at Bethany.{isMa}

## The death of Lazarus

Martha went out to meet Jesus while Mary stayed in the house. When he asked whether she believed that he was the resurrection and the life, she answered that she had believed that he was the Christ, the Son of God.«mt:John 11:20»«mt:John 11:25»«mt:John 11:26»«mt:John 11:27» At the tomb she objected to removing the stone, since it was the fourth day, and her brother was then raised.«mt:John 11:38»«mt:John 11:39»«mt:John 11:44»

## The supper

At a dinner for Jesus at Bethany six days before the Passover, Martha again served.«mt:John 12:1»«mt:John 12:2»

## Questions

She is inferred to have been the elder sister, since the house was hers and she was usually the one to act first. Because two Gospels place a like supper in the house of Simon the leper, some have concluded that she was Simon's wife or widow.{isMa}
"""

mab=f"""**Mary of Bethany**, sister of Martha and Lazarus, is remembered for sitting at the feet of Jesus and for pouring costly perfume on them.«mt:Luke 10:39»«mt:John 11:1»«mt:John 11:2»

[[picture 1]]

## At his feet

When Jesus was received by Martha, Mary sat down at his feet and listened to his word. When her sister complained, he said that Mary had "chosen the good portion, which will not be taken away from her."«mt:Luke 10:39»«mt:Luke 10:40»«mt:Luke 10:42»

## Lazarus

Coming to Jesus after her brother's death, she fell at his feet. Seeing her weeping, he was deeply moved, and he shed tears.«mt:John 11:32»«mt:John 11:33»«mt:John 11:35»

## The perfume

At a dinner six days before the Passover she put a pound of very costly nard on his feet and wiped them with her hair. Judas Iscariot objected that it should have been sold for the poor; Jesus told him to leave her alone, speaking of the day of his burial.«mt:John 12:1»«mt:John 12:3»«mt:John 12:4»«mt:John 12:5»«mt:John 12:7»

## Other women

Luke also tells of a sinful woman who wept at the feet of Jesus and wiped them with her hair, and whether the two accounts concern the same event is a known difficulty.{isMy} Louis Matthews Sweet argues that it is not, since the time, the setting, the complaint and the lesson all differ, and that Mary is therefore not that woman.{isMy}
"""

jai=f"""**Jairus** was a ruler of a synagogue whose daughter Jesus raised.«mt:Mark 5:22»«mt:Luke 8:41»

[[picture 1]]

## The appeal

He fell at the feet of Jesus and begged him to come, because his only daughter, about twelve years old, was dying.«mt:Luke 8:41»«mt:Luke 8:42»

## The house

On the way, word came that she had died. Jesus said to him, "Do not fear, only believe." Taking only Peter, James and John with him, he went to the house, where people were weeping, and said that the child was not dead but sleeping. They laughed at him.«mt:Mark 5:35»«mt:Mark 5:36»«mt:Mark 5:37»«mt:Mark 5:38»«mt:Mark 5:39»«mt:Mark 5:40»

## The raising

With the parents present, he took her by the hand and said "Talitha koum," translated "Little girl, I say to you, arise." She got up and walked, and he told them to give her something to eat.«mt:Mark 5:40»«mt:Mark 5:41»«mt:Mark 5:42»«mt:Mark 5:43»

## In Matthew

Matthew tells of a ruler, without naming him, whose daughter had just died when he came to Jesus.«mt:Matthew 9:18» C. M. Kerr treats this as the same event, the accounts being substantially alike though differing in detail.{isJ}
"""

pub([("philip","Philip the Evangelist","One of the Seven",phi,[("Baptism of the eunuch by Philip painting","Philip baptizes the Ethiopian.")]),
("cleopas","Cleopas","A disciple on the road to Emmaus",cle,[("Supper at Emmaus painting","The supper at Emmaus.")]),
("martha","Martha (sister of Lazarus)","The host at Bethany",mar,[("Christ in the house of Martha and Mary painting","Jesus in the house of Martha and Mary.")]),
("mary","Mary of Bethany","The sister who sat and listened",mab,[("Mary of Bethany anointing feet Tissot","Mary anoints the feet of Jesus.")]),
("jairus","Jairus","The father whose daughter was raised",jai,[("Raising of Jairus daughter painting","The raising of the daughter of Jairus.")])])
