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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)

iBg=isb('G/gate-the-beautiful','Gate, the Beautiful','W. Shaw Caldecott')
bg=f"""**The Beautiful Gate** was a gate of the temple in Jerusalem, named in the New Testament as the place where Peter and John healed a man who had been lame from birth.«mt:Acts 3:2»{iBg}

## In Acts

The man was carried every day to the gate to ask alms of those entering the temple.«mt:Acts 3:2» Seeing Peter and John about to go in, he asked them for something,«mt:Acts 3:3» and Peter told him to rise and walk in the name of Jesus Christ.«mt:Acts 3:6» He leaped up and entered the temple with them,«mt:Acts 3:8» and the people recognized him as "the one who used to sit for alms at the Beautiful Gate of the temple".«mt:Acts 3:10»

## Which gate

W. Shaw Caldecott writes that there is little dispute in identifying it with the splendid gate of Nicanor mentioned in the Mishnah, which Josephus calls the Corinthian Gate.{iBg} Opinion is divided over where that gate stood: at the eastern entrance to the court of the women, which most favored, or at the top of fifteen steps between that court and the court of the men.{iBg}

It was named Nicanor after an Alexandrian Jew who made it or paid for it, and an ossuary found on the Mount of Olives bears a Greek inscription naming *Nicanor the Alexandrian, who made the doors*.{iBg} The name Corinthian refers to its costly Corinthian bronze.{iBg} Josephus says that it was larger than the other gates, fifty cubits high, and so heavy that twenty men were needed to move it.{iBg}
"""

iPo=isb('P/porch-portico-solomons','Porch, Portico, Solomon\'s','W. Shaw Caldecott')
po=f"""**Solomon's Portico** (Solomon's Porch) was a covered colonnade in Herod's temple in Jerusalem, running along the eastern side of the Court of the Gentiles.{iPo}

## The structure

A portico is a roofed walk carried on columns. This one had a double row of columns, while the Royal Portico on the south side had four.{iPo} Its name preserved a traditional connection with Solomon, although it belonged to the temple as Herod rebuilt it.{iPo}

## In the New Testament

The portico is mentioned three times.{iPo} At the winter Feast of Dedication, "Jesus was walking in the temple, in Solomon's Colonnade".«mt:John 10:22»«mt:John 10:23» After the lame man was healed at the Beautiful Gate, the people ran to Peter and John "at the portico called Solomon's".«mt:Acts 3:11» Later the apostles worked signs among the people, and the believers were "all with one accord in Solomon's Portico".«mt:Acts 5:12»
"""

iTa=isb('T/temple-a1','Temple, A1','W. Shaw Caldecott and James Orr')
fo=f"""**The House of the Forest of Lebanon** was a great hall that Solomon built among the royal buildings in Jerusalem, apparently named for its many pillars of cedar.«mt:1 Kings 7:2»{iTa}

## The building

The first book of Kings gives its size as a hundred cubits long, fifty wide and thirty high, on four rows of cedar pillars with cedar beams.«mt:1 Kings 7:2» It was paneled with cedar above, and had window frames in three rows facing one another and squared doorways.«mt:1 Kings 7:3»«mt:1 Kings 7:4»«mt:1 Kings 7:5» For comparison, the house built for Jehovah was sixty cubits long, twenty wide and thirty high.«mt:1 Kings 6:2»

## Its use

Solomon placed in the hall the two hundred large shields and three hundred other shields that he made of beaten precious metal,«mt:1 Kings 10:16»«mt:1 Kings 10:17» and the vessels of the hall were of the same costly kind as the king's drinking cups.«mt:1 Kings 10:21» The International Standard Bible Encyclopedia says that it was used partly as an armory.{iTa}

## Uncertainties

The same work calls the whole construction obscure and doubtful, saying that the few details given have baffled commentators.{iTa} It is disputed, for example, whether the count of forty-five, fifteen to a row, refers to the pillars or to side chambers; if it refers to the pillars, the Greek translation's reading of three rows instead of four is preferable.{iTa}
"""

iVs=isb('S/salt-valley-of','Salt, Valley of','E. W. G. Masterman')
vs=f"""**The Valley of Salt** was the scene of victories over Edom in the reigns of David and, later, of Amaziah.{iVs}

## In the Bible

David "made a name when he returned from striking Aram in the Valley of Salt — eighteen thousand".«mt:2 Samuel 8:13» The parallel in Chronicles names Edom, and credits the victory to Abishai (1 Chronicles 18:12).{iVs} The heading of Psalm 60 says that Joab "struck Edom in the Valley of Salt — twelve thousand".«mt:Psalms 60:1» Amaziah king of Judah later defeated the same people there (2 Kings 14:7; 2 Chronicles 25:11).{iVs}

## Location

It is tempting to place the valley in the salty marsh that stretches south from the Dead Sea, but the International Standard Bible Encyclopedia points out that the ground there is so soft that a battle would be almost impossible, and that it was probably under water in earlier times.{iVs} The article thinks it far more natural to identify it with the Wadi el-Milh, one of three valleys that meet at Beersheba and together form a natural frontier.{iVs}
"""

iAn=isb('A/angels-of-the-seven-churches','Angels of the Seven Churches','E. J. Banks'); iAs=isb('A/asia','Asia','E. J. Banks')
sc=f"""**The Seven Churches of Asia** are the seven congregations to which the book of Revelation is addressed: those of Ephesus, Smyrna, Pergamum, Thyatira, Sardis, Philadelphia and Laodicea.{P("Revelation",1)}

## The setting

John greets "the seven congregations in Asia" and is told to write what he sees in a scroll and send it to them, naming the seven cities.{P("Revelation",1)} Asia here is the Roman province in western Asia Minor, and the history of that province is largely the history of its important cities, these among them.{iAs}

## The lampstands and the angels

In his vision John sees seven stars and seven golden lampstands, and is told that "the seven stars are angels of the seven congregations, and the seven lampstands are seven congregations".{P("Revelation",1)} A letter follows for each church.{P("Revelation",2)}{P("Revelation",3)}

Who the angels are has been variously understood. E. J. Banks notes that the word *angel* can mean a superhuman guardian or, in some passages, a human being.{iAn} Banks suggests that, the letters being figurative, the angels may be too, and may stand for the bishops who presided over the churches or be personifications of the churches themselves.{iAn}
"""

pub([("beautiful-gate","The Beautiful Gate","The temple gate where Peter and John healed a lame man",bg,[]),
("solomons-portico","Solomon's Portico","The eastern colonnade of Herod's temple",po,[]),
("house-of-the-forest-of-lebanon","The House of the Forest of Lebanon","Solomon's great hall of cedar pillars",fo,[]),
("valley-of-salt","The Valley of Salt","The scene of victories over Edom",vs,[]),
("seven-churches","The Seven Churches of Asia","The congregations addressed in Revelation",sc,[])])
