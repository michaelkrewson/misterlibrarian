# -*- coding: utf-8 -*-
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
iRe=isb('R/rephaim-vale-of','Rephaim, Vale of','W. Ewing')
iSi=isb('S/simon-magus','Simon Magus','John Rutherfurd')
iDo=isb('D/dorcas','Dorcas','S. F. Hunter')
iAn=isb('A/antiochus-iv-antiochus-epiphanes','Antiochus IV; Antiochus Epiphanes','J. E. Harry')
iAb=isb('A/abomination-of-desolation','Abomination of Desolation','Frank E. Hirsch')
iOb=isb('O/obadiah','Obadiah','John Richard Sampey')

re_=f"""**The Valley of Rephaim** was a fertile valley on the southwest side of Jerusalem, on the border of Judah, where the Philistines twice spread out against David.«mt:Joshua 15:8»«mt:2 Samuel 5:18»{iRe}

## In the Bible

The border of Judah climbed to the top of the mountain facing the Valley of Hinnom, "which is at the northern end of the Valley of Rephaim".«mt:Joshua 15:8» "And the Philistines came, and spread out in the valley of Rephaim."«mt:2 Samuel 5:18» "And once more the Philistines went up, and spread out in the valley of Rephaim."«mt:2 Samuel 5:22»

## The Valley of Rephaim in the reference work

The International Standard Bible Encyclopedia article by Ewing calls it a fertile vale to the southwest of Jerusalem, on the border between Judah and Benjamin, and notes that the King James Version calls it the valley of the giants.{iRe} Ewing says Josephus places it between Jerusalem and Bethlehem, identifies it with the modern el-Biqa, which falls away southwest from the lip of the valley of Hinnom, and suggests that the ancient name may have covered a wider area, perhaps almost all the land between the two towns.{iRe}
"""

si=f"""**Simon Magus** was a man of Samaria who practiced magic, believed Philip's preaching, and tried to buy from the apostles the power to give the Holy Spirit.«mt:Acts 8:9»«mt:Acts 8:18»{iSi}

## In the Bible

Simon had been "practicing magic and amazing the nation of Samaria, saying that he himself was someone great".«mt:Acts 8:9» People said, "This man is the Power of God that is called Great."«mt:Acts 8:10» Seeing that the Spirit was given through the apostles' hands, he "offered them money".«mt:Acts 8:18» Peter told him to perish with his money, "because you thought to acquire the gift of God through money!"«mt:Acts 8:20» Simon asked, "Make petition for me to the Lord, so that nothing of what you have said may come upon me."«mt:Acts 8:24»

## Simon Magus in the reference work

The International Standard Bible Encyclopedia article by Rutherfurd says the title Magus does not appear in the New Testament but is rightly used for him, and takes Simon's belief to have been wondering amazement at the signs rather than repentance.{iSi} It notes that the word simony, for buying or selling a spiritual office, comes from his name.{iSi}

Early Christian writers have much more to say. Justin Martyr, a Samaritan himself, says Simon came from the village of Gitton and was worshiped as a god at Rome in the time of Claudius, with a statue on an island in the Tiber.{iSi} Rutherfurd points to an inscribed stone found there in 1574, dedicated to the Sabine god Semo Sancus, as the likely source of Justin's mistake, and calls many of the other stories legend.{iSi}
"""

ta_=f"""**Tabitha**, called Dorcas in Greek, was a disciple at Joppa, full of good works, whom Peter raised from death.«mt:Acts 9:36»{iDo}

## In the Bible

In Joppa there was "a certain woman disciple named Tabitha, which, translated, is called Dorcas".«mt:Acts 9:36» She fell sick and died,«mt:Acts 9:37» and when Peter arrived the widows stood by him "weeping and showing the tunics and garments that Dorcas used to make".«mt:Acts 9:39» Peter prayed and said, "Tabitha, rise", and she opened her eyes and sat up.«mt:Acts 9:40» It became known throughout Joppa, "and many believed on the Lord".«mt:Acts 9:42»

## Tabitha in the reference work

The International Standard Bible Encyclopedia article on Dorcas, by Hunter, says Dorcas is the Greek for the Aramaic Tabitha and means a gazelle.{iDo} Hunter notes that Luke's word for a woman disciple occurs nowhere else in the New Testament, that she seems to have had means and been a leader among the Christians of Joppa, and that she made garments for the poor with her own hands.{iDo} Hunter adds that the many Dorcas societies of the church keep her memory, as does a school for poor girls in Jaffa.{iDo}
"""

an=f"""**Antiochus IV Epiphanes** was the Seleucid king of Syria whose attack on the Jewish worship led to the revolt of the Maccabees.{iAn}

## In the Bible

Daniel does not name him. The book speaks of "a contemptible man" who will "seize the kingdom by smooth intrigues",«mt:Daniel 11:21» and of forces that "profane the sanctuary", remove the daily offering and "set up the abomination that desolates".«mt:Daniel 11:31» The International Standard Bible Encyclopedia article on the abomination of desolation, by Hirsch, takes it that the pagan altar built at Antiochus's order on the altar of burnt offering in December 168 BC was evidently what the phrase refers to.{iAb}

## Antiochus in the reference work

The International Standard Bible Encyclopedia article by Harry says Antiochus was a son of Antiochus III, lived at Rome as a hostage in boyhood, and became king after his brother Seleucus IV was murdered by Heliodorus.{iAn} He was drawn into a quarrel over the high priesthood in Jerusalem, in which Onias was driven out and Jason put in his place.{iAn}

Harry records war with Egypt, from which the Roman ambassador Popilius Laenas forced the king to withdraw, and a return to Jerusalem in which many thousands were killed and the temple treasures taken.{iAn} By forbidding Jewish worship and introducing that of the Olympian Zeus, Harry says, the king brought on the Maccabean revolt, which the king fought without success from 167 to 164 BC, and died in the eastern provinces after failing in an attack on a temple of the sun in Elymais.{iAn} The king's title Epiphanes means illustrious.{iAn}
"""

ob=f"""**Obadiah** was the steward over Ahab's household who feared Jehovah and hid a hundred prophets from Jezebel.«mt:1 Kings 18:3»«mt:1 Kings 18:4»{iOb}

## In the Bible

"And Ahab called Obadiah, who was over the household. And Obadiah feared Jehovah greatly".«mt:1 Kings 18:3» When Jezebel cut off the prophets, he "took a hundred prophets and hid them, fifty men in a cave, and sustained them with bread and water".«mt:1 Kings 18:4» Meeting Elijah on the road, he fell on his face,«mt:1 Kings 18:7» and feared that if he told Ahab and Elijah then vanished, the king would kill him.«mt:1 Kings 18:12» Yet "Obadiah went to meet Ahab and told him".«mt:1 Kings 18:16»

## Obadiah in the reference work

The International Standard Bible Encyclopedia article by Sampey says the name means servant of Jehovah, calls the steward Ahab's prime minister, and says he met Elijah on the prophet's return from Zarephath and carried the news to the king.{iOb} Sampey lists him first among some thirteen men of the name, the prophet Obadiah being a separate entry, and notes that the name was common from David's day to the close of the Old Testament.{iOb} Sampey adds that an ancient Hebrew seal names an Obadiah as a servant of the king.{iOb}
"""
pub([("valley-of-rephaim","Valley of Rephaim","The valley at Jerusalem where David fought the Philistines",re_,[]),("simon-magus","Simon Magus","The magician of Samaria who offered money for the Spirit",si,[]),("tabitha","Tabitha (Dorcas)","The disciple of Joppa whom Peter raised",ta_,[]),("antiochus-iv","Antiochus IV Epiphanes","The Seleucid king who provoked the Maccabean revolt",an,[]),("obadiah-steward","Obadiah (steward of Ahab)","The palace steward who hid the prophets",ob,[])])
