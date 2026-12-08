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

nce=cite('New Catholic Encyclopedia, "John, Apostle, St." (R. E. Brown and F. J. Moloney)',EJ+'john-apostle-st')
ce=cite('Catholic Encyclopedia (1910), "St. John the Evangelist"',NA+'08492a.htm')
john=f"""**John**, son of Zebedee and brother of James, was a fisherman who became one of Jesus' twelve apostles«mt:Matthew 10:2» and, with Peter and James, one of the three closest to him. Christian tradition also identifies him with the "disciple whom Jesus loved" and credits him with the Gospel and letters of John and the Revelation, identifications that many modern scholars question.{nce} He is a different person from John the Baptist.

[[picture 1]]

## Called from the boat

Jesus sees James and John in a boat with their father, mending nets, and calls them;«mt:Matthew 4:21» they leave the boat and their father at once and follow.«mt:Matthew 4:22» Luke says the brothers were partners of Simon Peter.«mt:Luke 5:10» Because James is usually named first, John is thought to have been the younger.{ce}

## One of three

Peter, James and John are the only disciples taken into the house where Jesus raises a dead girl,«mt:Mark 5:37» up the mountain where he is transfigured,«mt:Mark 9:2» and apart with him in his anguish before the arrest.«mt:Mark 14:33»

## Sons of Thunder

Jesus gives the two brothers the name Boanerges, "Sons of Thunder."«mt:Mark 3:17» John reports that they tried to stop a man casting out demons in Jesus' name because he was not one of their company,«mt:Mark 9:38» and when a Samaritan village does not receive Jesus«mt:Luke 9:53», James and John ask whether they should call down fire from heaven; he rebukes them.«mt:Luke 9:54»«mt:Luke 9:55» In Mark the two ask for the places at Jesus' right and left in his glory,«mt:Mark 10:37» and are told that they will drink his cup, though those places are not his to give.«mt:Mark 10:39»«mt:Mark 10:40» In Matthew it is their mother who asks.«mt:Matthew 20:20»

## After the resurrection

Luke has Peter and John sent to prepare the Passover,«mt:Luke 22:8» and Acts keeps the pair together. They go up to the temple where a lame man is healed,{P('Acts',3)} are brought before the rulers and elders, who see that they are "unlettered and ordinary men,"{P('Acts',4)} and are sent to Samaria.{P('Acts',8)} John's brother James is put to death by Herod.{P('Acts',12)} Paul names James, Cephas and John as those "who seemed to be pillars" in Jerusalem.{P('Galatians',2)}

## The beloved disciple

[[picture 2]]

## About the sources

The two reference works used here are both Catholic, and they disagree.

The Fourth Gospel never names the son of Zebedee, though it once mentions "the sons of Zebedee."«mt:John 21:2»{ce} It speaks of a disciple whom Jesus loved, who reclines beside him at the last supper,«mt:John 13:23» receives his mother from the cross«mt:John 19:26» and is said to be the witness who "wrote these things."«mt:John 21:24» The Catholic Encyclopedia of 1910 takes this disciple to be John and defends his authorship of all five writings that bear the name.{ce} The later New Catholic Encyclopedia calls the identification of the beloved disciple with the son of Zebedee speculative, resting on later church tradition. It thinks it most unlikely that he wrote Revelation, and more likely that the Gospel grew from a community inspired by a former disciple of John the Baptist.{nce}

## Later tradition

Irenaeus, writing in the second century and drawing on Polycarp, who was said to have known John, reports that he lived at Ephesus until the reign of Trajan.{nce} Tradition places his exile on Patmos under Domitian and his death at Ephesus about the year 100 at a great age.{ce} Tertullian tells that at Rome he was thrown into boiling oil and came out unharmed, a story the New Catholic Encyclopedia judges unhistorical.{nce} Jerome records that in old age he kept repeating, "Little children, love one another."{ce}

In art he is often shown with an eagle, for the soaring opening of the Gospel, or with a chalice. His feast is December 27.{ce}
"""

jeJ=cite('The Jewish Encyclopedia (1906), "Jeroboam" (Emil G. Hirsch)',JE+'8599-jeroboam')
ejJ=cite('Encyclopaedia Judaica (2007), "Jeroboam" (Bustanay Oded and S. David Sperling)',EJ+'jeroboam')
jero=f"""**Jeroboam**, son of Nebat, was the first king of the northern kingdom of Israel after it broke away from the house of David. He reigned twenty-two years,«mt:1 Kings 14:20» approximately 928 to 907 BCE.{ejJ} He is distinct from the later king Jeroboam II.

[[picture 1]]

## Servant and rebel

He was an Ephraimite of Zeredah, the son of a widow named Zeruah, and a servant of Solomon.«mt:1 Kings 11:26» Solomon, seeing how he worked, put him in charge of the forced labour of the house of Joseph.«mt:1 Kings 11:28» On the road from Jerusalem the prophet Ahijah tore a new cloak into twelve pieces and told him to take ten, for Jehovah would give him ten tribes,«mt:1 Kings 11:30»«mt:1 Kings 11:31» with the promise of a lasting house if he kept the commandments as David had.«mt:1 Kings 11:38» Solomon sought to kill him, and he fled to Shishak, king of Egypt.«mt:1 Kings 11:40»

## The kingdom divides

After Solomon's death the assembly asked his son Rehoboam to lighten the yoke.«mt:1 Kings 12:4» Rehoboam answered that he would make it heavier.«mt:1 Kings 12:14» Israel renounced the house of David,«mt:1 Kings 12:16» and made Jeroboam king; only Judah is said to have stayed with David's line.«mt:1 Kings 12:20»

## The golden calves

Jeroboam fortified Shechem and Penuel.«mt:1 Kings 12:25» Fearing that pilgrimage to Jerusalem would draw the people back to Rehoboam,«mt:1 Kings 12:27» he made two golden calves, saying, "Look, your gods, O Israel, who brought you up from the land of Egypt,"«mt:1 Kings 12:28» and set one in Bethel and the other in Dan.«mt:1 Kings 12:29» He appointed priests who were not Levites«mt:1 Kings 12:31» and held a feast in the eighth month, a month "he had devised from his own heart."«mt:1 Kings 12:33»

## Prophets against him

A man of God from Judah cried out against the altar at Bethel, naming a future king Josiah who would defile it. When Jeroboam stretched out his hand to have him seized, the hand dried up, and it was restored at the prophet's prayer.«mt:1 Kings 13:2»«mt:1 Kings 13:4»«mt:1 Kings 13:6» Later, when his son Abijah fell sick, Jeroboam sent his wife in disguise to Ahijah,«mt:1 Kings 14:2» who foretold the child's death and the destruction of the whole house.«mt:1 Kings 14:10»«mt:1 Kings 14:12» Jeroboam's son Nadab reigned two years before Baasha killed him«mt:1 Kings 15:27»«mt:1 Kings 15:28» and then wiped out the house.«mt:1 Kings 15:29» Later kings of Israel were measured by him: Omri«mt:1 Kings 16:26» and Ahaziah«mt:1 Kings 22:52» are each condemned for walking in the way of "Jeroboam son of Nebat."

## War and Egypt

In the fifth year of Jeroboam's reign Shishak invaded. The biblical account is mostly concerned with Judah, but the Egyptian king's list of conquests at Karnak shows that Israel suffered heavily, and excavation has found towns destroyed in the campaign.{ejJ} Jeroboam also fought Rehoboam's son Abijah and was defeated, losing territory to Judah.{jeJ}{ejJ}

## In rabbinic tradition

For the rabbis Jeroboam was the model of one who leads others into sin, and he was counted among those with no share in the world to come.{jeJ} Yet they also said he won the throne by rebuking Solomon, and that pride undid him.{jeJ}{ejJ}

## Critical scholarship

The account in Kings is shaped by the religious outlook of later Judean editors.{jeJ} Calf worship was probably not an invention but the revival of an older Israelite practice at two long-standing holy places, the calf serving as a pedestal for Jehovah or as an image of him; some scholars read the story of the golden calf in Exodus as a polemic against Jeroboam's shrines.{ejJ} The Jewish Encyclopedia adds that the complaint about non-Levite priests reflects a later standard, and that the feast in the eighth month probably followed the later harvest of the north.{jeJ}
"""

jeZ=cite('The Jewish Encyclopedia (1906), "Zebulun" (Emil G. Hirsch)',JE+'15197-zebulun')
ejZ=cite('Encyclopaedia Judaica (2007), "Zebulun" (Yehuda Elitzur)',EJ+'zebulun')
zeb=f"""**Zebulun** is the tenth son of Jacob, the sixth and last borne to him by Leah, and the ancestor of the Israelite tribe that bears his name.{ejZ}

[[picture 1]]

## Birth and name

At his birth Leah says: "God has endowed me with a good endowment; now my husband will honor me, because I have borne him six sons."«mt:Genesis 30:20» Genesis names three sons of Zebulun, Sered, Elon and Jahleel,«mt:Genesis 46:14» who head the tribe's clans.{ejZ}

## The blessings

Jacob's last words place him by the water: "Zebulun shall dwell at the shore of seas; and he shall be a shore for ships, and his flank toward Sidon."«mt:Genesis 49:13» The blessing of Moses pairs him with Issachar, "Rejoice, Zebulun, in your going out," and speaks of the abundance of the seas.«mt:Deuteronomy 33:18»«mt:Deuteronomy 33:19»

## Territory

The tribe received the third lot in the division of the land,«mt:Joshua 19:10» in Galilee, north of Issachar and west and south of Naphtali. The boundary list in Joshua is hard to follow, and the two poems suggest that the tribe also reached the sea. Its land was small but fertile and crossed by important roads between the Jordan and the Mediterranean.{jeZ}

## In war and judgeship

Zebulun did not drive out all the Canaanites, who lived on in its midst as forced labour.{P('Judges',1)} With Naphtali it supplied the army that Barak led down from Mount Tabor,{P('Judges',4)} and the Song of Deborah praises it as "a people who risked their lives to death."{P('Judges',5)} Elon the Zebulunite judged Israel for ten years.«mt:Judges 12:11»

## Later history

The region was annexed by Assyria under Tiglath-pileser in 734–733 BCE.{jeZ} The Encyclopaedia Judaica holds that its people were not wholly uprooted and probably formed part of the nucleus of later Jewish Galilee.{ejZ} The Gospel of Matthew, quoting Isaiah, sees Jesus' move to Capernaum as light coming to "Land of Zebulun and land of Naphtali."{P('Matthew',4)}

## In rabbinic tradition

The sages spoke warmly of Zebulun, partly because important centres of learning after the destruction of the Temple, such as Sepphoris and Bet She'arim, lay in its old territory. Legends of Issachar and Zebulun reflect the support that prosperous Galileans gave to scholars.{ejZ}
"""

nceA=cite('New Catholic Encyclopedia, "Apollos" (R. G. Boucher)',EJ+'apollos')
jeA=cite('The Jewish Encyclopedia (1906), "Apollos" (C. H. Toy and K. Kohler)',JE+'1650-apollos')
apo=f"""**Apollos** was a Jewish Christian teacher from Alexandria who worked in Ephesus and Corinth in the time of Paul. He is known from Acts and from Paul's letters. His name is a short form of Apollonius.{nceA}

[[picture 1]]

## In Ephesus

Acts introduces him as "an eloquent man," powerful in the Scriptures, who spoke with fervour and taught accurately about Jesus, though he knew only the baptism of John. When Priscilla and Aquila heard him in the synagogue, they took him aside and explained the way of God to him more accurately.{P('Acts',18)}

## In Corinth

With a letter of welcome from the believers he crossed to Achaia, where he was of great help and publicly argued from the Scriptures that the Christ was Jesus.{P('Acts',18)} Corinth is named as the city.{P('Acts',19)}

## "I am of Apollos"

Factions formed in the Corinthian church, some saying "I am of Paul," others "I of Apollos" or "I of Cephas."{P('1 Corinthians',1)} Paul refuses the rivalry: "What then is Apollos? And what is Paul? Servants through whom you believed." And: "I planted, Apollos watered, but God kept making it grow."{P('1 Corinthians',3)} He asks that none be puffed up for one against the other,{P('1 Corinthians',4)} and later reports that he strongly urged Apollos to visit Corinth again, but that Apollos was not willing to come at that time.{P('1 Corinthians',16)}

## Last mention

The letter to Titus asks that Zenas the lawyer and Apollos be sent on their way lacking nothing.{P('Titus',3)} A later Greek tradition makes him bishop of Caesarea.{nceA}

## Questions scholars raise

Since Luther many have proposed Apollos as the author of the letter to the Hebrews.{jeA}{nceA} The Jewish Encyclopedia suggests that his Alexandrian learning gave his preaching a character quite different from Paul's, which would explain its appeal in Corinth, and that he may have helped bring Alexandrian ideas of the divine Word into Christian belief; both are inferences, and it calls his relation to the school of Philo a matter of conjecture.{jeA} The New Catholic Encyclopedia suggests that he may have been a travelling lecturer or professional speaker.{nceA}
"""

jeP=cite('The Jewish Encyclopedia (1906), "Pharaoh" (E. G. Hirsch and L. H. Gray)',JE+'12086-pharaoh')
ejP=cite('Encyclopaedia Judaica (2007), "Pharaoh"',EJ+'pharaoh')
pha=f"""**The Pharaoh of Joseph** is the unnamed king of Egypt in Genesis who raises Joseph from prison to govern the country and later welcomes his family. "Pharaoh" is a title, not a name: it comes from an Egyptian phrase meaning "great house," first used of the palace and only later of the king.{ejP}{jeP}

[[picture 1]]

## The dreams

Pharaoh dreams that he is standing by the Nile.«mt:Genesis 41:1» None of Egypt's diviner-priests and wise men can interpret his dreams,«mt:Genesis 41:8» and Joseph is hurried from the pit to stand before him.«mt:Genesis 41:14» Joseph answers, "Not I — God will answer for Pharaoh's peace."«mt:Genesis 41:16»

## Joseph raised up

[[picture 2]]

Pharaoh asks, "Can we find one like this — a man in whom is the spirit of God?"«mt:Genesis 41:38» He sets Joseph over all Egypt, second only to the throne,«mt:Genesis 41:40» gives him his signet ring, fine linen and a gold collar,«mt:Genesis 41:42» renames him Zaphenath-paneah and gives him Asenath, daughter of the priest of On, as his wife.«mt:Genesis 41:45»

## Welcome to Jacob's family

Hearing that Joseph's brothers have come, Pharaoh invites the whole household and sends wagons for them.«mt:Genesis 45:18»«mt:Genesis 45:19» He lets them settle in the best of the land, in Goshen.«mt:Genesis 47:6» Jacob is brought before him and blesses him, both on arriving and on leaving.«mt:Genesis 47:7»«mt:Genesis 47:10» In the famine Joseph buys the land of Egypt for the crown,«mt:Genesis 47:20» and when Jacob dies Pharaoh gives Joseph leave to bury him in Canaan.«mt:Genesis 50:6»

Acts recalls that God gave Joseph favour and wisdom before Pharaoh.«mt:Acts 7:10»

## Which king?

Genesis gives too little to identify him. The Jewish Encyclopedia thought he was perhaps one of the Hyksos, or "foreign," dynasty, and found the old view that he was Apophis II quite improbable.{jeP} It observed that the title Pharaoh, the word used for the Nile and the Egyptian personal names in the story point to a late date for the narrative or its editing, the names being of forms common only after the twenty-fifth dynasty. No certain record of such a seven-year famine exists, though a very late inscription at the Nile cataracts speaks of one under an early king. On the other side it noted that Egyptian sources attest a Semite in high office and foreign herdsmen admitted to graze in Goshen.{jeP}

## In rabbinic tradition

Although in Genesis this king is generous, rabbinic literature, coloured by the sufferings of Jews in Roman Egypt, treats him with disdain and counts him among the wicked. Some even identified him with the Pharaoh of the oppression: the king of Exodus was not new, only his decrees, and he chose to forget Joseph.{ejP}
"""

pub([("john","John (son of Zebedee)","Fisherman, apostle and one of the three",john,[("El Greco Saint John the Evangelist chalice","El Greco painted John holding a chalice, one of his emblems."),("Leonardo Last Supper","Leonardo da Vinci's Last Supper.")]),
("jero","Jeroboam I","First king of the northern kingdom of Israel",jero,[("Fragonard Jeroboam sacrificing to the idols","Fragonard's painting of Jeroboam sacrificing to the idols.")]),
("zeb","Zebulun (son of Jacob)","The son of Leah and his tribe",zeb,[("Chagall Zebulun window","Marc Chagall's stained-glass window for the tribe of Zebulun.")]),
("apo","Apollos","The eloquent teacher from Alexandria",apo,[("P46 papyrus Pauline epistles","An ancient papyrus manuscript with text from Paul's letters.")]),
("pha","Pharaoh of Joseph","The king who set Joseph over Egypt",pha,[("Joseph interprets Pharaoh's dream painting","Joseph before Pharaoh, interpreting his dreams."),("Tissot Joseph dwelleth in Egypt","James Tissot's picture of Joseph in Egypt.")])])
