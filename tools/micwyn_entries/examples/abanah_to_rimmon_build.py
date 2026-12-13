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
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)

iAb=isb('A/abanah','Abanah','C. H. Thomson'); jPh=cite('Jewish Encyclopedia, "Pharpar" (E. G. Hirsch and S. Ochser)',JE+'12088-pharpar')
ab=f"""**Abanah and Pharpar** are the two rivers of Damascus that Naaman the Syrian held to be better than all the waters of Israel.«mt:2 Kings 5:12»{iAb}

## In the story of Naaman

Naaman, commander of the army of the king of Aram, had a scaly disease.«mt:2 Kings 5:1» When Elisha sent word that he should wash seven times in the Jordan,«mt:2 Kings 5:10» Naaman asked angrily, "Are not Amanah and Pharpar, the rivers of Damascus, better than all the waters of Israel? May I not wash in them and be clean?"«mt:2 Kings 5:12» In the end he did dip in the Jordan, and was clean.«mt:2 Kings 5:14»

## The name

The first river appears as *Abanah* and as *Amanah*. C. H. Thomson judges Amanah, perhaps meaning the constant or perennial stream, the better reading on the whole, though both forms may have been in use.{iAb}

## The Barada

The Abanah is identified with the stream the Greeks called Chrysorrhoas, the modern Nahr Barada.{iAb} It rises in the Antilebanon, is more than doubled in volume by the water of the spring at Ain Fijeh, passes through a gorge to Damascus, and there fans out into many channels across the plain before losing itself in marshes about 18 miles east of the city.{iAb} Thomson calls its value to Damascus, as a source of fertility and of charm, inestimable.{iAb}

## The Pharpar

The second river flows from Mount Hermon south of Damascus, turns southeast and ends in the lakes of the plain.{jPh} Hirsch and Ochser report that W. M. Thomson, author of *The Land and the Book*, identifies it with the Awaj, while G. A. Smith and Socin take it for the Sabirani, which joins the Awaj before reaching the lakes.{jPh}
"""

iKv=isb('K/kings-vale',"King's Vale",'E. W. G. Masterman')
kv=f"""**The King's Valley** was a valley, evidently near Salem, where Abram was met by the king of Sodom and where Absalom later set up a monument to himself.«mt:Genesis 14:17»«mt:2 Samuel 18:18»{iKv}

## In the Bible

After Abram's victory over Chedorlaomer, the king of Sodom went out to meet him "at the Valley of Shaveh (that is, the King's Valley)".«mt:Genesis 14:17» Melchizedek king of Salem came to him with bread and wine.«mt:Genesis 14:18» Long afterwards Absalom, saying that he had no son to keep his name in remembrance, set up a pillar "in the king's valley" and called it by his own name.«mt:2 Samuel 18:18»

## Location

Masterman reasons that if Salem is Jerusalem, Absalom's pillar stood near that city, and notes that Josephus places it two stadia from Jerusalem.{iKv} The pillar was probably a rough upright stone, and its site is lost.{iKv} The rock-cut monument in the Kidron valley that bears Absalom's name is much later, and Masterman holds that the Kidron ravine cannot be the King's Valley.{iKv}
"""

iMz=isb('M/mizpah-mizpeh','Mizpah; Mizpeh','W. Ewing')
mz=f"""**Mizpeh of Moab** was the town where David brought his father and mother to the king of Moab for safety while Saul was pursuing him.«mt:1 Samuel 22:3»{iMz}

## In the Bible

After escaping to the cave of Adullam,«mt:1 Samuel 22:1» David went to Mizpeh of Moab and asked the king to let his parents stay, "until I know what God will do for me".«mt:1 Samuel 22:3» They stayed with the king of Moab all the time that David was in the stronghold,«mt:1 Samuel 22:4» until a prophet told him to leave it and go into Judah.«mt:1 Samuel 22:5»

## Name and location

The name means an *outlook* or *watchtower*, and several places bore it, naturally on high ground with wide views.{iMz} Ewing says that this one may possibly be the town at modern Kerak, where David would naturally go to speak with the king, but that nothing is certain. Ewing also raises the possibility that "the stronghold" in the story should be read as *Mizpah*.{iMz}
"""

iEt=isb('E/etam','Etam','E. W. G. Masterman'); jEt=ej('etam','Etam','Michael Avi-Yonah')
et=f"""**The Rock of Etam** was the rock in Judah in whose cleft Samson stayed after striking the Philistines, and from which the men of Judah took him bound.«mt:Judges 15:8»«mt:Judges 15:13»{iEt}

## In the story of Samson

Samson struck the Philistines "leg on thigh, a great slaughter", and went down to stay in the cleft of the rock of Etam.«mt:Judges 15:8» Three thousand men of Judah came there to him, reminding him that the Philistines ruled over them.«mt:Judges 15:11» He had them swear not to attack him themselves, and they bound him with two new ropes and brought him up from the rock.«mt:Judges 15:12»«mt:Judges 15:13»

## Location

The rock was apparently in the low hill country of Judah.{iEt} Masterman reports the proposal of Beit Atab, near Zorah, but thinks that a cavern high on the cliffs of the Wadi Ismain suits the story better.{iEt} Avi-Yonah notes that some scholars identify the cleft with Iraq Ismain, southeast of Zorah.{jEt} There was also a town of Etam near Bethlehem, fortified by Rehoboam,{jEt} and Masterman thinks it quite possible that the rock belongs to the same place.{iEt}
"""

iRg=isb('R/rimmon-%282%29','Rimmon (2)','Nathan Isaacs'); jRg=ej('rimmon','Rimmon','Chayim Cohen')
hr=f"""**The house of Rimmon** was the temple of the god Rimmon, where the king of Aram bowed down, attended by Naaman, the commander of his army.«mt:2 Kings 5:1»«mt:2 Kings 5:18»{jRg}

## In the story of Naaman

Cured of his scaly disease,«mt:2 Kings 5:14» Naaman declared that he would offer sacrifice to no god but Jehovah,«mt:2 Kings 5:17» and asked pardon for one thing: when his lord went into the house of Rimmon and leaned on his hand, he too would be bowing down there.«mt:2 Kings 5:18» The prophet answered, "Go in peace."«mt:2 Kings 5:19»

## The god

Cohen writes in the Encyclopaedia Judaica that Rimmon was apparently a title used in Damascus for the chief Aramean god, Hadad.{jRg} Akkadian texts call the weather god Adad by the name Rammanu, perhaps from a word meaning *to thunder*, and it is thought that the Arameans transferred that name to their own chief god.{jRg} Nathan Isaacs notes that Rimmon has been identified with the Assyrian god of wind, rain and storm, and calls the meaning of the name doubtful.{iRg}

The word forms part of the names Tabrimmon and Hadadrimmon.{jRg} Tabrimmon's son Ben-hadad was king of Aram in Damascus in the time of Asa.«mt:1 Kings 15:18»
"""

pub([("abana-pharpar","Abanah and Pharpar","The two rivers of Damascus",ab,[]),
("kings-valley","The King's Valley","Where Abram was met and Absalom set up a pillar",kv,[]),
("mizpeh-moab","Mizpeh of Moab","Where David left his parents for safety",mz,[]),
("rock-of-etam","The Rock of Etam","Samson's refuge in Judah",et,[]),
("house-of-rimmon","The House of Rimmon","The temple of the god of Damascus",hr,[])])
