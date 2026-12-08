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

ejU=cite('Encyclopaedia Judaica (2007), "Uzziah" (B. Oded)',EJ+'uzziah')
uzz=f"""**Uzziah**, also called Azariah, was king of Judah for 52 years in the eighth century BCE, the son of Amaziah and father of Jotham. The Encyclopaedia Judaica dates his reign to about 785–734 BCE.{ejU}

[[picture 1]]

## A strong reign

He came to the throne at sixteen, after his father was murdered by conspirators. He recovered Elath on the Red Sea, built forts and towers in the Arabah and the Negev, fought the Philistines, fortified Jerusalem and reorganised the army.{ejU} The sources, Chronicles above all, make his reign one of Judah's golden ages.{ejU}

## The incense and the skin disease

According to Chronicles, he entered the Temple to burn incense, which the priests declared to be their right alone, and was struck with a skin disease. He lived apart from then on, and Jotham governed for him. The disease, traditionally called leprosy, was probably not what is now known by that name.{ejU}

## The earthquake

Amos dates his prophecy to Uzziah's days, "two years before the earthquake."{P('Amos',1)} The historian Josephus joins that quake to the scene in the Temple. Some scholars accept both the disease and the earthquake as history but regard the link between them as legend.{ejU}

[[picture 2]]

## Death and burial

Isaiah dates his great vision to "the year that King Uzziah died."«mt:Isaiah 6:1» A burial inscription of the Second Temple period, found on the Mount of Olives, says that the bones of Uzziah were brought there and that the place is not to be opened.{ejU}
"""
ejH=cite('Encyclopaedia Judaica (2007), "Hazael" (T. S. Frymer and S. D. Sperling)',EJ+'hazael')
haz=f"""**Hazael** was king of Aram, ruling from Damascus from about 842 to 798 BCE, and the ruler under whom Aram reached its widest control and Israel its greatest weakness.{ejH}

[[picture 1]]

## Rise

In the books of Kings, Jehovah tells Elijah to anoint him king over Aram.«mt:1 Kings 19:15» Later his sick master Ben-hadad sends him to ask Elisha whether he will recover. Elisha weeps, foreseeing what Hazael will do to Israel, and tells him that he will be king.«mt:2 Kings 8:8»«mt:2 Kings 8:11»«mt:2 Kings 8:12»«mt:2 Kings 8:13» The next day a wet cloth is spread over the king's face, he dies, and Hazael reigns in his place.«mt:2 Kings 8:15»

The wording has usually been understood to mean that Hazael smothered him, though some interpreters have read it otherwise.{ejH} An Assyrian inscription calls him the "son of a nobody," though the Encyclopaedia Judaica notes that this and the biblical picture of him as a royal servant may both be enemy propaganda.{ejH}

## War with Assyria

In 841 he stood alone against Shalmaneser III and held out in Damascus under siege while his neighbours submitted. A second Assyrian attempt also failed.{ejH}

[[picture 2]]

## Master of the south

He then took Israel's lands east of the Jordan, overran the country as far as Gath, and left Jerusalem only on payment of a heavy tribute.{ejH} Amos threatens fire against "the house of Hazael" for what Damascus did to Gilead.{P('Amos',1)}

## Remains

An ivory inscribed as belonging to "our Lord Hazael" was found at Arslan Tash. He is most likely the Aramean king who claimed victory over "the house of David" in the Tel Dan inscription.{ejH}
"""
nceP=cite('New Catholic Encyclopedia, "Philip, Apostle, St." (C. H. Pickar)',EJ+'philip-apostle-st')
phi=f"""**Philip** was one of the twelve apostles of Jesus, a man of Bethsaida in Galilee. Outside the Gospel of John he is little more than a name in the lists of the Twelve.{nceP}

[[picture 1]]

## Call

Jesus found him and said, "Follow me." Philip in turn found Nathanael, and met his doubt that anything good could come from Nazareth with "Come and see."{P('John',1)}

## The loaves

Before feeding the crowd, Jesus asked Philip where bread could be bought, to test him. Philip reckoned that two hundred denarii would not buy enough for each to have a little.«mt:John 6:5»«mt:John 6:6»«mt:John 6:7»

## The Greeks

Some Greeks who had come to the feast approached him, wishing to see Jesus. He told Andrew, and the two told Jesus.«mt:John 12:20»«mt:John 12:21»«mt:John 12:22»

## "Show us the Father"

At the last supper Philip said, "Lord, show us the Father, and that is enough for us." Jesus answered, "Whoever has seen me has seen the Father."«mt:John 14:8»«mt:John 14:9»{nceP}

[[picture 2]]

## Another Philip

Some early writers confused him with Philip the deacon, one of the seven chosen to serve in Jerusalem, who is a different man.«mt:Acts 6:5»{nceP} A Gnostic gospel was also circulated under his name.{nceP}

## About the sources

The reference work cited here is Catholic.
"""
ceB=cite('The Catholic Encyclopedia (1907), "Bethany" (A. E. Breen)',NA+'02531a.htm')
ceL=cite('The Catholic Encyclopedia (1910), "Lazarus" (W. Drum)',NA+'09096a.htm')
sim=f"""**Simon the leper** was the owner of the house in Bethany where a woman poured costly perfumed oil over Jesus' head two days before the Passover.«mt:Mark 14:1»«mt:Mark 14:3»«mt:Matthew 26:6»

[[picture 1]]

## The meal

As Jesus reclined at table, the woman broke an alabaster jar of pure nard and poured it on him. Some protested that it could have been sold for more than three hundred denarii and the money given to the poor.«mt:Mark 14:3»«mt:Mark 14:4»«mt:Mark 14:5» Jesus defended her: she had anointed his body beforehand for burial, and what she had done would be told wherever the good news was proclaimed.«mt:Mark 14:6»«mt:Mark 14:8»«mt:Mark 14:9»

## The name

The accounts of the meal give no details about Simon himself. The Law required a person with an active scaly skin disease to live alone, outside the camp.«mt:Leviticus 13:46» The Gospels do not say how this bears on Simon.

[[picture 2]]

## Related accounts

John tells of an anointing at a dinner in Bethany six days before the Passover; there the woman is Mary, she anoints Jesus' feet, and Simon is not mentioned.«mt:John 12:1»«mt:John 12:2»«mt:John 12:3» The Catholic Encyclopedia nevertheless takes this to be the banquet that Simon gave, with Lazarus among the guests.{ceL} Luke has a similar scene in the house of a Pharisee, also named Simon, with a different point: the woman is called a sinner, and the host doubts that Jesus is a prophet.«mt:Luke 7:36»«mt:Luke 7:37»«mt:Luke 7:39»«mt:Luke 7:40»

## The house

Pilgrims were later shown the site of Simon's house at Bethany. The Catholic Encyclopedia regards the identification as imaginary.{ceB}

## About the sources

The reference works cited here are Catholic.
"""
nceJ=cite('New Catholic Encyclopedia, "Jeremiah" (G. Couturier)',EJ+'jeremiah')
jer=f"""**Jeremiah** was a prophet of Judah whose ministry ran from the reign of Josiah until after the fall of Jerusalem in 587 BCE. The book of Jeremiah bears his name.{nceJ}

[[picture 1]]

## The call

He came from a priestly family of Anathoth, near Jerusalem.{nceJ} The word of Jehovah came to him in the thirteenth year of Josiah. He objected that he was "only a youth," and was told not to be afraid.{P('Jeremiah',1)}

## Preaching

Under Jehoiakim he attacked idolatry and hollow worship and opposed alliance with Egypt against Babylon. Under Zedekiah he insisted that Judah must submit to Babylon.{nceJ} For him, worship was empty unless it came from a heart of love, justice and faith.{nceJ}

## Persecution

The priest Pashhur struck him and put him in the stocks.«mt:Jeremiah 20:1»«mt:Jeremiah 20:2» After a sermon in the Temple, priests, prophets and people seized him, saying that he must die.«mt:Jeremiah 26:7»«mt:Jeremiah 26:8» He was persecuted again at the time of the city's fall and was held in detention.{nceJ}

[[picture 2]]

## Egypt

After the city fell he joined the governor Gedaliah at Mizpah. When Gedaliah was murdered, fugitives forced him to go with them to Egypt, where he died.{nceJ}

## Legacy

His complaints to God, often called his confessions, show a prophet's inner struggle between love for his people and the harshness of his message. The New Catholic Encyclopedia argues that the old picture of him as a weeping prophet, helped by the attribution of Lamentations to him, is mistaken.{nceJ}

## About the sources

The reference work cited here is Catholic.
"""
pub([
("uzz","Uzziah (king of Judah)","Fifty-two years on the throne of Judah",uzz,[("King Uzziah leprosy","King Uzziah is struck in the Temple."),("Uzziah tablet inscription","The burial inscription that names King Uzziah.")]),
("haz","Hazael","King of Aram in Damascus",haz,[("Arslan Tash ivory Louvre","An ancient ivory furniture plaque of a woman at a window."),("Tel Dan inscription","A drawing of the Tel Dan inscription.")]),
("phi","Philip the Apostle","The disciple from Bethsaida",phi,[("Saint Philip apostle painting","The apostle Philip."),("Feeding of the five thousand painting","The feeding of the five thousand.")]),
("sim","Simon the leper","In whose house Jesus was anointed",sim,[("Anointing of Jesus at Bethany painting","Mary anoints Jesus' feet at Bethany, as John tells it, in a medieval manuscript."),("Bethany al-Eizariya village","An old photograph of Bethany.")]),
("jer","Jeremiah (prophet)","The prophet of Judah's fall",jer,[("Jeremiah Michelangelo Sistine Chapel","Jeremiah, in an engraving after Michelangelo's figure in the Sistine Chapel."),("Rembrandt Jeremiah lamenting destruction of Jerusalem","Jeremiah mourns over Jerusalem, by Rembrandt.")]),
])
