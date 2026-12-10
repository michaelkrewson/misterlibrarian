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
iSi=isb('S/sinai','Sinai','C. R. Conder'); jSi=ej('sinai-mount','Sinai, Mount','O. Lipschitz and S. D. Sperling'); jSiG=ej('sinai-mount','Sinai, Mount','S. Gibson'); jSiA=ej('sinai-mount','Sinai, Mount','H. Freedman')
iOl=isb('O/olive-tree','Olive Tree','E. W. G. Masterman'); jOl=ej('olive','Olive','J. Feliks'); jOlG=ej('olive','Olive','S. Gilboa')
iSh=isb('S/shammah','Shammah','Horace J. Wolf'); jSh=ej('shammah','Shammah','S. Balter')
iMa=isb('M/maacah-maachah','Maacah; Maachah','W. Ewing'); jMa=ej('maacah','Maacah')

si=f"""**Mount Sinai** is the mountain in the wilderness where, in the book of Exodus, Jehovah appeared to Israel and gave the Law; it is also called Horeb, and its exact location is disputed.«mt:Exodus 19:20»{iSi}{jSi}

## In the Bible

In the third month after leaving Egypt the Israelites "came into the wilderness of Sinai."«mt:Exodus 19:1» On the third day "there were thunders and lightnings and a thick cloud on the mountain".«mt:Exodus 19:16» The text says that "Jehovah came down on Mount Sinai, to the top of the mountain, and Jehovah called Moses to the top of the mountain".«mt:Exodus 19:20» The appearance of the glory of Jehovah was "like a devouring fire on the top of the mountain".«mt:Exodus 24:17» Earlier, at the burning bush, Moses was told that the people would "serve God on this mountain."«mt:Exodus 3:12» The same mountain is called Horeb, as in the story of Elijah, who went forty days and nights "as far as the mountain of God, Horeb."«mt:1 Kings 19:8» Poetry recalls the mountain too: "Jehovah came from Sinai, and dawned upon them from Seir".«mt:Deuteronomy 33:2» The Song of Deborah says that the mountains quaked before Jehovah, "that Sinai".{P("Judges",5)}

## Mount Sinai in the reference works

C. R. Conder, in the International Standard Bible Encyclopedia, derives the name probably from a root meaning "to shine", counts 35 passages of the Old Testament that name Sinai, and a further 17 in which the same desert and mountain are called Horeb. Conder defends the traditional site, Jebel Musa (7,370 feet), because the plain of er Rachah to its northwest forms a natural camp large enough for Israel, because the neighborhood is well watered (Conder quotes the explorer F. W. Holland on this), and because the tradition runs back to the fourth century AD, with anchorites there by 365 and a monastery built by Justinian in 527. Conder rejects Lepsius's choice of Jebel Serbal and the view that Sinai lay in Midian, calling the latter impossible for travelers with women, children and flocks.{iSi}

O. Lipschitz and S. D. Sperling, in the Encyclopaedia Judaica, state that there is no Jewish tradition of where the mountain was and that its location may have been obscure already in the monarchy. They trace the identification with Jebel Serbal or Jebel Musa to the fourth century CE, and note that the nineteenth-century idea of a volcanic theophany moved the site to Arabia, a view held by some scholars, while comparison with other ancient Near Eastern theophanies removes the need for a volcano. They list candidate mountains along each proposed route of the Exodus and conclude that the multiple traditions in the Pentateuch make an identification impossible. They also report that, according to biblical scholars, the account of the events at Sinai does not reflect a historical occurrence but is a tale perhaps belonging to a festival of the covenant.{jSi}

S. Gibson, in the second edition's addition, notes that E. Anati has proposed Har Karkom in the Negev, an identification that has won few supporters although the site has unusual finds.{jSiG}

## In later tradition

H. Freedman, in the Aggadah section of the Encyclopaedia Judaica, records that the mountain was said to have five names, among them the mountain of God, Horeb and Sinai, and that the mountains quarreled over which should receive the Torah, until Sinai was chosen because no idolatry had been practiced on it, or because it modestly thought itself too low.{jSiA}

## Where the works differ

The two works differ on the site. Conder holds to Jebel Musa and fixes it partly from the "three days' journey" of Exodus 5:3«mt:Exodus 5:3» and the eleven days of Deuteronomy 1:2,{P("Deuteronomy",1)} while Lipschitz and Sperling call the three days a typological number, not a measure of distance, and judge Deuteronomy 1:2 too little to support even a plausible suggestion. They differ too on the fourth-century tradition: Conder calls it a constant tradition that agrees with the indications in the Old Testament, while Lipschitz and Sperling stress the gap between the biblical period and the rise of the tradition, which pointed to Jebel Serbal as well as Jebel Musa. Conder does not take up the question whether the account describes a historical event, which the Judaica article reports as a scholarly view that it does not.{iSi}{jSi}
"""

ol=f"""**Olive tree** (Olea europaea) is the evergreen tree whose fruit and oil were central to the economy of the land of Israel; it is the first tree named in the fable of the trees and the source of the olive leaf the dove brought to Noah.«mt:Genesis 8:11»«mt:Judges 9:8»{iOl}{jOl}

## In the Bible

A dove returned to Noah with "a freshly plucked olive leaf in her beak."«mt:Genesis 8:11» The promised land is "a land of olive oil and honey".«mt:Deuteronomy 8:8» In the fable of Jotham, "The trees went out to anoint a king over themselves," and the olive is the first they ask.«mt:Judges 9:8» The lamp in the tabernacle was to burn "pure, beaten olive oil for the light".«mt:Exodus 27:20» The prophet sees "two olive trees by it" beside the lampstand.«mt:Zechariah 4:3» The children round a table are "olive shoots around your table."«mt:Psalms 128:3» And Paul speaks of branches broken off, and a wild olive "grafted in among them".«mt:Romans 11:17»

## Olive tree in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, calls the olive one of the most characteristic and useful trees of Palestine, thinks it highly probable, from the Bible's references, the archaeology and the product's place in the economy, that the land is the home of the cultivated olive, and notes that the wild olive is native there. Masterman describes a slow-growing tree that needs years of patient labor, so that its planting implies settlement and peace, which Masterman says may have something to do with its being the emblem of peace. Masterman describes grafting onto wild stock at three years, flowering in May, harvest from September to December, beating with sticks, gleaning left to the poor, oil crushed in mills and used for food, medicine, anointing and lamps, and the abundance of ancient presses, such as those at Gezer, that shows cultivation was once more extensive. Masterman adds that grafting a wild olive branch into a fruitful tree would be contrary to Nature, citing Romans 11:17.{iOl}

J. Feliks, in the Encyclopaedia Judaica, describes the wild olive of Upper Galilee and Carmel, trees in Israel estimated to be a thousand years old, and the oil-rich fruit that turns from green to black. Feliks notes that the olive is among the seven species with which the land is blessed, that western Galilee, the territory of Asher, was especially rich in olives, that David appointed an overseer over the olive plantations of the Shephelah (1 Chronicles 27:28), and that the "olive plants" of Psalm 128:3 are the shoots sprouting from the roots. Feliks reports that the hard, beautifully grained wood suits small articles, but not furniture because of the hollow trunk. Feliks also describes the two harvest methods, beating the branches and picking by hand, the second being the usual one in the time of the Mishnah.{jOl}

S. Gilboa, in a later section of the same article, gives the modern figures for olive growing in Israel.{jOlG}

## Where the works differ

Both works describe the shoots from the roots, the beating of the branches and the gleaning left for the poor. They differ on the wood: Masterman calls it valuable for many forms of carpentry, while Feliks finds the hollow trunk unsuitable for furniture. They also differ in emphasis on the harvest, since Feliks says beating was the biblical method and plucking by hand the usual one in mishnaic times, while Masterman describes only the beating, with children climbing into the branches.{iOl}{jOl}
"""

sh=f"""**Shammah son of Agee** was a Hararite, one of David's three mighty men, who stood in the middle of a field of lentils and drove back the Philistines.«mt:2 Samuel 23:11»«mt:2 Samuel 23:12»{iSh}{jSh}

## In the Bible

The list of David's mighty men names "Shammah son of Agee the Hararite."«mt:2 Samuel 23:11» The Philistines gathered at "a plot of the field full of lentils", and the people fled.«mt:2 Samuel 23:11» Shammah "took his stand in the midst of the plot, and delivered it, and struck the Philistines; and Jehovah worked a great salvation."«mt:2 Samuel 23:12»

## Shammah in the reference works

Horace J. Wolf, in the International Standard Bible Encyclopedia, lists four men of the name; the third is the son of Agee, a Hararite, one of the "three mighty men" of David, who held the field against the Philistines. Wolf notes that the parallel passage in 1 Chronicles 11 ascribes the deed to Eleazar the son of Dodo, and that the later water-from-the-well-of-Bethlehem incident is often credited to Shammah and two others although the text says those three belong to "the thirty". Wolf adds that 2 Samuel 23:33 should be read "Jonathan, son of Shammah, the Hararite", with the word "son" accidentally omitted, and lists the Harodite Shammah of the thirty separately, probably a native of Harod.{iSh}

S. Balter, in the Encyclopaedia Judaica, lists the same men: an Edomite chief, the third son of Jesse (also called Shimeah, Shimei and Shimea), the son of Agee, and a Harodite. Balter says that the son of Agee, one of the three mighty men, single-handedly defeated the Philistines when they tried to invade a lentil field, notes that the parallel in 1 Chronicles has "barley" for "lentils" and wrongly attributes the feat to Eleazar, and says that the Harodite of the thirty is probably identical with the son of Agee.{jSh}

## Where the works differ

Both works record that the parallel in 1 Chronicles gives the deed to Eleazar, though only Balter mentions that it also has barley for lentils. They differ on the Harodite: Wolf lists the Harodite separately, as a member of the thirty, while Balter regards the Harodite as probably the same man as the son of Agee.{iSh}{jSh}
"""

ma=f"""**Maacah** (the queen mother) was called the daughter of Abishalom and was queen mother of Judah in the days of Abijah and Asa until Asa removed her for making a horror for the Asherah.«mt:1 Kings 15:2»«mt:1 Kings 15:13»{iMa}{jMa}

## In the Bible

Kings names the king Abijam, whom the reference works call Abijah,«mt:1 Kings 15:1» and gives his mother as "Maacah daughter of Abishalom."«mt:1 Kings 15:2» The mother of Asa is named in the same words.«mt:1 Kings 15:10» Of Asa's reform it says: "And even Maacah his mother: he removed her from being queen mother, because she had made a horror for the Asherah".«mt:1 Kings 15:13» Both reference works note that in Chronicles the mother is Maacah in 2 Chronicles 11 and 15, while 2 Chronicles 13:2 in the Hebrew text has Micaiah daughter of Uriel.{iMa}{jMa}

## Maacah in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, takes "daughter" to mean "granddaughter", since Tamar was Absalom's only daughter: if Tamar married Uriel of Gibeah, Maacah was her daughter, and Micaiah in Chronicles would be a copyist's error or a variant of Maacah. Ewing calls her a woman of strong personality whose influence was cast upon the side of idolatry, who kept her place in the palace until the reign of her grandson Asa, possibly acting as regent during Asa's minority, and who was finally degraded by Asa.{iMa}

The Encyclopaedia Judaica's article sets out the contradictions: a literal reading makes her Absalom's daughter, yet Absalom had only Tamar, and 2 Chronicles 13:2 in the Hebrew text has Micaiah daughter of Uriel. The article would correct that verse by the Septuagint, which reads Maacah daughter of Uriel, making her granddaughter of Absalom and grandmother of Asa, and notes that the Bible often uses "children" for "grandchildren". It then reports other views: W. Rudolph, following M. Noth, treats 2 Chronicles 13:2 as the original text of 1 Kings 15:2, making Abijah the son of Micaiah and Asa the son of a Maacah who was a literal daughter of an unknown Absalom, while S. Yeivin holds that Maacah is Abijah's mother, Micaiah is Asa's mother, and Asa was Abijah's half brother.{jMa}

## Where the works differ

Both works reach the reading of "daughter of Abishalom" as a granddaughter through Tamar and Uriel as the main solution, and both have Asa depose her. They differ on how many solutions are open: Ewing treats Micaiah as a copyist's error or variant of Maacah, while the Encyclopaedia Judaica lays out the Septuagint correction and two alternatives. In the view of Rudolph and Noth, Asa's mother is still Maacah while Abijah's mother becomes Micaiah; only Yeivin gives Asa a different mother from Maacah.{iMa}{jMa}
"""
pub([("mount-sinai","Mount Sinai","Mountain of the Law, also called Horeb",si,[]),("olive-tree","Olive tree","Source of the land's oil",ol,[]),("shammah-son-of-agee","Shammah (son of Agee)","One of David's three mighty men",sh,[]),("maacah-queen-mother","Maacah (queen mother)","Queen mother removed by Asa",ma,[])])
