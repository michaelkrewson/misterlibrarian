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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iCo=isb('C/cornelius','Cornelius','G. H. Trever'); iAn=isb('A/anna','Anna','Dwight M. Pratt'); iLy=isb('L/lysanias','Lysanias','C. M. Kerr'); iSl=isb('S/shealtiel','Shealtiel'); iAc=isb('A/achshaph','Achshaph')
jSl=ej('shealtiel','Shealtiel','B. Porten'); jAc=ej('achshaph','Achshaph','Michael Avi-Yonah')
A10=P("Acts",10); L2=P("Luke",2); L3=P("Luke",3); M1=P("Matthew",1); H1=P("Haggai",1)

cor=f"""**Cornelius the centurion** was a Roman officer in Caesarea, a devout man who feared God, to whom Peter was sent and who, with those gathered at his house, heard Peter speak as the Holy Spirit fell on all who were hearing.{A10}{iCo}

## The man

"Now there was a certain man in Caesarea named Cornelius, a centurion of the cohort called Italian,"«mt:Acts 10:1» "devout and fearing God with all his household, doing many alms for the people and beseeching God continually."«mt:Acts 10:2» G. H. Trever says the name is Roman, that Cornelius was probably an Italian of Roman blood, and that the Roman government mingled 600 free Italian volunteers with the locally recruited auxiliary garrison, with which cohort he was connected as centurion.{iCo} The men sent to Peter described him as "a righteous man and one fearing God, and well spoken of by the whole nation of the Jews."«mt:Acts 10:22»

## The vision and the summons

About the ninth hour of the day Cornelius saw an angel of God coming in to him,«mt:Acts 10:3» who said: "Your prayers and your alms went up as a memorial before God;"«mt:Acts 10:4» "and now send men to Joppa and summon a certain Simon who is called Peter."«mt:Acts 10:5» He sent two household servants and a devout soldier of those in constant attendance on him.«mt:Acts 10:7»«mt:Acts 10:8»

## Peter in his house

When Peter arrived, Cornelius had called together his relatives and close friends, and he fell at Peter's feet and bowed down. Peter raised him up and said, "Stand up; I myself also am a man."«mt:Acts 10:24»«mt:Acts 10:25»«mt:Acts 10:26» Peter told the gathering that it was unlawful for a Jewish man to join himself to one of another tribe, "and yet God showed me that I should call no person common or unclean."«mt:Acts 10:28» He said: "In truth I am grasping that God is not partial,"«mt:Acts 10:34» "but in every nation the one who fears him and works righteousness is welcome to him."«mt:Acts 10:35»

While Peter was still speaking, "the Holy Spirit fell upon all who were hearing the word." The believers from the circumcision who had come with Peter were amazed that the gift had been poured out even on the nations, and Peter ordered those who had received the Spirit to be baptized in the name of Jesus Christ.«mt:Acts 10:44»«mt:Acts 10:45»«mt:Acts 10:48»

## In Jerusalem

When the apostles and brothers in Judea heard that the nations had received the word, those of the circumcision contended with Peter, saying, "You went in to uncircumcised men and ate with them."«mt:Acts 11:1»«mt:Acts 11:2»«mt:Acts 11:3» When they heard these things, they "quieted down and glorified God, saying, “So then, to the nations also God gave the repentance that leads to life.”"«mt:Acts 11:18»

## Interpretations

Trever says Cornelius was certainly not a proselyte of the sanctuary, circumcised and a member of the Jewish communion, and notes that the question whether he was an inferior form of proselyte, later called "proselytes of the gate," is still debated: Ramsay holds that "God-fearing" in Acts always refers to that kind of adherent, while Renan denies that Cornelius was a proselyte at all and calls him a devout Gentile who adopted some Jewish customs. Trever himself regards him as the first-fruits of the Gentiles, and sees in the incident a decision that the church was not to be an appendix to the synagogue.{iCo} He adds that nothing further is known of Cornelius, though one tradition says he founded the church in Caesarea and a legend that he became bishop of Scamandros.{iCo}
"""

ann=f"""**Anna the prophetess** was a very old woman of the tribe of Asher who served in the temple at Jerusalem and spoke of the child Jesus to those waiting for the redemption of Jerusalem.{L2}{iAn}

## In the Gospel of Luke

"And there was a prophetess, Anna, daughter of Phanuel, of the tribe of Asher. She was well advanced in days, having lived with a husband seven years from her virginity,"«mt:Luke 2:36» "and then a widow until eighty-four years — and she never left the temple, serving night and day with fastings and prayers."«mt:Luke 2:37» The passage follows the account of the man in the temple who took the child into his arms,«mt:Luke 2:28» and says that "at that very hour she came up and began to give thanks to God, and to speak about him to all who were waiting for the redemption of Jerusalem."«mt:Luke 2:38»

## Her age and her place

Dwight M. Pratt reads the text as saying she had been a widow 84 years after a short marriage of seven, which would put her considerably over 100. He notes that she is said not to have departed from the temple, which he says some have mistakenly taken to mean permanent residence there, and says that her tribe, Asher, was not among those that returned from the exile but that many of its chief families must have done so.{iAn} He says her early life fell in a period of war and national oppression that created in her, as in the aged man who greeted the child, an intense longing for the redemption promised through the Messiah.{iAn}

## Another Anna

Pratt also lists an Anna who was the wife of Tobit.{iAn}
"""

lys=f"""**Lysanias** was the tetrarch of Abilene, named by Luke among the rulers of the fifteenth year of Tiberius.{L3}{iLy}

## In the Gospel of Luke

Luke dates the coming of the word of God to John by a list of rulers: "In the fifteenth year of the rule of Tiberius Caesar — while Pontius Pilate was governing Judea, and Herod was tetrarch of Galilee, and his brother Philip was tetrarch of the region of Ituraea and Trachonitis, and Lysanias was tetrarch of Abilene."«mt:Luke 3:1» C. M. Kerr says the list fixes the date at about 26 or 28 AD.{iLy}

## The question of the date

Kerr reports that Josephus mentions a Lysanias who ruled over Chalcis and Abilene and was slain by Mark Antony at the instigation of Cleopatra, about 36 BC, and that Luke has been charged with inaccuracy because of it. He says inscriptions support the view that the Lysanias of Luke was probably a descendant of the Lysanias of Josephus.{iLy}
"""

she=f"""**Shealtiel** is named as the father of Zerubbabel, the governor of Judah in the time of Haggai, and an ancestor of Jesus in the genealogies of Matthew and Luke.{H1}{iSl}{jSl}

## In the books of Haggai, Matthew and Luke

The word of Jehovah came by the hand of Haggai "to Zerubbabel son of Shealtiel, governor of Judah."{H1} Jehovah said: "I will take you, Zerubbabel son of Shealtiel, my servant," and "make you like a signet."«mt:Haggai 2:23»

Matthew's genealogy says: "after the deportation to Babylon, Jechoniah fathered Shealtiel, and Shealtiel fathered Zerubbabel."{M1} Luke's list reads, "of Zerubbabel, of Shealtiel, of Neri."«mt:Luke 3:27»

## His family

The International Standard Bible Encyclopedia says Shealtiel is named as the father of Zerubbabel in Ezra, Nehemiah and Haggai, that according to 1 Chronicles he was the oldest son of King Jeconiah, and that in the Masoretic text of 1 Chronicles a brother of his, Pedaiah, is the father of Zerubbabel.{iSl} B. Porten says the name means "I asked of God," that the bearer was either the first or the second son of King Jehoiachin, and that a Babylonian ration tablet of 592 BC lists Jehoiachin and five sons, so Shealtiel may have been born before his father's exile. He adds that Zerubbabel, given a Babylonian name, was his son, or his nephew according to 1 Chronicles, and served as governor of Judah under Darius.{jSl}
"""

ach=f"""**Achshaph** was a Canaanite town in the north whose king joined the coalition against Joshua, and which lay on the border of the tribe of Asher.«mt:Joshua 11:1»«mt:Joshua 19:25»{iAc}{jAc}

## In the book of Joshua

When Jabin king of Hazor heard, "he sent to Jobab king of Madon, and to the king of Shimron, and to the king of Achshaph,"«mt:Joshua 11:1» and to the kings of the north; they camped together at the waters of Merom to fight against Israel.«mt:Joshua 11:1»«mt:Joshua 11:5» The king of Achshaph appears among the kings listed in Joshua 12, a list the International Standard Bible Encyclopedia calls that of conquered kings.«mt:Joshua 12:20»{iAc} In the inheritance of the tribe of Asher, "their border was Helkath, and Hali, and Beten, and Achshaph."«mt:Joshua 19:25»

## The name and the site

The International Standard Bible Encyclopedia gives the name as meaning "sorcery" or "fascination," and says explorers are not agreed on its site.{iAc} Michael Avi-Yonah says the town is usually mentioned together with Acre in Egyptian documents from the Middle and New Kingdoms, among them the El-Amarna letters of the fourteenth century BC and the Papyrus Anastasi of the thirteenth, and that the sources point to the southern part of the Plain of Acre, perhaps to Tell Kisan, 6 miles (10 km) southeast of Acre, or to Khirbet al-Harbaj, east of Haifa.{jAc}
"""
pub([("cornelius","Cornelius the centurion","The Roman officer to whom Peter was sent in Caesarea",cor,[]),
("anna-the-prophetess","Anna the prophetess","The aged prophetess of the tribe of Asher in the temple",ann,[]),
("lysanias","Lysanias (tetrarch of Abilene)","The ruler of Abilene in Luke's list",lys,[]),
("shealtiel","Shealtiel","The father of Zerubbabel",she,[]),
("achshaph","Achshaph","A Canaanite town of the north, on the border of Asher",ach,[])])
