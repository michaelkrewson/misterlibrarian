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
jLy=ej('lydda','Lydda','M. Avi-Yonah'); iLy=isb('L/lod-lydda','Lod; Lydda','W. Ewing')
jMp=ej('machpelah-cave','Machpelah, Cave of','J. Braslavi and S. Gibson')
iKe=isb('K/keilah','Keilah','E. W. G. Masterman'); jKe=ej('keilah','Keilah','M. Avi-Yonah')
iJa=isb('J/jabesh-gilead','Jabesh-gilead','W. Ewing'); jJa=ej('jabesh-gilead','Jabesh-Gilead','M. Avi-Yonah')
iMc=isb('M/macedonia','Macedonia','M. N. Tod'); jMc=ej('macedonia','Macedonia','I. Gafni')
iMp=isb('M/machpelah','Machpelah','E. W. G. Masterman')

lyd=f"""**Lydda** (Hebrew Lod) is a town in the coastal plain of Israel, about ten miles southeast of Jaffa, where the apostle Peter healed the paralyzed Aeneas; it lay near Joppa.«mt:Acts 9:32»«mt:Acts 9:33»«mt:Acts 9:38»{iLy}{jLy}

## In the Bible

"Peter, passing through all, came down also to the holy ones who lived at Lydda."«mt:Acts 9:32» There he "found a man named Aeneas, lying on a mat for eight years, who was paralyzed."«mt:Acts 9:33» Peter said, "Aeneas, Jesus Christ heals you; rise and make your own bed,"«mt:Acts 9:34» and "all who lived at Lydda and the Sharon saw him, and they turned to the Lord."«mt:Acts 9:35» When Tabitha died at Joppa, "since Lydda was near Joppa, the disciples, hearing that Peter was in it, sent two men to him."«mt:Acts 9:38»

## Lydda in the reference works

M. Avi-Yonah, in the Encyclopaedia Judaica, places Lydda in the coastal plain, ten miles (16 km) southeast of Tel Aviv-Jaffa, and says it first appears in the Canaanite period (1465 BC) in the town list of Thutmose III. Avi-Yonah reports that the Talmud says the city was fortified in the days of Joshua son of Nun, while the Bible says it was built by Shemed, a Benjamite (1 Chronicles 8:12), and that it appears with Ono and Hadid among the places resettled after the return from Babylon (Ezra 2:33; Nehemiah 7:37) and in the Benjamite settlement list (Nehemiah 11:35).{jLy} W. Ewing, in the International Standard Bible Encyclopedia, gives the number of the children of Lod, Hadid and Ono who returned with Zerubbabel as 725, and suggests the town may have lain in the "valley of craftsmen" of Nehemiah 11:35.{iLy}

Avi-Yonah writes that in the Hellenistic period the town lay outside the boundaries of Judea and was detached from Samaria and given to Jonathan the Hasmonean by Demetrius II in 145 BC (1 Maccabees 11:34), becoming a toparchy of Judea, and that Cassius sold its inhabitants into slavery in 43 BC. Avi-Yonah reports that Cestius Gallus burned it in AD 66 and Vespasian occupied it in AD 68, that it was counted as a village in the Roman period although as populous as a city, that it flourished between the First and Second Jewish Wars with a large market and textile, dyeing and pottery industries, and that it was the seat of a Sanhedrin where rabbis including Tarfon, Eliezer ben Hyrcanus and Akiva taught. Avi-Yonah places a Christian community there in the time of Peter (Acts 9:32–35).{jLy}

Avi-Yonah says that the emperor Septimius Severus established a Roman city there in AD 200 under the name Colonia Lucia Septimia Severa Diospolis, and that the town remained partly Jewish. In Byzantine times, Avi-Yonah says, it was predominantly Christian with a bishop, and Justinian built a church there; it was the legendary birthplace of Saint George, whence the name Georgiopolis in late Byzantine and crusader sources. Avi-Yonah reports that it was captured by a Muslim general in 636 and, until the founding of Ramleh (about 715), served as headquarters of the province of Filastin, and that the crusaders took it in 1099 and built a Church of Saint George, still partly preserved.{jLy}

Ewing adds that the bishop of Lydda attended the Council of Nicea, that the trial of Pelagius for heresy took place there in AD 415, that it was rebuilt by the crusaders but destroyed by Saladin in 1191, and that the town stood on the great caravan road between Babylon and Egypt near its crossing with the road from Joppa to Jerusalem; Ewing describes the modern village of Ludd as lying about 11 miles southeast of Jaffa in the plain of Sharon.{iLy}
"""

kei=f"""**Keilah** was a fortified city of Judah in the Shephelah, which David rescued from the Philistines and from which he fled when told its leaders would hand him over to Saul.«mt:1 Samuel 23:5»«mt:1 Samuel 23:12»«mt:Joshua 15:44»{iKe}{jKe}

## In the Bible

Keilah is listed in Judah's district: "and Keilah, and Achzib, and Mareshah; nine cities, with their villages."«mt:Joshua 15:44» David was told, "the Philistines are fighting against Keilah, and they are plundering the threshing floors."«mt:1 Samuel 23:1» After inquiring of Jehovah, "David and his men went to Keilah, and fought with the Philistines, and drove away their livestock, and struck them with a great slaughter; and David saved the inhabitants of Keilah."«mt:1 Samuel 23:5»

Saul heard of it and said, "God has disowned him into my hand; for he has shut himself in by entering a city with gates and bars,"«mt:1 Samuel 23:7» and "summoned all the people to war, to go down to Keilah, to besiege David and his men."«mt:1 Samuel 23:8» David asked, "Will the lords of Keilah hand me and my men over into the hand of Saul?" Jehovah answered that they would.«mt:1 Samuel 23:12» So "David and his men arose, about six hundred men, and went out of Keilah."«mt:1 Samuel 23:13» The book of Nehemiah later names half-district rulers of Keilah among those who repaired the wall of Jerusalem (Nehemiah 3:17–18).{iKe}

## Keilah in the reference works

E. W. G. Masterman writes that the story of David's wandering gives the most information about the place, that its reputed strength is confirmed by five Tell el-Amarna tablets that mention it beside Gedor, Gath, Rabbah and Gezer, and that there is now general agreement that the site is Khurbet Kila, a hill covered with ruins in the upper Wady es Sur, 1,575 feet above sea level, with terraced sides covered with grainfields. Masterman notes that Eusebius puts it 8 miles from Eleutheropolis, which fits the distance of Khurbet Kila from Beit Jibrin, and that an early Christian tradition places the burial of the prophet Habakkuk at Keilah.{iKe}

M. Avi-Yonah similarly says it was first mentioned in the Amarna letters in connection with disputes between the king of Jerusalem and the kings of the Shephelah, that after the exile it was the headquarters of a district divided into two parts, and that it is identified with the same ruin, 10 miles (16 km) northwest of Hebron. Avi-Yonah adds that Eusebius and Sozomen locate a tomb of Habakkuk near the village.{jKe}
"""

jab=f"""**Jabesh-gilead** was an Israelite city east of the Jordan in Gilead, punished in the period of the Judges, rescued by Saul from Nahash the Ammonite, and the place where Saul and his sons were buried.«mt:Judges 21:8»«mt:1 Samuel 11:1»«mt:1 Samuel 31:11»{iJa}{jJa}

## In the Bible

Jabesh-gilead sent no man to the assembly of Israel at Mizpah: "no man had come to the camp from Jabesh-gilead, to the assembly."«mt:Judges 21:8» The congregation sent twelve thousand men to "strike the inhabitants of Jabesh-gilead with the edge of the sword"«mt:Judges 21:10» and "found among the inhabitants of Jabesh-gilead four hundred young women, virgins,"«mt:Judges 21:12» who were given to the Benjaminites.«mt:Judges 21:14»

"Nahash the Ammonite came up and encamped against Jabesh-gilead,"«mt:1 Samuel 11:1» and demanded "gouging out every right eye of yours."«mt:1 Samuel 11:2» The elders sent messengers throughout Israel; when Saul heard, "the spirit of God rushed on Saul,"«mt:1 Samuel 11:6» and he summoned the people to Bezek.«mt:1 Samuel 11:8» Saul divided the people into three companies, who "struck Ammon until the heat of the day."«mt:1 Samuel 11:11»

After Saul's death on Gilboa, "the inhabitants of Jabesh-gilead heard concerning him what the Philistines had done to Saul;"«mt:1 Samuel 31:11» "all the valiant men arose, and went all night, and took the body of Saul and the bodies of his sons from the wall of Beth-shan,"«mt:1 Samuel 31:12» and "buried them under the tamarisk in Jabesh; and they fasted seven days."«mt:1 Samuel 31:13» David sent word: "Blessed are you of Jehovah, because you have done this kindness with your lord, with Saul, and buried him."«mt:2 Samuel 2:5»

## Jabesh-gilead in the reference works

W. Ewing writes that the city lay east of the Jordan, that the ancient name still lingers in the valley called Wady Yabis, and that the site remains in doubt. Ewing reports Robinson's suggestion of ed-Deir, about 6 miles from Pella on the southern bank of the wady, which agrees with the distance Eusebius gives, and that others would identify it with the ruins of Meriamin, about 3 miles southeast of Pella.{iJa}

M. Avi-Yonah says that two biblical traditions show close ties between its inhabitants and the tribe of Benjamin, that some scholars suggest Elijah's surname should be read "the Jabeshite" instead of "the Tishbite," and that Eusebius locates the city 6 Roman miles south of Pella on the road to Gerasa. Avi-Yonah gives an accepted identification and notes that Glueck proposed Tell Abu Kharaz for the Israelite city and Tell al-Maqbara for the Roman-Byzantine city; Avi-Yonah adds that these proposals disregard Eusebius's statement.{jJa}
"""

mac=f"""**Macedonia** was the country north of Greece that became a Roman province; in the New Testament the name always refers to the province, where Paul founded the churches of Philippi, Thessalonica and Berea.«mt:Acts 16:9»«mt:Acts 16:12»«mt:Acts 20:1»{iMc}

## In the Bible

Paul received a vision in which "a certain Macedonian man was standing and begging him"«mt:Acts 16:9» to "Cross over into Macedonia and help us."«mt:Acts 16:9» From Troas the party went by way of Neapolis "to Philippi, which is the first city of the district of Macedonia, a colony."«mt:Acts 16:12» Later Paul "went out to journey into Macedonia,"«mt:Acts 20:1» and after three months in Greece "came to a decision to return through Macedonia."«mt:Acts 20:3»

In his letters: "Macedonia and Achaia have been pleased to make some contribution for the poor among the holy ones in Jerusalem."«mt:Romans 15:26» Paul wrote of "the grace of God that has been given in the congregations of Macedonia"{P("2 Corinthians",8)}, where "during a great test of affliction, their abundance of joy and their deep poverty overflowed into the riches of their generosity."{P("2 Corinthians",8)} To the Thessalonians: "you became a pattern to all who believe in Macedonia and in Achaia."{P("1 Thessalonians",1)}

## Macedonia in the reference works

M. N. Tod writes in the International Standard Bible Encyclopedia that the Macedonians were a mixed people, the ruling element tracing descent through the royal house to Argos and settling the plains around the lower Haliacmon and Axius rivers, with the capital moved from Edessa (Aegae) to Pella by Philip II. Tod says Philip II (359 BC onward) welded the tribes into a nation and was recognized by the Greeks as captain-general after the battle of Chaeronea (338 BC), and that his son Alexander the Great overthrew the Persian empire; 1 Maccabees 1:1 calls him "Alexander the Macedonian, the son of Philip." After Alexander's death in 323 BC his empire divided into kingdoms including Macedonia, Syria and Egypt. Tod reports that Rome defeated Philip V at Cynoscephalae, ending a war that began in 200 BC and Perseus at Pydna in 168 BC, divided the land into four regions, and in 148 BC, after the revolt of Andriscus, made it a province, building the Via Egnatia from Dyrrhachium to Thessalonica; that in 27 BC Macedonia and Achaia went to the Senate, in AD 15 were transferred to Tiberius, and in AD 44 were restored to the Senate by Claudius.{iMc}

Tod's survey of Paul's visits says Paul crossed from Troas to Neapolis and went on to Philippi, then along the road through Amphipolis and Apollonia to Thessalonica, then to Berea, and that on his third journey he made two further visits, writing 2 Corinthians from Macedonia. Tod says Paul commends the Macedonian churches' liberality, joy and patience in persecution and love of the brethren, and observes the prominence of women in them, which Tod says is probably due to the higher social position of women in the province than in Asia Minor (citing Lightfoot).{iMc}

I. Gafni, in the Encyclopaedia Judaica, says the rabbis generally translated the Hebrew "Javan" as "Macedonia" after Alexander's conquests, that a Jewish community existed there toward the end of the Second Temple period, with Philo listing the Jews of Macedonia, and that Paul's journeys and the ready acceptance of his teaching there tend to substantiate this. Gafni adds that papyrological research has shown "Macedonian," used of Jews in Alexandria, eventually lost its ethnic meaning and designated a specific military status.{jMc}
"""

mch=f"""**Machpelah** is the field and cave near Hebron that Abraham bought from Ephron the Hittite as a burial place, where Sarah, Abraham, Isaac, Rebekah, Jacob and Leah were buried.«mt:Genesis 23:17»«mt:Genesis 25:9»«mt:Genesis 49:31»{iMp}{jMp}

## In the Bible

Abraham asked the sons of Heth to have Ephron "give me the cave of Machpelah that is his, at the edge of his field."«mt:Genesis 23:9» "Abraham weighed out to Ephron the silver he had named in the hearing of the sons of Heth — four hundred shekels of silver, at the merchant's standard."«mt:Genesis 23:16» "So the field of Ephron at Machpelah, which faced Mamre — the field, and the cave that was in it, and every tree in the field, within all its border round about — was made over"«mt:Genesis 23:17» "to Abraham as a purchase."«mt:Genesis 23:18» "Abraham buried Sarah his wife in the cave of the field of Machpelah, facing Mamre — that is, Hebron — in the land of Canaan."«mt:Genesis 23:19»

"Isaac and Ishmael his sons buried him in the cave of Machpelah, in the field of Ephron son of Zohar the Hittite."«mt:Genesis 25:9» Jacob charged his sons: "Bury me with my fathers, in the cave that is in the field of Ephron the Hittite,"«mt:Genesis 49:29» and said: "There they buried Abraham and Sarah his wife; there they buried Isaac and Rebekah his wife; and there I buried Leah."«mt:Genesis 49:31» "His sons carried him to the land of Canaan and buried him in the cave of the field of Machpelah."«mt:Genesis 50:13»

## Machpelah in the reference works

E. W. G. Masterman writes that the word is supposed to mean "double," referring to the cave, which the Septuagint renders "double cave," and that the name is applied to the ground in some passages and to the cave in others. Masterman says Josephus speaks of the monuments of Abraham and his descendants shown at Hebron, and that early Christian references, such as the Bordeaux Pilgrim of AD 333, apply only doubtfully to the present buildings and may refer to Ramet el-Khalil, while from the tenth century the references surely concern the present site. Masterman adds that, if the great buttressed wall enclosing the site is, as good authorities maintain, at least as early as Herod, it is difficult to believe that the earlier references are to any other site; Conder and Warren thought its masonry like that of the Jerusalem temple enclosure and so Herodian.{iMp}

Masterman gives the dimensions of the enclosure as 197 feet by 111 feet, with walls 8 to 9 feet thick and about 40 feet high, and a church, probably of the crusading period, at the southern end. Masterman places the cenotaphs of Isaac and Rebekah inside the church, those of Abraham and Sarah in chapels of the porch, and those of Jacob and Leah near the north end. In Masterman's day it was not known that any living man had entered the cave; Masterman quotes Benjamin of Tudela (1163) describing a descent to a third cave with six sepulchres, and reports that Conder, in 1882, lowering a lantern through an opening near the north wall of the church, saw a chamber about 15 feet below, some 12 feet square, with plastered walls and a door resembling a rock-cut tomb. Masterman concludes that the evidence seems to show the cave occupies only the south end of the enclosure.{iMp}

J. Braslavi and S. Gibson, in the Encyclopaedia Judaica, say the rabbis and the early translations understood "Machpelah" as "double," interpreted either as a double cave or as the couples buried there, and that the site is identified with the Haram el-Khalil in modern Hebron. They report that the surrounding wall, 39 feet (12 m) high, is attributed to Herod the Great, with similar pilastered walls at the Temple Mount and at Mamre, and that the Herodian walls were carefully fitted to the irregularities of the rock beneath. They say the Byzantines built a church at the southeastern end, later converted to a mosque, with two openings in its floor leading to the cave below, and that the cave is thought to consist of at least two chambers joined by a passage. The earliest source on the arrangement of the graves, they say, is the Book of Jubilees, which states that Leah is buried to the left of Sarah. They also record that in 1267 the Mamluk sultan Baybars prohibited Jews and Christians from praying within the area and that Jews were afterward permitted to ascend steps on the eastern wall and insert petitions into a hole in it, and that, in their words, use of the site by both Jews and Muslims has made it "one more bone of contention in a divided city."{jMp}
"""

pub([("lydda","Lydda","The town where Peter healed Aeneas",lyd,[]),
("keilah","Keilah","The Judean city David rescued and fled",kei,[]),
("jabesh-gilead","Jabesh-gilead","The Gilead city that buried Saul",jab,[]),
("macedonia","Macedonia","The Roman province of Philippi and Thessalonica",mac,[]),
("machpelah","Machpelah","The field and cave Abraham bought for burial",mch,[])])
