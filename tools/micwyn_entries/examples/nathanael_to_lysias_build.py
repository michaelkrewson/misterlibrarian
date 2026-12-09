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

caN=cite('The Catholic Encyclopedia (1911), "Nathanael" (J. F. Driscoll)',NA+'10711b.htm')
ncB=cite('New Catholic Encyclopedia, "Bartholomew, Apostle, St." (C. McMahon)',EJ+'bartholomew-apostle-st')
ncS=cite('New Catholic Encyclopedia, "Simon, Apostle, St." (J. A. Lefrançois)',EJ+'simon-apostle-st')
caS=cite('The Catholic Encyclopedia (1912), "St. Simon the Apostle" (K. Löffler)',NA+'13796b.htm')
caSa=cite('The Catholic Encyclopedia (1912), "Salome" (J. F. Driscoll)',NA+'13403a.htm')
ebG=cite('Encyclopædia Britannica (1911), "Gallio, Junius Annaeus"','https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Gallio,_Junius_Annaeus')
J1=P("John",1); A1=P("Acts",1)
ABOUT1="\n## About the sources\n\nThe reference work cited here is Catholic.\n"
ABOUT="\n## About the sources\n\nThe reference works cited here are Catholic.\n"

nat=f"""**Nathanael**, from Cana of Galilee, was one of the first disciples of Jesus.{caN} Jesus praised him as "truly an Israelite, in whom there is no deceit."{J1}«mt:John 21:2»

[[picture 1]]

## The meeting

Philip told him that they had found the one Moses and the prophets wrote about, Jesus from Nazareth. Nathanael asked, "Can anything good come out of Nazareth?" Philip answered, "Come and see."{J1} Jesus said that he had seen him under the fig tree before Philip called him, and Nathanael replied, "Rabbi, you are the Son of God; you are the King of Israel!" Jesus told him that he would see greater things.{J1}

## After the resurrection

He is named among the disciples who were together by the Sea of Tiberias after the resurrection.«mt:John 21:1»«mt:John 21:2»

## Is he Bartholomew?

The first three Gospels never mention Nathanael, and John never mentions Bartholomew.{ncB}{caN} Most scholars today identify the two: Bartholomew is a name meaning "son of Tholmai," and in the lists of the Twelve he stands with Philip, who in John brings Nathanael to Jesus.{ncB}{caN}«mt:Matthew 10:3» The New Catholic Encyclopedia says that this solution is not without its problems. Augustine and Jerome did not count Nathanael among the Twelve, and some early catalogues of saints identified him instead with Simon the Zealot, an identification the New Catholic Encyclopedia judges not well founded.{ncB}
{ABOUT}"""

sim=f"""**Simon the Zealot**, also called Simon the Cananaean, was one of the twelve apostles of Jesus.«mt:Matthew 10:4»«mt:Luke 6:15»

[[picture 1]]

## In the lists

He appears in the lists of the Twelve: as "Simon the Cananaean" in Matthew and Mark, and as the Zealot in Luke and Acts.«mt:Matthew 10:4»«mt:Mark 3:18»«mt:Luke 6:15»{A1}

## The surname

"Cananaean" transliterates an Aramaic word for zealous, which Luke translates. It has nothing to do with Canaan, nor does it mean a man of Cana, as Jerome took it.{ncS} Why he was so called is uncertain: either he had belonged to the party of the Zealots, or he was zealous for the law of Moses.{ncS} The 1912 Catholic Encyclopedia took the second view.{caS}

## Later traditions

Very little is known of him.{ncS} Many have identified him with the Simon named among the brothers of Jesus, though the New Catholic Encyclopedia thinks this unlikely.{ncS}«mt:Matthew 13:55» Where he preached is uncertain.{caS} Later legends have him preach in the Near East and die by being sawn in two, and so art usually shows him with a saw. The Western church keeps his feast with Jude on 28 October.{ncS}{caS}
{ABOUT}"""

sal=f"""**Salome** was a follower of Jesus who watched the crucifixion and went to the tomb with spices.«mt:Mark 15:40»«mt:Mark 16:1» She is a different person from the daughter of Herodias, who also bears that name.{caSa}

[[picture 1]]

## At the cross

Mark names her among the women looking on from a distance, with Mary Magdalene and Mary the mother of James and Joses. These women had followed Jesus and ministered to him in Galilee.«mt:Mark 15:40»«mt:Mark 15:41»

## At the tomb

When the Sabbath was over she and the two Marys bought spices to anoint him.«mt:Mark 16:1» Coming to the tomb at sunrise, they found the great stone rolled back and saw a young man in a white robe, who told them that Jesus had been raised. They fled, "and they said nothing to anyone, for they were afraid."«mt:Mark 16:2»«mt:Mark 16:4»«mt:Mark 16:5»«mt:Mark 16:6»«mt:Mark 16:8»

## The mother of the sons of Zebedee?

Where Mark has Salome, Matthew's list has "the mother of the sons of Zebedee."«mt:Matthew 27:56» The Catholic Encyclopedia judges it probable that they are the same woman. Some writers have further conjectured that she was a sister of Mary, the mother of Jesus.{caSa}
{ABOUT1}"""

gal=f"""**Gallio** was the Roman proconsul of Achaia who refused to hear a charge brought against Paul.«mt:Acts 18:12»«mt:Acts 18:15»

[[picture 1]]

## Life

Born at Cordova about the beginning of the Christian era, he was a son of the elder Seneca, a teacher of rhetoric, and elder brother of the philosopher Seneca. His original name was Lucius Annaeus Novatus; he took the name Junius Gallio from the man who adopted him.{ebG}

## Paul before him

At Corinth, where Paul stayed teaching for a year and six months,«mt:Acts 18:1»«mt:Acts 18:11» his Jewish opponents brought him to the judgment seat, charging that he was persuading people to worship God "contrary to the law." Before Paul could speak, Gallio said that he would have heard a case of wrongdoing, but not questions about words, names and their own law, and he drove them away.«mt:Acts 18:12»«mt:Acts 18:13»«mt:Acts 18:14»«mt:Acts 18:15»«mt:Acts 18:16» Then they all seized Sosthenes, the ruler of the synagogue, and beat him before the judgment seat, "and none of these things mattered to Gallio."«mt:Acts 18:17» The Britannica of 1911 dates the hearing to AD 53 and sees in it the impartial attitude of Roman officials toward Christianity in its early days.{ebG}

## Later years

He seems to have given up his post early because of ill health. He outlived his brother, and in AD 65 was either put to death by Nero's order or took his own life.{ebG}
"""

lys=f"""**Claudius Lysias** was the Roman tribune in Jerusalem who took Paul into custody, saved him from violence and sent him to the governor Felix.«mt:Acts 21:31»«mt:Acts 23:26»

[[picture 1]]

## The arrest

Hearing that all Jerusalem was in confusion, the tribune ran down with soldiers, and the crowd stopped beating Paul. He had Paul bound with two chains and taken to the barracks, asking whether he was not an Egyptian who had led a revolt.«mt:Acts 21:31»«mt:Acts 21:32»«mt:Acts 21:33»«mt:Acts 21:34»«mt:Acts 21:38»

## A Roman citizen

He ordered Paul examined by flogging. On learning that Paul was a Roman he was afraid. "I bought this citizenship for a large sum," he said, and Paul answered that he had been born a citizen.«mt:Acts 22:24»«mt:Acts 22:25»«mt:Acts 22:28»«mt:Acts 22:29»

## The plot

When a hearing before the Sanhedrin grew violent, he had Paul pulled out.«mt:Acts 22:30»«mt:Acts 23:10» Told by Paul's nephew of an ambush by more than forty men, he sent Paul by night to Caesarea under a large escort.«mt:Acts 23:16»«mt:Acts 23:21»«mt:Acts 23:23»«mt:Acts 23:31»

## The letter

His covering letter to Felix says that he rescued Paul "having learned that he is a Roman," and that he found no accusation worthy of death or bonds.«mt:Acts 23:26»«mt:Acts 23:27»«mt:Acts 23:29» Felix afterward put off the case until Lysias should come down.«mt:Acts 24:22»
"""

pub([("nathanael","Nathanael (disciple)","The disciple seen under the fig tree",nat,[("Nathanael under the fig tree painting","Nathanael and the fig tree.")]),
("simonz","Simon the Zealot","One of the twelve apostles",sim,[("Apostle Simon with saw painting","The apostle Simon with his saw.")]),
("salome","Salome (disciple)","A woman at the cross and the tomb",sal,[("Three Marys at the tomb painting","The women at the tomb.")]),
("gallio","Gallio","The proconsul who would not judge Paul",gal,[("Ancient Corinth bema photograph","The judgment platform at ancient Corinth.")]),
("lysias","Claudius Lysias","The tribune who rescued Paul",lys,[("Tissot Saint Paul rescued from the multitude","Paul rescued from the crowd.")])])
