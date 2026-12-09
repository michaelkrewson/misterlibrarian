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
iDa=cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "Dan (2)" (W. Ewing)','https://www.internationalstandardbible.com/D/dan-%282%29.html'); jDa=ej('dan','Dan','M. Avi-Yonah and S. Gibson')
iDo=isb('D/dor-dora','Dor; Dora','H. Porter'); jDo=ej('dor','Dor','S. Gibson')
iCs=isb('C/caesarea','Caesarea','W. Ewing'); jCs=ej('caesarea','Caesarea','M. Avi-Yonah')
iCr=isb('C/crete','Crete','W. M. Calder'); jCr=ej('crete','Crete','S. Marcus')
iGl=isb('G/galilee','Galilee','W. Ewing'); jGl=ej('galilee','Galilee','M. Avi-Yonah')
Mk1=P("Mark",1); Ju1=P("Judges",1); Ti1=P("Titus",1); Ac1=P("Acts",1)

dan=f"""**Dan** was a city near the sources of the Jordan in the far north of the land, originally called Laish, captured and renamed by the tribe of Dan, the northern limit of the phrase "from Dan to Beersheba," and the site of one of Jeroboam's two calf images.«mt:Judges 18:29»«mt:Judges 20:1»«mt:1 Kings 12:29»{iDa}{jDa}

## In the Bible

The Danites "came upon Laish, upon a people quiet and secure," and "burned the city with fire";«mt:Judges 18:27» "there was no one to deliver them, for it was far from Sidon."«mt:Judges 18:28» Then: "They named the city Dan, after the name of Dan their father, who was born to Israel; but Laish was the name of the city before."«mt:Judges 18:29» Israel assembled "from Dan to Beersheba."«mt:Judges 20:1» Of Jeroboam's two calf images: "he set the one in Bethel, and the other he put in Dan,"«mt:1 Kings 12:29» and "the people went before the one, as far as Dan."«mt:1 Kings 12:30» Ben-hadad, at Asa's request, "struck Ijon and Dan and Abel-beth-maacah and all Chinneroth."«mt:1 Kings 15:20» The name appears earlier than the founding story: Abram "gave chase as far as Dan,"«mt:Genesis 14:14» and Jehovah showed Moses "all the land — Gilead, as far as Dan."«mt:Deuteronomy 34:1»

## Dan in the reference works

W. Ewing says the city's ancient name was Laish or Leshem, that it was probably an outlying settlement of Tyre or Sidon whose peaceful traders were defenseless against the Danite raiders, and that it lay in the valley near Beth-rehob. Ewing identifies it with Tell el-Qadi, a mound forty to eighty feet high in the plain west of Banias, where the largest of the Jordan's springs rises, Qadi being the exact Arabic equivalent of the Hebrew Dan, and reports that Eusebius places it four Roman miles from Paneas. Ewing says the Danite sanctuary lasted as long as the house of God was in Shiloh, that its priesthood stayed in the family of Jonathan until the conquest by Tiglath-pileser, that Dan fell to Ben-hadad of Syria, was regained by Jeroboam II, and shared the country's fate at the hands of Tiglath-pileser.{iDa}

M. Avi-Yonah and S. Gibson write that Laish appears in the Egyptian Execration Texts of the early eighteenth century BC and in the list of Thutmose III's conquests, that the Bible calls the city Dan anachronistically in the accounts of Abraham's pursuit and of Moses' view of the land, and that Tiglath-pileser III's conquest in 733 BC ended the sanctuary. They say excavations begun in 1966 under Avraham Biran confirmed the identification with Tell al-Qadi (Tel Dan) through a bilingual Greek and Aramaic inscription "To the God who is in Dan," and uncovered Early Bronze fortifications, a Middle Bronze triple-arched mud-brick gateway, a fourteenth-century tomb with Mycenaean imports, and in the ninth century fortifications, gates and a stone-paved piazza with standing stones. They add that fragments of an Aramaic stele found there, mentioning the "king of Israel" and the "house of David," have been the subject of various interpretations, which they list in a bibliography.{jDa}
"""

dor=f"""**Dor** was a Canaanite coastal city south of Mount Carmel, in the territory assigned to Manasseh, which Israel did not drive out; it was later a Sidonian colony and a Solomonic district seat.«mt:Joshua 17:11»«mt:1 Kings 4:11»{iDo}{jDo}

## In the Bible

Jabin of Hazor sent word to the kings "in the regions of Dor on the west."«mt:Joshua 11:2» Joshua's list of defeated kings includes "the king of Dor, in the region of Dor."«mt:Joshua 12:23» Of Manasseh's holdings: "Manasseh had, within Issachar and Asher, Beth-shean and its towns, and Ibleam and its towns, and the inhabitants of Dor and its towns."«mt:Joshua 17:11» Judges says Manasseh "did not drive out Beth-shean and its daughter-towns," nor "the inhabitants of Dor and its daughter-towns."{Ju1} Among Solomon's officials: "the son of Abinadab, in all the heights of Dor; Taphath, the daughter of Solomon, was his wife."«mt:1 Kings 4:11»

## Dor in the reference works

H. Porter describes Dor as a town on the coast about eight miles north of Caesarea, occupied from the earliest times by Canaanites and probably Phoenician, said by tradition to be a Sidonian colony, valued for the shellfish used in Tyrian purple. Porter says a tribe of the northern peoples that settled the coast in the twelfth century BC occupied it, that Tiglath-pileser III reduced it and set a governor over it, that Pompey made it free and joined it to the province of Syria, that it was of little importance later, and that it is now a miserable village among the ruins.{iDo}

S. Gibson writes that the earliest known mention of Dor is in an Egyptian inscription from Nubia of the time of Rameses II, that it fell in the twelfth or eleventh century BC to the Sikila (Tjekker), one of the Sea Peoples, that Tiglath-pileser III's conquest in 732 BC made it the seat of an Assyrian province, and that in the Persian period it was a Sidonian colony and in the early Hellenistic period a Ptolemaic royal fortress. Gibson reports that Ephraim Stern excavated the tell from 1980 to 2000 and found an Israelite city wall and gates beneath Persian and Hellenistic ones, including a four-chamber gate of the ninth to eighth centuries BC whose destruction is ascribed to the Assyrians in 734 BC, a Hellenistic dyeing installation with large quantities of murex shells, and, in the lower city, Claudine Dauphin's excavation of an episcopal basilica of the fourth century AD built over a Graeco-Roman sanctuary.{jDo}
"""

cae=f"""**Caesarea** was the harbor city that Herod the Great built on the coast between modern Tel Aviv and Haifa, the seat of the Roman governors of Judea, where Peter met Cornelius, where Philip lived, and where Paul was imprisoned.«mt:Acts 10:1»«mt:Acts 21:8»«mt:Acts 23:23»{iCs}{jCs} It is distinct from Caesarea Philippi in the north.

## In the Bible

Luke records that "Philip was found at Azotus, and passing through, he was bringing the good news to all the cities until he came to Caesarea."«mt:Acts 8:40» "Now there was a certain man in Caesarea named Cornelius, a centurion of the cohort called Italian."«mt:Acts 10:1» Herod Agrippa, "going down from Judea to Caesarea, he spent time there,"«mt:Acts 12:19» and there died.«mt:Acts 12:23» Of Saul at Jerusalem, "the brothers learned of it" and "brought him down to Caesarea and sent him off to Tarsus."«mt:Acts 9:30» Paul and his companions came "to Caesarea, and having entered the house of Philip the evangelist, who was one of the Seven, we stayed with him."«mt:Acts 21:8» The order was given for soldiers "to go as far as Caesarea" with Paul for the governor Felix,«mt:Acts 23:23» and Festus later "answered that Paul was being kept at Caesarea."«mt:Acts 25:4»

## Caesarea in the reference works

W. Ewing says the ruins, still called Qaisariyeh, lie about thirty miles north of Jaffa, that Herod built the city on the site of Strato's Tower and named it Caesarea Sebaste for Augustus, and that its great work was an artificial harbor with a breakwater formed by letting down stones fifty feet long into twenty fathoms of water; Ewing calls Josephus's comparison of the harbor to the Piraeus an exaggeration. Ewing adds that it became the residence of the Roman procurator, that riots between Gentiles and Jews there gave rise to the war, that Vespasian was hailed emperor there, and that Eusebius was bishop there (313–40); Ewing says the city passed into Muslim hands in 638, changed hands in the Crusades, and was finally overthrown by Sultan Baybars in 1265.{iCs}

M. Avi-Yonah writes that it was originally Straton's Tower, after Straton, probably a ruler of Sidon in the fourth century BC, that Alexander Yannai captured it in 96 BC, that Augustus returned it to Herod, who enlarged it and inaugurated it about 13 BC with a deep sea harbor called Sebastos, and that after Archelaus's banishment in AD 6 it became the seat of the Roman procurators. Avi-Yonah says the population was half Gentile and half Jewish and their divergent claims to citizenship led to frequent disputes, that Vespasian made it his headquarters in the Jewish war and later a Roman colony, that Origen and Eusebius made it a center of Christian learning, that R. Abbahu led its Jewish community before the Roman governor, and that it was the last Palestinian city to fall to the Muslims, in 640. Among the finds, Avi-Yonah lists the first epigraphic mention of Pontius Pilate.{jCs}
"""

cre=f"""**Crete** is the large Greek island on the south side of the Aegean, which the Bible mentions as the place where Paul's ship sheltered on the voyage to Rome, where Titus was left to appoint elders, and which many scholars identify with Caphtor, the home of the Philistines.«mt:Acts 27:7»{Ti1}{iCr}{jCr}

## In the Bible

At Pentecost the listeners include "Cretans and Arabs."«mt:Acts 2:11» On the voyage to Rome, "we sailed under Crete, off Salmone,"«mt:Acts 27:7» "we came to a certain place called Fair Havens,"«mt:Acts 27:8» and "since the harbor was unsuitable for wintering, the majority gave counsel to set sail from there, if somehow they could reach Phoenix and winter there, a harbor of Crete."«mt:Acts 27:12» Paul writes to Titus: "For this reason I left you behind in Crete, that you might set right what was left undone and appoint elders in every town."{Ti1} Of the Cretans he quotes: "Cretans are always liars, evil beasts, lazy gluttons."{Ti1} The Old Testament names the Cherethites among the Philistines: "I will cut off the Cherethites and make the remnant of the seacoast perish."«mt:Ezekiel 25:16»

## Crete in the reference works

W. M. Calder describes Crete as about 156 miles long, with a mountain chain rising to 8,193 feet at Mount Ida, and calls it a center of Mediterranean civilization in an early age on the evidence of the excavations at Knossos. Calder says the island was annexed by Metellus in 67 BC and linked with Cyrene as a Roman province, that Jews there secured Roman protection in 141 BC, and that the Old Testament Cherethites are usually taken to mean Cretans, the name being connected with Caphtor. Calder says Paul's ship took shelter off the south coast and the narrative does not say that Paul landed; and that the line Paul quotes in Titus is from the Cretan poet Epimenides, whose view of the Cretans was the one current in antiquity.{iCr}

S. Marcus writes that Crete is apparently identical with the biblical Caphtor, the original home of the Philistines (Deuteronomy 2:23; Jeremiah 47:4; Amos 9:7), that David's bodyguard of Cherethites and Pelethites was probably composed of Philistines and Cretans, that the earliest evidence of a Jewish community there is a circular letter of the Roman Senate in 142 BC (1 Maccabees 15:23) forwarded to Gortyna, and that the Saracens, who invaded in 823, founded a fortified city whose ditch, khandak, gave the name Candia.{jCr}
"""

gal=f"""**Galilee** is the northern region of the land of Israel, west of the Jordan and the lake called the Sea of Galilee, whose name means "circle" or "district"; it is the region of Nazareth and of most of Jesus' ministry, and Matthew, quoting Isaiah, calls it "Galilee of the nations."«mt:Matthew 4:15»{iGl}{jGl}

## In the Bible

Kedesh is placed "in Galilee, in the hill country of Naphtali."«mt:Joshua 20:7» Solomon "gave Hiram twenty cities in the land of Galilee."«mt:1 Kings 9:11» Matthew says that when Jesus heard that John had been handed over, "he withdrew into Galilee,"«mt:Matthew 4:12» settled in Capernaum, and quotes Isaiah on "Galilee of the nations,"«mt:Matthew 4:15» and "he went about in all Galilee, teaching in their synagogues and proclaiming the good news of the kingdom."«mt:Matthew 4:23» Mark says: "Jesus came from Nazareth of Galilee and was baptised in the Jordan by John."{Mk1} Peter is told: "You too were with Jesus the Galilean."«mt:Matthew 26:69» Others say: "Are you from Galilee too? Search and see: no prophet arises from Galilee."«mt:John 7:52» After the resurrection, "Men of Galilee, why do you stand looking into heaven?"{Ac1} Later, "the congregation throughout all Judea and Galilee and Samaria had peace."«mt:Acts 9:31»

## Galilee in the reference works

W. Ewing says the name seems originally to have meant the territory of Naphtali, was applied under Solomon to a wider region including Asher, and was given as "Galilee of the nations" because the population was a mixture of Jews and others; that after the Assyrian conquest the non-Jewish element must have increased rapidly; and that after the exile it was the most northerly of the three divisions of western Palestine, divided into Lower and Upper Galilee and bounded, in Josephus's description, by Phoenicia and Syria. Ewing says the population was probably a mixture of Aramaean, Iturean, Phoenician and Greek elements, and quotes Josephus's view that the Galileans were inured to war from infancy. Ewing writes that Herod Antipas, tetrarch from 4 BC, founded Tiberias as his capital, and that after the fall of Jerusalem Galilee became the home of Jewish learning, with the Mishnah written down and the Jerusalem Talmud composed at Tiberias.{iGl}

M. Avi-Yonah writes that Galilee is derived from the Hebrew galil, "circle," and appears in the Zeno papyri of 259 BC, and that in biblical times it was divided among Asher, Zebulun, Naphtali and Issachar. Avi-Yonah says Tiglath-pileser III conquered it in 732 BC and made it the Assyrian province of Magiddu, that it entered the Hasmonean kingdom under Judah Aristobulus I in 104 BC and rapidly became completely Jewish, and that Herod was governor of Galilee for a time under Hyrcanus II. Avi-Yonah says Josephus defended it in the revolt of 66 and lost it to Vespasian in 67, and that after the expulsion of Jews from Judea Galilee was the stronghold of Judaism in the land through the Mishnaic and Talmudic periods, with the Sanhedrin settling in Sepphoris and finally Tiberias, and with the remains of a score of synagogues and the necropolis at Bet She'arim as evidence of its vitality.{jGl}
"""

pub([("dan-city","Dan (city)","The northern city once called Laish",dan,[]),
("dor","Dor","The Canaanite harbor city south of Carmel",dor,[]),
("caesarea-maritima","Caesarea (on the coast)","Herod's harbor city and Roman capital",cae,[]),
("crete","Crete","The island of Fair Havens and of Titus",cre,[]),
("galilee","Galilee","The northern region of Nazareth and Capernaum",gal,[])])
