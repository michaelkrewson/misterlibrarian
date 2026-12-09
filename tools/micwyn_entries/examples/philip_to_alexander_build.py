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

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iHe=isb('H/herod','Herod','Henry E. Dosker'); iSh=isb('S/shadrach','Shadrach','R. Dick Wilson'); iMe=isb('M/meshach','Meshach'); iAb=isb('A/abed-nego','Abed-nego','R. Dick Wilson')
iHa=isb('H/hananiah','Hananiah','J. J. Reeve'); iMi=isb('M/mishael','Mishael'); iAz=isb('A/azariah','Azariah','W. W. Davies')
iEr=isb('E/erastus','Erastus','S. F. Hunter'); iGa=isb('G/gaius','Gaius','C. M. Kerr'); iAl=isb('A/alexander','Alexander','John Rutherfurd')
L3=P("Luke",3); D1=P("Daniel",1); D3=P("Daniel",3); A19=P("Acts",19); A20=P("Acts",20); R16=P("Romans",16); T4=P("2 Timothy",4); C1=P("1 Corinthians",1); J1=P("3 John",1); M6=P("Mark",6); T1=P("1 Timothy",1)

phi=f"""**Philip the tetrarch** was a son of Herod the Great who inherited Gaulonitis, Trachonitis and Paneas at his father's death and is named by the Gospel of Luke as tetrarch of the region of Ituraea and Trachonitis.{iHe}{L3}

## His tetrarchy

Henry E. Dosker says that Philip was a son of Herod the Great, and that when his father died he inherited Gaulonitis, Trachonitis and Paneas, as "tetrarch."{iHe} Luke names him among the rulers in the fifteenth year of Tiberius Caesar: "Herod was tetrarch of Galilee, and his brother Philip was tetrarch of the region of Ituraea and Trachonitis."«mt:Luke 3:1»

## His character and end

Dosker calls him apparently utterly unlike the rest of the Herodian family: "retiring, dignified, moderate and just," free of the intriguing spirit of his brothers, a character he supposes Philip inherited from his mother. He says that Philip died in AD 34, and that three years later his territory was given to Agrippa I, his nephew, together with the tetrarchy of Lysanias.{iHe}

## Not the Philip of Herodias

Mark calls Herodias "the wife of his brother Philip," and Matthew has "his brother Philip's wife."«mt:Mark 6:17»«mt:Matthew 14:3» Dosker treats the husband of Herodias as a different man: a son of Herod the Great and Mariamne, daughter of Simon, whom the New Testament calls Philip and about whose later history nothing is known. He lists him separately from Philip the tetrarch.{iHe}
"""

han=f"""**Hananiah, Mishael, and Azariah** were three young men of Judah taken to Babylon with Daniel, renamed Shadrach, Meshach and Abednego, and thrown into the fiery furnace for refusing to worship Nebuchadnezzar's golden image.{D1}{D3}

## At the court

In the third year of Jehoiakim, Nebuchadnezzar had Ashpenaz bring some of the sons of Israel, of the royal seed and of the nobles, to learn the writing and tongue of the Chaldeans. "Among them, from the sons of Judah, were Daniel, Hananiah, Mishael, and Azariah," and the chief of the officials gave them names: Shadrach, Meshach and Abednego for the three.{D1} Daniel asked not to defile himself with the king's food or wine; the steward tested the four for ten days on vegetables and water, and at the end their appearance was better and fuller in flesh than that of the youths who ate the king's food. God gave them knowledge and skill, and the king found them "ten hands better than all the magicians and enchanters in his whole kingdom."{D1}

## The names

The Hebrew names are ones the International Standard Bible Encyclopedia glosses as "Yahweh hath been gracious" for Hananiah,{iHa} perhaps "who is equal to God?" for Mishael,{iMi} and "Yahweh has helped" for Azariah.{iAz} R. Dick Wilson says that Shadrach is probably the Sumerian form of a Babylonian name meaning "servant of Sin," though one scholar proposes Merodach.{iSh} The Meshach entry says that the name is possibly a form of a Babylonian name meaning "the shadow of the prince."{iMe} For Abed-nego Wilson reports that many hold that "nego" is a deliberate corruption of Nebo, but thinks it more probable that "nego" translates a Babylonian word, reading it as "the shining one" and the name as Arad-Ishtar, "servant of Ishtar."{iAb}

## In Babylon

R. Dick Wilson says the wise men of Babylon were to be slain because they could not tell Nebuchadnezzar's dream;{iSh} Daniel made the matter known to Hananiah, Mishael and Azariah so that they might seek mercy from the God of heaven.«mt:Daniel 2:17»«mt:Daniel 2:18» Afterwards Daniel asked the king, "and he appointed Shadrach, Meshach, and Abednego over the affairs of the province of Babylon."«mt:Daniel 2:49»

## The fiery furnace

[[picture 1]]

Nebuchadnezzar made a golden image sixty cubits high and six wide, on the plain of Dura, and decreed that whoever did not fall down and worship at the sound of the music would be thrown into a burning fiery furnace.«mt:Daniel 3:1»«mt:Daniel 3:5»«mt:Daniel 3:6» Certain Chaldeans denounced the three, saying "they do not serve your gods, and they do not worship the golden image."«mt:Daniel 3:12» Before the king they answered: "our God whom we serve is able to deliver us from the burning fiery furnace, and he will deliver us from your hand, O king."«mt:Daniel 3:17» And then: "But if not, let it be known to you, O king, that we will not serve your gods."«mt:Daniel 3:18»

The king had the furnace heated seven times more than usual. The men who took the three up were killed by the flame.«mt:Daniel 3:19»«mt:Daniel 3:22» Nebuchadnezzar then saw four men, unbound, walking in the fire and unharmed, "and the appearance of the fourth is like a son of the gods."«mt:Daniel 3:25» He called them out; their hair was not singed and "the smell of fire had not even come upon them."«mt:Daniel 3:26»«mt:Daniel 3:27» The king said, "Blessed be the God of Shadrach, Meshach, and Abed-nego, who sent his angel and delivered his servants," and promoted them in the province of Babylon.«mt:Daniel 3:28»«mt:Daniel 3:30»

## Elsewhere

R. Dick Wilson notes that the three friends are referred to by name in First Maccabees and by implication in the Letter to the Hebrews.{iAb}
"""

era=f"""**Erastus** is a name that occurs three times in the New Testament, each time of a companion of Paul: a helper sent to Macedonia with Timothy, the city's treasurer who sent greetings in the Letter to the Romans, and a man who remained at Corinth. Whether they are one man or more is not known.{A19}{iEr}

## In the New Testament

Paul sent "two of those who served him," Timothy and Erastus, to Macedonia while he stayed on for a time in Asia.«mt:Acts 19:22» In the Letter to the Romans: "Gaius, my host and the host of the whole congregation, greets you. Erastus, the city's treasurer, greets you."«mt:Romans 16:23» And in the Second Letter to Timothy: "Erastus remained at Corinth."«mt:2 Timothy 4:20»

## One man or more

S. F. Hunter says that the name occurs three times, each time for a companion of Paul, and that there is no means of knowing whether one or more than one person is meant.{iEr} He calls the treasurer apparently an important person in the Corinthian community, who with Gaius probably represented that church to the Christians in Rome.{iEr} He notes that A. C. Headlam thinks it improbable that a man holding an office that implied residence in one place would be a traveling companion, and that on the other hand Paul may be naming the man by an office he once held and gave up to engage in mission work.{iEr}
"""

gai=f"""**Gaius** is the name of several men in the New Testament, among them a Macedonian seized at Ephesus, a man of Derbe, Paul's host at Corinth, a man Paul baptized at Corinth, and the man to whom the Third Letter of John is addressed.{iGa}

## Gaius of Macedonia

In the uproar at Ephesus the crowd rushed into the theater, "seizing Gaius and Aristarchus, Macedonians, Paul's traveling companions."«mt:Acts 19:29» C. M. Kerr says the silversmith Demetrius and his fellow craftsmen seized them.{iGa}

## Gaius of Derbe

When Paul left Greece, "there accompanied him Sopater son of Pyrrhus, a Beroean, and of the Thessalonians Aristarchus and Secundus, and Gaius of Derbe, and Timothy, and of Asia Tychicus and Trophimus."«mt:Acts 20:4» C. M. Kerr says that a similar list in the "Contendings of Paul" gives this Gaius as "Gallius."{iGa}

## Paul's host

In the Letter to the Romans: "Gaius, my host and the host of the whole congregation, greets you."«mt:Romans 16:23» In the First Letter to the Corinthians Paul says that he baptized none of the church except Crispus and Gaius.{C1} Kerr says that since Paul wrote Romans from Corinth, the host is probably the man baptized at Corinth.{iGa}

## The addressee of the Third Letter of John

The letter begins: "The elder — to Gaius the beloved, whom I love in truth."{J1} Kerr adds that some identify him with a Gaius whom the Apostolical Constitutions say John appointed bishop of Pergamum.{iGa}
"""

ale=f"""**Alexander** was a man at Ephesus whom the Jews put forward from the crowd during the riot against Paul and who was shouted down when it was seen that he was a Jew.{A19}

## The riot

After the silversmith Demetrius told his craftsmen that Paul threatened both their trade and the temple of Artemis, the city was filled with confusion, and the crowd rushed into the theater.«mt:Acts 19:24»«mt:Acts 19:27»«mt:Acts 19:29» "And from the crowd they put forward Alexander, the Jews pushing him to the front; and Alexander, motioning with his hand, wished to make a defense to the people."«mt:Acts 19:33» When they recognized that he was a Jew, "one voice arose from all, crying out for about two hours," "Great is Artemis of the Ephesians!"«mt:Acts 19:33»«mt:Acts 19:34»

## What he was there to do

John Rutherfurd says the Jews had done nothing to cause the disturbance and that, fearing that the fury of the people might fall on them, they put Alexander forward so that his skill as a speaker might clear them of having instigated it or of complicity with Paul.{iAl} He quotes Ramsay that the demonstration mixed anti-Jewish and anti-Christian feeling, that Alexander's putting forward was probably to turn the general feeling away from the Jews, and that it is possible he was "the worker in bronze, who afterward did Paul much harm."{iAl}

## Other men named Alexander

Rutherfurd counts five places where the New Testament names an Alexander: a son of Simon of Cyrene, a man of the high-priestly family in Jerusalem,«mt:Acts 4:6» this man at Ephesus, the false teacher of First Timothy and the coppersmith of Second Timothy. He says it is not certain that the last three are one man.{iAl} In the First Letter to Timothy, Hymenaeus and Alexander are men whom Paul "handed over to Satan so that they may be taught not to blaspheme."{T1} In the Second Letter to Timothy: "Alexander the coppersmith did me much harm; the Lord will repay him according to his works."«mt:2 Timothy 4:14» Timothy is told, "Be on guard against him yourself too, for he strongly opposed our words."«mt:2 Timothy 4:15» Rutherfurd calls it quite possible that the heretical teacher and the coppersmith are one man, since the two references to them lie only a year or two apart, and says that all three lived at Ephesus.{iAl}
"""
pub([("philip-the-tetrarch","Philip the tetrarch","A son of Herod the Great and tetrarch of Gaulonitis, Trachonitis and Paneas",phi,[]),
("hananiah-mishael-azariah","Hananiah, Mishael, and Azariah","Daniel's three companions, called Shadrach, Meshach and Abednego",han,[("Shadrach Meshach Abednego fiery furnace","Shadrach, Meshach and Abednego in the furnace, from a painting in the Catacomb of Priscilla, Rome")]),
("erastus","Erastus (companion of Paul)","A name that three New Testament verses give to companions of Paul",era,[]),
("gaius","Gaius (in the New Testament)","The name of several men in Paul's circle and the addressee of Third John",gai,[]),
("alexander-ephesus","Alexander (at Ephesus)","The man the Jews put forward in the theater at Ephesus",ale,[])])
