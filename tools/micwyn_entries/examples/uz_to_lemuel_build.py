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
iUz1=isb('U/uz-%281%29','Uz (1)','J. J. Reeve'); iUz2=isb('U/uz-%282%29','Uz (2)','T. H. Weir'); jUz=ej('uz','Uz','D. Boyarin')
iTo=isb('T/tob-the-land-of','Tob, the Land of','W. Ewing'); jTo=ej('tob','Tob','B. Oded')
iTi=isb('T/tirhakah','Tirhakah','T. G. Pinches'); jTi=ej('tirhakah','Tirhakah','I. Grumach')
iOr=isb('O/orpah','Orpah'); jOr=ej('orpah','Orpah','N. M. Sarna'); jOr2=ej('orpah','Orpah')
iLe=isb('L/lemuel','Lemuel','J. F. Genung'); jLe=ej('lemuel','Lemuel','M. V. Fox and H. L. Ginsberg')

uz=f"""**Uz** is the name of a land, the home of Job, and also of several persons and peoples in the genealogies of Genesis; where the land lay is one of the unsettled questions of biblical geography.«mt:Genesis 10:23»«mt:Genesis 22:21»«mt:Genesis 36:28»{P("Job",1)}{iUz1}{iUz2}{jUz}

## In the Bible

The name first appears among the descendants of Shem: "The sons of Aram: Uz, Hul, Gether, and Mash."«mt:Genesis 10:23» In the line of Nahor it belongs to a firstborn son: "Uz his firstborn, and Buz his brother".«mt:Genesis 22:21» A different Uz appears among the Horites of Seir: "These are the sons of Dishan: Uz and Aran."«mt:Genesis 36:28» The land itself is the setting of the book of Job, which opens "There was a man in the land of Uz, Job was his name".{P("Job",1)} Jeremiah lists "all the kings of the land of Uz" among the nations to drink the cup of judgment,«mt:Jeremiah 25:20» and Lamentations addresses Edom: "Rejoice and be glad, daughter of Edom, you who dwell in the land of Uz!"{P("Lamentations",4)}

## Uz in the reference works

J. J. Reeve, in the International Standard Bible Encyclopedia, lists six uses of the name: a district or nation descended from Aram (Genesis 10:23; 1 Chronicles 1:17), a son of Nahor and Milcah, a son of Dishan the Horite, the native land of Job, a kingdom of some importance in southern Syria mentioned by Jeremiah, and the same kingdom as inhabited by or subject to the Edomites in Lamentations. Reeve notes that Job's land lay near the Temanites, Shuhites, Naamathites and Buzites and was open to raids by Chaldeans and Sabeans and to the Arabian desert.{iUz1}

T. H. Weir, in the second International Standard Bible Encyclopedia article, argues from the same data that the land of Uz lay northeast of Palestine. Weir connects Buz with Nahor's son and Shuah with Abraham's son by Keturah, notes Assyrian records of a place called Suhu near Carchemish and of a "land of Uzza," and cites Josephus, who says Uz founded Trachonitis and Damascus. Weir adds that Arabian tradition places Job's sufferings in the Hauran at Deir Eiyub, near Nawa, where a spring and a tomb are shown.{iUz2}

D. Boyarin, in the Encyclopaedia Judaica, writes that two distinct places are called Uz. Genesis 10:23, 22:21 and 1 Chronicles 1:17 associate it with Aram, while Genesis 36:28, 1 Chronicles 1:42 and Lamentations 4:21 associate it, less clearly, with Edom, and Lamentations may use the name for a wide region of which Edom is part, or for Edom itself. Boyarin reports three solutions: S. R. Driver and G. B. Gray suggest that Uz was the name of widely scattered Arab tribes, though in Job it means Aram; N. H. Tur-Sinai suggests that Job, and perhaps a tribe called Uz, lived first in Edom and later in Aram; and P. Dhorme, noting that Job's friends are linked to southern places, put Uz in Edom. Boyarin quotes M. H. Pope's conclusion that it seems impossible to reconcile the conflicting evidence and opinions as to the exact location of Uz.{jUz}

## Location

Reeve's list and Boyarin both attach the name to Aram and to Edom. Weir argues for a site northeast of Palestine, near Damascus and the Hauran; Dhorme, as reported by Boyarin, favors Edom; and Pope, as reported there, leaves the question open.{iUz2}{jUz}
"""

tb=f"""**Tob** (Hebrew, "good") was a land east of the Jordan where Jephthah took refuge when his brothers drove him out, and which later sent men to help the Ammonites against David.«mt:Judges 11:3»«mt:Judges 11:5»«mt:2 Samuel 10:6»{iTo}{jTo}

## In the Bible

Jephthah "fled from his brothers and lived in the land of Tob; and empty men gathered to Jephthah and went out with him."«mt:Judges 11:3» When the Ammonites made war, "the elders of Gilead went to bring Jephthah from the land of Tob."«mt:Judges 11:5» In David's reign the Ammonites hired Aramean forces, among them twelve thousand men of Tob, under the name "Ish-tob",«mt:2 Samuel 10:6» which the Judaica renders "a man of Tob",{jTo} and the troops stood "by themselves in the field" at the battle.«mt:2 Samuel 10:8»

## Tob in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, notes that Jephthah gathered raiders in Tob and trained for war there, and that the land supplied twelve thousand men to the allies defeated by Israel. Ewing connects it with a land named in 1 Maccabees 5:13, where about a thousand Jews were killed, and with the "men of Tobit" of 2 Maccabees 12:17, and mentions Ptolemy's Thauba southwest of Zobah. Ewing reports that the Talmud identifies Tob with the district of Hippene, which would put it at Hippos (modern Susiyeh), east of the Sea of Galilee, and says the most likely identification is that of G. A. Smith with et-Taiyibeh, 10 miles south of Umm Qeis (Gadara), a name with the same meaning.{iTo}

B. Oded, in the Encyclopaedia Judaica, reads "a man of Tob" as most likely meaning the people of the land of Tob or a Tobite ruler, comparing the titles of Canaanite rulers in the El-Amarna tablets. Oded reports B. Mazar's suggestion that a place named in second-millennium documents, alongside cities of Bashan, points to the neighborhood of Taiyibeh, east of Edrei, and concludes that Tob seems to have been back country that served as an asylum for outlaws.{jTo}

## Location

Both works name a place called Taiyibeh but locate it differently: Ewing at et-Taiyibeh, 10 miles south of Umm Qeis, and Oded, following Mazar, in the vicinity of the settlement of Taiyibeh east of Edrei in Bashan. Ewing also reports the Talmudic identification with Hippos.{iTo}{jTo}
"""

ti=f"""**Tirhakah** (Egyptian *Taharqa*) was a king of the Twenty-Fifth, or Cushite, Dynasty of Egypt, named in the Bible as the "king of Cush" who marched against Sennacherib when the Assyrians were threatening Hezekiah's Jerusalem.«mt:2 Kings 19:9»{iTi}{jTi}

## In the Bible

The book of Kings reports that Sennacherib "heard concerning Tirhakah king of Cush" that he had come out to fight, and so "sent messengers to Hezekiah".«mt:2 Kings 19:9» Pinches cites Isaiah 37:9 as the parallel passage.{iTi}

## Tirhakah in the reference works

T. G. Pinches, in the International Standard Bible Encyclopedia, gives the hieroglyphic name Taharqa and the Assyrian forms Tarqu and Tarqu'u, and says Tirhakah was a son, apparently the favorite, of Piankhy II; Tirhakah left Napata at the age of 20, and his mother, following him north, found him crowned king of Egypt. Pinches places his accession about 693 BC and death in 667 BC, notes the chronological difficulty that the clash with the Assyrians is dated 701 BC, and records two explanations: Petrie's suggestion that Tirhakah acted for the reigning Pharaoh, his cousin, and the general opinion that the Assyrian and biblical writers have mingled two of Sennacherib's campaigns. Pinches then summarizes the later Assyrian invasions: Esarhaddon's entry into Memphis in 672 BC, Tirhakah's flight to Thebes before Ashurbanipal, and his death in Cush.{iTi}

I. Grumach, in the Encyclopaedia Judaica, dates Tirhakah to 690/89–664 BCE, fourth pharaoh of the Twenty-Fifth (Ethiopian) Dynasty, and judges the biblical references to appear to be an anachronism. By Grumach's reading of the passages and the Assyrian inscriptions, Hezekiah's revolt began in 703 BCE and Sennacherib's punitive campaign came in 701 BCE, so the pharaoh who unsuccessfully helped Hezekiah can only have been Tirhakah's brother and predecessor Shebitku, the Sithos of Herodotus. The Bible's wording is still not inappropriate, Grumach says, because the citations stand for the historical role of the whole Ethiopian dynasty, whose kings made a long, unsuccessful stand against Assyria; Tirhakah suffered the final defeat, when Egypt was invaded in 671 and 667 BCE, Tirhakah withdrew to Nubia, and Thebes was destroyed in 664. Grumach adds that Strabo listed Tirhakah among the heroes of antiquity.{jTi}

## Chronology

The two works part on the date of the Bible's Tirhakah. Pinches dates his reign from about 693 BC and offers two explanations of the earlier clash; Grumach dates it from 690/89 BCE and concludes that the pharaoh of 701 was Shebitku. Both works describe Esarhaddon's and Ashurbanipal's invasions of Egypt and Tirhakah's flight south.{iTi}{jTi}
"""

orp=f"""**Orpah** was a Moabite woman, married to one of the two sons of Elimelech and Naomi, who parted from Naomi on the road to Judah while her sister-in-law Ruth went on with Naomi.{P("Ruth",1)}{iOr}{jOr}

## In the Bible

After Elimelech's sons took wives in Moab, the book of Ruth says, "the name of the one was Orpah, and the name of the second Ruth — and they lived there about ten years."{P("Ruth",1)} When Naomi set out for Judah and urged her daughters-in-law to turn back, "Orpah kissed her mother-in-law, but Ruth clung to her."{P("Ruth",1)} Naomi then said to Ruth that her sister-in-law "has turned back to her people and to her gods."{P("Ruth",1)}

## Orpah in the reference works

The International Standard Bible Encyclopedia describes a Moabitess, whom it calls the wife of Mahlon, who unlike Ruth returned to her own people after escorting Naomi on her way to Judah. It says her name is supposed to come from the Hebrew word for "neck," meaning "stiff-necked" because of her turning back, while others take it to mean "gazelle."{iOr} The book of Ruth itself, however, names Ruth, not Orpah, as Mahlon's wife: "Ruth the Moabite, the wife of Mahlon, I have acquired as my wife".«mt:Ruth 4:10» The Judaica pairs the two sons with the two women without saying which was married to which, and on the book's own wording Orpah's husband would be Chilion.{jOr}

N. M. Sarna, in the Encyclopaedia Judaica, tells the same outline: the family left Bethlehem in Judah for Moab because of famine, Mahlon and Chilion married Orpah and Ruth, and after the deaths of the sons Orpah obeyed Naomi's urging to remain in Moab.{jOr}

The Aggadah section of the Encyclopaedia Judaica, which is a separate, unsigned section, makes Orpah a daughter of Eglon, king of Moab, and explains her name as coming from *oref*, "nape of the neck," for turning her back on her mother-in-law. In that tradition she is identified with the mother of four Philistine giants, of whom Goliath was one, granted her because she shed four tears for Naomi, and she was killed by David's general Abishai when she tried to keep him from reaching her son Ishbibenob.{jOr2}

## The name

Both works connect the name with the neck and with turning away; the ISBE also gives "gazelle" as an alternative.{iOr}{jOr}
"""

le=f"""**Lemuel** is the king named in the opening of Proverbs 31, to whom a mother's instruction is addressed; the identity of the king and the meaning of the word *massa* beside the name are both disputed.«mt:Proverbs 31:1»«mt:Proverbs 31:2»{iLe}{jLe}

## In the Bible

The chapter opens: "The words of Lemuel the king — the oracle with which his mother disciplined him."«mt:Proverbs 31:1» The mother's address begins "What, my son? And what, son of my womb? And what, son of my vows?"«mt:Proverbs 31:2» The preceding chapter opens in similar form, "The words of Agur son of Jakeh, the oracle."«mt:Proverbs 30:1»

## Lemuel in the reference works

J. F. Genung, in the International Standard Bible Encyclopedia, describes a king whose words, an oracle taught him by his mother, fill Proverbs 31:1–9, and says the acrostic poem that follows (31:10–31) may come from the same source. Genung notes that some propose to read *massa* as a proper name, "king of Massa," a son of Ishmael in Genesis 25:14, but observes that Agur's words in the previous chapter carry the same word with less reason to find a country in it.{iLe}

M. V. Fox and H. L. Ginsberg, in the Encyclopaedia Judaica, read Lemuel as apparently a foreign king whose mother's instruction is given in Proverbs 31:2–9. They divide verse 1 after *massa* rather than after *melekh*, making the man "Lemuel, king of Massa," a North Arabian tribe known from Genesis 25:14 and one of the Kedemite peoples whose wisdom the Israelites esteemed, as in the case of Agur son of Jakeh. The Judaica notes that the Septuagint recognized neither *Lemuel* nor *massa* as a proper noun, and that some modern scholars, including R. B. Y. Scott, followed it with emendations to read a warning to a king acting foolishly; the Judaica judges the readings of the Septuagint, Torczyner (Tur-Sinai) and Scott dubious in text or grammar.{jLe}

## The word *massa*

Both works cite Genesis 25:14 for Massa as a place or tribe. Genung retains "oracle" in both Proverbs 30 and 31; the Judaica adopts the proper name.{iLe}{jLe}
"""

pub([("uz","Uz","Land of Job; Aramean and Edomite name",uz,[]),
("tob","Tob","Land east of the Jordan where Jephthah took refuge",tb,[]),
("tirhakah","Tirhakah","Cushite king of Egypt named in Kings and Isaiah",ti,[]),
("orpah","Orpah","Moabite daughter-in-law of Naomi",orp,[]),
("lemuel","Lemuel","King of Proverbs 31",le,[])])
