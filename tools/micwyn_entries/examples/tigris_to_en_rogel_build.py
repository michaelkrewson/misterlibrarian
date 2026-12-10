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
iTi=isb('T/tigris','Tigris','G. F. Wright'); jTi=ej('tigris','Tigris')
iTe=isb('T/teman','Teman','W. Ewing'); jTe=ej('teman','Teman')
iTr=isb('T/trachonitis','Trachonitis','W. Ewing'); jTr=ej('trachonitis','Trachonitis')
iMi=isb('M/misrephoth-maim','Misrephoth-maim','H. Porter'); jMi=ej('misrephoth-maim','Misrephoth-Maim','M. Avi-Yonah')
iEn=isb('E/en-rogel','En-rogel','E. W. G. Masterman'); jEn=ej('en-rogel','En-Rogel','M. Avi-Yonah')

ti=f"""**The Tigris** is the great river of southwestern Asia that rises in the mountains of Armenia and flows through Mesopotamia; the Bible names it as the third river of Eden and as the "great river" beside which Daniel received a vision.«mt:Genesis 2:14»«mt:Daniel 10:4»{iTi}{jTi}

## In the Bible

The account of Eden says: "The name of the third river is Tigris; it runs east of Asshur."«mt:Genesis 2:14» Daniel says, "I was beside the great river, that is, the Tigris."«mt:Daniel 10:4»

## The Tigris in the reference works

G. F. Wright, in the International Standard Bible Encyclopedia, gives the Greek name as equivalent to the Hebrew *chiddeqel*, says the river is called Dijleh in Mesopotamia today, a name generally supposed to be a Semitic corruption of Tigra, meaning an arrow, symbolizing the river's rapid motion, and notes that the apocryphal books also mention it. Wright says it rises in the mountains of Armenia only a few miles from the main branch of the Euphrates, passes through mountain gorges and emerges in the region of low hills about Nineveh, and is joined on its way to Baghdad by the Great Zab, the Lesser Zab, the Adhem and the Diyaleh. Wright describes a flood season that begins in March and reaches its climax about May 1, gives the total length as 1,146 miles, and says the river now joins the Euphrates about 40 miles northwest of the Persian Gulf, though in early historical times the two entered the gulf by separate mouths, before the sediment silted up its head.{iTi}

The Encyclopaedia Judaica entry (unsigned) gives the length as about 1,150 miles (1,850 km) and lists the names in several languages, and says the river is mentioned twice in the Bible, in the account of Eden and as the scene of Daniel's vision. The entry says that the Targum and the Talmud call it Diglat, the earlier form of the name, that Neubauer regards the Hebrew name as compounded of two words meaning "the swiftly flowing Diklah," and that R. Ashi in the Talmud interprets the name as meaning "sharp and quick." The entry adds that its waters were regarded as healthy for body and mind, that a blessing was to be said on seeing it because it is mentioned in connection with creation, and that in Talmudic times it formed the boundary of Babylonia from Baghdad to Apamea.{jTi}

## Length and name

The two works give nearly the same length (1,146 miles in Wright, about 1,150 in the Judaica entry), and both trace the name to Tigra: Wright says the modern Dijleh is generally supposed to be a Semitic corruption of Tigra, "an arrow," and the Judaica entry lists Old Persian Tigra among the names. They differ in emphasis: Wright describes the river's course and floods, while the Judaica entry gives the Talmudic and rabbinic treatment.{iTi}{jTi}
"""

te=f"""**Teman** was a district and town in Edom, whose people were famous for their wisdom and whose name stood, together with Bozrah, for the whole land of Edom in the prophets.«mt:Genesis 36:11»{P("Amos",1)}{iTe}{jTe}

## In the Bible

Teman appears first as a person: "the sons of Eliphaz were Teman, Omar, Zepho, and Gatam, and Kenaz."«mt:Genesis 36:11» One of Edom's early kings was "Husham of the land of the Temanites".«mt:Genesis 36:34» In the prophets, the name is a place: "I will send fire into Teman, and it will devour the citadels of Bozrah."{P("Amos",1)} Obadiah says: "your warriors will be shattered, Teman, so that everyone from the mountain of Esau will be cut off in the slaughter."{P("Obadiah",1)} Ezekiel has Jehovah say that Edom will become "a ruin from Teman, and as far as Dedan they will fall by the sword."«mt:Ezekiel 25:13» The reference works add that the people of Teman were noted for wisdom, Ewing citing Jeremiah and Obadiah and the Judaica entry Jeremiah, and that Eliphaz the Temanite appears among the friends of Job in the book of Job.{iTe}{jTe}

## Teman in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, gives the meaning of the Hebrew as "on the right," that is "south," and describes a district and town in Edom named after Teman the grandson of Esau; a duke Teman among the chiefs of Edom; and Husham of the land of the Temanites. Ewing reasons that, since Dedan lay in the south, Teman must be sought in the north, notes that Eusebius's Onomasticon knows a district called Theman in the Gebalene region and a town of the same name, held by a Roman garrison, 15 miles from Petra, but says that no trace of the name has yet been found and that it may have been on the road from Elath to Bozrah. Ewing says the manner in which the prophets mention the city, now by itself and now as standing for Edom, shows its importance.{iTe}

The Encyclopaedia Judaica entry (unsigned) gives "right, south" for the name and says it is both a grandson of Esau and a place in Edom, with Teman and Bozrah representing the whole land of Edom. The entry identifies Teman with a site below Jebel Heidan, northeast of Elji, where a great amount of Edomite pottery dated from about 1200 to 600 BC was discovered, as reported by Glueck. It also notes that, at least from the period of the geonim, the term was used for the South Arabian region of Yemen.{jTe}

## Location

The two works differ on the site. Ewing says no trace of the name has been found and looks to the area between Elath and Bozrah, while the Judaica entry identifies Teman with a site northeast of Elji and reports the pottery found there.{iTe}{jTe}
"""

tr=f"""**Trachonitis** was a rugged volcanic region east of the Jordan, part of Bashan, named once in the New Testament as part of the tetrarchy of Philip.«mt:Luke 3:1»{iTr}{jTr}

## In the Bible

Luke dates events by the rulers of the region, among them "Philip was tetrarch of the region of Ituraea and Trachonitis".«mt:Luke 3:1» Ewing notes that the name appears in Scripture only in this phrase.{iTr}

## Trachonitis in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, gives the sense of the Greek name as a "rugged stony tract" and describes two volcanic districts south and east of Damascus to which the Greeks applied it: el-Leja' to the northwest of the mountain of Bashan, which lies amid arable and pastoral country and has probably always been inhabited, and es-Safa to the northeast, a wild, waterless desert tract that plays no part in history. Ewing says el-Leja' is roughly triangular, with sides of about 25 miles and a base of about 20, that the lava has cracked into fantastic forms, that water depends on cisterns, and that many ruined sites remain. Ewing mentions a theory that el-Leja' corresponds to the Old Testament Argob. Ewing says that Herod the Great routed out the robbers who used its caves, that it was included in the tetrarchy of Philip and joined to Syria at Philip's death, that Caligula gave it to Agrippa I and Agrippa II ruled it from 53 to 100, and that in 106 it was incorporated in the province of Arabia. Ewing adds that under the Romans the district enjoyed great prosperity, to which Greek inscriptions, theaters, temples and roads testify, and that Druzes and Arabs now hold it.{iTr}

The Encyclopaedia Judaica entry (unsigned) describes a province of Bashan east of the Jordan and north of the Yarmuk, one of three provinces into which the Ptolemies divided the area, the other two being Gaulonitis and Batanaea. The entry says the Targum renders Argob as "the province of Trachonitis," that Augustus awarded it to Herod and it remained with his heirs until Agrippa II, that in 106 it was annexed to the province of Arabia, and that when its inhabitants rebelled against Herod, his commander Zamaris cleared it of marauders. The entry adds that, for the purposes of Jewish law, Trachonitis was regarded as part of the territory of the land of Israel, so that the laws of the Sabbatical Year applied.{jTr}

## Extent and Argob

Both works connect the region with Argob, Ewing through a theory that el-Leja' is Argob and the Judaica entry through the Targum, and both give 106 as the year of its annexation to Arabia. They differ on the later history: Ewing has the district joined to Syria after Philip's death, then given to Agrippa I, administered by Roman officers and ruled by Agrippa II, while the Judaica entry says it remained with Herod's heirs until Agrippa II. Ewing describes the physical land, the two districts and the Roman remains, while the Judaica entry gives the Ptolemaic provinces and the Jewish-law status.{iTr}{jTr}
"""

mi=f"""**Misrephoth-maim** was a place in the far north to which the Canaanite coalition fled after its defeat at the waters of Merom; the Bible also names it as a boundary of the Sidonians, and its site is uncertain.«mt:Joshua 11:8»«mt:Joshua 13:6»{iMi}{jMi}

## In the Bible

After the victory, Jehovah gave the enemy "into the hand of Israel," and they "pursued them as far as great Sidon, and as far as Misrephoth-maim, and as far as the valley of Mizpeh eastward".«mt:Joshua 11:8» Later the unconquered land is described: "all the inhabitants of the hill country from Lebanon as far as Misrephoth-maim, all the Sidonians".«mt:Joshua 13:6»

## Misrephoth-maim in the reference works

H. Porter, in the International Standard Bible Encyclopedia, describes a place to which Joshua chased the tribes confederated under Jabin after their defeat at the waters of Merom, mentioned after great Sidon and so, Porter reasons, in the same region but farther from the field. Porter says that, since the second passage connects it with the Sidonians, it must have been in the coast district of Phoenicia, and that, as some fugitives would seek the coast by a more southerly route than Sidon's, it may be looked for there. Porter reports Dr. Thomson's location at Ras el-Musheirifeh, some 13 miles south of Tyre, where there was a stronghold, and says that, though the name hardly suggests Misrephoth-maim, the identification may be accepted until a better one is found.{iMi}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it one of the farthest limits of the flight of the Canaanites and a boundary of the Sidonians, and says some scholars suggest reading *Misrefot mi-Yam*, "at the sea," meaning on the west. Avi-Yonah says the name may be mentioned in Egyptian Execration texts of about 1800 BC beside Achsaph, and that Abel and others identified it with Khirbat al-Mushayrifa near Rosh ha-Nikrah, a site partly excavated in 1951, where remains of the Early Bronze Age, including a wall, and of the Middle Bronze Age I were found but none of the Late Bronze Age, which corresponds to the time of the biblical descriptions. Avi-Yonah adds that Aharoni recently suggested the name is not that of a city but a definition of the border of Sidon, which may be identified with the outlet of the Litani River.{jMi}

## Identification

The two works appear to name the same ruin, which Porter calls Ras el-Musheirifeh and the Judaica entry Khirbat al-Mushayrifa. They differ on its strength: Porter accepts the identification until a better one is found, while Avi-Yonah notes that the site lacks remains from the Late Bronze Age and reports Aharoni's suggestion that the name marks a border and not a city.{iMi}{jMi}
"""

en=f"""**En-rogel** was a spring or well southeast of Jerusalem, a landmark on the boundary between Judah and Benjamin, where David's messengers waited for news and where Adonijah held a sacrificial feast.«mt:Joshua 15:7»«mt:2 Samuel 17:17»{P("1 Kings",1)}{iEn}{jEn}

## In the Bible

Judah's boundary ran past "the waters of En-shemesh, and its ends were at En-rogel".«mt:Joshua 15:7» Benjamin's boundary "went down the Valley of Hinnom to the shoulder of the Jebusite on the south, and went down to En-rogel".«mt:Joshua 18:16» During Absalom's revolt, "Jonathan and Ahimaaz were standing by En-rogel", and a maidservant went to tell them the news.«mt:2 Samuel 17:17» "Adonijah sacrificed sheep and oxen and fatlings by the Stone of Zoheleth, which is beside En Rogel".{P("1 Kings",1)}

## En-rogel in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, says the meaning of the name is uncertain: some take it as "the spring of the fuller," a very doubtful rendering, and fulling vats are in any case common near town springs, while G. A. Smith thinks "spring of the current" more probable. Masterman says two sites have been proposed. The older view identifies it with the Virgin's Fount, the intermittent spring on the west side of the Kidron valley, and its strongest argument is Clermont-Ganneau's finding of the name es Zechweleh, echoing Zoheleth, on a rock scarp opposite; Masterman answers that Zoheleth was a stone, not a scarp, that names move, and that the name covers the whole ridge, and adds that the Virgin's Fount is better identified with Gihon and that the two springs cannot be at one site, as the narrative of Adonijah and Solomon shows. The other view, which Masterman favors, places En-rogel at Bir Eyyub, a well 125 feet deep with an inexhaustible supply, though its water is brackish and it overflows today only after heavy rain, which Masterman attributes to debris covering the valley bed. Masterman says the Judah-Benjamin boundary line passed down the Kidron valley past Bir Eyyub and up the Valley of Hinnom, and says the spot suits Adonijah's feast, being out of sight of Gihon yet near enough for the shouting there, where Solomon was saluted, to be heard.{iEn}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it a spring or well southeast of Jerusalem between En-shemesh and the Hinnom Valley, probably identical with "the Well of the Tannin" of Nehemiah's night inspection of the walls.«mt:Nehemiah 2:13» Avi-Yonah says it has been identified with a well, 60 feet (18 m) deep, called Bir Eyyub in Masterman's spelling ("Job's Well," perhaps a corruption of "Joab's well," according to Ahituv), at the convergence of the Hinnom and Kidron valleys some 500 meters south of the City of David, which overflows in rainy winters, and adds that the well may alternatively have been dug on the site of the ancient spring that was stopped up.{jEn}

## Location

The two works agree on Bir Eyyub as the likely site, at the junction of the Hinnom and Kidron valleys, though Masterman gives the depth of the well as 125 feet and Avi-Yonah gives 60 feet. Masterman also discusses and rejects the rival identification with the Virgin's Fount.{iEn}{jEn}
"""

pub([("tigris","Tigris","The great river of Mesopotamia and Eden",ti,[]),
("teman","Teman","The Edomite district famed for wisdom",te,[]),
("trachonitis","Trachonitis","The volcanic region of Philip's tetrarchy",tr,[]),
("misrephoth-maim","Misrephoth-maim","The place of the Canaanites' flight toward Sidon",mi,[]),
("en-rogel","En-rogel","The spring southeast of Jerusalem",en,[])])
