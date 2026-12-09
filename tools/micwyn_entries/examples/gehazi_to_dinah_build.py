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

ejG=cite('Encyclopaedia Judaica (2007), "Gehazi" (Isaac Avishur)',EJ+'gehazi')
ejGa=cite('Encyclopaedia Judaica (2007), "Gehazi," section "In the Aggadah"',EJ+'gehazi')
ejO=cite('Encyclopaedia Judaica (2007), "Omri" (Bustanay Oded)',EJ+'omri')
ejAg=cite('Encyclopaedia Judaica (2007), "Agag" (Hanna Weiner)',EJ+'agag')
ejAa=cite('Encyclopaedia Judaica (2007), "Agag," section "In the Aggadah"',EJ+'agag')
jeAg=cite('The Jewish Encyclopedia (1906), "Agag," section "Biblical Data" (J. Frederic McCurdy)',JE+'886-agag')
ncN=cite('New Catholic Encyclopedia, "Nathan" (F. Buck)',EJ+'nathan-0')
ejDi=cite('Encyclopaedia Judaica (2007), "Dinah" (Jacob S. Levinger and S. David Sperling)',EJ+'dinah')
ejDa=cite('Encyclopaedia Judaica (2007), "Dinah," section "In the Aggadah"',EJ+'dinah')

geh=f"""**Gehazi** was the attendant of the prophet Elisha. He took gifts from the Aramean commander Naaman by deceit and was struck with Naaman's disease.«mt:2 Kings 4:12»«mt:2 Kings 5:20»«mt:2 Kings 5:27»

[[picture 1]]

## The woman of Shunem

Elisha sent Gehazi to call a woman of Shunem who had provided for him,«mt:2 Kings 4:8» and it was Gehazi who pointed out what she lacked: "she has no son, and her husband is old."«mt:2 Kings 4:12»«mt:2 Kings 4:14» When she later came to Elisha in bitter distress and took hold of his feet, Gehazi moved to thrust her away, and was told to let her alone.«mt:2 Kings 4:27» Sent ahead with the prophet's staff, he laid it on the face of her dead boy, without result.«mt:2 Kings 4:29»«mt:2 Kings 4:31»

## Naaman's silver

Elisha refused any present from the healed Naaman.«mt:2 Kings 5:16» Gehazi resolved to get something for himself, ran after him and said that his master now wanted silver and garments for two young prophets who had just arrived. Naaman pressed two talents on him.«mt:2 Kings 5:20»«mt:2 Kings 5:22»«mt:2 Kings 5:23» Gehazi stored them away and told Elisha that he had gone nowhere. The prophet answered that the disease of Naaman would cling to him and his descendants forever, and he left "white as snow."«mt:2 Kings 5:24»«mt:2 Kings 5:25»«mt:2 Kings 5:27»

## Before the king

In a later chapter Gehazi is telling the king of Israel about Elisha's great deeds when the woman whose son Elisha had revived arrives to plead for her house and field.«mt:2 Kings 8:4»«mt:2 Kings 8:5»

## In critical study

Isaac Avishur argues that the stories about Gehazi are probably not in order of time, since he would hardly have stood before the king after being struck with the disease, and that they reflect two separate traditions. The Hebrew term for the affliction, he adds, does not mean true leprosy.{ejG}

## In Jewish tradition

The rabbis said that on the way with the staff he mockingly asked those he met whether it could revive the dead, and counted him among the four commoners with no share in the world to come. Yet they also faulted Elisha for pushing him away too harshly.{ejGa}
"""

omr=f"""**Omri** was a king of Israel, the founder of Samaria as its capital and father of King Ahab.«mt:1 Kings 16:24»«mt:1 Kings 16:28» The Encyclopaedia Judaica dates his reign to about 882–871 BC.{ejO}

[[picture 1]]

## Rise to power

Omri was commander of the army, in camp, when news came that Zimri had conspired against the king and struck him down. All Israel made Omri king that same day.«mt:1 Kings 16:16» Omri besieged Tirzah, and Zimri died in the burning palace.«mt:1 Kings 16:17»«mt:1 Kings 16:18» The people then split, half following Tibni son of Ginath; Omri's side prevailed, and Tibni died.«mt:1 Kings 16:21»«mt:1 Kings 16:22»

## Samaria

After six years at Tirzah, Omri bought a hill from Shemer for two talents of silver, built a city on it and called it Samaria after its owner.«mt:1 Kings 16:23»«mt:1 Kings 16:24» It remained the capital as long as the northern kingdom lasted.{ejO}

## The biblical verdict

The book of Kings says that Omri did evil, worse than all who were before him, and followed the way of Jeroboam. For the rest of his acts and his might it refers the reader to the book of the acts of the days of the kings of Israel.«mt:1 Kings 16:25»«mt:1 Kings 16:26»«mt:1 Kings 16:27»

## In history

Bustanay Oded writes that Omri brought stability after a long period of turmoil and founded a dynasty that lasted nearly fifty years. The stele of Mesha, king of Moab, relates that Omri gained possession of Madaba. His house made peace with Judah and allied itself with Sidon through Ahab's marriage to Jezebel, which brought prosperity and also the worship of the Tyrian Baal. Assyrian documents went on using his name for Israel's kingdom or kings even after his dynasty had ended.{ejO}
"""

aga=f"""**Agag** was a king of Amalek, captured by Saul and killed by the prophet Samuel.«mt:1 Samuel 15:8»«mt:1 Samuel 15:33»

[[picture 1]]

## In Balaam's oracle

The name first appears when Balaam says of Israel, "His king shall be higher than Agag."«mt:Numbers 24:7» The use of the name there makes it likely, in J. Frederic McCurdy's view, that Agag was a standing title of the kings of Amalek.{jeAg}

## Captured and spared

Samuel delivered to Saul a command to destroy Amalek and all it had, sparing nothing.«mt:1 Samuel 15:2»«mt:1 Samuel 15:3» Saul took Agag alive, and he and the people spared him along with the best of the animals.«mt:1 Samuel 15:8»«mt:1 Samuel 15:9» This disobedience brought on the final break between Samuel and Saul.{ejAg}

## Death at Gilgal

Agag was brought to Samuel in fetters, saying, "Surely the bitterness of death has turned aside." Samuel answered that as Agag's sword had made women childless, so his mother would be childless, and cut him down before Jehovah at Gilgal.«mt:1 Samuel 15:32»«mt:1 Samuel 15:33»

## Haman the Agagite

The book of Esther calls Haman, the enemy of the Jews in Persia, an Agagite, which connects him with the Amalekites.{ejAg} Jewish tradition made him Agag's descendant, saying that had Saul killed the king at once, Agag would not have lived long enough to become Haman's ancestor.{ejAa}
"""

Mt1=P('Matthew',1)
nat=f"""**Nathan** was a son of King David, born in Jerusalem. He is a different person from Nathan the prophet.«mt:2 Samuel 5:14»{ncN}

## David's son

Nathan is named among the sons born to David after he came from Hebron to Jerusalem, third in the list, just before Solomon.«mt:2 Samuel 5:13»«mt:2 Samuel 5:14»

## In Luke's genealogy

The Gospel of Luke traces the ancestry of Jesus back to David through Nathan.«mt:Luke 3:31»{ncN} The Gospel of Matthew traces it through Solomon.{Mt1}{ncN}

## A family of Nathan

The book of Zechariah mentions a family of Nathan; the New Catholic Encyclopedia judges that this son of David was probably its ancestor.{ncN}

## The name

Nathan is a shortened form of a longer name that includes a word for God, meaning "God has given."{ncN}

## About the sources

The reference work cited here is Catholic.
"""

din=f"""**Dinah** was the daughter of Jacob and Leah. Genesis tells how she was violated by Shechem, a local prince, and how her brothers Simeon and Levi took violent revenge.«mt:Genesis 30:21»«mt:Genesis 34:2»«mt:Genesis 34:25»

[[picture 1]]

## At Shechem

Dinah "went out to see the daughters of the land." Shechem son of Hamor the Hivite saw her, took her and violated her.«mt:Genesis 34:1»«mt:Genesis 34:2» He then loved her and asked his father to get her for him as a wife, and Hamor came to Jacob to propose the marriage.«mt:Genesis 34:3»«mt:Genesis 34:4»«mt:Genesis 34:8»

## The revenge

Jacob's sons answered with deceit: they would consent only if every male of the city were circumcised, and the men agreed.«mt:Genesis 34:13»«mt:Genesis 34:15»«mt:Genesis 34:24» On the third day, while they were in pain, Simeon and Levi killed every male, including Hamor and Shechem, and took Dinah out of Shechem's house.«mt:Genesis 34:25»«mt:Genesis 34:26» The sons of Jacob plundered the city and carried off its women and children.«mt:Genesis 34:27»«mt:Genesis 34:29»

## Two judgments

Jacob reproached Simeon and Levi for endangering his household; they replied, "Should he treat our sister like a prostitute?"«mt:Genesis 34:30»«mt:Genesis 34:31» In his last words Jacob cursed their anger and said that they would be scattered in Israel.«mt:Genesis 49:5»«mt:Genesis 49:7»{ejDi} Dinah is later listed among the family of Jacob that went to Egypt.«mt:Genesis 46:15»{ejDi}

## In scholarship

Some scholars who find history behind the story read it as explaining why Simeon and Levi are missing from the roll of tribes in the Song of Deborah. Others read it as being about marriage inside and outside the group, or as a veiled argument from after the exile against conversion. Whether it describes rape has also been debated, a question complicated by the lack of a single word for rape in biblical Hebrew.{ejDi}

## In Jewish tradition

Some rabbis laid part of the blame on Jacob and Leah; another view held that Dinah never left her tent willingly but was drawn out by a trick. One tradition made Asenath, the wife of Joseph, her daughter.{ejDa}
"""

pub([("gehazi","Gehazi","The attendant of the prophet Elisha",geh,[("Elisha refusing the gifts of Naaman painting","Elisha refuses Naaman's gifts, which Gehazi then pursued.")]),
("omri","Omri","The king of Israel who built Samaria",omr,[("Samaria Sebaste ancient ruins photograph","Remains at Samaria, the city Omri founded.")]),
("agag","Agag","The king of Amalek whom Saul spared",aga,[("Saul spares Agag painting","Agag, the captive king.")]),
("nathanson","Nathan (son of David)","A son of David born in Jerusalem",nat,[]),
("dinah","Dinah","The daughter of Jacob and Leah",din,[("James Tissot Dinah","Dinah, daughter of Jacob and Leah.")])])
