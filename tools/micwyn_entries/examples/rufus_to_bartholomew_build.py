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
iRu=isb('R/rufus','Rufus','S. F. Hunter'); iAr=isb('A/archippus','Archippus'); iOn=isb('O/onesimus','Onesimus','J. Rutherfurd'); iCh=isb('C/chloe','Chloe'); iBa=isb('B/bartholomew','Bartholomew','C. M. Kerr')
Phm=P("Philemon",1); C1=P("1 Corinthians",1)

ruf=f"""**Rufus** is a name that occurs twice in the New Testament: as the son of Simon of Cyrene in Mark, and as a man greeted in the letter to the Romans.«mt:Mark 15:21»«mt:Romans 16:13»{iRu}

## In the New Testament

Mark says that they "press into service a certain passer-by, Simon of Cyrene, coming in from the field, the father of Alexander and Rufus, to carry his cross."«mt:Mark 15:21»

Paul's letter to the Romans says: "Greet Rufus, chosen in the Lord, and his mother and mine."«mt:Romans 16:13»

## Rufus in the reference works

S. F. Hunter says Rufus was well known among those for whom Mark primarily wrote the Gospel, which according to tradition was the Christian community at Rome, and that there seems no reason to doubt that the Rufus of Mark and the Rufus of Paul are the same person. Hunter adds that the name, meaning "red" or "reddish," was one of the commonest of slave names, so the identification is merely a conjecture. Hunter takes "the chosen in the Lord" to mean, in words Hunter quotes from another writer, "that choice Christian," a title that must express some distinction since all Christians are chosen, and says the phrase "his mother and mine" shows that Rufus's mother had played the mother's part to Paul on some occasion that is not known.{iRu}
"""

arc=f"""**Archippus** is a man named in two of Paul's letters, as "our fellow soldier" in the letter to Philemon and as the recipient of a charge in the letter to the Colossians.{Phm}«mt:Colossians 4:17»{iAr}

## In the New Testament

Paul's letter to Philemon is addressed to Philemon, "and to Apphia the sister, and to Archippus our fellow soldier, and to the congregation in your house."{Phm} The letter to the Colossians says: "And say to Archippus," followed by the charge: "See to the service you received in the Lord, that you fulfill it."«mt:Colossians 4:17»

## Archippus in the reference works

The International Standard Bible Encyclopedia says Archippus was probably a member of Philemon's family circle, holding some official position in the church. It says the tradition that he was one of the seventy disciples, became bishop of Laodicea and later became a martyr seems to have little historical foundation.{iAr}
"""

one=f"""**Onesimus** is the slave for whom Paul appeals in his letter to Philemon, and is named as "the faithful and beloved brother" in the letter to the Colossians.{Phm}«mt:Colossians 4:9»{iOn}

## In the letter to Philemon

Paul writes: "I appeal to you for my child, whom I begot in my chains, Onesimus," who "once was useless to you but now is useful both to you and to me."{Phm} Paul adds: "I have sent back to you — him, that is, my very heart."{Phm} "For perhaps this is why he was parted from you for an hour: that you might have him back forever," and the next verse continues, "no longer as a slave but more than a slave, a beloved brother."{Phm} "If, then, you count me a partner, receive him as you would me."{Phm} "And if he has wronged you in anything, or owes you, charge it to my account."{Phm}

## In the letter to the Colossians

Paul says he has sent Tychicus to the Colossians,«mt:Colossians 4:8» and that Tychicus comes "with Onesimus, the faithful and beloved brother, who is one of you. They will make known to you everything here."«mt:Colossians 4:9»

## Onesimus in the reference works

J. Rutherfurd says Onesimus was a slave belonging to Philemon, a citizen of Colosse, that he defrauded his master and ran off, and that in Rome he came into contact with Paul, though what brought them together is not known. Rutherfurd says Onesimus was converted through Paul, who sent him back to Colosse and entrusted the letter to the Colossians to the joint care of Tychicus and Onesimus. Rutherfurd says that a slave who was a thief and a runaway could expect torture or death, and takes Paul's letter as vouching for the change in Onesimus, whose name means "profitable" or "helpful." Rutherfurd concludes that it cannot be imagined the appeal was in vain.{iOn}
"""

chl=f"""**Chloe** is a woman named once in the New Testament, in Paul's first letter to the Corinthians, whose people brought him word of quarrels among the Corinthians.{C1}{iCh}

## In the first letter to the Corinthians

Paul writes: "For it has been made clear to me about you, my brothers, by Chloe's people, that there are quarrels among you."{C1}

## Chloe in the reference works

The International Standard Bible Encyclopedia says Chloe was presumably a Christian, mentioned only in 1 Corinthians 1:11, and a resident of either Corinth or Ephesus. It says Paul had been informed of the dissensions by some of her household, probably Christian slaves, that the name means "a tender shoot," and that nothing more is known of her.{iCh}
"""

bar=f"""**Bartholomew** is the name of one of the Twelve apostles, named in the lists of the apostles in Matthew, Mark, Luke and Acts.«mt:Matthew 10:3»«mt:Mark 3:18»«mt:Luke 6:14»{iBa}

## In the New Testament

Matthew's list of the twelve apostles includes "Philip and Bartholomew; Thomas and Matthew the tax collector."«mt:Matthew 10:3» Mark's list reads, "and Andrew and Philip and Bartholomew and Matthew and Thomas."«mt:Mark 3:18» Luke's reads, "and Philip and Bartholomew."«mt:Luke 6:14» In the book of Acts the eleven in the upper room are listed, "Philip and Thomas, Bartholomew and Matthew."{P("Acts",1)}

## Bartholomew in the reference works

C. M. Kerr says that there is no further reference to Bartholomew in the New Testament, and gives the name as meaning "son of Tolmai." Kerr cites a document, the "Genealogies of the Twelve Apostles," according to which Bartholomew was of the house of Naphtali and was formerly named John, and says a "Gospel of Bartholomew" is mentioned by Hieronymus and that Gelasius gives a tradition that Bartholomew brought the Hebrew gospel of Matthew to India. Kerr adds that another text has Bartholomew preaching probably in the oasis of Al Bahnasa, a third has him laboring among the Parthians, and the "Martyrdom of Bartholomew" states that he was placed in a sack and cast into the sea. Kerr says that from the ninth century onward Bartholomew has generally been identified with Nathanael, but that this view has not been conclusively established.{iBa}
"""
pub([("rufus","Rufus (in Mark and Romans)","The son of Simon of Cyrene and the man greeted in Romans",ruf,[]),
("archippus","Archippus","The fellow soldier named in Philemon and Colossians",arc,[]),
("onesimus","Onesimus","The slave for whom Paul appeals in Philemon",one,[]),
("chloe","Chloe (in 1 Corinthians)","The woman whose people reported to Paul",chl,[]),
("bartholomew","Bartholomew (apostle)","One of the Twelve",bar,[])])
