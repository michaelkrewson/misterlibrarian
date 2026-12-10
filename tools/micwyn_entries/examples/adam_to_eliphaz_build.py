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
iAd=isb('A/adam-city-of','Adam, City of','G. F. Wright'); jAd=ej('adam','Adam','M. Avi-Yonah')
iHa=isb('H/haran-%282%29','Haran (2)','W. Ewing'); jHa=ej('haran','Haran','W. W. Hallo')
iEl=isb('E/elah-%282%29','Elah (2)','S. K. Mosiman'); iEl1=isb('E/elah-%281%29','Elah (1)'); jEl=ej('elah','Elah')
iNe=isb('N/nephilim','Nephilim','J. Orr'); jNe=ej('nephilim','Nephilim','B. J. Bamberger')
iEi=isb('E/eliphaz-%282%29','Eliphaz (2)','J. F. Genung'); iEi1=isb('E/eliphaz-%281%29','Eliphaz (1)'); jEi=ej('eliphaz','Eliphaz','H. L. Ginsberg'); jEi2=ej('eliphaz','Eliphaz')

ad=f"""**Adam** was a town on the Jordan, named in the account of Israel's crossing of the river as the place where the waters piled up; it is placed at the ford now called Damiyeh, near the mouth of the Jabbok.«mt:Joshua 3:16»{iAd}{jAd}

## In the Bible

When the priests carrying the ark entered the river, "the waters coming down from above stood; they rose up in one heap very far away, from Adam, the city that is beside Zarethan; and those going down toward the sea of the Arabah, the Salt Sea, were finished, cut off. And the people crossed over opposite Jericho."«mt:Joshua 3:16» The king cast Solomon's metalwork in the Jordan plain "between Succoth and Zarethan",«mt:1 Kings 7:46» and the Judaica places those foundries in the vicinity of Adam.{jAd}

## Adam in the reference works

G. F. Wright, in the International Standard Bible Encyclopedia, describes a city in the middle of the Jordan valley near Zarethan, whose name probably survives at the Damieh ford, near the mouth of the Jabbok, twenty miles above Jericho. Wright reports an Arabian historian who says the river was blocked here by a landslide about 1265 AD, and notes that the inner gorge of the Jordan is narrow here with high banks, which would favor an obstruction like the one that let the waters pile up above Adam and run out below.{iAd}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls Adam a city on the eastern bank of the Jordan, mentioned in Joshua 3:16 as the place where the Jordan ceased to flow, and also in the inscriptions of Pharaoh Shishak. Avi-Yonah adds that Solomon's foundries lay in the vicinity (1 Kings 7:46; 2 Chronicles 4:17), that the place is perhaps also mentioned in Hosea 6:7 and in three psalms as an ancient site of worship, and that the ford is marked on the Madaba Map and is still found at a place the Arabs call Damiyeh, on the road from Shechem to Gilead and Moab. Avi-Yonah places it south of the meeting of the Jabbok and the Jordan, and reports pottery from Canaanite, Israelite, Roman and Byzantine times on the small Tell el-Damiyeh near the ford.{jAd}

## Location

Both works put the town at the ford at Damiyeh (Damieh), near the Jabbok. Wright goes on to the landslide of 1265 AD as a natural parallel; Avi-Yonah adds the Shishak inscription, the Madaba Map and the excavated pottery.{iAd}{jAd}
"""

ha=f"""**Haran** was a city of northern Mesopotamia on the great east-west road, where Terah stopped on the journey from Ur, where he died, and from which Abram set out for Canaan; it was the home of Laban and, from very ancient times, a seat of the worship of the moon-god Sin.«mt:Genesis 11:31»«mt:Genesis 11:32»«mt:Genesis 12:4»{iHa}{jHa}

## In the Bible

"Terah took his son Abram, his grandson Lot son of Haran, and his daughter-in-law Sarai, his son Abram's wife, and together they set out from Ur of the Chaldeans for the land of Canaan. But when they came to Haran, they settled there."«mt:Genesis 11:31» "The days of Terah came to 205 years, and Terah died in Haran."«mt:Genesis 11:32» Abram "was 75 years old when he left Haran."«mt:Genesis 12:4» Rebekah tells Jacob, "rise, flee to Laban my brother, to Haran",«mt:Genesis 27:43» and the men he meets there tell him, "We are from Haran."«mt:Genesis 29:4» The Assyrian king's messengers list it among cities destroyed by his fathers,«mt:2 Kings 19:12» and Ezekiel lists "Haran and Canneh and Eden" among Tyre's traders.«mt:Ezekiel 27:23»

## Haran in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, describes the city where Terah settled and from which Abram set out, probably also "the city of Nahor" to which Abraham's servant came for a wife for Isaac. Ewing says the name in Assyro-Babylonian texts means "road," that the city was a seat of the worship of the moon-god Sin from very ancient times, and traces its history through Assyrian kings, the rebuilding of its temple by Ashurbanipal, Nabonidus's lavish restoration, the defeat of Crassus nearby in 53 BC, and the assassination of Caracalla in 217 AD. Ewing adds that it was a bishopric in the fourth century, that the moon cult persisted into the Christian centuries, that the chief temple was destroyed by the Mongols in the thirteenth century, and that the ancient city is represented by modern Charran, southeast of Edessa, where a well is identified as the one at which Eliezer met Rebekah.{iHa}

W. W. Hallo, in the Encyclopaedia Judaica, gives the Akkadian meaning as "caravan station" and places Haran about 10 miles north of the Syrian border, halfway between Gozan and Carchemish, at the crossroads of the routes from Mesopotamia to the west and from the Euphrates to Anatolia. Hallo reads the biblical name Paddan-aram as a synonym for the same site, notes that Old Babylonian letters from Mari about 1790 BCE show Haran as an important center, and argues that those letters make plausible a settlement there of several generations of pastoral Terahides. Hallo traces the city through Hurrian, Hittite, Middle Assyrian and Aramean times; as an Assyrian crownland always loyal to the king, where the last Assyrian king made a final stand before fleeing in 609 BCE; and as one of the centers of Nabonidus's religious and political activity. Hallo identifies the site with Sultan Tepe, near which an important library of the Babylonian period has been found.{jHa}

## Site

The two works give different modern names for the site: Ewing names Charran southeast of Edessa; Hallo identifies Haran with Sultan Tepe. Both mention Nabonidus's restoration or activity there.{iHa}{jHa}
"""

el=f"""**Elah** was the son of Baasha and, in the ISBE's count, the fourth king of Israel, who reigned briefly in Tirzah and was murdered while drunk by Zimri, the commander of half his chariots, which ended the house of Baasha.«mt:1 Kings 16:8»«mt:1 Kings 16:9»«mt:1 Kings 16:10»{iEl}{jEl}

## In the Bible

"Baasha lay down with his fathers and was buried in Tirzah; and Elah his son reigned in his place."«mt:1 Kings 16:6» "In the twenty-sixth year of Asa king of Judah, Elah son of Baasha reigned over Israel in Tirzah, two years."«mt:1 Kings 16:8» His servant Zimri, commander of half the chariots, conspired against him while Elah was in Tirzah, "drinking himself drunk in the house of Arza";«mt:1 Kings 16:9» Zimri "came in and struck him and killed him, in the twenty-seventh year of Asa king of Judah, and reigned in his place."«mt:1 Kings 16:10» The people were then camped against Gibbethon, which belonged to the Philistines.«mt:1 Kings 16:15»

## Elah in the reference works

S. K. Mosiman, in the International Standard Bible Encyclopedia, gives the reign as two years, 888–887 BC, and reads the accession in Asa's twenty-sixth year and death in the twenty-seventh as an example of how the Hebrew method synchronized the two kingdoms' reigns. Mosiman says Elah appears to have been a debauchee, that according to Josephus Zimri took advantage of the army's absence at Gibbethon, and that the extirpation of the royal family followed the murder, so that Baasha's dynasty, which began in murder, ended in murder. A separate article lists other bearers of the name, including an Edomite chief, a son of Caleb, a Benjamite and the father of Hoshea, the last king of Israel.{iEl}{iEl1}

The Encyclopaedia Judaica entry dates the reign about 883–882 BCE and says that although 1 Kings gives two years, it was in effect only a few months, a short time before and after the official new year. The article says Elah was murdered while intoxicated by Zimri, the captain of half his chariot force, in the house of his steward Arza in the capital Tirzah, and that the murder was apparently connected with the army's dissatisfaction over his indifference to the renewed campaign against the Philistines near Gibbethon, which continued the efforts of Nadab son of Jeroboam to secure the southwestern border.{jEl}

## Dates and cause

The works differ on the length of the reign, the date and the cause. Mosiman gives two years, 888–887 BC and cites Josephus on the army's absence; the Judaica gives about 883–882 BCE, says it was in effect only a few months, and ties the murder to the army's dissatisfaction over the campaign at Gibbethon.{iEl}{jEl}
"""

ne=f"""**The Nephilim** are the figures named in the opening chapters of Genesis as present on the earth in the days before the Flood and "afterward too", and in the report of the spies as the ancestors of the sons of Anak, the giants who made Israel feel like grasshoppers.«mt:Genesis 6:4»«mt:Numbers 13:33»{iNe}{jNe}

## In the Bible

"The Nephilim were on the earth in those days — and afterward too — when the sons of God came in to the daughters of humankind and had children by them. These were the mighty men of old, the men of renown."«mt:Genesis 6:4» In the spies' report: "there we saw the Nephilim — the sons of Anak, who come from the Nephilim — and in our own eyes we were like grasshoppers, and so we were in their eyes."«mt:Numbers 13:33»

## The Nephilim in the reference works

J. Orr, in the International Standard Bible Encyclopedia, notes that the word, translated "giants" in the King James Version and kept in the Revised Version, occurs in two passages: Genesis 6:4, about the antediluvians, and Numbers 13:33, about the sons of Anak in Canaan. Orr says that in the first place the Nephilim are not necessarily to be identified with the children born to the sons of God and the daughters of men, and seem to be distinguished from them as upon the earth before that union, though the passage is not easy to interpret; in the second they clearly represent men of gigantic stature; and the Septuagint was warranted in translating by *gigantes*.{iNe}

B. J. Bamberger, in the Encyclopaedia Judaica, describes a race of giants said to have lived in pre-Israelite Canaan, and says that Genesis 6:4 could mean that the Nephilim were contemporaneous with, but not identical to, the offspring of the divine beings and mortal women (so Morgenstern), though an ancient tradition equates the Nephilim with the *gibborim*, the heroes of old, as those offspring. Bamberger surveys the Second Temple apocryphal elaboration, in which the angels were rebels who "fell," their giant offspring were wicked and violent, and the Flood came because of their sinfulness; notes that none of these ideas is in the biblical text and that the myth does not appear in the apocalypses of Baruch and Esdras or in the aggadah of the Talmudic period; and notes that the Targum and Midrash explain the sons of God as young aristocrats. Bamberger adds that the Palestinian Targum identifies the Nephilim as the fallen angels Shamhazzai and Uzziel, that the Zohar does likewise, and that medieval commentators generally rejected the mythological reading.{jNe}

## Interpretation

Both works record the reading in which the Nephilim are distinct from the offspring of the sons of God and the daughters of men: Orr says they seem to be distinguished from them, and Bamberger reports Morgenstern's view that they were contemporaneous but not identical. Bamberger also gives the ancient tradition that equates them with the heroes of old, and the later traditions; Orr says the passage is not easy to interpret.{iNe}{jNe}
"""

ei=f"""**Eliphaz** is the name of Eliphaz the Temanite, the first named of Job's three friends, and also of a son of Esau who was the father of Teman among others.«mt:Job 2:11»«mt:Genesis 36:10»«mt:Genesis 36:11»{iEi}{iEi1}{jEi}

## In the Bible

Job's "three friends heard of all this evil that had come upon him, and they came, each from his place — Eliphaz the Temanite, and Bildad the Shuhite, and Zophar the Naamathite; and they agreed together to come to condole with him and to comfort him."«mt:Job 2:11» At the end of the book Jehovah tells Eliphaz the Temanite, "My anger is hot against you and against your two friends".«mt:Job 42:7» and the three friends "did as Jehovah had spoken to them".«mt:Job 42:9» Genesis lists "Eliphaz the son of Adah, Esau's wife"«mt:Genesis 36:10» and his sons, "Teman, Omar, Zepho, and Gatam, and Kenaz".«mt:Genesis 36:11»

## Eliphaz in the reference works

J. F. Genung, in the International Standard Bible Encyclopedia, says Eliphaz is the first and most prominent of the three friends, their leader and spokesman, whose speeches carry greater weight and originality than the others, which largely echo them, and who is taken as their representative when God appoints their expiation. Genung describes him as a venerable and benignant sage from Teman in Idumaea, a place noted for its wisdom, whose wisdom claims a secondary revelation, and summarizes the three speeches: in the first Eliphaz deduces Job's affliction from the sequence of cause and effect, with innate impurity included, deprecates his outbursts, and promises restoration through penitence; in the second he is irritated by Job's words and describes the fate of the wicked; in the third he imputes actual crimes to Job on the strength of his theory but leaves open the way of penitence. Genung calls the speeches well composed and judicial, though Job thinks them too coldly academic, and places their error in presupposing Job's wickedness and clinging to theory in the face of fact. A separate short article gives Eliphaz as a son of Esau by Adah and the father of Teman, Kenaz and Amalek.{iEi}{iEi1}

H. L. Ginsberg, in the Encyclopaedia Judaica, notes the two bearers: the oldest son of Esau and Adah, ancestor of Edomite clans, of which Teman is the most important, and Eliphaz the Temanite, the oldest of the three friends in what Ginsberg calls the later stratum of the book. Ginsberg suggests the author of that stratum may have chosen the name and nationality because the older stratum places Job in the land of Uz and the Kedemites, Uz is linked with Edom, and within Edom the tribal name Teman and the personal name Eliphaz were available from the first Eliphaz. The Aggadah section, unsigned, identifies Job's friend with Esau's son, who grew up under Isaac's care and so became righteous.{jEi}{jEi2}

## One man or two

The works differ on whether the two are connected. The ISBE gives the friend and the son of Esau separate articles; the Judaica's Aggadah section identifies them, and Ginsberg treats the choice of name as shaped by the first Eliphaz.{iEi}{jEi}{jEi2}
"""

pub([("adam-city","Adam (city)","Town on the Jordan where the waters piled up",ad,[]),
("haran-city","Haran (city)","Mesopotamian city where Terah settled",ha,[]),
("elah-son-of-baasha","Elah (son of Baasha)","Fourth king of Israel",el,[]),
("nephilim-entry","Nephilim","Giants of Genesis 6 and Numbers 13",ne,[]),
("eliphaz","Eliphaz","First named of Job's three friends",ei,[])])
