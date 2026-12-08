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

G1=P("Genesis",1); C15=P("1 Corinthians",15); C1=P("1 Corinthians",1)
ejA=cite('Encyclopaedia Judaica (2007), "Adam" (M. H. Pope)',EJ+'adam-1')
ejAa=cite('Encyclopaedia Judaica (2007), "Adam," section "In the Aggadah" (E. E. Halevy)',EJ+'adam-1')
ejAc=cite('Encyclopaedia Judaica (2007), "Adam," section "In Christian Tradition"',EJ+'adam-1')
ada=f"""**Adam** is the first man in Genesis and the forefather of the human race.«mt:Genesis 2:7»{ejA}

[[picture 1]]

## In Genesis

In the first creation account humankind is made in God's image and given dominion over the creatures.{G1} In the second, Jehovah God forms "the human" from the dust of the ground, breathes life into him and sets him in the garden of Eden to work it and watch over it. He may eat from every tree but one, the tree of the knowledge of good and evil.«mt:Genesis 2:7»«mt:Genesis 2:15»«mt:Genesis 2:16»«mt:Genesis 2:17» He names the animals, and a woman is built from his side.«mt:Genesis 2:20»«mt:Genesis 2:22»

The two eat the forbidden fruit. The man is told that the ground is cursed because of him and that he will return to it, and he is sent out of Eden.«mt:Genesis 3:6»«mt:Genesis 3:17»«mt:Genesis 3:19»«mt:Genesis 3:23» He fathers Cain, and later Seth, and dies at 930.«mt:Genesis 4:1»«mt:Genesis 4:25»«mt:Genesis 5:5»

## Word and name

Hebrew *adam* means a human being. In the early part of the story it carries the article, "the human," and only later reads clearly as a name. The play on *adamah*, "ground," suggests the sense "earthling," and the root is also associated with the colour red. Critics who separate sources assign the two creation accounts to different writers; U. Cassuto argued otherwise.{ejA}

## In the New Testament

Luke traces the genealogy of Jesus back to "Adam, of God."«mt:Luke 3:23»«mt:Luke 3:38» Paul writes that through one man sin and death entered the world, and calls Adam a type of the one who was to come.«mt:Romans 5:12»«mt:Romans 5:14» "As in Adam all die, so also in Christ all will be made alive."{C15}

## Later traditions

Jewish aggadah says that Adam was created last, so that he would enter a world already prepared for him, or so that, if he grew proud, he could be told that the gnat came first.{ejAa} Christian theology built on Adam's fall its teaching on original sin, especially as developed by Augustine from Paul.{ejAc}
"""
sos=f"""**Sosthenes** is a name found in the New Testament in the account of Paul at Corinth and in the opening of his first letter to the Corinthians.

[[picture 1]]

## The synagogue ruler

When the proconsul Gallio would not take up the complaint against Paul at Corinth, they all seized Sosthenes, the ruler of the synagogue, and beat him in front of the judgment seat. Gallio paid no attention.«mt:Acts 18:1»«mt:Acts 18:12»«mt:Acts 18:15»«mt:Acts 18:17»

## The co-sender of 1 Corinthians

Paul's first letter to the Corinthians opens in the names of Paul "and Sosthenes the brother."{C1}

## One man or two

Neither passage says whether the two are the same person.«mt:Acts 18:17»{C1}
"""
na=cite('The Catholic Encyclopedia (1910), "Joseph of Arimathea" (F. Gigot)',NA+'08520a.htm')
je=cite('The Jewish Encyclopedia (1906), "Joseph of Arimathaea" (C. H. Toy and K. Kohler)',JE+'8815-joseph-of-arimatha')
jos=f"""**Joseph of Arimathea** was the member of the council who asked Pilate for the body of Jesus and buried it.«mt:Mark 15:43»

[[picture 1]]

## In the Gospels

Mark calls him a prominent council member who was waiting for the kingdom of God, and says that he took courage and went in to Pilate. He wrapped the body in linen, laid it in a rock-cut tomb and rolled a stone to the door.«mt:Mark 15:43»«mt:Mark 15:46» Matthew calls him a rich man and a disciple of Jesus, and says the new tomb was his own.«mt:Matthew 27:57»«mt:Matthew 27:60» Luke describes him as good and righteous and says that he had not consented to the council's action.«mt:Luke 23:50»«mt:Luke 23:51» John calls him a secret disciple, and has Nicodemus join him with myrrh and aloes.«mt:John 19:38»«mt:John 19:39»

## Arimathea

The Catholic Encyclopedia considers the town very likely the same as Ramatha, the birthplace of Samuel, though some scholars have preferred Ramleh.{na}

## Assessments

The Jewish Encyclopedia suggests that Joseph was probably an Essene, that the description of him as a disciple developed later, and that Isaiah's words about a grave with the rich may have given rise to Matthew's account of the tomb.{je} The Catholic Encyclopedia holds that he was probably a disciple from the time of Jesus' first preaching in Judea, and sees in the burial a fulfilment of the same words of Isaiah.{na}

## Legends

Later stories take him to Gaul and to Britain, where he was said to have founded an oratory at Glastonbury. The Catholic Encyclopedia calls this fabulous. In 1910 his feast was kept on 31 July in the Greek Church and 17 March in the Roman.{na}
"""
jeG=cite('The Jewish Encyclopedia (1906), "Agabus" (K. Kohler)',JE+'885-agabus')
ncG=cite('New Catholic Encyclopedia, "Agabus, St." (J. A. Grassi)',EJ+'agabus-st')
aga=f"""**Agabus** was an early Christian prophet who appears in the book of Acts.«mt:Acts 11:28»«mt:Acts 21:10»

[[picture 1]]

## The famine

Coming down with other prophets from Jerusalem to Antioch, Agabus signified through the Spirit that a great famine was about to come over the inhabited world, and Acts adds that it happened in the time of Claudius. The disciples at Antioch sent help to Judea by Barnabas and Saul.«mt:Acts 11:27»«mt:Acts 11:28»«mt:Acts 11:29»«mt:Acts 11:30» This is most probably the famine in Judea that Josephus describes.{ncG}

## Paul's belt

Later he came down from Judea, took Paul's belt, bound his own feet and hands, and said that the owner of the belt would be bound in this way in Jerusalem and handed over to the nations.«mt:Acts 21:10»«mt:Acts 21:11» The two appearances are almost certainly of the same man.{ncG}

## Prophecy

Prophecy, which Pharisaic Judaism regarded as suspended, was a conspicuous feature of early Christian life, though it was not unknown among Jews who believed in the working of the Holy Spirit.{jeG} The Eastern Church venerates Agabus as a martyr on 8 March.{ncG}
"""
jeS=cite('The Jewish Encyclopedia (1906), "Shear-jashub" (E. G. Hirsch and S. Ochser)',JE+'13513-shear-jashub')
she=f"""**Shear-jashub** was a son of the prophet Isaiah. His name is a sentence meaning "a remnant will return."«mt:Isaiah 7:3»

[[picture 1]]

## The meeting with Ahaz

Jehovah told Isaiah to go out, with his son, to meet King Ahaz at the end of the conduit of the upper pool, on the road of the Fuller's Field.«mt:Isaiah 7:3» The kings of Aram and Israel had gone up against Jerusalem, and Isaiah was to tell Ahaz not to be afraid.«mt:Isaiah 7:1»«mt:Isaiah 7:4»

## The name

Isaiah gave the name as a prophecy, either that God would restore the remnant of his people or, in the words of a later chapter of Isaiah, that the remnant of Jacob would return to the mighty God.{jeS}
"""
E=[
("adam","Adam (first man)","The first human in Genesis",ada,[("Terra rossa soil field","Red soil. The Hebrew word adam is linked with ground and with the colour red.")]),
("sosthenes","Sosthenes","A name in Acts and 1 Corinthians",sos,[("Bema of Corinth","The judgment platform at ancient Corinth.")]),
("josepha","Joseph of Arimathea","The council member who buried Jesus",jos,[("Joseph of Arimathea before Pilate","Joseph of Arimathea asks Pilate for the body.")]),
("agabus","Agabus","A prophet in the book of Acts",aga,[("Caesarea Maritima ruins","Ruins at Caesarea on the coast.")]),
("shear","Shear-jashub","Isaiah's son with a prophetic name",she,[("Isaiah prophet painting","The prophet Isaiah, father of Shear-jashub, in a later painting.")]),
]
pub(E)
