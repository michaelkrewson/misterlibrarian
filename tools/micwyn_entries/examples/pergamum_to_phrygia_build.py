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
iPe=isb('P/pergamos-pergamum','Pergamos; Pergamum','E. J. Banks'); jPe=ej('pergamum','Pergamum','I. Gafni')
iNo=isb('N/nob','Nob','W. Ewing'); jNo=ej('nob','Nob','M. Avi-Yonah')
iBi=isb('B/bithynia','Bithynia','G. E. White'); jBi=ej('bithynia','Bithynia','A. Schalit')
iMi=isb('M/miletus','Miletus','E. J. Banks'); jMi=ej('miletus','Miletus','I. Gafni')
iPh=isb('P/phrygia','Phrygia','E. J. Banks'); jPh=ej('phrygia','Phrygia','I. Gafni')

pe=f"""**Pergamum** (also Pergamos) was the capital of the Attalid kings and later of the Roman province of Asia, a city of Mysia near the northwest coast of Asia Minor, and the seat of one of the seven congregations addressed in the book of Revelation.{P("Revelation",1)}«mt:Revelation 2:12»{iPe}{jPe}

## In the Bible

The scroll is to be sent to the seven congregations, "to Ephesus, and to Smyrna, and to Pergamum, and to Thyatira, and to Sardis, and to Philadelphia, and to Laodicea."{P("Revelation",1)} The message begins, "to the angel of the congregation in Pergamum write."«mt:Revelation 2:12» It says, "I know where you live — where Satan's throne is,"«mt:Revelation 2:13» and commends the congregation because "you did not deny my faith even in the days of Antipas, my witness, my faithful one, who was killed among you."«mt:Revelation 2:13»

## Pergamum in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, describes a city in the Caicus valley about 15 miles from the sea, with its acropolis, temples and theaters on the hill between two streams. Banks says Lysimachus left a treasure of 9,000 talents of gold there, which Philetaerus (283-263 BC) used to found the Attalid dynasty; that Attalus I (241-197 BC) was the first to take the title of king; that under Eumenes II (197-159 BC) the city reached its greatest height, with a library of 200,000 volumes, and that its most renowned structure was the 40-foot altar of Zeus; and that when Attalus III died in 133 BC he left his kingdom to Rome, so that after Aristonicus was defeated in 129 BC the province of Asia was formed with Pergamos as capital. Banks reports that the name gave "parchment" its word, that temples to Zeus, Dionysus, Athena and Asklepios stood there, that it was "Thrice Neokoros" with three temples of the emperor cult, that its people passed a decree in favor of the Jews in 130 BC, and that Antipas of Revelation 2:13 was the first Christian put to death by the Roman state. Banks reads "where Satan's throne is" as probably referring to the temples of the Roman emperors. Banks adds that the city fell to the Seljuks in 1304 and to the Turks in 1336, is now Bergama, and was excavated by Humann from 1879 to 1886, with the friezes of the altar of Zeus now in the Pergamon Museum in Berlin.{iPe}

I. Gafni, in the Encyclopaedia Judaica, dates the city's independence from the early third century BC and its prime to the first half of the second century BC, and says it came under direct Roman influence as part of the province of Asia after Attalus III died in 133 BC. Gafni cites Josephus's record of a decree of the people of Pergamum about relations with the Jewish nation, probably written in the time of John Hyrcanus I (about 113-112 BC), which assures friendship "remembering that in the time of Abraham, who was the father of all Hebrews, our ancestors were their friends"; Gafni takes such claims as an accepted mode of Greek diplomatic correspondence. Gafni adds that Herod the Great included the city among those given generous gifts, and that Cicero's reference to confiscated Temple funds shows a Jewish community there by the first century BC.{jPe}
"""

no=f"""**Nob** was a priestly town in Benjamin near Jerusalem, where David received bread and a sword from the priest Ahimelech while fleeing Saul, and which Saul's order destroyed.«mt:1 Samuel 21:1»«mt:1 Samuel 22:19»{iNo}{jNo}

## In the Bible

"David came to Nob, to Ahimelech the priest."«mt:1 Samuel 21:1» The priest gave him holy bread, "for there was no bread there but the bread of the presence."«mt:1 Samuel 21:6» Doeg the Edomite, stationed over Saul's servants, told Saul that he had seen David "coming to Nob, to Ahimelech son of Ahitub,"«mt:1 Samuel 22:9» and that "provisions he gave him, and the sword of Goliath the Philistine he gave him."«mt:1 Samuel 22:10»

On Saul's order Doeg fell upon the priests and put to death on that day "eighty-five men carrying a linen ephod,"«mt:1 Samuel 22:18» and the town itself was struck with the sword.«mt:1 Samuel 22:19» The text calls it "Nob, the city of the priests,"«mt:1 Samuel 22:19» and records that "one son of Ahimelech son of Ahitub escaped, and his name was Abiathar; and he fled after David."«mt:1 Samuel 22:20» W. Ewing cites Nehemiah 11:32, where Nob is named in a list of cities immediately after Anathoth, and Isaiah's account of the Assyrian advance on Jerusalem, which places Nob south of Anathoth.{iNo} The Encyclopaedia Judaica cites Isaiah 10:32 for Nob as the last stopping point, after Anathoth, of Sennacherib's northern army.{jNo}

## Nob in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, says that no place bearing the name has been found, so no sure identification is possible, but the district is indicated: Anathoth lies about 2½ miles northeast of Jerusalem, and Nob must lie between it and the city, at a point from which the city and the temple could be seen. Ewing describes the ridge Ras el-Mesharif, the "look-out" (2,665 feet), more than a mile north of Jerusalem, notes that Conder identifies it with Mount Scopus, where Titus camped, and proposes the small plateau just south of the ridge as a very probable site.{iNo}

M. Avi-Yonah, in the Encyclopaedia Judaica, says Nob was one of the towns resettled after the return from Babylon, that the Mishnah discusses the permissibility of high places at Nob (Zevahim 14:7), and that the ancient city is identified with a site on Mount Scopus near the Hebrew University's modern campus. Avi-Yonah notes that Abiathar, who escaped, later became high priest under David.{jNo}
"""

bi=f"""**Bithynia** was a province in the northwest of Asia Minor, on the Propontis and the Black Sea, which Paul's party tried to enter, and one of the provinces to which the first letter of Peter is addressed.«mt:Acts 16:7»{P("1 Peter",1)}{iBi}{jBi}

## In the Bible

Paul's party, having come alongside Mysia, were "trying to go on into Bithynia, and the Spirit of Jesus did not allow them."«mt:Acts 16:7» The first letter of Peter is addressed "to the chosen exiles of the Dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia."{P("1 Peter",1)}

## Bithynia in the reference works

G. E. White, in the International Standard Bible Encyclopedia, describes a coast province along the Propontis and the Black Sea, with the Sangarius as its one large river and the Mysian Olympus rising to 6,400 feet. White says the earliest discernible Bithynians were Thracian immigrants, that the country passed to Croesus and then Persia in 546 BC, became independent after Alexander and was ruled by kings from 278 to 74 BC, when the last king bequeathed it to Rome. White notes the cities Nicomedia, Prusa, Nicea and Chalcedon, and says Pliny, sent as governor in AD 111-113, found so many Christians that the heathen temples were almost deserted, which led to the correspondence with Trajan; that the first ecumenical council was held at Nicea and later ones at Chalcedon; and that Orchan chose Brousa as capital in 1326.{iBi}

A. Schalit, in the Encyclopaedia Judaica, says the Talmud identifies Bithynia with biblical Tubal (Yoma 10a), that there is information dated 139 BC of a Jewish settlement in Amysos, which belonged to its expanded territory, and that talmudic sources mention cheeses of Bet-Unyaki, identified with Bithynia, which were forbidden because most of the calves there were offered to idols. Schalit adds that the spread of Christianity at the beginning of the second century alarmed its governor, Pliny the Younger (about AD 112), who asked Trajan for instructions, and that Trajan's answer shaped Rome's policy toward Christianity for generations.{jBi}
"""

mi=f"""**Miletus** was an old Ionian Greek city on the coast of Caria near the mouth of the Meander River, where Paul met the elders of the Ephesian congregation and left a sick companion.«mt:Acts 20:15»«mt:Acts 20:17»«mt:2 Timothy 4:20»{iMi}{jMi}

## In the Bible

Paul's party sailed on, and "on the next we came to Miletus";«mt:Acts 20:15» and "from Miletus, having sent to Ephesus, he called over the elders of the congregation."«mt:Acts 20:17» When he had finished speaking, "kneeling down, he prayed with them all,"«mt:Acts 20:36» and "there was considerable weeping from all."«mt:Acts 20:37» They were "grieving most of all over the word that he had spoken, that they were about to see his face no more. And they escorted him to the ship."«mt:Acts 20:38» A later letter says, "Erastus remained at Corinth, and Trophimus I left sick at Miletus."«mt:2 Timothy 4:20»

## Miletus in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, says Miletus was an early trading post that is said to have founded 75 colonies, that the Persians took it in 494 BC and Alexander recovered it, and that it declined rapidly afterward. Banks explains that sediment from the Meander has nearly filled the gulf, so that the modern village of Palatia stands 6 miles from the coast, and that the changed coast line helps explain the travel in Acts 20; Banks notes that the theater, the largest in Asia Minor, is practically the only remaining object of unusual interest.{iMi}

I. Gafni, in the Encyclopaedia Judaica, says Alexander captured Miletus in 334 BC and cites a document in Josephus saying that its inhabitants in the Roman period attacked the Jews, "forbidding them to observe their Sabbaths, perform their native rites or manage their produce [tithes] in accordance with their custom," until the Roman proconsul Publius Servilius Galba ruled for restoring their rights. Gafni notes an inscription from the Roman theater referring to "the place of the Jews who are also called God-fearing," and that some think a ruined building of the late Roman-Byzantine period was a synagogue.{jMi}
"""

ph=f"""**Phrygia** was a large mountainous country of central Asia Minor, later divided between the Roman province of Asia and Galatia, which Paul traversed and whose Jews were among those in Jerusalem at Pentecost.«mt:Acts 2:1»«mt:Acts 2:10»«mt:Acts 16:6»«mt:Acts 18:23»{iPh}{jPh}

## In the Bible

The list of those present in Acts 2 includes "Phrygia and Pamphylia, Egypt and the parts of Libya around Cyrene."«mt:Acts 2:10» Paul and his companions "went through Phrygia and the Galatian country,"«mt:Acts 16:6» and later Paul went out, "passing through the Galatian country and Phrygia in order, strengthening all the disciples."«mt:Acts 18:23»

## Phrygia in the reference works

E. J. Banks, in the International Standard Bible Encyclopedia, says the name comes from the Phryges, a tribe from Thrace that invaded the country and absorbed earlier peoples, among them the Hittites; Banks notes rock-hewn tombs, including those called by the names of the kings Midas and Gordius. Banks writes that in Roman times it was divided into Galatian Phrygia (a small strip along the Pisidian mountains with Antioch, Iconium and Apollonia) and the larger Asian Phrygia, and that about AD 295 the parts were known as Phrygia Prima and Phrygia Secunda. Banks says Christianity was introduced by Paul and Barnabas but spread slowly there, and that churches were later founded at Colossae, Laodicea and Hierapolis.{iPh}

I. Gafni, in the Encyclopaedia Judaica, says a Jewish community existed in Phrygia by the end of the third century BC, when, according to Josephus, Antiochus III transported 2,000 Jewish families from Mesopotamia and Babylonia to the fortresses and important places of Phrygia and Lydia as military settlers, with their own laws and tax exemptions. Gafni reports that funds gathered at Apamea and Laodicea for the Temple were confiscated in 62-61 BC by the Roman governor Flaccus, and that Jewish grave inscriptions found in Phrygia include one of AD 248-49 invoking the curses of Deuteronomy and a tomb at Hierapolis naming a fee payable to the Jewish community in Jerusalem.{jPh}
"""

pub([("pergamum","Pergamum","The Attalid capital and congregation of Revelation",pe,[]),
("nob","Nob","The priestly town where David received bread",no,[]),
("bithynia","Bithynia","The Black Sea province Paul's party was kept from",bi,[]),
("miletus","Miletus","The Ionian port of Paul's farewell",mi,[]),
("phrygia","Phrygia","The highland country of Asia Minor",ph,[])])
