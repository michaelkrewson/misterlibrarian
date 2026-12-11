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
iMe=isb('M/medeba','Medeba','W. Ewing'); iMi=isb('M/michmash','Michmash','W. Ewing'); iMy=isb('M/mysia','Mysia','E. J. Banks'); iNa=isb('N/narcissus','Narcissus','S. F. Hunter'); iNe=isb('N/neapolis','Neapolis','M. N. Tod')

me=f"""**Medeba** was a city of the high tableland of Moab, named with Heshbon and Dibon in the account of Israel's conquest and later contested between Israel and Moab.«mt:Numbers 21:30»{iMe}

## In the Bible

The song of the conquest says of Sihon's land, "we laid waste as far as Nophah, which reaches to Medeba".«mt:Numbers 21:30» The land that Moses gave the Reubenites and the Gadites beyond the Jordan included "all the tableland from Medeba as far as Dibon",«mt:Joshua 13:9» and Reuben's border took in "all the tableland by Medeba".«mt:Joshua 13:16»

## Medeba in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, says the name may mean "gently flowing water" but the sense is doubtful, and places the city in the Mishor, the high pastoral land of Moab. Ewing cites the battle there in which the Ammonites and their Syrian allies drew up against Joab (1 Chronicles 19:7), and notes that the city changed hands several times: Omri took it from Moab, Mesha claims to have recovered it, and Isaiah 15:2 calls it a city of Moab. In the later history Ewing mentions the Jambri of Medeba, who killed John, son of Mattathias (1 Maccabees 9:36 ff), and the captures by Hyrcanus and by Janneus, and says the city became a bishopric, named at the Council of Chalcedon in 451 AD.{iMe}

Ewing identifies the ancient city with modern Madeba, a ruined site with an Arab village on a low hill about six miles south of Heshbon, joined to it by a Roman road. The ruins are mainly Christian in date, with a large dry tank, and in December 1896 a mosaic was found there which proved to be a map of part of Palestine and Lower Egypt from the time of Justinian.{iMe}
"""

mi=f"""**Michmash** was a town of Benjamin on the north side of a steep gorge, across from Geba, where the Philistines encamped and Jonathan made his raid on their outpost.«mt:1 Samuel 13:5»«mt:1 Samuel 14:1»{iMi}

## In the Bible

Saul chose three thousand men: "two thousand were with Saul at Michmash".«mt:1 Samuel 13:2» The Philistines then "encamped at Michmash, east of Beth-aven"«mt:1 Samuel 13:5» and later, while Saul and Jonathan stayed at Geba, "the Philistines encamped at Michmash."«mt:1 Samuel 13:16» Jonathan said to the young man who carried his armor, "let us cross over to the outpost of the Philistines that is on the other side there."«mt:1 Samuel 14:1»

## Michmash in the reference work

W. Ewing, in the International Standard Bible Encyclopedia, identifies Michmash with the modern village of Mukhmas, about seven miles north of Jerusalem, on the north of the great gorge of Wady es-Suweinit. Ewing describes the ancient path from Ai crossing the gorge by a narrow pass, with Geba on the south side, and judges that the Philistines held Geba to command the pass and pitched their camp east of Michmash, so that Jonathan's raid was made while the armies faced each other across the gorge. Ewing quotes Josephus's description of the place as "upon a precipice with three peaks".{iMi}

Ewing lists the later notices: the men of Michmash who returned with Zerubbabel (Ezra 2:27 and Nehemiah 7:31), Isaiah's picture of the Assyrian leaving his baggage at Michmash to go lightly through the pass, the town's fame for barley, which the Mishnah turns into a saying like carrying coal to Newcastle, and its use as the seat of government under Jonathan Maccabeus (1 Maccabees 9:73).{iMi}
"""

my=f"""**Mysia** was a region in the northwest of Asia Minor, passed by Paul's company on the way to Troas.«mt:Acts 16:7»«mt:Acts 16:8»{iMy}

## In the Bible

In Acts, "having come alongside Mysia, they were trying to go on into Bithynia, and the Spirit of Jesus did not allow them",«mt:Acts 16:7» and "passing by Mysia, they went down to Troas."«mt:Acts 16:8»

## Mysia in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, says that the boundaries of Mysia were always vague: it reached the Sea of Marmora on the north, Bithynia and Phrygia on the east, the region of Lydia on the south and the Hellespont on the west, and some authors included the Troad. Banks lists Assos, Troas and Adramyttium among its cities in the New Testament and says that after it passed into the Roman province of Asia (dated by Banks to 190 BC) the old name fell into disuse, the region being called Hellespontus. Banks reads Acts as saying Paul passed through without preaching, notes a tradition that he founded churches at Poketos and Cyzicus, and mentions that Onesiphorus, martyred between 109 and 114 AD, is supposed to have evangelized the region.{iMy}
"""

na=f"""**Narcissus** was the name of a man whose household, with Christians among its members, receives Paul's greeting at the end of the letter to the Romans.«mt:Romans 16:11»{iNa}

## In the Bible

Paul writes, "Greet those of the household of Narcissus who are in the Lord."«mt:Romans 16:11»

## Narcissus in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, observes with Denney that the closing words suggest the household had other members besides the Christians greeted, and that Narcissus was a common name among freedmen and slaves, but that, as with Aristobulus, some famous bearer of the name must be meant. Hunter reports that Conybeare and Howson name two, the favorite of Claudius and a favorite of Nero who was put to death by Galba, and prefer the second, while Lightfoot holds that only the powerful freedman of Claudius, with his proverbial wealth, satisfies the condition. Hunter says this man was put to death by Agrippina in 54 AD, three or four years before Romans was written, and adds that his property would have been confiscated and his slaves, as the emperor's, would have swelled "Caesar's household" as Narcissiani.{iNa}
"""

ne=f"""**Neapolis** was the seaport of Philippi on the northern Aegean, the first point in Europe where Paul and his companions landed.«mt:Acts 16:11»{iNe}

## In the Bible

Luke writes: "So, putting out to sea from Troas, we made a straight run to Samothrace, and on the next day to Neapolis".«mt:Acts 16:11» Neither of the later passages names Neapolis. After the uproar had ceased Paul "went out to journey into Macedonia",«mt:Acts 20:1» and on his last journey from Macedonia "we sailed away from Philippi after the days of Unleavened Bread, and came to them at Troas in five days".«mt:Acts 20:6»

## Neapolis in the reference work

M. N. Tod, in the International Standard Bible Encyclopedia, gives Neapolis as a town of Thrace that later fell within the Roman province of Macedonia, the seaport of Philippi and the first European landing of Paul. Tod says it probably stood at modern Kavalla, on a rocky headland with a spacious harbor, about ten Roman miles from Philippi by a road over the ridge named Symbolum. The harbor on the western side of the headland held the fleet of Brutus and Cassius at the battle of Philippi in 42 BC. Some have placed Neapolis at Eski Kavalla instead. Tod adds that it was probably a colony from Thasos, belonged to the first and second Athenian confederacies, was praised in an Athenian decree for loyalty during the Thasian revolt of 411-408 BC, and had as its chief cult "The Virgin", usually identified with Artemis. Tod thinks Paul probably passed through it again on his second visit to Macedonia and certainly embarked there on the voyage to Troas.{iNe}
"""
pub([("medeba","Medeba","City of the Moabite tableland",me,[]),("michmash","Michmash","Town of Benjamin above the gorge",mi,[]),("mysia","Mysia","Region of northwest Asia Minor",my,[]),("narcissus","Narcissus","Household greeted in Romans 16",na,[]),("neapolis","Neapolis","Port of Philippi",ne,[])])
