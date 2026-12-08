import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''The Canaanites were the inhabitants of Canaan, the ancient land along the eastern Mediterranean that the Bible presents as promised to Israel. The word is used both for the whole population west of the Jordan before Israel and for one people among several there. Canaan was never a single state but a patchwork of city-states under local kings.«ejC»«jeS»

[[picture 1]]

## Name

The name appears in records of the 15th century BCE in Akkadian, Egyptian, Ugaritic and Phoenician forms. Most scholars connect it with a Hurrian word for reddish purple, the dye that was a famous export of the coast. Because Phoenicians traded in purple cloth, "Canaanite" also came to mean merchant.«ejC» An older explanation took the name to mean "lowland"; the Jewish Encyclopedia in 1906 kept it only provisionally and called the origin doubtful.«jeC»

## Where Canaan was

No single definition exists. The name can cover much of Palestine and Syria or only a coastal strip.«ejC» Genesis draws the border of the Canaanites from Sidon down to Gaza and across to Sodom and Gomorrah.«mt:Genesis 10:19» Another passage places the Canaanite "by the sea and along the Jordan," with other peoples in the hills.«mt:Numbers 13:29» The land east of the Jordan is generally not counted as Canaan.«ejC»«jeC» In the biblical sources critics distinguish, one writer regularly says "Canaanite" where another says "Amorite."«jeS»

## The peoples of Canaan

The table of nations makes Canaan a son of Ham and the father of Sidon, Heth, the Jebusites, Amorites, Girgashites, Hivites and others.«mt:Genesis 10:6»«mt:Genesis 10:15»«mt:Genesis 10:16»«mt:Genesis 10:17»«mt:Genesis 10:18» Lists of the land's peoples often name the Canaanite beside the Hittite, Amorite, Perizzite, Hivite and Jebusite.«mt:Exodus 3:8» The population was mixed but mainly Semitic, as place names such as Jericho, Megiddo and Sidon show; Hurrian and Indo-European groups entered in the 17th and 16th centuries BCE.«ejC»

## History

The oldest mention may be of "thieves and Canaanites" in a text from Mari of the 18th century BCE. In the 15th and 14th centuries Egyptian records speak of deported Canaanites, and the Amarna letters preserve the correspondence of Canaanite kings with their overlord, the pharaoh. The kings of cities such as Hazor, Megiddo, Shechem, Jerusalem and Ashkelon fought one another while greater powers (Egypt, Babylonia, Mitanni and later the Hittites) competed for the region.«ejC»

Around 1200 BCE the arrival of the Israelites and other peoples, the Sea Peoples among them, ended the Canaanite period in the interior. Canaanite culture lived on in the coastal cities of Tyre, Sidon and Gebal, and the name narrowed to the coast later called Phoenicia.«ejC» Coins of Phoenician cities still used it.«jeS»«ejC»

## Language, writing and religion

Much of what is known of Canaanite thought comes from Ugarit, a city on the Syrian coast destroyed about 1200 BCE, whose clay tablets were found from 1929 on. They include texts in a cuneiform alphabet of thirty signs. Its classification is debated; M. J. Dahood judged it most reasonable to count it a Canaanite dialect close to the language of Hebrew poetry.«nce» (Not everyone treated Ugarit itself as part of Canaan: a merchant list found there counts a Canaanite among foreigners.)«ejC»

The tablets contain myths and legends. The longest, the Baal Cycle, tells of the struggles of Baal, god of storm and fertility, against Sea and against Mot, or Death. El stands at the head of the gods, and the goddess Anat appears in the legend of Aqhat.«nce»

[[picture 2]]

## In the Bible

Noah curses Canaan, not his father Ham: "the lowest of servants he will be to his brothers."«mt:Genesis 9:25» When Abram arrives, "the Canaanites were then in the land,"«mt:Genesis 12:6» and the land is promised to his offspring.«mt:Genesis 15:18»

The law forbids Israel to follow the practices of Canaan,«mt:Leviticus 18:3» and says that the land "vomited out its inhabitants" for their conduct.«mt:Leviticus 18:24»«mt:Leviticus 18:25» Deuteronomy commands that seven nations, the Canaanites among them, be devoted to destruction, with no treaty and no intermarriage.«mt:Deuteronomy 7:1»«mt:Deuteronomy 7:2»«mt:Deuteronomy 7:3»

The narratives show that they did not disappear. Manasseh could not drive them out of certain cities and later put them to forced labor,«mt:Joshua 17:12»«mt:Joshua 17:13» and Solomon made the descendants of the surviving peoples into forced laborers.«mt:1 Kings 9:20»«mt:1 Kings 9:21»

In the Gospels, a woman whom Matthew calls Canaanite, and Mark a Syrophoenician, asks Jesus to heal her daughter.«mt:Matthew 15:22»«mt:Mark 7:26»

## Later interpretation

Rabbinic writers puzzled over why Canaan should suffer for his father's offense, and some answered that he had wronged Noah himself. The curse was used to explain the low condition of slaves, whom these writers regarded as Canaan's descendants. One tradition held that the land had fallen by lot to Shem and that Canaan seized it, so that Israel only recovered it. Medieval Jews of France and Germany applied the name "Canaanites" to the Slavs, from the likeness of "Slav" to the word for slave.«jeC»

## Modern use

In twentieth-century Israel "Canaanites" was also the nickname, later adopted by its members, of a small cultural and political movement that is a separate subject from the ancient people.«ejM»

Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).
'''
base='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
fixed={'ejC':'"Canaan, Land of," Bustanay Oded and Shimon Gibson, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+base+'canaan-land',
'jeC':'"Canaan," Emil G. Hirsch and Louis Ginzberg, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/3955-canaan',
'jeS':'"Canaanites, The," Emil G. Hirsch and Frants Buhl, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/3956-canaanites-the',
'nce':'"Ugarit," M. J. Dahood, *New Catholic Encyclopedia*, via Encyclopedia.com: '+base+'ugarit',
'ejM':'"Canaanites," Binyamin Eliav, *Encyclopaedia Judaica*, via Encyclopedia.com: '+base+'canaanites'}
build(head,fixed,"","Canaanites","The people of ancient Canaan: their cities, language and gods, and how the Bible and later readers saw them","canaan",pictures=[{"search":"Baal with thunderbolt stele Ugarit Louvre","caption":"A stone stele showing Baal, the Canaanite storm god."},{"search":"Amarna letter clay tablet British Museum","caption":"One of the Amarna letters, a clay tablet covered in cuneiform writing."}])
