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

jeD=cite('The Jewish Encyclopedia (1906), "Dan"',JE+'4866-dan')
ejD=cite('Encyclopaedia Judaica (2007), "Dan" (Isaac Avishur)',EJ+'dan-0')
dan=f"""**Dan** is the fifth son of Jacob, the first borne to him by Bilhah, Rachel's maid, and the ancestor of the Israelite tribe of Dan.{ejD} The tribe's name also passed to a city in the far north.

[[picture 1]]

## Birth and name

At his birth Rachel says, "God has judged me, and has also heard my voice and given me a son," and names him Dan.«mt:Genesis 30:6» The name plays on the Hebrew verb "to judge" or "vindicate."{ejD} Genesis gives him a single son, Hushim.«mt:Genesis 46:23»

## The blessings

Jacob says that "Dan shall judge his people," and calls him "a serpent on the way, a viper on the path" that bites a horse's heels and throws its rider.«mt:Genesis 49:16»«mt:Genesis 49:17» Moses calls him "a lion's cub, that leaps forth from Bashan."«mt:Deuteronomy 33:22»

## The southern territory

The tribe received the seventh lot,«mt:Joshua 19:40» between Ephraim, Benjamin and Judah and reaching into the coastal plain.{ejD} It did not hold it securely: the Amorites pressed the Danites back into the hill country.{P('Judges',1)} Samson was born to a Danite family of Zorah,{P('Judges',13)} and his struggles with the Philistines belong to the southern clans.{ejD}

## The move north

Judges tells how the tribe, still seeking land, attacked the quiet city of Laish, burned it, rebuilt it and named it Dan, taking with them an image and a priest from the house of Micah.{P('Judges',18)} Joshua mentions the same conquest, calling the city Leshem.«mt:Joshua 19:47» Jeroboam later set one of his two golden calves there.«mt:1 Kings 12:29»

## People of the tribe

Oholiab, a chief craftsman of the tabernacle, was a Danite.«mt:Exodus 31:6» So was the mother of the man who cursed the Name.«mt:Leviticus 24:11» The Song of Deborah asks of Dan, "why did he stay with the ships?"{P('Judges',5)}

## Later history

The northern district suffered in the wars with Aram and was conquered by Tiglath-pileser III of Assyria, with the rest of Galilee, in 732 BCE.{ejD} The tribe of Dan is missing from the list of the sealed in Revelation.{P('Revelation',7)}

## In rabbinic tradition

The rabbis read Jacob's blessing of Dan chiefly as a prophecy of Samson. Some traditions are harsh: they say that Dan wanted Joseph dead more than any of his brothers did, and that his descendants all worshipped idols.{ejD}

## Scholarship

The list of Danite towns in Joshua has been dated anywhere from before the move north to the reigns of Solomon or Josiah.{ejD} The archaeologist Yigael Yadin proposed that Dan was originally connected with the Danaoi, one of the seafaring "Sea Peoples"; the Encyclopaedia Judaica doubts it, explaining the likenesses as contact and influence.{ejD}
"""

jeA1=cite('The Jewish Encyclopedia (1906), "Asher"',JE+'1916-asher')
jeA=cite('The Jewish Encyclopedia (1906), "Asher, Tribe and Territory"',JE+'1917-asher-tribe-and-territory')
ejA=cite('Encyclopaedia Judaica (2007), "Asher"',EJ+'asher')
ash=f"""**Asher** is the eighth son of Jacob, the second borne by Zilpah, Leah's maid, and the ancestor of the tribe of Asher.{ejA}

[[picture 1]]

## Birth and name

Leah greets him with the words "Happy am I! for the daughters will call me happy," and names him Asher.«mt:Genesis 30:13» His children are Imnah, Ishvah, Ishvi, Beriah and a daughter, Serah.«mt:Genesis 46:17»

## The blessings

Jacob promises him plenty: "his bread shall be rich, and he shall give royal delicacies."«mt:Genesis 49:20» Moses calls him "blessed above sons" and wishes that he may "dip his foot in oil."«mt:Deuteronomy 33:24»

## Territory

Asher received the fifth lot,«mt:Joshua 19:24» in north-western Canaan: the plain of Acre, western Galilee and the country behind Tyre and Sidon.{ejA} It was some of the most productive land in Palestine, famous for its olive oil.{jeA} The tribe did not drive out the people of Acco, Sidon and other towns, but lived among the Canaanites.{P('Judges',1)}

## In Israel's story

In the Song of Deborah, Asher is rebuked for staying by its harbours on the seashore while others fought.{P('Judges',5)} It did answer Gideon's call.«mt:Judges 6:35» It produced no national leader in the time of the judges; its comfort, the Encyclopaedia Judaica suggests, took away the incentive.{ejA} In Luke the prophetess Anna, who speaks of the infant Jesus in the temple, belongs to the tribe of Asher.{P('Luke',2)}

## In rabbinic tradition

The rabbis made Asher's land so fertile that it supplied olive oil to all Israel, even in a sabbatical year, and said that the women of the tribe were so beautiful that priests and princes sought them in marriage.{jeA1}

## History and scholarship

Egyptian inscriptions from before the Israelite monarchy seem to mention a people or land of Asher in western Galilee, which has raised the question whether the name was there before the Israelite tribe.{jeA}{ejA} The Jewish Encyclopedia calls Asher one of the most elusive of the tribes, and concludes that it consisted of clans allied with parts of Israel but never fully joined to the nation.{jeA} The Encyclopaedia Judaica reports the view that the name is connected with a male counterpart of the goddess Asherah.{ejA}
"""

jeI=cite('The Jewish Encyclopedia (1906), "Issachar"',JE+'8334-issachar')
jeIt=cite('The Jewish Encyclopedia (1906), "Issachar, Tribe of"',JE+'8335-issachar-tribe-of')
ejI=cite('Encyclopaedia Judaica (2007), "Issachar" (Samuel Abramsky and Moshe Beer)',EJ+'issachar')
iss=f"""**Issachar** is the ninth son of Jacob, the fifth borne by Leah, and the ancestor of the tribe of Issachar.{ejI}

[[picture 1]]

## Birth and name

Leah, bearing again after a long interval, says, "God has given my hire, because I gave my maidservant to my husband," and names him Issachar.«mt:Genesis 30:18» The name has been explained as "there is a reward" or "man of hire."{jeI} His sons head the tribe's clans.«mt:Genesis 46:13»«mt:Numbers 26:23»

## The blessings

Jacob's words are blunt: "Issachar is a bony donkey, crouching between the saddlebags," who found rest good, "bent his shoulder to bear, and became a slave at forced labour."«mt:Genesis 49:14»«mt:Genesis 49:15» The blessing of Moses couples him with Zebulun: "Rejoice, Zebulun, in your going out, and Issachar, in your tents."«mt:Deuteronomy 33:18»

## Territory

The tribe lived south of Zebulun and Naphtali and north of Manasseh, between the Jordan and the plain of Jezreel, with towns including Jezreel and Shunem.{ejI} Its country held the fertile plain of Esdraelon.{jeIt} The line about forced labour has been read as a hint that the tribe was for a time subject to the Canaanites.{ejI}

## In Israel's story

"The princes of Issachar were with Deborah" in the war against Sisera.{P('Judges',5)} The judge Tola, who led Israel for twenty-three years, was from Issachar,«mt:Judges 10:1»«mt:Judges 10:2» and so was Baasha, who overthrew the house of Jeroboam and became king of Israel.«mt:1 Kings 15:27» The territory fell to Assyria in 732 BCE.{ejI}

## The scholar and the merchant

Later Jewish tradition turned the tribe into a model of learning. Zebulun, the trader, supported Issachar so that Issachar could study the Torah, and the "tents" of the blessing became houses of study.{ejI} The bowed shoulder was read as bearing the weight of the Torah, and the tribe was said to have supplied two hundred heads of the Sanhedrin.{ejI}{jeIt} The pair became the example for laypeople who support students.{ejI}
"""

jeJ=cite('The Jewish Encyclopedia (1906), "Jonah"',JE+'8750-jonah')
ejJ=cite('Encyclopaedia Judaica (2007), "Jonah, Book of"',EJ+'jonah-book')
jon=f"""**Jonah**, son of Amittai, is the prophet of the Book of Jonah, who flees from his mission, spends three days inside a great fish, and then sees the city of Nineveh repent at his preaching. A prophet of the same name is mentioned in the reign of Jeroboam II, as coming from Gath-hepher.{jeJ}

[[picture 1]]

## Flight

Jehovah sends him to Nineveh to cry out against its evil. Jonah goes the other way, boarding a ship at Joppa for Tarshish.{P('Jonah',1)} A storm strikes, and the lot shows that he is its cause.{ejJ} "Lift me up and hurl me into the sea," he tells the sailors; when they do, the sea grows calm, and they offer sacrifice to Jehovah.{P('Jonah',1)}

## The fish

[[picture 2]]

Jehovah appoints a great fish to swallow him, and he is inside it three days and three nights.{P('Jonah',1)} There he prays, "from the belly of Sheol I cried for help,"«mt:Jonah 2:2» and the fish casts him up on dry land.«mt:Jonah 2:10»

## Nineveh

Called a second time,«mt:Jonah 3:1» he goes and announces: "Yet forty days, and Nineveh is overthrown!"«mt:Jonah 3:4» The people believe God, fast and put on sackcloth,«mt:Jonah 3:5» and God does not do what he had threatened.«mt:Jonah 3:10»

## The anger and the plant

Jonah is furious. This, he says, is why he fled: he knew that God is "gracious and merciful, slow to anger."«mt:Jonah 4:2» A plant grows up to shade him, a worm kills it, and he wishes to die.«mt:Jonah 4:6»«mt:Jonah 4:7»«mt:Jonah 4:8» The book ends with God's question: if Jonah pitied a plant, should God not pity Nineveh, with more than 120,000 people who do not know their right hand from their left, "and many beasts?"«mt:Jonah 4:10»«mt:Jonah 4:11»

## In the Gospels

Jesus answers a demand for a sign with "the sign of Jonah": as Jonah was three days and nights in the sea-monster, so the Son of Man will be in the heart of the earth.«mt:Matthew 12:39»«mt:Matthew 12:40» The people of Nineveh, who repented, will condemn the present generation.«mt:Luke 11:32»

## In Jewish tradition

One explanation of the flight is that Jonah knew the Ninevites would repent, to Israel's shame.{ejJ} Legends tell that the sailors first lowered him into the sea by degrees, the storm stopping and starting each time, and that the fish had been prepared from the creation of the world, with lamps or a great pearl to light its inside.{jeJ}

## In the Quran

Jonah (Yunus) is a prophet of the Quran, and its tenth chapter is named for him. It tells that he fled in a laden ship, and that had he not praised God he would have stayed in the fish until the resurrection.{ejJ}

## Scholarship

The book does not claim to be written by Jonah; it tells a story about him.{jeJ} Unlike the other books of the twelve minor prophets, it is almost all narrative, its prophecy being only five Hebrew words.{ejJ} The prayer in chapter 2 is a psalm of thanksgiving that many scholars take to be inserted, though others argue it belonged to the book from the start.{ejJ} Its purpose has been sought in opposition to narrow attitudes in the time of Ezra and Nehemiah, or in reflection on the prophet's office; the Encyclopaedia Judaica finds it a lesson about God's government, forgiveness and mercy.{ejJ}
"""

ejAb=cite('Encyclopaedia Judaica (2007), "Abel"',EJ+'abel')
ejC=cite('Encyclopaedia Judaica (2007), "Cain"',EJ+'cain')
def q(a): return cite(f'Quran {a}, Saheeh International',f'https://api.alquran.cloud/v1/ayah/{a}/en.sahih')
abel=f"""**Abel** is the second son of Adam and Eve, a shepherd killed by his elder brother Cain, the first death by violence in the Bible.{ejAb}

[[picture 1]]

## The offerings

Abel keeps sheep and Cain works the ground.«mt:Genesis 4:2» Cain brings some of the fruit of the ground to Jehovah;«mt:Genesis 4:3» Abel brings "some of the firstborn of his flock, and their fat portions," and Jehovah has regard for him and his offering,«mt:Genesis 4:4» but not for Cain's.«mt:Genesis 4:5» The story does not say why.{ejAb}

## The murder

In the field Cain rises against his brother and kills him.«mt:Genesis 4:8» Asked where Abel is, he answers, "Am I my brother's keeper?"«mt:Genesis 4:9» God replies: "The voice of your brother's blood is crying out to me from the ground."«mt:Genesis 4:10» Eve later names her son Seth as one given in Abel's place.«mt:Genesis 4:25»

## The name

Abel's Hebrew name, *Hevel*, is not explained in the text. It may be connected with the word for "breath" or "vapor," suiting the shortness of his life, or with an Akkadian word for "son."{ejAb}

## In the New Testament

Jesus speaks of "all the righteous blood" shed on earth, "from the blood of Abel the righteous."«mt:Matthew 23:35» Hebrews says that by faith Abel offered a better sacrifice than Cain,«mt:Hebrews 11:4» and speaks of a blood that "speaks better than Abel."«mt:Hebrews 12:24» The first letter of John contrasts Cain's evil works with his brother's righteous ones.{P('1 John',3)}

## In Jewish tradition

The rabbis supplied what Genesis leaves out. In one account the brothers quarrel over dividing the world; in another over a twin sister. Abel, the stronger, had Cain down and spared him when he begged, and was then killed.{ejC}

## In Christian tradition

Early Christian writers saw in the innocent shepherd, his accepted sacrifice and his death a foreshadowing of Jesus, and a model for martyrs. Augustine made Abel the figure of the spiritually reborn person and Cain of the unregenerate. The Roman canon of the mass names Abel's sacrifice with those of Abraham and Melchizedek.{ejC}

## In the Quran

The Quran tells of the two sons of Adam, without naming them, one of whose sacrifices was accepted. Threatened with death, the accepted one answers that he will not raise his hand to kill his brother, for he fears God.{q('5:27')}{q('5:28')} Later Muslim writers call them Habil and Qabil.{ejC}

## Interpretation

The story has often been read as reflecting the rivalry of farmers and herders. The Encyclopaedia Judaica rejects this: nothing in it disparages farming, and the contrast lies rather in the quality of the offerings, Abel's being from the choicest of his flock.{ejAb}
"""

pub([("dan","Dan (son of Jacob)","The son of Bilhah, his tribe and its two homes",dan,[("Chagall Dan window Hadassah","Marc Chagall's stained-glass window for the tribe of Dan.")]),
("ash","Asher (son of Jacob)","The son of Zilpah and his tribe",ash,[("Chagall Asher window Hadassah","Marc Chagall's stained-glass window for the tribe of Asher.")]),
("iss","Issachar (son of Jacob)","The son of Leah and his tribe",iss,[("Chagall Issachar window Hadassah","Marc Chagall's stained-glass window for the tribe of Issachar.")]),
("jon","Jonah (prophet)","The prophet who ran, and the city that repented",jon,[("Michelangelo Jonah Sistine Chapel","Michelangelo's Jonah on the Sistine Chapel ceiling."),("Gustave Dore Jonah cast forth by the whale","Gustave Dore's engraving of Jonah cast up from the fish.")]),
("abel","Abel (son of Adam)","The shepherd killed by his brother",abel,[("Titian Cain and Abel","Titian's painting of Cain killing Abel.")])])
