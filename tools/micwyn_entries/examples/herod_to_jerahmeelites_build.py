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
iHe=isb('H/herod','Herod','H. E. Dosker'); iMi=isb('M/michael','Michael','J. A. Lees'); iJo=isb('J/joshua-%283%29','Joshua (3)','D. F. Roberts'); iEp=isb('E/ephah-%281%29','Ephah (1)','C. B. Williams'); iJe=isb('J/jerahmeel-jerahmeelites','Jerahmeel; Jerahmeelites','D. F. Roberts')
jHe=ej('herod-i','Herod I','S. Applebaum'); nMi=cite('New Catholic Encyclopedia, "Michael, Archangel" (T. L. Fallon)',EJ+'michael-archangel')
M2=P("Matthew",2); Hg1=P("Haggai",1); Jd=P("Jude",1); S27=P("1 Samuel",27); Lk1=P("Luke",1)

her=f"""**Herod the Great** was the king of Judea at the time of Jesus' birth, an Idumean who ruled as king from 37 BC and rebuilt the Temple at Jerusalem.{M2}{jHe}{iHe}

## In the Gospels

Luke places the priest Zechariah "in the days of Herod, king of Judea."{Lk1} Matthew says that "when Jesus had been born in Bethlehem of Judea in the days of Herod the king," magi from the east arrived in Jerusalem asking: "Where is the one born king of the Jews?"«mt:Matthew 2:1»«mt:Matthew 2:2» "But when Herod the king heard it he was shaken, and all Jerusalem with him;"«mt:Matthew 2:3» "and gathering together all the chief priests and the scribes of the people, he inquired of them where the Christ was to be born."«mt:Matthew 2:4» He secretly called the magi and ascertained the time of the star, and told them: "Go and search out exactly concerning the child; and when you find him, report to me, so that I too may come and bow down before him."«mt:Matthew 2:7»«mt:Matthew 2:8» Warned in a dream, the magi withdrew by another road.«mt:Matthew 2:12»

An angel told Joseph: "Rise, take the child and his mother and flee to Egypt, and stay there until I tell you; for Herod is about to seek the child, to destroy him."«mt:Matthew 2:13» Joseph took them by night and stayed in Egypt "until the death of Herod."«mt:Matthew 2:14»«mt:Matthew 2:15» "Then Herod, seeing that he had been outwitted by the magi, was greatly enraged, and he sent and killed all the boys in Bethlehem and in all its districts, from two years old and under, according to the time he had ascertained exactly from the magi."«mt:Matthew 2:16» When Herod had died, an angel told Joseph in Egypt to return to the land of Israel; hearing that Archelaus was reigning over Judea in place of his father Herod, Joseph withdrew into the district of Galilee.«mt:Matthew 2:19»«mt:Matthew 2:20»«mt:Matthew 2:21»«mt:Matthew 2:22»

## Rise to power

S. Applebaum says Herod, born about 73 BC, was the second son of the Idumean Antipater, was appointed governor of Galilee in 47 BC, and was named tetrarch of Judea by Mark Antony in 41 BC. Applebaum says that the senate, on the advice of Antony and Octavian, proclaimed him king of Judea, and that Jerusalem fell to Herod and the Romans in 37 BC after a five-month siege.{jHe} H. E. Dosker says Herod obtained the crown of Judea through the favor of Antony and Augustus and took Jerusalem by storm, both in 37 BC, and that Herod rid his dominion of freebooters and won favor by raising tribute for Rome.{iHe}

Applebaum says that when Antony was defeated at Actium Herod abandoned his old friend and won the favor of the victor, who returned to him the regions Antony had given to Cleopatra; and that Augustus later added territories in northern Transjordan.{jHe}

## The dynastic murders

Applebaum records that Herod put to death 45 members of the Sanhedrin who supported the Hasmoneans, had the young high priest Aristobulus drowned in 36 BC, executed the aged Hyrcanus, and put his wife Mariamne to death in 29 BC (Dosker gives 28 BC). Applebaum says that in 7 BC Herod had Mariamne's two sons, Alexander and Aristobulus, put to death after a trial, and that Herod's son Antipater was condemned, with the sentence carried out five days before Herod's own death; Applebaum reports that Augustus is said to have remarked that it was better to be Herod's pig than his son.{jHe} Dosker likewise names the executions of Mariamne, her mother Alexandra and her sons, and of Antipater.{iHe}

## Building

Dosker says Herod's greatest talent was his architectural taste and ability. Dosker says Herod rebuilt the Temple of Zerubbabel, rebuilt Strato's Tower as Caesarea with a harbor made by a mole far out into the sea, rebuilt Samaria as Sebaste, and built three great towers at Jerusalem, as well as a theater and an amphitheater.{iHe} Applebaum says about 10,000 commoners and 1,000 priests worked nine years on the Temple, and that "Herod's building" is the Temple described in the Mishnah and Josephus. Applebaum lists Sebaste, Caesarea, Antipatris, Phasaelis, the Antonia in Jerusalem, Machaerus, Herodium and Masada among his works, and says he gave aid to gymnasiums in Greece and helped finance the Olympic games.{jHe}

## Judgments

Dosker calls him a man of talent and statecraft, and also of cruelty, suspicion and brute lust, who "bathed his own house and his own people in blood," and quotes Josephus's epitaph describing "a man he was of great barbarity toward all men equally."{iHe} Applebaum calls him a courageous soldier, an efficient administrator and a talented diplomat, a man of unlimited ambition who ruled with cruelty intensified by suspicion and jealousy; Applebaum says the Jews regarded him as the destroyer of their traditional institutions and the murderer of their kings and leaders. Applebaum adds that, according to Jewish law, Herod was a full Jew, being the grandson of an Edomite proselyte, though not qualified to reign, and that the Talmud calls him "a slave of the Hasmonean dynasty."{jHe}

## His death and successors

Applebaum says Herod died in 4 BC of apparently cardio-renal failure, having been ill from about 7 BC, and that his will divided the kingdom among Archelaus, Herod Antipas and Philip.{jHe} Dosker says the dying king ordered the execution of his son Antipater and the killing of nobles confined in the hippodrome.{iHe}
"""

mic=f"""**Michael** is the name of the archangel who appears in Daniel as the great prince of Israel, in Jude as disputing with the devil over the body of Moses, and in Revelation as leading the war in heaven.{Jd}{iMi}{nMi}

## In Daniel

The one speaking to Daniel says that the prince of the kingdom of Persia stood opposite him twenty-one days, "and there, Michael, one of the chief princes, came to help me."«mt:Daniel 10:13» The speaker says: "there is not one who holds strongly with me against these, except Michael your prince."«mt:Daniel 10:21» And: "at that time Michael shall stand up, the great prince who stands over the sons of your people; and there shall be a time of distress such as has never been since there was a nation until that time."«mt:Daniel 12:1»

## In Jude and Revelation

"But Michael the archangel, when he disputed with the devil and argued about the body of Moses, did not dare bring a blasphemous judgment, but said," "May Jehovah rebuke you."{Jd} "And war broke out in heaven: Michael and his angels waging war against the dragon."«mt:Revelation 12:7» The dragon "did not prevail," and the great dragon, "the ancient serpent, the one called Devil and Satan," was thrown down to the earth, and his angels with him.«mt:Revelation 12:8»«mt:Revelation 12:9»

## Michael in the reference works

J. A. Lees says that in the Old Testament Michael is mentioned by name only in Daniel, where he appears as the heavenly patron and champion of Israel, and that in the uncanonical apocalyptic writings he is the first of four presences that stand before God. Lees reports that the passage in Jude is, according to most modern authorities, derived from the apocryphal Assumption of Moses, and that earlier Protestant scholars usually identified Michael with the preincarnate Christ.{iMi}

T. L. Fallon says the name means "who is like God?", that the background of Daniel's vision is the Seleucid period, and that Michael is presented as the angel protector of Israel. In the Christian cult, Fallon says, Michael was venerated in the East as having care of the sick and in the West as head of the heavenly armies and patron of soldiers, with churches dedicated to him from as early as the fourth century; the Roman feast was September 29, and the Eastern feast of the Archangels is November 8.{nMi}

## Other men named Michael

Lees lists ten other men of the name, among them the father of the Asherite spy Sethur, two Gadites, and a son of King Jehoshaphat.{iMi}
"""

jos=f"""**Joshua son of Jehozadak** was the high priest at Jerusalem after the return from exile, named with Zerubbabel in Haggai and shown in Zechariah's vision in filthy garments before the angel of Jehovah.{Hg1}{iJo}

## In Haggai

The word of Jehovah came by the hand of Haggai "to Zerubbabel son of Shealtiel, governor of Judah, and to Joshua son of Jehozadak, the high priest."{Hg1} "Then Zerubbabel son of Shealtiel and Joshua son of Jehozadak, the high priest, and all the remnant of the people, obeyed the voice of Jehovah their God," and Jehovah stirred up the spirit of Zerubbabel, of Joshua and of the remnant, "and they came and did work on the house of Jehovah of armies."{Hg1} A later message says: "be strong, Joshua son of Jehozadak, the high priest, and be strong, all you people of the land."«mt:Haggai 2:4»

## The vision of Zechariah 3

"Then he showed me Joshua the high priest standing before the angel of Jehovah, and the Accuser standing at his right hand to accuse him."«mt:Zechariah 3:1» Jehovah said: "Jehovah rebuke you, Accuser!"«mt:Zechariah 3:2» Joshua, "dressed in filthy garments," was told: "See — I have caused your iniquity to pass from you, and I will clothe you with fine robes."«mt:Zechariah 3:3»«mt:Zechariah 3:4» They put a clean turban on his head.«mt:Zechariah 3:5» The angel "solemnly charged Joshua,"«mt:Zechariah 3:6» saying: "If you walk in my ways and keep my charge, you also will govern my house and also keep my courts, and I will give you free access among these who stand here."«mt:Zechariah 3:7» "Hear now, Joshua the high priest, you and your companions sitting before you — for they are men who are a sign — for look, I am bringing my servant, Sprout."«mt:Zechariah 3:8»

## The crown

Jehovah told Zechariah to take from the exiles who had come from Babylon,«mt:Zechariah 6:10» "Take silver and gold, and make crowns, and set them on the head of Joshua son of Jehozadak, the high priest."«mt:Zechariah 6:11» He was to say that a man whose name is Sprout would build the temple of Jehovah,«mt:Zechariah 6:12» "and he will be a priest on his throne, and a counsel of peace will be between the two of them."«mt:Zechariah 6:13»

## Joshua in the reference works

D. F. Roberts says Joshua's father was among the captives at the fall of Jerusalem in 586 BC and his grandfather Seraiah was put to death at Riblah, that he is called Jeshua in Ezra and Nehemiah and appears there with Zerubbabel at the head of the returned exiles, building an altar and laying the foundation of the temple.{iJo}

On Zechariah 3 Roberts sets out several interpretations: a contest between the civil and religious powers represented by Zerubbabel and Joshua, a trial of Joshua for the offenses of his predecessors, and a vision in which Satan, held responsible for the community's ills, is silenced; Roberts finds it difficult to decide which, if any, is correct. On Zechariah 6 he says commentators hold that the text has been altered and that the crowning was of Zerubbabel, the Branch of Davidic descent, and that what became of Zerubbabel after this is not known.{iJo}
"""

eph=f"""**Ephah** was a son of Midian, named in Genesis and again in Isaiah.«mt:Genesis 25:4»«mt:Isaiah 60:6»{iEp}

## In Genesis and Isaiah

Abraham took another wife, Keturah, who bore him Midian among others.«mt:Genesis 25:1»«mt:Genesis 25:2» "And the sons of Midian: Ephah, Epher, Hanoch, Abida, and Eldaah. All these were the sons of Keturah."«mt:Genesis 25:4» Isaiah 60 says: "A multitude of camels will cover you, young camels of Midian and Ephah; all from Sheba will come; gold and frankincense they will carry, and the praises of Jehovah they will proclaim."«mt:Isaiah 60:6»

## Ephah in the reference works

C. B. Williams says that, according to Delitzsch, Schrader and Hommel, Ephah is an abbreviation of Ayappa, the name of the Kha-yappa Arabs of the time of Tiglath-pileser III and Sargon.{iEp}

## Others named Ephah

Williams lists two more bearers of the name: a concubine of Caleb, and a son of Jahdai, a descendant of Judah.{iEp}
"""

jer=f"""**The Jerahmeelites** are a people whose Negev David named in his reports to Achish, a tribal name in the books of Samuel.{S27}{iJe}

## In the books of Samuel

David told Achish, when asked where he had raided: "Against the Negev of Judah, and against the Negev of the Jerahmeelite, and toward the Negev of the Kenite."«mt:1 Samuel 27:10» David sent some of the spoil to the elders of Judah,«mt:1 Samuel 30:26» and to others, among them "those in the cities of the Jerahmeelite."«mt:1 Samuel 30:29»

## Jerahmeel in the reference works

D. F. Roberts says that in Chronicles Jerahmeel is the son of Hezron, the son of Perez, the son of Judah by Tamar, and that the Jerahmeelites is a tribal name probably in use before the personal name; Roberts cites the south of the Jerahmeelites in 1 Samuel 27:10 and their cities in 1 Samuel 30:29.{iJe}

## Other men named Jerahmeel

Roberts lists a Merarite Levite and a king's son sent by Jehoiakim to arrest Jeremiah and Baruch, called "the king's son" in the Revised Version.{iJe}
"""
pub([("herod-the-great","Herod the Great","The Idumean king of Judea at the time of Jesus' birth",her,[]),
("michael-archangel","Michael (archangel)","The archangel of Daniel, Jude and Revelation",mic,[]),
("joshua-highpriest","Joshua son of Jehozadak","The high priest of Haggai and Zechariah",jos,[]),
("ephah","Ephah (son of Midian)","The son of Midian named in Genesis and Isaiah",eph,[]),
("jerahmeelites","Jerahmeelites","A tribal name of the Negev in the books of Samuel",jer,[])])
