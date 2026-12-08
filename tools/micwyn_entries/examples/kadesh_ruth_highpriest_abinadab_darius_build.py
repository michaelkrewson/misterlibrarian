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

RU=P("Ruth",1); DT=P("Deuteronomy",1); MA=P("Matthew",1)
ejK=cite('Encyclopaedia Judaica (2007), "Kadesh" (Y. Aharoni)',EJ+'kadesh')
kad=f"""**Kadesh**, or **Kadesh-barnea**, was an oasis on the southern border of Canaan where the Israelites made a long halt between the exodus and their entry into the land.{ejK}{DT}

[[picture 1]]

## In Genesis

The place is also called En-mishpat, "spring of judgment," when the invading kings strike the country there.«mt:Genesis 14:7»{ejK} The well Beer-lahai-roi lay between Kadesh and Bered,«mt:Genesis 16:14» and Abraham settled for a time between Kadesh and Shur.«mt:Genesis 20:1»

## In the wilderness

Deuteronomy puts it eleven days from Horeb by way of Mount Seir.{DT} From Kadesh the scouts went into Canaan, and to it they returned.«mt:Numbers 13:26»{ejK} Miriam died and was buried there.«mt:Numbers 20:1» There Moses struck the crag for water, and he and Aaron were told that they would not bring the people into the land; the water was called the waters of Meribah.«mt:Numbers 20:11»«mt:Numbers 20:12»«mt:Numbers 20:13» From Kadesh Moses sent messengers to the king of Edom,«mt:Numbers 20:14» and from there the people moved on to Mount Hor.«mt:Numbers 20:22» Moses later recalls that from Kadesh-barnea to the crossing of the brook Zered was thirty-eight years.«mt:Deuteronomy 2:14»

## The site

The place has been identified with a group of springs about 75 kilometres south of Beersheba. The old name survives at Ain Qudays, but most scholars identify Kadesh-barnea with Ain el-Qudeirat to the north, a much richer spring watering a fertile plain. Excavations in 1976 and 1982 uncovered three fortresses one above another, dated to the eleventh century BCE, to about the time of King Hezekiah, and to the seventh century.{ejK}

[[picture 2]]

## Other places of the name

Several other towns bore similar names, among them Kedesh in Galilee, a city of refuge, and Kadesh on the Orontes in Syria, near which Ramses II fought the Hittites.{ejK}
"""
ejR=cite('Encyclopaedia Judaica (2007), "Ruth, Book of"',EJ+'ruth-book-0')
rut=f"""**Ruth** was a Moabite woman who left her own country with her widowed mother-in-law, Naomi, married Boaz of Bethlehem, and became the great-grandmother of King David. The Book of Ruth tells her story.«mt:Ruth 4:17»

[[picture 1]]

## Moab and the return

In the days of the judges a famine drove Elimelech of Bethlehem to Moab with his wife Naomi and their two sons. The father died, the sons married Moabite women, Orpah and Ruth, and after about ten years the sons died too.{RU} When Naomi set out for home, Orpah turned back but Ruth would not: "your people are my people, and your God my God."{RU} The two reached Bethlehem at the beginning of the barley harvest.{RU}

## Boaz

Ruth went to glean behind the reapers and came by chance to the field of Boaz, a man of Elimelech's clan.«mt:Ruth 2:3» He had heard what she had done for Naomi and wished her a full reward from Jehovah, "under whose wings you have come to take refuge."«mt:Ruth 2:11»«mt:Ruth 2:12» Later, on Naomi's instructions, she went down to the threshing floor, lay at his feet and at midnight asked him to spread his wing over her as a redeemer, and he called her "a woman of valour."«mt:Ruth 3:6»«mt:Ruth 3:7»«mt:Ruth 3:8»«mt:Ruth 3:9»«mt:Ruth 3:11»

[[picture 2]]

## Marriage and descendants

Before the elders Boaz acquired Elimelech's property and took Ruth as his wife, "to raise up the name of the dead on his inheritance."«mt:Ruth 4:9»«mt:Ruth 4:10» She bore Obed, the father of Jesse and grandfather of David.«mt:Ruth 4:13»«mt:Ruth 4:17» The Gospel of Matthew names her in the genealogy of Jesus.{MA}

## The book

In the Hebrew Bible Ruth is one of the five scrolls in the Writings; in the Greek translation, followed by Christian Bibles, it comes after Judges. The Encyclopaedia Judaica dates it to the Persian period and reads it as an idyllic account of David's origins and as a quiet but forceful protest against the attitude to foreign wives found in Ezra and Nehemiah: had Boaz not married a Moabite, David would never have been born.{ejR}

## In Jewish tradition

Ruth is regarded as the model of the righteous convert. The Midrash makes her a daughter of the king of Moab.{ejR}
"""
ejH=cite('Encyclopaedia Judaica (2007), "High Priest" (I. Gafni)',EJ+'high-priest')
hp=f"""The **high priest** was the head of the priesthood of ancient Israel and of the temple in Jerusalem. The Hebrew title, ha-kohen ha-gadol, is used of Aaron's anointed successors and later of the chief priests of both temples.{ejH}

[[picture 1]]

## Consecration and dress

The anointing oil was poured on his head.«mt:Exodus 29:7»«mt:Leviticus 21:10» He wore garments made "for glory and for beauty," among them a breastplate, an ephod, a robe and a turban.«mt:Exodus 28:2»«mt:Exodus 28:4» On his shoulders and over his heart he carried the names of the children of Israel; the breastplate held the Urim and Thummim; and a plate of pure gold was engraved "HOLY TO JEHOVAH."«mt:Exodus 28:12»«mt:Exodus 28:29»«mt:Exodus 28:30»«mt:Exodus 28:36»

## Rules of holiness

He was not to tear his clothes or go near a dead body, even that of a parent, and he was to marry only a virgin of his own people.«mt:Leviticus 21:10»«mt:Leviticus 21:11»«mt:Leviticus 21:14»

## The Day of Atonement

Once a year, on the tenth day of the seventh month, the anointed priest made atonement for the sanctuary, the priests and all the people.«mt:Leviticus 16:29»«mt:Leviticus 16:32»«mt:Leviticus 16:33»«mt:Leviticus 16:34» His death also had legal effect: a person who had struck someone down by error could then leave the city of refuge.«mt:Numbers 35:11»«mt:Numbers 35:25»«mt:Numbers 35:28»

[[picture 2]]

## History

After the exile the office grew greatly in power. By late Persian or early Greek times the high priest also headed internal government and represented the Jews to foreign powers, and the Hasmonean rulers clung to the title, which was probably even more revered than that of king. Under Herod and the Romans it became a political instrument; high priests were made from new families, and by the end of the Second Temple period the office was held in much less esteem.{ejH}

## In the New Testament

The letter to the Hebrews calls Jesus "a great high priest who has passed through the heavens," who entered the sanctuary once for all by his own blood.«mt:Hebrews 4:14»«mt:Hebrews 9:11»«mt:Hebrews 9:12»
"""
ejA=cite('Encyclopaedia Judaica (2007), "Abinadab"',EJ+'abinadab')
abn=f"""**Abinadab** was a man of Kiriath-jearim in whose house on the hill the ark of the covenant was kept after the Philistines returned it.«mt:1 Samuel 7:1»

[[picture 1]]

## Guardian of the ark

After a disaster at Beth-shemesh, where the ark had come back, messengers asked the men of Kiriath-jearim to take it.«mt:1 Samuel 6:19»«mt:1 Samuel 6:20»«mt:1 Samuel 6:21» They brought it to Abinadab's house and consecrated his son Eleazar to guard it.«mt:1 Samuel 7:1» Twenty years passed.«mt:1 Samuel 7:2»

## The new cart

When David set out to bring the ark up,«mt:2 Samuel 6:2» it was carried from the house on a new cart driven by Abinadab's sons Uzzah and Ahio.«mt:2 Samuel 6:3» At the threshing floor of Nacon the oxen let it slip, Uzzah took hold of it, and he died there beside the ark.«mt:2 Samuel 6:6»«mt:2 Samuel 6:7»

[[picture 2]]

## Name and tradition

The name means that the divine Father is generous. The Jewish historian Josephus says that Abinadab and his sons were Levites, which no other source supports. It has been suggested that Uzzah and Eleazar were the same person.{ejA}

## Others of the name

A brother of David and a son of King Saul were also called Abinadab.«mt:1 Samuel 16:8»«mt:1 Samuel 31:2»
"""
ejD=cite('Encyclopaedia Judaica (2007), "Darius the Mede" (J. C. Greenfield)',EJ+'darius-mede')
dar=f"""**Darius the Mede** is the king who, in the Book of Daniel, takes over the kingdom of Babylon after the death of Belshazzar.«mt:Daniel 5:30»«mt:Daniel 5:31»

[[picture 1]]

## In Daniel

He is about sixty-two when he receives the kingdom.«mt:Daniel 5:31» He appoints a hundred and twenty satraps with three presidents over them, one of them Daniel.«mt:Daniel 6:1»«mt:Daniel 6:2» Officials looking for a charge against Daniel induce him to sign a decree forbidding any petition for thirty days except to the king, on pain of the lions' den.«mt:Daniel 6:4»«mt:Daniel 6:5»«mt:Daniel 6:7»«mt:Daniel 6:9» He has Daniel thrown in, saying, "Your God, whom you serve continually, he will rescue you."«mt:Daniel 6:16» When Daniel survives, Darius orders all in his dominion to fear Daniel's God.«mt:Daniel 6:22»«mt:Daniel 6:26»

Elsewhere the book calls him "son of Ahasuerus, of the seed of the Medes,"«mt:Daniel 9:1» and says that Daniel prospered in his reign and in that of Cyrus the Persian.«mt:Daniel 6:28»

## The historical problem

The Encyclopaedia Judaica states that the account is historically impossible and has caused much confusion. One explanation it offers is that the story reflects the recapture of Babylon by Darius I in 520 BCE, together with a loose use of "Mede" for "Persian." Another is that the writer followed a scheme of three world empires in succession, the Chaldeans, the Medes and the Persians, and so placed Darius between Belshazzar and Cyrus.{ejD}
"""
pub([
("kad","Kadesh-barnea","Oasis on the southern border of Canaan",kad,[("Kadesh Barnea","A map of Kadesh-barnea and its surroundings, after H. C. Trumbull."),("Qadesh Barnea fortress Sinai","Remains of the fortress at Ain el-Qudeirat.")]),
("rut","Ruth the Moabite","The woman who became David's great-grandmother",rut,[("Millet harvesters resting Ruth and Boaz","Ruth among the harvesters."),("Ruth and Boaz painting","Ruth and Boaz.")]),
("hp","High priest (ancient Israel)","Head of the priesthood",hp,[("Kohen Gadol","The high priest in his garments."),("Aaron the High Priest painting","Aaron wearing the high priest's breastplate.")]),
("abn","Abinadab","Keeper of the ark at Kiriath-jearim",abn,[("Ark brought to house of Abinadab","The ark at Kiriath-jearim."),("Death of Uzzah ark painting","The death of Uzzah beside the ark.")]),
("dar","Darius the Mede","King of Babylon in the Book of Daniel",dar,[("Briton Riviere Daniel answer to the King","Daniel in the lions' den.")]),
])
