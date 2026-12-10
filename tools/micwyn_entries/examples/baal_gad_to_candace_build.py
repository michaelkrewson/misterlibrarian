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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iBg=isb('B/baal-gad','Baal-gad'); jBg=ej('baal-gad','Baal-Gad','Y. Aharoni'); iBe=isb('B/beroea','Beroea','Marcus N. Tod and W. Ewing'); iBt=isb('B/bethesda','Bethesda','E. W. G. Masterman'); iBz=isb('B/bozrah','Bozrah','W. Ewing'); iCa=isb('C/candace','Candace'); iCaE=isb('E/ethiopia','Ethiopia','Camden M. Cobern')

bg=f"""**Baal-gad** was the northern limit of Joshua's conquest, in the valley of Lebanon under Mount Hermon, named with Mount Halak in the south to state the whole reach of the campaign.«mt:Joshua 11:17»«mt:Joshua 12:7»{iBg}{jBg}

## In the Bible

Joshua's victories extended "from Mount Halak, that goes up to Seir, as far as Baal-gad in the valley of Lebanon, under Mount Hermon".«mt:Joshua 11:17» The kings he struck lay "from Baal-gad in the valley of Lebanon as far as Mount Halak".«mt:Joshua 12:7» The land still to be taken ran "from Baal-gad under Mount Hermon, as far as Lebo-hamath".«mt:Joshua 13:5»

## Baal-gad in the reference work

The International Standard Bible Encyclopedia says that Joshua reached as far north as Baal-gad in the valley of Lebanon under Mount Hermon (Joshua 11:17), which definitely locates it in the valley between the Lebanons, to the west or northwest of Hermon. The article warns that it must not be confused with Baal-hermon, and adds that Conder thinks it may be represented by Ain Jedeideh.{iBg}

Y. Aharoni, in the Encyclopaedia Judaica, says the place was apparently sacred to Gad, the god of fortune, so that the name may mean "Baal is fortune", and notes that the land that remained unconquered extends "from Baal-Gad under Mount Hermon unto the entrance of Hamath" (Joshua 13:5) or, in a parallel passage, "from Mount Baal-Hermon unto Lebo-Hamath" (Judges 3:3). Aharoni says the exact location is not known but must be in the southern part of the Lebanon valley, at the foot of Hermon, not far from Dan, and that it has been proposed to identify it with Hasbaya on the Hasbani River.{jBg}

## Where the works differ

Both works put Baal-gad in the valley at the foot of Hermon. The International Standard Bible Encyclopedia warns against confusing it with Baal-hermon, while the Encyclopaedia Judaica reads the phrase "Mount Baal-Hermon" in Judges 3:3 as a parallel to it. The first proposes Ain Jedeideh and the second Hasbaya.{iBg}{jBg}
"""

be=f"""**Beroea** was a town in southwestern Macedonia to which the brothers sent Paul and Silas by night from Thessalonica, where the Jews examined the Scriptures daily to see whether what Paul said was so.«mt:Acts 17:10»«mt:Acts 17:11»{iBe}

## In the Bible

Luke writes that "the brothers immediately sent out both Paul and Silas by night to Beroea".«mt:Acts 17:10» Luke says "these were more noble than those in Thessalonica, in that they received the word with all eagerness, examining the Scriptures daily to see whether these things were so."«mt:Acts 17:11» Among those who later went with Paul was "Sopater son of Pyrrhus, a Beroean".«mt:Acts 20:4»

## Beroea in the reference work

Marcus N. Tod, in the International Standard Bible Encyclopedia, places the town in the district of Emathia at the foot of Mount Bermius, on a tributary of the Haliacmon, and traces its history from an inscription of the late fourth century BC, through its being the first city to surrender to Rome after Pydna in 168 BC. Tod says that Paul and Silas preached in the synagogue and that many of the Jews believed after a candid examination of the message in the light of their Scriptures, together with a number of honorable Greek women and men, until hostile Jews from Thessalonica caused a disturbance and Paul had to leave. Tod suggests that the Sopater of Beroea who later accompanied Paul to Asia may have been a convert, notes that the city became a bishopric under Thessalonica, with a tradition that its first bishop was Onesimus, and says that the town still bears the ancient name, pronounced Verria. The article lists two other places of the name, the city called Aleppo today and a place in 1 Maccabees 9:4, treated by W. Ewing.{iBe}
"""

bt=f"""**Bethesda** was a pool in Jerusalem by the Sheep Gate with five porticoes, where Jesus healed a man who had been ill thirty-eight years; its site is disputed.«mt:John 5:2»«mt:John 5:5»«mt:John 5:8»«mt:John 5:9»{iBt}

## In the Bible

"Now there is in Jerusalem, by the Sheep Gate, a pool, called in Hebrew Bethesda, having five porticoes."«mt:John 5:2» A man was there "who had been thirty-eight years in his sickness".«mt:John 5:5»

## Bethesda in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, notes that the Textus Receptus reads Bethesda, probably "house of mercy", with other variant forms, and that many ancient authorities add the troubling of the water by an angel. Masterman says the name does not help with the site, since no such name occurs elsewhere in Jerusalem, and that the word "gate" is supplied, so that "sheep pool" or "sheep place" is as probable, and the troubling of the water is best explained by an intermittent spring. Masterman describes the traditional site: a pool a little northwest of one of the present city gates, pointed out from the fourth century, lost, then replaced from the thirteenth century by the Birket Israel, and rediscovered near the Church of Anne as a rock-cut cistern 55 feet by 12, roofed by an early church with five arches commemorating the five porches. Masterman judges that Robinson's and Conder's proposal, the Virgin's Fount (Gihon), an intermittent spring, is more probable.{iBt}
"""

bz=f"""**Bozrah** was the chief city of Edom, "sheepfold" in Hebrew, named in the list of Edomite kings and in the prophets' threats against Edom; a second Bozrah lay in Moab.«mt:Genesis 36:33»{P("Amos",1)}{iBz}

## In the Bible

In the list of the kings of Edom, "Jobab the son of Zerah, of Bozrah, reigned in his place."«mt:Genesis 36:33» Amos says of Edom, "I will send fire into Teman, and it will devour the citadels of Bozrah."{P("Amos",1)} The reference work also cites Isaiah 34:6, Isaiah 63:1 and Jeremiah 49:13 for the Edomite city and Jeremiah 48:24 for the one in Moab.{iBz}

## Bozrah in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, gives two cities: first the capital of Edom, a city of great antiquity, perhaps identical with Buceirah, about seven miles southwest of Tufileh on the main road to Petra; and second a city in Moab mentioned in Jeremiah 48:24, probably identical with Bezer, the city of refuge, which may be represented today by Qusur Bashair, some fifteen miles southeast of Dibon.{iBz}
"""

ca=f"""**Candace** (Kandake) was the name or title of the queen of the Ethiopians whose treasurer, an Ethiopian eunuch, had come to Jerusalem to worship.«mt:Acts 8:27»{iCa}{iCaE}

## In the Bible

Luke tells of "an Ethiopian man, a eunuch, a high official of Candace, queen of the Ethiopians, who was over all her treasure".«mt:Acts 8:27»

## Candace in the reference work

The International Standard Bible Encyclopedia says that Pliny states that the name Candace had already been borne for many years by the queens of Ethiopia, and that her treasurer, a eunuch of great authority, was baptized by an evangelist named Philip on his return from worshiping in Jerusalem.{iCa}

Camden M. Cobern, in the article on Ethiopia, says that Candace seems certainly to have been an official or dynastic name for a number of Ethiopian queens, that one of the pyramids of Meroe was Candace's, and that to her belonged a treasure of jewelry found in 1834 and now in Berlin. Cobern adds that Petronius raided Ethiopia for Rome in 24 BC and stormed the capital, but that Candace sent ambassadors to Rome and obtained peace, and that the eunuch who may have been this queen's treasurer was probably, in W. Max Muller's words, a Jew who had placed the business ability of his race at the service of the Nubian woman.{iCaE}
"""
pub([("baal-gad","Baal-gad","Northern limit of Joshua's conquest",bg,[]),("beroea","Beroea","Macedonian town where Paul preached",be,[]),("bethesda","Bethesda","Pool by the Sheep Gate",bt,[]),("bozrah","Bozrah","Chief city of Edom",bz,[]),("candace","Candace","Queen of the Ethiopians",ca,[])])
