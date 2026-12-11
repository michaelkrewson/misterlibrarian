# -*- coding: utf-8 -*-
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
iSh=isb('S/sharon','Sharon','W. Ewing'); iRa=isb('R/ramah','Ramah','W. Ewing'); iTi=isb('T/tiberius','Tiberius','S. Angus'); iNo=isb('N/no-amon','No-amon','M. G. Kyle'); iHa=isb('H/hananel-the-tower-of','Hananel, the Tower of','E. W. G. Masterman')

sh=f"""**Sharon** is the fertile coastal plain of Palestine, between the mountains and the Mediterranean, known for its pastures and flocks.«mt:Isaiah 65:10»{iSh}

## In the Bible

Isaiah promises that "Sharon will be a pasture for flocks".«mt:Isaiah 65:10» Another passage joins it with Carmel: "the splendor of Carmel and Sharon".«mt:Isaiah 35:2» In Acts, "all who lived at Lydda and the Sharon saw him, and they turned to the Lord."«mt:Acts 9:35» The list of defeated kings includes "the king of the Sharon, one".«mt:Joshua 12:18»

## Sharon in the reference work

The International Standard Bible Encyclopedia article by Ewing describes Sharon as the strip of fairly level land from the southern stream Nahr Ruben to Mount Carmel, 8 to 12 miles wide, with deep rich loam suited to cereals, orange, vine and olive.{iSh} Ewing notes four perennial streams fed by fountains, wells that can be dug almost anywhere, and traces of a great forest in the north, with a considerable oak wood still standing, which Ewing connects with the Greek term for the region and with the splendor of Carmel and Sharon in Isaiah 35:2.{iSh}

Ewing says the plain has long been pasture for cattle, pointing to Shitrai the Sharonite, who was over David's herds there (1 Chronicles 27:29), and to Jerome's praise of its cattle and wine.{iSh} Ewing holds that the "rose of Sharon" of the Song of Songs is a mistranslation, since the Hebrew word names a white flower that abounds on the plain in season.{iSh} Ewing lists two other uses of the name: a district east of the Jordan occupied by Gad (1 Chronicles 5:16), which Kittel takes to be a corruption of Sirion, that is, Hermon; and the king of Joshua 12:18, where Ewing suggests reading the king of Aphek in Sharon.{iSh}
"""

ra=f"""**Ramah** is a Hebrew name meaning "the height", borne by several towns, among them a town of Benjamin a few miles north of Jerusalem.«mt:Joshua 18:25»{iRa}

## In the Bible

Benjamin's list names "Gibeon, and Ramah, and Beeroth".«mt:Joshua 18:25» The Levite proposes to his young man that they spend the night "in Gibeah or in Ramah".«mt:Judges 19:13» Baasha "went up against Judah and built Ramah, so as to let no one go out or come in to Asa king of Judah", and Asa carried away its stones and timber to build Geba and Mizpah.«mt:1 Kings 15:17»«mt:1 Kings 15:22» Jeremiah writes: "A voice is heard in Ramah, wailing, bitter weeping".«mt:Jeremiah 31:15» Another Ramah appears in the list of Naphtali, "and Adamah, and Ramah, and Hazor".«mt:Joshua 19:36»

## Ramah in the reference work

The International Standard Bible Encyclopedia article by Ewing explains that the name denotes height, from a root meaning to be high, and that the towns bearing it seem all to have stood on elevated sites; Ewing then distinguishes six.{iRa} The first is Naphtali's fenced city, probably the modern er-Rameh, about 8 miles west-southwest of Safed.{iRa} The second is a city on Asher's boundary, perhaps the modern Ramiyeh, some 13 miles southeast of Tyre.{iRa}

The third, the town of Benjamin, is named between Gibeon and Beeroth in Joshua's list, and Ewing gathers from the passages that it lay some distance north of Gibeah (Tell el-Ful) and near Gibeon and Beeroth; Ewing also cites Eusebius, who places it 6 Roman miles north of Jerusalem, and Josephus, who gives 40 furlongs, and concludes that the evidence points to er-Ram, a village on a high limestone hill.{iRa} Ewing connects with it the palm of Deborah, Baasha's fortifying, Jeremiah's release by the captain of the Babylonian guard, Isaiah's picture of the Assyrian approach, and the exiles' return.{iRa}

The fourth is the home of Elkanah and Hannah and the birthplace of Samuel, called Ramathaim-zophim in 1 Samuel 1:1; Ewing observes that the Hebrew phrase is grammatically incorrect and suggests tampering with the text.{iRa} Ewing names two serious rivals for the site, Beit Rima and Ramallah, and rejects Ramleh because that place did not exist before Arab times.{iRa} The fifth is Ramah of the South, in Simeon's allotment, probably another name for Baalath-beer (Joshua 19:8), for which Ewing finds no substantial ground for any proposed site; and the sixth is Ramah in 2 Kings 8:29 and 2 Chronicles 22:6, a contraction of Ramoth-gilead.{iRa}
"""

ti=f"""**Tiberius** was the second Roman emperor, who ruled from AD 14 to 37 and is named once in the New Testament, in the date given for the ministry of John the Baptist.«mt:Luke 3:1»{iTi}

## In the Bible

Luke dates the start of John's work "In the fifteenth year of the rule of Tiberius Caesar".«mt:Luke 3:1» The Jewish leaders told Pilate, "you are no friend of Caesar", if he released Jesus.«mt:John 19:12»

## Tiberius in the reference work

The International Standard Bible Encyclopedia article by Angus gives Tiberius's birth as 16 November 42 BC, son of Tiberius Claudius Nero and of Livia, who became the wife of Augustus, so that Tiberius was the stepson of Augustus.{iTi} Angus says Augustus accepted Tiberius as successor only when every other hope failed, that Tiberius was raised to co-regency in AD 13 (or, by Mommsen's reckoning, 11) and succeeded when Augustus died on 19 August AD 14.{iTi} Angus says Tiberius retired to Capreae in AD 26 and died at Misenum on 16 March AD 37.{iTi}

On administration, Angus says Tiberius followed the conservative policy of Augustus but approached nearer to monarchy by receiving supreme power for an indefinite period; Angus adds that Tiberius transferred elections from the popular assemblies to the senate and established a permanent praetorian camp at Rome, while improving the civil service and keeping taxes light.{iTi} On character, Angus notes that the ancient writers differ: Tacitus, Suetonius and Dio Cassius paint the darkest picture, Velleius Paterculus the other side, and Angus judges that Tiberius left the empire prosperous and at peace, though the last part of the reign was one of terror under the law of treason.{iTi}

For the New Testament, Angus observes that Luke 3:1 raises the question whether the fifteenth year is reckoned from the co-regency or from the accession in AD 14, that the "Caesar" of the Gospels is Tiberius, and that Herod Antipas built the city of Tiberias in the emperor's honor.{iTi} Angus thinks it unlikely that Tiberius ever heard anything about Christianity, and mentions an apocryphal tradition that Tiberius summoned Pilate to Rome over the crucifixion; Angus points out that Pilate was in fact sent to Rome by the governor of Syria to answer a charge of cruelty, and Tiberius died before Pilate arrived.{iTi}
"""

no=f"""**No-amon** is the Hebrew name, meaning the city of the god Amon, of an Egyptian city that Kyle identifies as Thebes.«mt:Nahum 3:8»{iNo}

## In the Bible

Nahum asks Nineveh: "Are you better than No of Amon, that sat among the canals of the Nile, waters around her".«mt:Nahum 3:8» Ezekiel's word against Egypt includes: "set a fire in Zoan, and do acts of judgment in No."«mt:Ezekiel 30:14»

## No-amon in the reference work

The International Standard Bible Encyclopedia article by Kyle explains the name from the Egyptian: a word for "city", with a feminine ending, joined to Amon, the god, so that the name means the City of Amon, the city above all others of that god.{iNo} Kyle says the King James Version's "populous No" follows the Vulgate in misunderstanding the Hebrew word for Amon.{iNo} Kyle finds the phrase Amon of No in Jeremiah 46:25 and counts the "No" of Ezekiel 30:14-16 as the same city.{iNo}

Kyle notes that the description in Nahum 3:8 sounds like that of a delta city, but resolves the difficulty by taking the Hebrew word for "sea" there as a poetic name for the Nile, as in Job 41:31 and Isaiah 18:2.{iNo} With that settled, Kyle says the Egyptian etymology leaves no doubt that the city in the days of Nahum, Jeremiah and Ezekiel was Thebes.{iNo}
"""

ha=f"""**The Tower of Hananel** was a tower in the wall of Jerusalem near its northeast corner, used in the Bible to mark one end of the city's boundary.«mt:Jeremiah 31:38»{iHa}

## In the Bible

Jeremiah promises that the city will be rebuilt for Jehovah, "from the Tower of Hananel to the Corner Gate."«mt:Jeremiah 31:38» Zechariah pictures Jerusalem dwelling in her place "from the Tower of Hananel to the king's winepresses."«mt:Zechariah 14:10» The tower is also named in Nehemiah's account of the rebuilt wall and the procession on it (Nehemiah 3:1; 12:39).{iHa}

## The Tower of Hananel in the reference work

The International Standard Bible Encyclopedia article by Masterman explains the name as meaning that God is gracious and describes the tower as adjoining the tower of Hammeah.{iHa} Masterman notes that the Levites' company coming from the west passed the Fish Gate, the Tower of Hananel and the Tower of Hammeah on the way to the Sheep Gate, and takes Jeremiah 31:38 to describe apparently the whole stretch of the north wall.{iHa} For Zechariah 14:10, Masterman reads the distance from the tower to the king's winepresses, probably near Siloam, as the greatest length of the city from north to south.{iHa}

Masterman concludes that all the indications point to a tower close to Hammeah near the northeast corner, a point that always needed special fortification and was later the site first of the Baris and then of the Antonia.{iHa}
"""

pub([("sharon","Sharon (coastal plain)","The fertile coastal plain between the hills and the Mediterranean",sh,[]),
("ramah","Ramah","'The height': the name of several towns, chiefly one in Benjamin north of Jerusalem",ra,[]),
("tiberius","Tiberius","Roman emperor AD 14-37, named in Luke's dating of John the Baptist",ti,[]),
("no-amon","No-amon","The City of Amon: the Egyptian city the Greeks called Thebes",no,[]),
("hananel-tower","Tower of Hananel","A tower at the northeast corner of Jerusalem's wall",ha,[])])
