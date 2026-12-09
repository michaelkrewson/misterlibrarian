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
iLo=isb('L/laodicea','Laodicea','E. J. Banks'); jLo=cite('New Catholic Encyclopedia, "Laodicea" (H. Dressler)',EJ+'laodicea')
iMa=isb('M/mamre','Mamre','E. W. G. Masterman'); jMa=ej('mamre','Mamre','M. Avi-Yonah')
iMh=isb('M/mahanaim','Mahanaim','W. Ewing'); jMh=ej('mahanaim','Mahanaim','M. Avi-Yonah')
iHa=isb('H/hauran','Hauran','W. Ewing'); jHa=ej('hauran','Hauran','M. Avi-Yonah')
iHu=isb('H/huldah','Huldah','J. J. Reeve'); jHu=ej('huldah','Huldah','T. S. Frymer, S. D. Sperling and A. Rothkoff')

lao=f"""**Laodicea** (the one in Phrygia, near the Lycus river; nine ancient cities shared the name) was a wealthy city in the Roman province of Asia, the home of one of the seven churches addressed in Revelation and a church named in Colossians.«mt:Revelation 3:14»«mt:Colossians 4:16»{iLo}{jLo}

## In the Bible

Revelation: "To the angel of the congregation in Laodicea write."«mt:Revelation 3:14» The message continues: "I know your works, that you are neither cold nor hot,"«mt:Revelation 3:15» and "because you are lukewarm, and neither hot nor cold, I am about to vomit you out of my mouth."«mt:Revelation 3:16» The church is charged: "you say, I am rich, and have grown wealthy, and need nothing, and do not know that you are the wretched one, and pitiable, and poor, and blind, and naked."«mt:Revelation 3:17» Of Epaphras, Paul writes that he "takes great pains for you and for those in Laodicea and those in Hierapolis,"«mt:Colossians 4:13» and tells the readers to "greet the brothers in Laodicea, and Nympha and the congregation at her house,"«mt:Colossians 4:15» and, "when this letter has been read among you, see that it is read also in the congregation of the Laodiceans, and that you also read the one from Laodicea."«mt:Colossians 4:16»

## Laodicea in the reference works

E. J. Banks says that Laodicea stood in the Lycus valley, was founded by Antiochus II (261–246 BC) and named for his wife Laodike, and became a great and wealthy center after the province of Asia was formed, famous for the fine black wool of its sheep and a Phrygian powder for the eyes, with a renowned school of medicine nearby. Banks says that in AD 60 the city was almost entirely destroyed by an earthquake but that its wealthy citizens refused Rome's offered aid and rebuilt at their own expense, a detail Banks sets beside Revelation 3:17. Banks adds that Laodicea was early the chief bishopric of Phrygia, that its bishop Sagaris was martyred about AD 166, and that the ruins, called Eski Hissar, include a well-preserved Roman theater, a stadium, a colonnade, the aqueduct with its inverted siphon and the remains of three early churches.{iLo}

H. Dressler, in the New Catholic Encyclopedia, writes that nine cities were called Laodicea and that the one in Phrygia, prosperous despite earthquakes, was noted for the quality of its woolen clothing, that friendly relations with Smyrna, Hierapolis, Pergamum and Nicomedia and its place on the main trade route from Ephesus to the East contributed to its affluence, that it had a well-organized Jewish community, and that a Pauline epistle to the Laodiceans is disputed. Dressler says a synod met there between 165 and 170 on the Easter question, and that a council about 360 listed the books of the Old and New Testaments in its canon 60 while omitting Judith, Tobit, Sirach, Maccabees and Revelation. Dressler reports that Turks and Mongols destroyed the city in the twelfth and thirteenth centuries and that its ruins had not yet been excavated. Banks gives the end differently: the Seljuks took the city in 1071, John Comnenus recovered it for the Christians in 1119, and it fell finally to the Turks in the thirteenth century.{iLo}{jLo}
"""

mam=f"""**Mamre** is the grove of oaks (terebinths) near Hebron where Abraham dwelt and built an altar, and the name of the Amorite who was his ally.«mt:Genesis 13:18»«mt:Genesis 14:13»{iMa}{jMa}

## In the Bible

"Abram moved his tent, and came and dwelt among the oaks of Mamre, which are in Hebron, and built there an altar to Jehovah."«mt:Genesis 13:18» A fugitive found Abram "dwelling by the oaks of Mamre the Amorite, brother of Eshcol and brother of Aner; and they were Abram's allies."«mt:Genesis 14:13» "Jehovah appeared to him by the oaks of Mamre, as he was sitting at the door of the tent in the heat of the day."«mt:Genesis 18:1» The field of Ephron at Machpelah "faced Mamre,"«mt:Genesis 23:17» and Abraham buried Sarah "in the cave of the field of Machpelah, facing Mamre — that is, Hebron."«mt:Genesis 23:19»

## Mamre in the reference works

E. W. G. Masterman explains that the grove was named for the Amorite chieftain, and that Machpelah is described as before, that is east of, Mamre. Masterman reports three traditional sites: a large oak about a mile and a half west-northwest of Hebron, a terebinth on the hill of Deir el-Arbain, and, oldest, a great terebinth in an enclosure about two miles north of Hebron, practically certain to be the enclosure Ramet el-Khalil, with massive masonry walls and a well, where, if the enclosure did surround a terebinth, a great annual fair was held before Constantine suppressed it and built a church nearby. Masterman also names Khirbet and Ain Nimreh, about half a mile north-northwest of Hebron, as the one site with a claim beyond tradition, since Nimreh may be a survival of the ancient name. Masterman judges that the enclosure seems too far from Hebron and Machpelah to suit the biblical data, that Mamre must have been nearer Deir el-Arbain, and that its site has probably been lost since very early times.{iMa}

M. Avi-Yonah says Mamre is also the name of a clan of Hebron allied with Abraham, that Josephus's time assumed a tree north of Hebron to be Abraham's terebinth, that the Talmud and Midrash name the site Butnah, where a famous fair was held and Hadrian sold the captives of the Bar Kokhba War, and that the site is now identified with Ramat al-Khalil, two miles north of Hebron. Avi-Yonah reports that Mader's excavations of 1926–28 cleared a Herodian enclosure wall, a well into which pilgrims threw gifts, and Constantine's basilica, with pottery of the ninth and eighth centuries BC showing the site was inhabited under the kings of Judah.{jMa}
"""

mah=f"""**Mahanaim** was a city east of the Jordan on the border of Gad and Manasseh, where Jacob met angels, where Abner made Ish-bosheth king, and where David stayed during Absalom's revolt.«mt:Genesis 32:2»«mt:2 Samuel 2:8»«mt:2 Samuel 17:24»{iMh}{jMh}

## In the Bible

"Jacob went on his way, and the angels of God met him,"«mt:Genesis 32:1» and on seeing them he said, "This is God's camp!"«mt:Genesis 32:2» "And he named that place Mahanaim."«mt:Genesis 32:2» Its location is given in the territory list: "from Mahanaim as far as the border of Debir."«mt:Joshua 13:26» "Abner son of Ner, the commander of Saul's army, took Ish-bosheth son of Saul and brought him over to Mahanaim,"«mt:2 Samuel 2:8» and when Absalom rebelled, "David came to Mahanaim."«mt:2 Samuel 17:24» One of Solomon's officers is "Ahinadab son of Iddo, in Mahanaim."«mt:1 Kings 4:14»

## Mahanaim in the reference works

W. Ewing says the city lay east of the Jordan, was assigned to Gad and the Merarite Levites, and was strong enough that Abner fixed there the capital of Ish-bosheth's kingdom and David fled to it. Ewing argues from Jacob's route that it must be north of the Jabbok, reviews proposals at Khirbet Saleikhat, Michneh, Ajlun and Jerash, raises objections to Ajlun and Michneh, notes that Jerash has no remains older than Greek-Roman times, and concludes that the site remains in doubt.{iMh}

M. Avi-Yonah writes that Mahanaim was named by Jacob "God's camp" after he saw the angels, that Shishak's list of conquered towns names it, and that all sources place it near the Jabbok in central Gilead although its exact identification is disputed. Avi-Yonah says that an early identification with a ruin about 2.5 miles north of Aijalon, followed by a thirteenth-century traveler, has been discarded by modern scholars, and reports that Dalman pointed to a twin site on the Jabbok, that Glueck would look for Penuel there instead, and that Aharoni suggests the western mound is Mahanaim and the eastern Penuel.{jMh} Ewing, by contrast, still treats a ruin about four miles north of Ajlun as a candidate.{iMh}
"""

hau=f"""**Hauran** is a region of northeastern Transjordan, named in the Bible only in Ezekiel 47, in the description of the ideal boundaries of the land.«mt:Ezekiel 47:16»«mt:Ezekiel 47:18»{iHa}{jHa}

## In the Bible

Ezekiel gives the northern boundary: "Hazer-hatticon, which is by the border of Hauran."«mt:Ezekiel 47:16» On the east: "from between Hauran and Damascus and between Gilead and the land of Israel, the Jordan."«mt:Ezekiel 47:18»

## Hauran in the reference works

W. Ewing says that Ezekiel's Hauran stretched from Dan in the north to Gilead in the south, covering the districts now known as el-Jedur, el-Jaulan and el-Chauran, that the name probably means "hollow land," and that the modern Hauran, a broad vale of about fifty miles by forty-five between the volcanic range Jebel ed-Druze and Jaulan, includes the districts en-Nuqrah, with rich volcanic soil and wheat, el-Leja, a rocky volcanic tract whose name, "the asylum," Ewing says it well deserves, and the mountain el-Jebel. Ewing adds that Jebel Hauran is named in the Mishnah as one of the heights from which fire-signals announced the new year.{iHa}

M. Avi-Yonah writes that the name first occurs as Hauranu in the account of Shalmaneser III's expedition against Hazael in 841 BC, and that Tiglath-pileser III made it an Assyrian province in 733/2. the Seleucids took it from the Ptolemies in 198 BC and then the Itureans held it, that Augustus assigned it in 23 BC to Herod, who settled Jews there in military colonies, and that it passed to Philip, Agrippa I and Agrippa II before being attached to Syria and later to the province of Arabia, flourishing in the Roman period when cities such as Canatha were founded.{jHa}
"""

hul=f"""**Huldah** was the prophetess in Jerusalem, wife of Shallum, whom King Josiah's officials consulted about the book of the law found in the temple.«mt:2 Kings 22:14»{iHu}{jHu}

## In the Bible

"Hilkiah the priest, and Ahikam, and Achbor, and Shaphan, and Asaiah went to Huldah the prophetess, wife of Shallum son of Tikvah son of Harhas, keeper of the garments — she was dwelling in Jerusalem, in the Second Quarter — and they spoke with her."«mt:2 Kings 22:14» She answered: "Thus says Jehovah, God of Israel: Say to the man who sent you to me."«mt:2 Kings 22:15» Of the king: "your heart was tender, and you humbled yourself before Jehovah,"«mt:2 Kings 22:19» and "I too have heard, declares Jehovah."«mt:2 Kings 22:19» The promise: "I am gathering you to your fathers, and you will be gathered to your graves in peace, and your eyes will not see all the evil that I am bringing upon this place."«mt:2 Kings 22:20»

## Huldah in the reference works

J. J. Reeve says Huldah lived in Jerusalem during Josiah's reign, resided in the Mishneh, or second quarter, and was consulted when the book of the law was discovered, the king and the high priest appealing to her rather than to Jeremiah, and that her word was accepted as the word of Jehovah; Reeve notes Cheyne's proposed change of the text and says Cheyne gives no reason for it.{iHu}

T. S. Frymer and S. D. Sperling write that she is one of five women in the Bible called a prophet and the only woman prophet in the book of Kings, that she prophesied God's ultimate judgment upon the nation, postponed until after Josiah's peaceful death, that since Josiah's death was not peaceful hers may be a genuine predictive prophecy, and that women prophets are well attested in roughly contemporary Neo-Assyrian sources. A. Rothkoff reports the rabbinic tradition that she was one of seven prophetesses, that Josiah consulted her rather than Jeremiah because he felt a woman would be more compassionate (Megillah 14b), and that the Huldah Gate of the Temple was said to have led to her schoolhouse.{jHu}
"""

pub([("laodicea","Laodicea (Phrygia)","The wealthy city of the lukewarm church",lao,[]),
("mamre","Mamre","The oaks where Abraham dwelt near Hebron",mam,[]),
("mahanaim","Mahanaim","God's camp east of the Jordan",mah,[]),
("hauran","Hauran","The region named in Ezekiel's boundary",hau,[]),
("huldah","Huldah","The prophetess consulted by Josiah",hul,[])])
