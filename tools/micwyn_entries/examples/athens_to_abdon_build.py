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
iAt=isb('A/athens','Athens','J. E. Harry'); jAt=ej('athens','Athens','M. Stern')
iAs=isb('A/ashkelon','Ashkelon','H. Porter'); jAs=ej('ashkelon','Ashkelon','M. Avi-Yonah and S. Gibson')
iAn=isb('A/antioch-in-syria','Antioch, in Syria','C. H. Thomson'); jAn=ej('antioch','Antioch','A. Haim and D. Kushner')
iBa=isb('B/bahurim','Bahurim','W. Ewing')
iAb=isb('A/abdon-%281%29','Abdon (1)','W. J. Beecher'); jAb=ej('abdon','Abdon')
Ju1=P("Judges",1); Sa1=P("2 Samuel",1); Ga2=P("Galatians",2)

ath=f"""**Athens** is the celebrated metropolis of Attica, now the capital of Greece, where the apostle Paul spoke to the philosophers and to the court of the Areopagus.«mt:Acts 17:15»«mt:Acts 17:22»{iAt}{jAt}

## In the New Testament

Paul's escorts "brought him as far as Athens."«mt:Acts 17:15» The text says: "while Paul was waiting for them in Athens, his spirit was provoked within him as he saw that the city was full of idols."«mt:Acts 17:16» The text says he "was reasoning in the synagogue with the Jews and the worshipers, and in the marketplace every day with those who happened to be there."«mt:Acts 17:17» Then "some of the Epicurean and Stoic philosophers engaged him,"«mt:Acts 17:18» and they led him to the Areopagus.«mt:Acts 17:19» The text remarks that "all Athenians and the foreigners living there had time for nothing other than telling or hearing something newer."«mt:Acts 17:21»

Paul began: "Men of Athens, in every respect I see you as very much given to the fear of divinities."«mt:Acts 17:22» He said he had found "an altar on which had been inscribed,"«mt:Acts 17:23» "To an unknown god."«mt:Acts 17:23» The response was divided: "some began to jeer, but others said,"«mt:Acts 17:32» "We will hear you about this again."«mt:Acts 17:32» Of those who joined him: "Dionysius the Areopagite and a woman named Damaris, and others with them."«mt:Acts 17:34» In his first letter to the Thessalonians Paul writes that "we thought it good to be left behind at Athens alone."«mt:1 Thessalonians 3:1»

## Athens in the reference works

J. E. Harry describes the ancient metropolis of Attica, joined to its harbor Peiraeus by two long walls, and describes a route into the city for Paul: past the Ceramicus, the Theseum and the Agora, just north of the Acropolis, a steep hill 200 feet high that Cimon began and Pericles completed as a sanctuary for the patron goddess. Harry says Paul met the Stoics in the Stoa Poecile, the "Painted Portico," and preached at the Court of the Areopagus where Socrates had faced his accusers in 399 BC. Harry says the population was at least a quarter of a million, that under Roman rule Athens was granted local independence in recognition of its history and became the university city of the Roman world, and that Philo calls the Athenians "keenest in intellect" and Josephus calls them the most god-fearing of the Greeks. Harry also sketches the earlier history, from the death of Codrus in 1068 BC after which the governing power was entrusted to an archon, through Draco, Solon, the Persian wars, the Peloponnesian War and the defeat at Chaeronea in 338 BC.{iAt}

M. Stern says Athens occupied a position of secondary importance in ancient Jewish history compared with Alexandria, Antioch, Rome and Cyrene, but that relations with Palestine can be traced to the beginning of the sixth century BC. Stern says large quantities of Attic pottery have been found in the region exposed to Athenian economic influence in the Persian era, and that coins minted under the Persian governors bore an owl resembling the Attic drachma. Stern cites a contract of 259 BC witnessed by "Heraklitus son of Phillip the Athenian," and says an Athenian commanded the troops Antiochus Epiphanes sent to Palestine to enforce his religious policies (2 Maccabees 6:1). Stern says Josephus records a resolution of the Athenians honoring the high priest Hyrcanus, which Josephus relates to Hyrcanus II and which most modern scholars attribute to Hyrcanus I, specifically to 106/5 BC.{jAt}

Stern says concrete information on a Jewish community in Athens begins in the first century AD, when Agrippa I mentions Attica among the places inhabited by Jews, and when Paul found at the synagogue "devout Gentiles" beside the Jews. Stern says inscriptions show Samaritans and Jews living in Athens, including one Jerusalemite, that Philo refers to Athens with profound respect, and that the Midrash on Lamentations tells stories, many beginning "An Athenian came to Jerusalem," to emphasize the wit of the Jerusalem Jews over the Athenians.{jAt}
"""

ash=f"""**Ashkelon** is a seaport between Jaffa and Gaza, one of the five chief cities of the Philistines.«mt:Joshua 13:3»{iAs}{jAs}

## In the Bible

The five lords of the Philistines are listed as "the Gazite, and the Ashdodite, the Ashkelonite, the Gittite, and the Ekronite."«mt:Joshua 13:3» "Judah captured Gaza and its territory, and Ashkelon and its territory, and Ekron and its territory."{Ju1} (Avi-Yonah and Gibson note that the Septuagint of this verse says Ashkelon, Gaza and Ekron were not taken.) In the story of Samson, "the spirit of Jehovah rushed on him, and he went down to Ashkelon."«mt:Judges 14:19» When the Philistines returned the ark with an offering, the text counts "for Ashkelon one."«mt:1 Samuel 6:17» David's lament says: "proclaim it not in the streets of Ashkelon."{Sa1} The prophets speak of the city's fall: "Ashkelon a desolation,"«mt:Zephaniah 2:4» and "Ashkelon will see and be afraid."«mt:Zechariah 9:5»

## Ashkelon in the reference works

H. Porter says the city is mentioned in the Tell el-Amarna Letters, which refer to a king named Yitia, that it revolted against Rameses II and was subdued, and that Tiglath-Pileser III names it among his tributaries. Porter says the Maccabean leader Jonathan captured it (1 Maccabees 10:86; 11:60), that Herod the Great was born there, that it was the seat of a bishopric in the fourth century AD, and that it was taken by the Crusaders and then by Saladin in 1187.{iAs}

M. Avi-Yonah and S. Gibson say the name is probably Western Semitic and may derive from a root meaning "to weigh," indicating a mercantile center, and that the city is first mentioned in the Egyptian Execration Texts. They say it revolted against Ramses II about 1280 BC, was captured again by Merneptah about 1229 BC, and was taken by the Philistines toward the middle of the 12th century BC. They say the Assyrians brought it under their suzerainty under Tiglath-Pileser III in 734 BC, that Sennacherib's account of 701 BC describes its submission, that Nebuchadnezzar destroyed it and deported many inhabitants (Jeremiah 47:5–7), and that under the Ptolemies it became a free port and an autonomous city with a flourishing Jewish community.{jAs}

Avi-Yonah and Gibson say Ashkelon regained its independence in 104 BC, reckoned its own era from that time, and was considered a "free and allied city" under Rome. They say Herod, though the city was not in his territory, built market places and public baths there and adorned it with gardens, perhaps because it was his birthplace. Porter, by contrast, says Herod the Great was born there. They say excavations from 1985 under L. E. Stager uncovered a Middle Bronze defensive system and a well-preserved gate flanked by towers, and Philistine fortifications dated to 1100 BC, and that the Philistine city was destroyed in 604 BC.{jAs}
"""

ant=f"""**Antioch** in Syria is the city on the Orontes River founded by Seleucus Nicator, the capital of the Seleucid kingdom and later of the Roman province of Syria, where the disciples were first called Christians.«mt:Acts 11:26»{iAn}{jAn}

## In the New Testament

Of those who had been scattered, the text says they went "as far as Phoenicia and Cyprus and Antioch, speaking the word to no one except Jews only."«mt:Acts 11:19» But "some of them, Cypriot and Cyrenian men, who, coming to Antioch, spoke also to the Hellenists, bringing the good news of the Lord Jesus."«mt:Acts 11:20» Barnabas "went out to Tarsus to search for Saul,"«mt:Acts 11:25» and after he found him, "in Antioch the disciples were first called Christians."«mt:Acts 11:26» The text says "there were in Antioch, in the congregation that was there, prophets and teachers."«mt:Acts 13:1» One of the seven chosen in Jerusalem was "Nicolaus, a proselyte of Antioch."«mt:Acts 6:5» Paul writes: "when Cephas came to Antioch, I opposed him to his face, because he stood condemned."{Ga2}

## Antioch in the reference works

C. H. Thomson says Seleucus Nicator founded Antioch in 301 BC, after the battle of Ipsus, on the left bank of the Orontes about 15 miles from the sea, naming it after his father Antiochus, and that it was enlarged by successive Seleucid kings, annexed to Rome by Pompey in 64 BC, and became the capital of the Roman province of Syria. Thomson calls it the "queen of the East," the third city of the Roman world after Rome and Alexandria, says Seleucus settled Jews there with equal rights with the Greeks, and says that for the early church it was the cradle of Gentile Christianity and of Christian missionary enterprise, and Paul's starting point on his three missionary journeys.{iAn}

A. Haim and D. Kushner describe a city in southern Turkey, today called Antakya, annexed to Turkey in 1939 (Thomson spells the modern name Antakiyeh), and give the founding as 300 BC. They say the Jews had full rights from the foundation, that soldiers of Jonathan the Hasmonean were sent to quell a revolt in 142 BC, that Josephus praises the beauty of the great synagogue, and that Jews were apparently dispersed throughout the city rather than in a separate quarter. They say that after the Roman war of 66–70 the inhabitants asked Titus to expel the Jews and to destroy the tablets recording their privileges, and that Titus refused. They say the Antiochian school of theology flourished in the third and fourth centuries and read Scripture by its historical and literal meaning, and that John Chrysostom, in six sermons, denounced Christians who attended synagogues.{jAn}
"""

bah=f"""**Bahurim** is a place in the territory of Benjamin, on an old road from Jerusalem to Jericho, associated with Michal's husband Paltiel, with Shimei son of Gera and with the hiding of David's messengers.«mt:2 Samuel 16:5»{iBa}

## In the books of Samuel and Kings

When David asked for his wife Michal, Ish-bosheth "took her from a man, from Paltiel son of Laish,"«mt:2 Samuel 3:15» and "her husband went with her, going and weeping behind her, as far as Bahurim; and Abner said to him:"«mt:2 Samuel 3:16» "Go, return."«mt:2 Samuel 3:16» When David fled, "King David came as far as Bahurim; and look, from there a man was coming out from the clan of the house of Saul, and his name was Shimei son of Gera, coming out and coming out, and cursing."«mt:2 Samuel 16:5» Jonathan and Ahimaaz "were standing by En-rogel,"«mt:2 Samuel 17:17» and when a young man saw them and told Absalom, "the two of them went quickly and came to the house of a man in Bahurim, and he had a well in his courtyard; and they went down there."«mt:2 Samuel 17:18» As David lay dying he charged Solomon, and the account recalls "Shimei son of Gera the Benjaminite, of Bahurim."«mt:1 Kings 2:8»

## Bahurim in the reference works

W. Ewing says Bahurim lay on an old road from Jerusalem to Jericho, followed by David in his flight from Absalom, running over the Mount of Olives and down the slopes to the east. Ewing says the Talmud identifies it with Almit, about a mile beyond Anata going from Jerusalem, and that if this is correct, Wady Farah may be the brook of water in 2 Samuel 17:20. Ewing lists the events there: the parting of Paltiel from his wife by Abner, the home of Shimei, who ran along a ridge of the hill cursing and throwing stones at the fugitive king, the hiding of Jonathan and Ahimaaz in a well by a loyal woman, says Azmaveth, one of David's heroes, was a native of Bahurim.{iBa}
"""

abd=f"""**Abdon son of Hillel** was a judge of Israel from Pirathon in Ephraim, who judged for eight years and had forty sons and thirty grandsons.«mt:Judges 12:13»«mt:Judges 12:14»{iAb}{jAb}

## In the book of Judges

Of Elon the Zebulunite, who "died and was buried in Aijalon,"«mt:Judges 12:12» the next verse continues: "After him Abdon son of Hillel the Pirathonite judged Israel."«mt:Judges 12:13» Then: "He had forty sons and thirty grandsons, who rode on seventy young donkeys. He judged Israel eight years."«mt:Judges 12:14» "Abdon son of Hillel the Pirathonite died and was buried in Pirathon, in the land of Ephraim, in the hill country of the Amalekites."«mt:Judges 12:15»

## Abdon in the reference works

W. J. Beecher says Abdon was a judge of Israel for eight years, that no great public services are mentioned, though he had seventy sons and grandsons, and that, so far as one can judge, he was placed in office as a wealthy elderly man who performed the routine duties acceptably. Beecher says an effort to identify him with the Bedan of 1 Samuel 12:11 is precarious. Beecher notes that Abdon is the last judge mentioned in the continuous account of Judges 2:6 through 13:1, followed by the forty years of Philistine rule, and says in the first person that the Philistines then asserted themselves as overlords and that many functions of the national judge drifted into the hands of Eli.{iAb}

The Encyclopaedia Judaica calls Abdon a minor judge from a town in Ephraim, possibly a village southwest of Shechem, and reads the statement about his 70 descendants on 70 donkeys as perhaps indicating widespread influence and wealth. Both works list other men of the name. Beecher lists the son of Jeiel and Maacah, a brother of Ner (1 Chronicles 8:30; 9:36), and a messenger of King Josiah to Huldah, called Achbor in 2 Kings 22:12. The Encyclopaedia Judaica gives the son of Micah in 2 Chronicles 34:20 as "probably corrupt" for Achbor, and a Benjamite family.{iAb}{jAb}
"""

pub([("athens","Athens","The Greek city where Paul spoke on the Areopagus",ath,[]),
("ashkelon","Ashkelon","The Philistine seaport",ash,[]),
("antioch-syria","Antioch (Syria)","The city of Syria where the disciples were first called Christians",ant,[]),
("bahurim","Bahurim","The village on David's road east of Jerusalem",bah,[]),
("abdon","Abdon son of Hillel","The judge from Pirathon",abd,[])])
