import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
def P(book,ch): return f"«src:{book} {ch}, Mister Translation|https://mistertranslation.com/{book.lower()}-{ch}.html»"
def cite(t,url): return f"«src:{t}|{url}»"
NA='https://www.newadvent.org/cathen/'

jeC=cite('The Jewish Encyclopedia (1906), "Caleb"',JE+'3918-caleb')
ejC=cite('Encyclopaedia Judaica (2007), "Caleb, Calebites" (Yohanan Aharoni)',EJ+'caleb-calebites')
caleb=f"""**Caleb**, son of Jephunneh, is one of the twelve men Moses sends from the wilderness to scout out Canaan, representing the tribe of Judah.«mt:Numbers 13:6» He and Joshua are the only two of that generation who live to enter the land,«mt:Numbers 26:65» and he is later given Hebron.«mt:Joshua 14:13»

[[picture 1]]

## The report on the land

The scouts go up into the Negev and reach Hebron, where descendants of Anak are living.«mt:Numbers 13:22» On their return Caleb hushes the people and says: "let us go up — go up now — and take possession of it; for we are surely able against it."«mt:Numbers 13:30» The men who had gone with him answer that the people there are too strong.«mt:Numbers 13:31» When the camp turns against Moses, Joshua and Caleb tear their clothes and insist that the land is very good and that the people need not be feared;«mt:Numbers 14:6» the congregation talks of stoning them.«mt:Numbers 14:10»

Jehovah's verdict singles him out: "my servant Caleb — because another spirit was with him, and he filled up after me — him I will bring into the land."«mt:Numbers 14:24» Moses' retelling in Deuteronomy makes the same promise, of the land Caleb walked on, to him and his sons.{P('Deuteronomy',1)}

## Dividing the land, and Hebron

Before the crossing Caleb is named for Judah among the chieftains who, with Eleazar and Joshua, are to take possession of the land for the people.«mt:Numbers 34:17»«mt:Numbers 34:19» In Joshua he approaches Joshua at Gilgal and recalls the promise: he was forty when he was sent out,«mt:Joshua 14:7» he is now eighty-five,«mt:Joshua 14:10» and he asks for the hill country where the Anakim live, "perhaps Jehovah will be with me, and I shall dispossess them."«mt:Joshua 14:12» Joshua blesses him and gives him Hebron.«mt:Joshua 14:13» He drives out Sheshai, Ahiman and Talmai, the three sons of Anak.«mt:Joshua 15:14» When Hebron is later listed among the priests' cities, its fields and villages remain Caleb's holding.«mt:Joshua 21:12»

## Achsah and Othniel

Caleb offers his daughter Achsah in marriage to whoever captures Kiriath-sepher (Debir).«mt:Joshua 15:16» Othniel son of Kenaz takes the town and marries her.«mt:Joshua 15:17» Achsah then asks her father for springs of water to go with her land in the Negev, and he gives her the upper and the lower springs.«mt:Joshua 15:19» The story is told again in Judges.{P('Judges',1)} Othniel later appears as a judge who delivers Israel from Cushan-rishathaim, king of Aram.{P('Judges',3)}

## Kenizzite and Judahite

Caleb is also called "the Kenizzite."«mt:Numbers 32:12»«mt:Joshua 14:14» Kenaz appears in Genesis among the chiefs descended from Esau.«mt:Genesis 36:15» The Encyclopaedia Judaica concludes that Caleb was related to the Kenizzites, who were in turn connected with the Edomites, and that the clans of Caleb had an independent origin and were later absorbed into Judah, which also gives him an Israelite genealogy as a descendant of Hezron.{ejC} Rabbinic tradition explains the title differently: Kenaz was Caleb's stepfather, which made Othniel his half-brother.{jeC}

## The Calebites

The name outlived the man. Nabal, Abigail's first husband, is called a Calebite,«mt:1 Samuel 25:3» and in David's time part of the south is still "the Negev of Caleb."«mt:1 Samuel 30:14» The Encyclopaedia Judaica holds that the Calebites were fully integrated into Judah only with the rise of the monarchy.{ejC}

## In later Jewish tradition

The rabbis read the name Jephunneh as a sign that Caleb "turned away" from the plan of the other scouts, and told that at Hebron he went to the tombs of the patriarchs to pray for help against them.{jeC} He was also said to have married Miriam.{jeC} A further tradition has Caleb and Joshua receiving the portions of land that had been meant for the other scouts.{jeC}

## Critical scholarship

Both reference works see more than one layer in the story. The Jewish Encyclopedia holds that in its oldest form Caleb is simply the man who drives the sons of Anak from Hebron, and that in the original spy story he alone brought back the favourable report.{jeC} The Encyclopaedia Judaica likewise thinks the account at first concerned Caleb alone and the district of Hebron, with Joshua added later, and that it preserves a memory of Calebites moving up from the Negev into the hills of Judah.{ejC} The Jewish Encyclopedia also notes that the name means "dog," which some took to point to a clan totem.{jeC}
""" + CREDIT

nceJ=cite('New Catholic Encyclopedia, "Joseph, St." (F. L. Filas)',EJ+'joseph-st')
ceJ=cite('Catholic Encyclopedia (1910), "St. Joseph"',NA+'08504a.htm')
joseph=f"""**Joseph** is the man to whom Mary is betrothed when Jesus is born, and the one known to his neighbours as Jesus' father.{P('Matthew',1)}«mt:Luke 4:22» The Gospels tell almost everything they have to say about him in the opening chapters of Matthew and Luke.{nceJ}

[[picture 1]]

## About the sources

Both reference works used for much of this entry are Catholic, and their judgments on doctrine are given as Catholic ones.

## Family

Both Matthew and Luke trace his descent from David, but by different lines. Matthew names his father as Jacob and runs the line through Solomon; Luke names Heli and runs it through Nathan.{nceJ} Luke introduces the list by calling Jesus the son, "as was supposed," of Joseph.«mt:Luke 3:23» Christian writers have proposed many ways of reconciling the two genealogies.{ceJ}

## Betrothal and the birth of Jesus

Mary, betrothed to Joseph, is found to be with child before they live together. Joseph, "being righteous and unwilling to expose her to disgrace," resolves to divorce her quietly, until an angel of Jehovah tells him in a dream to take her as his wife. He does so, and when the child is born he names him Jesus.{P('Matthew',1)} Jewish betrothal of the period was a binding contract, more than a modern engagement, so that ending it required a divorce.{nceJ}

Luke sets Joseph in Nazareth{P('Luke',1)} and sends him to Bethlehem to be registered, "because he was of the house and family line of David," taking Mary with him.«mt:Luke 2:4» There the shepherds find Mary, Joseph and the infant lying in a feeding trough.«mt:Luke 2:16»

## Egypt and Nazareth

[[picture 2]]

In Matthew, Joseph is guided by dreams. He is told to flee to Egypt with the child and his mother because Herod means to kill the child,«mt:Matthew 2:13» and after Herod's death to return.«mt:Matthew 2:19» Hearing that Archelaus rules Judea, and warned in another dream, he goes instead to Galilee and settles in Nazareth.«mt:Matthew 2:22»

## The last appearance

Luke says that Jesus' parents went to Jerusalem every Passover.«mt:Luke 2:41» When Jesus is twelve he stays behind, and they find him after three days in the temple; Mary says, "your father and I have been searching for you in distress."«mt:Luke 2:48» He returns with them to Nazareth and is subject to them.«mt:Luke 2:51» Joseph does not appear in the story again. Because he is absent from the accounts of Jesus' public ministry, and because Jesus on the cross places his mother in a disciple's care, it is commonly supposed that Joseph had died by then; the Gospels do not say when.{ceJ}

## Trade

Jesus is called "the carpenter's son,"«mt:Matthew 13:55» and in Mark simply "the carpenter."«mt:Mark 6:3» The Greek word, *tekton*, can mean a craftsman in general, though it is usually taken as carpenter, as Justin Martyr understood it.{ceJ}{nceJ}

## Later tradition

Apocryphal writings filled the silence. They make Joseph an old widower with six children from an earlier marriage when he is chosen for Mary, and one of them has him die at 111.{ceJ} Some used the earlier marriage to explain the "brothers" of Jesus named in the Gospels. The Catholic Encyclopedia rejects these stories as without authority,{ceJ} and the New Catholic Encyclopedia argues that Joseph was probably a young man.{nceJ} Catholic teaching holds that the marriage was a true one but was never consummated.{nceJ} Others read the Gospels' "brothers" of Jesus as children born to Joseph and Mary afterwards; Easton's Bible Dictionary calls that the most natural reading.«src:Easton's Bible Dictionary (1897), "Brother"|https://en.wikisource.org/wiki/Easton%27s_Bible_Dictionary_(1897)/Brother»

Devotion to Joseph developed slowly. It appears earliest in the East, spread in the West through figures such as Bernard of Clairvaux and, later, Jean Gerson, and his feast on March 19 entered the Roman calendar under Sixtus IV (1471–84). Pius IX declared him patron of the Catholic Church in 1870.{ceJ}
""" + CREDIT

nceM=cite('New Catholic Encyclopedia, "Mary, Blessed Virgin, I (in the Bible)"',EJ+'mary-blessed-virgin-i-bible')
ceM=cite('Catholic Encyclopedia (1912), "The Blessed Virgin Mary"',NA+'15464b.htm')
nceA=cite('New Catholic Encyclopedia, "Assumption of Mary"',EJ+'assumption-mary')
nceI=cite('New Catholic Encyclopedia, "Immaculate Conception"',EJ+'immaculate-conception')
def q(a,t): return cite(f'Quran {a}, Saheeh International',f'https://api.alquran.cloud/v1/ayah/{a}/en.sahih')
mary=f"""**Mary** is the mother of Jesus. In the New Testament she appears chiefly in the birth narratives of Matthew and Luke, in two scenes of John's Gospel and once in Acts.{nceM} She became one of the most honoured figures in Christianity, and the Quran also speaks of her at length.

[[picture 1]]

## About the sources

The fullest reference articles used here are Catholic. Where Christians differ, the view is attributed.

## The announcement

Luke tells how the angel Gabriel is sent to Nazareth, to a virgin betrothed to Joseph, of the house of David. He greets her, "Rejoice, favoured one — Jehovah is with you," and tells her she will bear a son to be named Jesus. She asks how this can be, since she does not know a man, is told that the Holy Spirit will come upon her, and answers: "Behold, the bondslave of Jehovah; may it happen to me according to your word."{P('Luke',1)}

She then visits her relative Elizabeth, who greets her with "Blessed are you among women," and Mary answers with the song known as the Magnificat: "My soul magnifies Jehovah."{P('Luke',1)}

Matthew tells the matter from Joseph's side: she is found to be with child by the Holy Spirit, and an angel tells him not to be afraid to marry her.{P('Matthew',1)}

## Birth and childhood

Jesus is born in Bethlehem, where Mary has gone with Joseph to be registered.«mt:Luke 2:5» After the shepherds' visit, "Mary kept all these things, putting them together in her heart."«mt:Luke 2:19» Simeon, in the temple, tells her that a sword will go through her own soul.«mt:Luke 2:35» In Matthew the family flees to Egypt and later settles in Nazareth.«mt:Matthew 2:14»«mt:Matthew 2:23» When the twelve-year-old Jesus stays behind in the temple, it is she who reproaches him.«mt:Luke 2:48»

## During the ministry

At a wedding in Cana she tells Jesus that the wine has run out and, after a reply that seems to put her off, tells the servants, "Whatever he tells you, do it."«mt:John 2:5» On another occasion his mother and brothers stand outside asking for him, and he answers that whoever does the will of God is his brother and sister and mother.«mt:Mark 3:35» When a woman blesses the womb that carried him, he replies that those who hear the word of God and keep it are blessed.«mt:Luke 11:28»

John places her by the cross. Jesus commits her to the disciple whom he loved, who takes her into his own home.«mt:John 19:27» After the ascension, Acts shows her in the upper room in Jerusalem, praying with the apostles, the women and Jesus' brothers.{P('Acts',1)} Paul alludes to her without naming her, saying that God's Son was "born of a woman."{P('Galatians',4)}

## The brothers of Jesus

The Gospels speak of brothers of Jesus, named as James, Joses, Judas and Simon, and of sisters.«mt:Mark 6:3» How they were related to Jesus has long been disputed. Catholic teaching holds that Mary remained a virgin all her life. Around 380 Helvidius argued from the Gospels that she had other children; Jerome replied that "brothers" could mean kinsmen, as it does for Abraham and his nephew Lot, and took them to be cousins. Catholic scholars still use his argument.{nceM} Some apocryphal writings made them Joseph's children by an earlier marriage.{ceJ} Easton's Bible Dictionary, a Protestant work, holds that they were probably younger children of Joseph and Mary, and calls this the most natural reading.«src:Easton's Bible Dictionary (1897), "Brother"|https://en.wikisource.org/wiki/Easton%27s_Bible_Dictionary_(1897)/Brother»

## Her parents and later life

The New Testament does not name her parents. The names Joachim and Anna come from the *Protevangelium of James*, an apocryphal gospel of the late second century. A few commentators have read Luke's genealogy as Mary's own, with Heli as her father.{ceM}

Nor does it narrate her death. The Catholic Encyclopedia says there are no authentic documents bearing directly on her life after Pentecost. Some tradition places her for a time in or near Ephesus; the same work judges the evidence for a permanent home in Jerusalem much stronger.{ceM}

## Doctrine and devotion

[[picture 2]]

The Council of Ephesus (431) upheld against Nestorius the title *Theotokos*, "Mother of God."{ceM}{nceA} The reasoning, as the Catholic Encyclopedia puts it, is that she was truly the mother of Jesus, and Jesus was truly God from the first moment of his conception.{ceM} Two later Catholic dogmas concern her. The Immaculate Conception, defined by Pius IX in 1854, holds that she was free from original sin from the first moment of her existence.{nceI} The Assumption, defined by Pius XII in 1950, holds that at the end of her earthly life she was taken body and soul into heaven.{nceA}

## In Islam

Mary (Maryam) is a revered figure in the Quran, and chapter 19 bears her name. Angels tell her that God has chosen her above the women of the worlds,{q('3:42','')} she asks how she can have a son when no man has touched her,{q('19:20','')} and when her people reproach her over the child, she points to him, and the infant Jesus speaks, calling himself God's servant and a prophet.{q('19:28','')}{q('19:29','')}{q('19:30','')}
""" + CREDIT

ejL=cite('Encyclopaedia Judaica (2007), "Leah" (Nili Shupak)',EJ+'leah')
leah=f"""**Leah** is the elder daughter of Laban, a wife of Jacob and the mother of six of his sons and his daughter Dinah. The priesthood and the royal house of Israel are both traced to her.{ejL}

[[picture 1]]

## The substituted bride

Genesis introduces the sisters together: "Leah's eyes were weak, but Rachel was beautiful in form and lovely to look at."«mt:Genesis 29:17» The Hebrew word for her eyes, *rakkot*, has been read both as "weak" and as "tender," which would make them an attractive feature.{ejL} Jacob serves seven years for Rachel, but Laban brings Leah to him in the evening instead,«mt:Genesis 29:23» and Jacob discovers it only in the morning.«mt:Genesis 29:25» Laban answers that it is not done in their place to give the younger before the firstborn; Jacob receives Rachel too, for seven more years of work.«mt:Genesis 29:27»

## Her children

"Jehovah saw that Leah was unloved, and he opened her womb; but Rachel was barren."«mt:Genesis 29:31» The names she gives her sons voice her situation. Reuben: "now my husband will love me."«mt:Genesis 29:32» Simeon, because Jehovah heard that she was unloved;«mt:Genesis 29:33» Levi, in the hope that her husband would be joined to her;«mt:Genesis 29:34» and Judah: "This time I will praise Jehovah."«mt:Genesis 29:35»

When she stops bearing, she gives Jacob her servant Zilpah, whose sons she names Gad and Asher.«mt:Genesis 30:11»«mt:Genesis 30:13» Later her son Reuben finds mandrakes, and Rachel asks for some. "Is it a small thing that you have taken my husband?" Leah replies; they agree that Jacob will spend the night with her in exchange.«mt:Genesis 30:15» She goes on to bear Issachar, Zebulun and Dinah.«mt:Genesis 30:18»«mt:Genesis 30:20»«mt:Genesis 30:21»

## With Jacob against Laban

[[picture 2]]

When Jacob decides to leave, Leah and Rachel answer as one that their father has treated them as foreigners and sold them, and tell him to do what God has said.«mt:Genesis 31:15»«mt:Genesis 31:16» Leah goes with him when he leaves.{ejL} At the meeting with Esau, Jacob places the servants and their children in front, Leah and hers next, and Rachel and Joseph last.«mt:Genesis 33:2»

## Death and memory

Her death is not narrated.{ejL} Jacob, giving instructions for his own burial, says that in the family cave he buried Leah.«mt:Genesis 49:31» In Ruth the people at the gate of Bethlehem bless Boaz's bride to be "like Rachel and like Leah, the two of whom built the house of Israel."«mt:Ruth 4:11»

## In later Jewish tradition

The rabbis said that Leah was as beautiful as Rachel and that her eyes were weak from weeping, because she expected to be married to Esau.{ejL} In one story Jacob reproaches her for answering to Rachel's name in the night, and she replies that she learned it from him, who had answered his father when called Esau.{ejL} She was said to be the first since creation to give thanks to God, at Judah's birth, and to have prayed that her seventh child be a girl so that Rachel could have a second son.{ejL}

## Scholarship

The Encyclopaedia Judaica connects her name with an Akkadian word for "cow," as Rachel's means "ewe." It also raises the possibility that the Leah tribes were an earlier confederation which the Rachel tribes joined later, and that the story follows a literary pattern of rival wives with different strengths.{ejL}
""" + CREDIT

ejK=cite('Encyclopaedia Judaica (2007), "Korah" (Jacob Liver and S. David Sperling)',EJ+'korah')
jeK=cite('The Jewish Encyclopedia (1906), "Korah"',JE+'9465-korah')
korah=f"""**Korah** is a Levite, a grandson of Kohath, who leads a revolt against Moses and Aaron in the wilderness.«mt:Numbers 16:1»«mt:Exodus 6:21» His name became a byword for rebellion, yet a family descended from him is remembered in the headings of psalms.

[[picture 1]]

## The revolt

Korah is joined by Dathan, Abiram and On of the tribe of Reuben, and by two hundred and fifty chieftains.«mt:Numbers 16:1»«mt:Numbers 16:2» They tell Moses and Aaron: "you have too much! For the whole congregation, all of them, are holy, and Jehovah is among them."«mt:Numbers 16:3» Moses answers Korah and the Levites that they have already been set apart to serve at the dwelling of Jehovah, "and you seek the priesthood also?"«mt:Numbers 16:10» He proposes a test: each man is to bring a censer with incense before Jehovah, Aaron among them.«mt:Numbers 16:17»

## The judgment

Moses declares that if the ground swallows the rebels, it will show that Jehovah sent him.«mt:Numbers 16:30» The earth opens and swallows them, their households, "and every human being who belonged to Korah,"«mt:Numbers 16:32» and fire consumes the two hundred and fifty who were offering incense.«mt:Numbers 16:35» Eleazar has their bronze censers beaten into a covering for the altar, a reminder that no one outside Aaron's line should offer incense.«mt:Numbers 16:40»

As the chapter now stands, the Jewish Encyclopedia observes, Korah and his followers are killed twice, by the earth and by fire.{jeK} A later census list says that the earth swallowed Dathan, Abiram "and Korah,"«mt:Numbers 26:10» and adds: "And the sons of Korah did not die."«mt:Numbers 26:11» The daughters of Zelophehad are at pains to say that their father was not in Korah's company.«mt:Numbers 27:3» Rabbinic tradition held that Korah was punished twice over, both burned and swallowed.{jeK}

## The sons of Korah

Exodus lists three sons, Assir, Elkanah and Abiasaph, as the heads of the Korahite families.«mt:Exodus 6:24» Several psalms are headed "of the sons of Korah,"{jeK}{ejK} among them Psalm 42«mt:Psalms 42:1» and Psalm 46.«mt:Psalms 46:1» Korahites also appear in Chronicles as singers and gatekeepers.{ejK} An inscription from the excavations at Arad mentions "sons of Korah," who the Encyclopaedia Judaica says were apparently serving in worship by the eighth century BCE or earlier.{ejK}

## In the New Testament

The letter of Jude, warning against ungodly people who have crept in, says that "in the rebellion of Korah they perished," setting it beside the way of Cain and the error of Balaam.{P('Jude',1)}

## In later Jewish tradition

The rabbis made Korah enormously rich, so that three hundred mules were needed to carry the keys to his treasures.{jeK} They traced his grievance to Moses' giving the headship of the Kohathites to the son of Kohath's youngest son.{jeK} In their telling he mocks the law with riddles, such as whether a garment made wholly of blue needs the blue-threaded fringe, and stirs up the people with the story of a poor widow stripped of everything by priestly dues.{jeK} His sons, who escaped, were counted as ancestors of the prophet Samuel.{ejK}

## In the Quran

Korah appears as Qarun, a man of great wealth and pride whom the earth swallows.{ejK}«src:Quran 28:76, Saheeh International|https://api.alquran.cloud/v1/ayah/28:76/en.sahih»«src:Quran 28:81, Saheeh International|https://api.alquran.cloud/v1/ayah/28:81/en.sahih»

## Critical scholarship

Scholars commonly find two accounts woven together in Numbers 16: an older one in which the Reubenites Dathan and Abiram challenge Moses' leadership, without any Levites, and a priestly one about Korah and the right to the priesthood.{ejK}{jeK} Deuteronomy, recalling the day, mentions Dathan and Abiram only.{jeK} The Encyclopaedia Judaica places the background of the Korah strand in disputes over rank among temple personnel in the Second Temple period, when the priesthood was restricted to Aaron's descendants.{ejK}
""" + CREDIT

E=[("caleb","Caleb (son of Jephunneh)","The scout who said the land could be taken",caleb,[("Poussin Automne","An engraving of Poussin's Autumn: two men carry a huge cluster of grapes from the Promised Land.")]),
("joseph","Joseph (husband of Mary)","The carpenter of Nazareth",joseph,[("Georges de La Tour Saint Joseph the Carpenter","Georges de La Tour's painting of Joseph at work by candlelight, with the child Jesus."),("Rembrandt Dream of Saint Joseph","Joseph's dream: an angel comes to him as he sleeps.")]),
("mary","Mary (mother of Jesus)","Her life in the New Testament and in later faith",mary,[("Fra Angelico Annunciation San Marco","Fra Angelico's Annunciation: the angel Gabriel and Mary."),("Theotokos of Vladimir icon","The Virgin of Vladimir, an icon of Mary holding the child Jesus.")]),
("leah","Leah (wife of Jacob)","Mother of six of the sons of Israel",leah,[("Michelangelo Leah statue San Pietro in Vincoli","The tomb of Julius II in Rome. Michelangelo carved the Leah and Rachel that stand on either side of his Moses."),("Dante Gabriel Rossetti Rachel and Leah","Rossetti's painting of Dante's vision of Rachel and Leah.")]),
("korah","Korah (Levite)","The revolt in the wilderness",korah,[("Botticelli Punishment of Korah Sistine Chapel","Botticelli's Sistine Chapel fresco of the punishment of Korah and the rebels.")])]
for n,t,s,body,pics in E:
    build(body,{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
    j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))
