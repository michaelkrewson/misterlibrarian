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
iSh=isb('S/shihor','Shihor','M. G. Kyle'); iSu=isb('S/shur','Shur','C. R. Conder'); iZa=isb('Z/zacchaeus','Zacchaeus','C. M. Kerr'); iPh=isb('P/philemon','Philemon','Charles Smith Lewis'); iSy=isb('S/sychar','Sychar','W. Ewing')

sh=f"""**Shihor** was a stream "before Egypt" that marks the southern limit of the land still unconquered in Joshua's day.«mt:Joshua 13:3»{iSh}

## In the Bible

The unconquered land ran "from the Shihor, which is before Egypt, even to the border of Ekron northward".«mt:Joshua 13:3» Jeremiah asks, "what have you to do with the way to Egypt, to drink the waters of the Nile?"«mt:Jeremiah 2:18» Kyle's article quotes the older English rendering of that verse as "the waters of Sihor".

## Shihor in the reference work

M. G. Kyle, in the International Standard Bible Encyclopedia, says commentators have taken the Shihor of Joshua 13:3 to be the brook of Egypt, now Wady el-Arish, and in Jeremiah 2:18 to be the Nile, and argues that both cannot be right, since one name must mean one stream in both passages. Kyle reports that Naville showed in 1913 that in the northeasternmost province of ancient Egypt there was a fresh-water canal drawn from the Nile called in Egyptian Shi-t-Hor, "the Horus Canal", since lost, though Bedouin of Wady el-Arish still hold a tradition that a branch of the Nile once came there. On this reading it was "before Egypt", as Joshua says, and the first sweet water a traveler from Palestine reached, as Jeremiah's "to drink the waters" implies, and Kyle finds that it also fits 1 Chronicles 13:5 and Isaiah 23:3, where the grain is Egyptian grain brought by way of the Shihor.{iSh}
"""

su=f"""**Shur** was a desert region on the northeast frontier of Egypt, east of the Gulf of Suez, whose name means "wall".«mt:Exodus 15:22»{iSu}

## In the Bible

The angel of Jehovah found Hagar "by the spring on the way to Shur."«mt:Genesis 16:7» Abraham "settled between Kadesh and Shur".«mt:Genesis 20:1» Ishmael's family "settled from Havilah to Shur, which faces Egypt".«mt:Genesis 25:18» After the Red Sea Moses led Israel "out into the wilderness of Shur; and they went three days in the wilderness and found no water."«mt:Exodus 15:22» Saul "struck Amalek from Havilah as you come to Shur, which faces Egypt."«mt:1 Samuel 15:7» David raided the peoples of the land "as you come to Shur, and as far as the land of Egypt."«mt:1 Samuel 27:8»

## Shur in the reference work

C. R. Conder, in the International Standard Bible Encyclopedia, says the word means "wall" and may refer to the mountain wall of the Tih plateau seen from the shore plains, and that these references leave no doubt of its position east of the Red Sea and the Bitter Lakes. Conder reports Brugsch's proposal to equate it with the Egyptian anbu, "wall", a fortification apparently near Kantarah, and the wall that Diodorus says Sesostris drew from Pelusium to Heliopolis. Conder rejects the link, since that line on the borders of Goshen lies much too far west to have anything to do with the desert of Shur east of the Gulf of Suez.{iSu}
"""

za=f"""**Zacchaeus** was a chief tax collector at Jericho, rich and short, who climbed a tree to see Jesus and received him at his house.«mt:Luke 19:2»{iZa}

## In the Bible

Luke writes: "there was a man named Zacchaeus. He was a chief tax collector, and he was rich."«mt:Luke 19:2» He "was trying to see who Jesus was, and could not because of the crowd, for he was small in stature."«mt:Luke 19:3» So "he ran on ahead and climbed up into a sycamore-fig tree to see him".«mt:Luke 19:4» Jesus looked up and said, "Zacchaeus, hurry and come down, for I must stay at your house today."«mt:Luke 19:5» The crowd began to grumble, saying that "He has gone in to lodge with a sinful man."«mt:Luke 19:7» Zacchaeus answered, "half of my possessions I am giving to the poor, and if I have defrauded anyone of anything, I am paying back four times as much."«mt:Luke 19:8» Jesus said, "For the Son of Man came to seek out and save the lost."«mt:Luke 19:10»

## Zacchaeus in the reference work

C. M. Kerr, in the International Standard Bible Encyclopedia, takes the name as from the Hebrew zakkay, "pure", and says the chief publican, or overseer among the tax-gatherers, had added opportunity for gain by farming the taxes. Kerr draws from the incident that a man regarded as a sinner and renegade was chosen as the Lord's host, and reads the vow of restitution as showing a completed change. Kerr lists three others of the name: an officer of Judas Maccabeus (2 Maccabees 10:19), a companion of Peter in the Clementine Homilies appointed bishop of Caesarea, and the teacher of the boy Jesus in the Gospel of the Childhood.{iZa}
"""

ph=f"""**Philemon** was a Christian of Colossae to whom Paul wrote the short letter that bears his name, asking him to take back his slave Onesimus.{P("Philemon",1)}{iPh}

## In the Bible

Paul addresses the letter "to Philemon our beloved fellow worker"{P("Philemon",1)} and "to Apphia the sister, and to Archippus our fellow soldier, and to the congregation in your house".{P("Philemon",1)} He tells Philemon that he "had much joy and comfort from your love, because the hearts of the holy ones have been refreshed through you, brother."{P("Philemon",1)} He appeals "for my child, whom I begot in my chains, Onesimus",{P("Philemon",1)} asks that Philemon receive him "no longer as a slave but more than a slave, a beloved brother",{P("Philemon",1)} and adds, "I will repay it — not to say to you that you owe me your very self besides."{P("Philemon",1)} To the Colossians Paul writes that Archippus is to be told, "See to the service you received in the Lord, that you fulfill it."«mt:Colossians 4:17»

## Philemon in the reference work

Charles Smith Lewis, in the International Standard Bible Encyclopedia, takes Philemon to be one of Paul's converts, perhaps at Ephesus, a man of some means known for hospitality and of importance in the Colossian church, whose house was a meeting place for a group of the Colossian Christians rather than the whole. Lewis says Philemon's wife was Apphia and that Archippus was no doubt Philemon's son, and that Paul's close relation with Philemon lets Paul press for forgiveness of the slave Onesimus for stealing and running away. Lewis reports the tradition that Philemon became bishop of Colossae and, with his wife, son and Onesimus, was martyred by stoning under Nero, but calls that evidence unsatisfactory and says the only sure information is in the letter itself.{iPh}
"""

sy=f"""**Sychar** was a town of Samaria near Jacob's spring, where Jesus stopped on his way through Samaria and spoke with a woman.«mt:John 4:5»{iSy}

## In the Bible

John writes that Jesus "comes to a town of Samaria called Sychar, near the plot of ground that Jacob gave to his son Joseph."«mt:John 4:5» "And Jacob's spring was there."«mt:John 4:6» The woman asks, "Sir, give me this water, so that I may not thirst or come here to draw."«mt:John 4:15»

## Sychar in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the name is mentioned only once, and that Jerome thought it a scribal error for Sychem. Ewing holds that the text is correct, that suggestions of a contemptuous nickname for Shechem or a change of letter may be set aside, and that the evidence for a distinct place east of Shechem is overwhelming, as G. A. Smith marshals it. Ewing notes that many have sought it at the village of Askar on the lower slope of Ebal, but that the copious spring there would have made the woman's trip to Jacob's well unnecessary, and that Macalister found the village no older than Arab times. Ewing reports that Macalister found at the mound Telul Balata, about a quarter mile from Jacob's well and just west of Joseph's tomb, occupation from the Hebrew monarchy to Christ's time, so that Sychar may perhaps be located there, with the name migrating to Askar later.{iSy}
"""
pub([("shihor","Shihor","Stream before Egypt",sh,[]),("shur","Shur","Desert on Egypt's frontier",su,[]),("zacchaeus","Zacchaeus","Chief tax collector of Jericho",za,[]),("philemon","Philemon","Colossian Christian and Paul's correspondent",ph,[]),("sychar","Sychar","Samaritan town by Jacob's spring",sy,[])])
