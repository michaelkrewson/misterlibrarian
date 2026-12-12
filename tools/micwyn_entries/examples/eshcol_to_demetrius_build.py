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
iEs=isb('E/eshcol-%282%29','Eshcol (2)','E. W. G. Masterman'); iEm=isb('E/eshcol-%281%29','Eshcol (1)'); iHr=isb('H/hadadrimmon','Hadadrimmon','W. Ewing'); iSh=isb('S/shamir-%281%29','Shamir (1)','E. W. G. Masterman'); iGo=isb('G/gomer-%282%29','Gomer (2)','J. J. Reeve'); iDe=isb('D/demetrius-%282%29','Demetrius (2)','E. J. Banks')

esh=f"""**The Wadi Eshcol** was a watercourse near Hebron where the scouts cut down a single cluster of grapes and carried it on a pole between two men.«mt:Numbers 13:23»{iEs}

## In the Bible

The scouts "came to the Wadi Eshcol, and cut down from there a branch with a single cluster of grapes, and carried it on a pole between two of them".«mt:Numbers 13:23» The place was named "the Wadi of the Cluster" for this.«mt:Numbers 13:24»

## The Wadi Eshcol in the reference work

The International Standard Bible Encyclopedia article by Masterman calls Eshcol a valley near Hebron rich in vineyards, and notes that fruitful vineyards are still the most characteristic feature of the neighborhood of Hebron, especially on the north.{iEs} Masterman says no particular valley can be identified, though popular tradition favors the wide fertile valley near the traditional site of Abraham's oak, a little west of the carriage road before it enters the outskirts of Hebron.{iEs} A separate, unsigned article in the same work names a man Eshcol, brother of Mamre and Aner, who lived near Hebron and may have given his name to the valley.{iEm}
"""

had=f"""**Hadad-rimmon** is a name in Zechariah's oracle of mourning in the valley of Megiddo; whether it names a place or a god has been disputed.«mt:Zechariah 12:11»{iHr}

## In the Bible

Zechariah says that "the mourning in Jerusalem will be great, like the mourning of Hadad-rimmon in the valley of Megiddo."«mt:Zechariah 12:11»

## Hadad-rimmon in the reference work

The International Standard Bible Encyclopedia article by Ewing records that the name was long taken to be a place in the plain of Megiddo and the mourning to be that for Josiah, slain in battle with Pharaoh-necoh (2 Kings 23:29), but that Josiah's mourning was certainly at Jerusalem.{iHr} Ewing adds that Jerome identified Hadad-rimmon with Maximianopolis, a village near Jezreel, probably the ancient Megiddo, and suggests that the form may have arisen from the joining of two divine names, so that the weeping may be that for Tammuz (Ezekiel 8:14), with whom the old Semitic deity had become confused in popular thought.{iHr}
"""

sha=f"""**Shamir** is the town in the hill country of Ephraim where Tola lived and was buried.«mt:Judges 10:1»{iSh}

## In the Bible

"After Abimelech there arose to save Israel Tola son of Puah, son of Dodo, a man of Issachar; and he lived in Shamir, in the hill country of Ephraim."«mt:Judges 10:1» Tola "judged Israel twenty-three years; then he died and was buried in Shamir."«mt:Judges 10:2»

## Shamir in the reference work

The International Standard Bible Encyclopedia article by Masterman first lists a Shamir in the hill country of Judah, named with Jattir and Socoh, then the Shamir of Ephraim, from which Tola came.{iSh} For the Ephraimite town Masterman reports an attractive theory, put forward by Schwartz, that it is Sanur, a semi-fortified, strongly placed town on the road from Nablus to Jenin, which a local chieftain fortified in the early nineteenth century; Masterman allows that Sanur could hardly have been within the bounds of Issachar, an objection that is not necessarily fatal.{iSh} Masterman also notes that Codex Alexandrinus of the Septuagint reads Samareia for Shamir.{iSh}
"""

gom=f"""**Gomer** was the daughter of Diblaim whom the prophet Hosea took as his wife.{P("Hosea",1)}{iGo}

## In the Bible

The book says: "he went and took Gomer daughter of Diblaim, and she conceived and bore him a son."{P("Hosea",1)}

## Gomer in the reference work

The International Standard Bible Encyclopedia article by Reeve takes the marriage to have been by divine appointment, the beginning of God's word to Hosea (Hosea 1:3; 3:1-4).{iGo} Reeve reads the command to marry a wife of whoredom as not meaning that Gomer was depraved at marriage but that she had inherited immoral instincts, which soon showed themselves, so that she seems to have left Hosea and become the slave of her paramour.{iGo} Reeve says Hosea is then commanded to buy her back at the price of an ordinary slave and to keep her for some time without a husband, and takes the experience as a type of Israel's unfaithfulness, exile and restoration.{iGo}
"""

dem=f"""**Demetrius** was a silversmith of Ephesus who stirred up the craftsmen against Paul because the trade in shrines of the goddess was losing profit.«mt:Acts 19:24»{iDe}

## In the Bible

Luke writes of "a certain man named Demetrius" who made "temples of Artemis" and gave the craftsmen "no small profit".«mt:Acts 19:24» He gathered the workmen of such trades and told them that from this business "we have our prosperity".«mt:Acts 19:25» A different Demetrius is praised in a short letter: "Demetrius has been testified to by all, and by the truth itself."{P("3 John",1)}

## Demetrius in the reference work

The International Standard Bible Encyclopedia article by Banks says the name belongs to two persons in the New Testament: a Christian disciple praised by John, and the silversmith of Ephesus who made little shrines of the goddess to sell to visiting pilgrims.{iDe} Banks says Demetrius was the chief of the riot, and that an inscription found among the ruins of Ephesus names a Demetrius as warden of the temple for the year AD 57, whom some authors take to be the same man.{iDe} Banks adds that the name was common among Greeks of every age, so the disciple of 3 John cannot be supposed to be the silversmith, nor the Demas of 2 Timothy 4:10, who bore the name in a contracted form.{iDe}
"""

pub([("eshcol","Wadi Eshcol","The valley near Hebron where the scouts cut the great cluster of grapes",esh,[]),
("hadad-rimmon","Hadad-rimmon","The mourning named in Zechariah 12:11",had,[]),
("shamir","Shamir (in Ephraim)","The hill-country town where Tola lived and was buried",sha,[]),
("gomer","Gomer (wife of Hosea)","The daughter of Diblaim whom Hosea married",gom,[]),
("demetrius","Demetrius (silversmith of Ephesus)","The craftsman who led the riot against Paul",dem,[])])
