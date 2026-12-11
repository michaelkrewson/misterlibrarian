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
iNi=isb('N/nicopolis','Nicopolis','J. E. Harry'); iPh=isb('P/phoebe','Phoebe','S. F. Hunter'); iPu=isb('P/publius','Publius','C. M. Kerr'); iRh=isb('R/rhegium','Rhegium','George H. Allen'); iSa=isb('S/samothrace','Samothrace','Arthur J. Kinsella')

ni=f"""**Nicopolis** ("Victory City") was a city where Paul asked Titus to join him for the winter; of the several cities of the name, the reference work takes it to be the one in Epirus in western Greece.«mt:Titus 3:12»{iNi}

## In the Bible

Paul writes to Titus: "When I send Artemas or Tychicus to you, do your best to come to me at Nicopolis, for I have decided to spend the winter there."«mt:Titus 3:12» The letter does not say which Nicopolis is meant.

## Nicopolis in the reference work

J. E. Harry, in the International Standard Bible Encyclopedia, first notes a Nicopolis in Palestine, halfway between Jaffa and Jerusalem, the modern Ammas, the earlier Emmaus, which was burnt by Quintilius Varus and rebuilt in 223 AD under that name (1 Maccabees 3:40, 57; 9:50). Harry thinks the city of Titus 3:12 is probably instead the one on the southwest promontory of Epirus, a few miles north of modern Prevesa. Harry reasons that if Paul carried out the plan he meant to evangelize Epirus and Western Greece, and suggests, as a probability, that Paul was arrested there in one of the winters between 64 and 67 AD and taken to Rome.{iNi}

Harry says Augustus founded the city on the spot where his army camped the night before his victory over Antony in 31 BC, on the north of the Gulf of Ambracia, with Actium across the water on the south. Augustus built a temple to the sea god on the hill of his own tent and instituted games in honor of Apollo; Nicopolis became the metropolis of Epirus, with Aetolia and Acarnania gathered into it and a place on the Amphictyonic Council. Harry reports that it had fallen partly into decay by the time of Julian (362), was plundered by the Goths and restored by Justinian, and disappeared in the Middle Ages, leaving considerable ruins including two theaters, a stadium and an aqueduct.{iNi}
"""

ph=f"""**Phoebe of Cenchreae** (Greek *Phoibe*) was a woman of the congregation at Cenchreae, the eastern port of Corinth, whom Paul commends to the Christians of Rome at the end of his letter to them.«mt:Romans 16:1»{iPh}

## In the Bible

Paul writes, "I commend to you Phoebe, our sister, who is also a servant of the congregation in Cenchreae,"«mt:Romans 16:1» and asks "that you welcome her in the Lord as the holy ones should, and stand by her in whatever matter she may need from you; for she herself has been a patron of many, and of me myself."«mt:Romans 16:2»

## Phoebe in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, comments on each of her three titles. "Sister" reflects the early church as a family. Of diakonos, Hunter says "servant" is vague and "deaconess" too technical; it fits a woman who ministered to the saints by charity and hospitality, since Hunter sees no reason to believe a settled order of deaconesses existed so early. The Greek prostatis is better "patroness", the feminine of the title Denney describes as that of a citizen at Athens who took charge of the interests of clients, and Hunter suggests the Cenchreae community probably met in her house and that she gave influence and means to brethren landing at the port. Hunter adds that Paul was among those she helped, that Gifford sees in this the occasion of the vow at Cenchreae (Acts 18:18),«mt:Acts 18:18» which seems to point to a deliverance from danger or sickness in which Phoebe may have attended Paul, and that the letter is generally assumed to have been carried to Rome by Phoebe.{iPh}
"""

pu=f"""**Publius** was the leading man of Malta, who received Paul and his shipwrecked company and whose father Paul healed.«mt:Acts 28:7»«mt:Acts 28:8»{iPu}

## In the Bible

Luke writes: "in the neighborhood of that place there were lands belonging to the leading man of the island, Publius by name, who received us and hosted us in a friendly way for three days."«mt:Acts 28:7» Luke adds that "the father of Publius was lying down, gripped by fevers and dysentery; and Paul, going in to him and praying and laying his hands on him, healed him."«mt:Acts 28:8»

## Publius in the reference work

C. M. Kerr, in the International Standard Bible Encyclopedia, takes Publius to have held office under the governor of Sicily and, as the leading official of Malta, to have been responsible for Roman soldiers and prisoners who landed there. Kerr says the Greek title "first" in Acts 28:7 was an official one found on an inscription from the island of Gaulus, and gives Ramsay's view that the Greek Poplios represents the Latin family name Popilius. Kerr cites the Apocryphal Acts of Paul, which says Publius did many acts of kindness, and the exactness of the medical terms for the father's illness as part of the evidence that the writer of Acts was a physician. Kerr adds that tradition makes Publius the first bishop of Malta and afterward bishop of Athens.{iPu}
"""

rh=f"""**Rhegium** was a port on the toe of Italy, on the east side of the Strait of Messina, where Paul's ship called on the way from Syracuse to Puteoli.«mt:Acts 28:13»{iRh}

## In the Bible

In Acts the party sailed on from Syracuse, "from where, casting off, we arrived at Rhegium."«mt:Acts 28:13» Luke goes on: "And after one day, a south wind springing up, we came on the second day to Puteoli".«mt:Acts 28:13»

## Rhegium in the reference work

George H. Allen, in the International Standard Bible Encyclopedia, places Rhegium, the modern Reggio di Calabria, on the east side of the Sicilian Straits about six miles south of the point opposite Messana. Allen recounts that it was a Chalcidian colony, prosperous in the fifth century BC, captured and destroyed by Dionysius of Syracuse in 387 BC and never fully recovered, and that in 280 BC it allied itself with Rome and received four thousand Campanian troops, who massacred the male inhabitants; Rome punished them in 270 BC and restored the town. Allen adds that Rhegium stayed loyal in the Second Punic War, was incorporated into the Roman state as a municipality, and that Paul's ship reached it by tacking against unfavorable winds, waited a day for a south wind, and then covered about 180 miles to Puteoli in perhaps 26 hours.{iRh}
"""

sa=f"""**Samothrace** was a mountainous island in the northern Aegean, where Paul's ship made a straight run from Troas on the way to Neapolis.«mt:Acts 16:11»{iSa}

## In the Bible

Luke writes: "putting out to sea from Troas, we made a straight run to Samothrace, and on the next day to Neapolis".«mt:Acts 16:11» It is the only place in the New Testament that names the island.

## Samothrace in the reference work

Arthur J. Kinsella, in the International Standard Bible Encyclopedia, places the island in the Aegean south of Thrace, opposite the mouth of the Hebrus and northwest of Troas, with a summit about a mile high. Kinsella notes that Homer makes it the seat of Poseidon and that it was famed for sanctity, with a cult of the Cabeiri whose mysteries later rivaled those of Eleusis and in which Philip of Macedon and Olympias were initiated. Kinsella adds that the Victory of Samothrace, set up about 300 BC, was found in 1863 and is in the Louvre. Kinsella thinks the ship could have anchored at a town at the island's northern end for the night, and that a landing on the return voyage (Acts 20:6)«mt:Acts 20:6» is possible but not recorded.{iSa}
"""
pub([("nicopolis","Nicopolis","City of Titus 3:12",ni,[]),("phoebe","Phoebe of Cenchreae","Servant of the congregation at Cenchreae",ph,[]),("publius","Publius","Leading man of Malta",pu,[]),("rhegium","Rhegium","Port on the toe of Italy",rh,[]),("samothrace","Samothrace","Island of the northern Aegean",sa,[])])
