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

def isb(w,t,who): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'" ('+who+')','https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iG=isb('G/gad-(2)','Gad (2)','Ella Davis Isaacs'); iH=isb('H/habakkuk','Habakkuk','F. C. Eiselen'); iD=isb('D/daniel','Daniel','R. Dick Wilson'); iT=isb('T/thessalonica','Thessalonica','M. N. Tod'); iN=isb('N/nahash','Nahash','W. W. Davies')
jH=ej('habakkuk','Habakkuk','Y. M. Grintz, D. Briskin-Nadiv and S. D. Sperling'); jHA=ej('habakkuk','Habakkuk: In the Arts'); jD=ej('daniel','Daniel','H. L. Ginsberg'); jDA=ej('daniel','Daniel: In the Aggadah'); jN=ej('nahash','Nahash')
H1=P("Habakkuk",1); H2=P("Habakkuk",2); H3=P("Habakkuk",3); D1=P("Daniel",1)

gad=f"""**Gad** the prophet, also called David's seer, was a bearer of Jehovah's word to King David.«mt:1 Samuel 22:5»«mt:2 Samuel 24:11»

[[picture 1]]

## In the years of flight

While David was a fugitive from Saul, Gad told him not to stay in the stronghold but to go into the land of Judah, and David went.«mt:1 Samuel 22:5»{iG}

## The three choices

After David had numbered the people, Gad brought him a choice of three punishments: famine, flight before enemies or pestilence. David chose to fall into the hand of Jehovah rather than that of man, and a pestilence followed.«mt:2 Samuel 24:12»«mt:2 Samuel 24:13»«mt:2 Samuel 24:14»«mt:2 Samuel 24:15»{iG}

## The altar

Gad then told David to raise an altar to Jehovah on the threshing floor of Araunah the Jebusite, and David went up as he said.«mt:2 Samuel 24:18»«mt:2 Samuel 24:19»

## In Chronicles

The books of Chronicles also credit him with a share in arranging the Levitical music and with a written account of part of David's reign; no writing of his is known to survive.{iG}
"""

hab=f"""**Habakkuk** was a Hebrew prophet, author by its heading of the book that bears his name.«src:Habakkuk 1, Mister Translation|https://mistertranslation.com/habakkuk-1.html»

[[picture 1]]

## The man

F. C. Eiselen writes that practically nothing is known of him, and that the legends that grew up about him have little or no historical value.{iH} One makes him the son of the Shunammite woman; in the story of Bel and the Dragon an angel carries him to Babylon to feed Daniel in the lions' den.{iH}

## The book

It opens with a complaint: "How long, Jehovah, must I cry for help and you do not hear?"{H1} The answer is that God is raising up the Chaldeans. The prophet takes his stand on the rampart to await a further reply, and is told to write the vision plainly. The reply includes the words "the righteous will live by his faithfulness."{H1}{H2} The third chapter is a prayer.{H3}

## Date and unity

Opinions differ. Eiselen dates the prophet's activity to shortly before 600 BC on the interpretation he prefers.{iH} The Encyclopaedia Judaica reports that critical scholars place him in the time of Jehoiakim, some earlier, at the end of Josiah's reign, and that most scholars hold the third chapter not to have been part of the original book.{jH} Eiselen held that it can be neither proved nor disproved that the prayer is his.{iH}

## Later use

Rabbi Simlai taught that Habakkuk summed up all the commandments in the one principle that the righteous live by faith; Paul quotes the same words.{jH} Donatello's statue known as Lo Zuccone represents him.{jHA}
"""

dan=f"""**Daniel** was a young man of Judah taken to Babylon, where he became an interpreter of dreams and a high official; he is the central figure of the book of Daniel, and R. Dick Wilson takes him to be its author as well.{D1}{iD}

[[picture 1]]

## At the court

In the third year of Jehoiakim, Nebuchadnezzar besieged Jerusalem. Daniel was among the youths of royal and noble family chosen to be trained for the king's service, and was given the name Belteshazzar. He resolved not to defile himself with the king's food and wine. God gave him understanding in visions and dreams.{D1} He later told Nebuchadnezzar both a dream, of a great image broken by a stone, and its meaning.{iD}

## Rise and danger

Nebuchadnezzar made him ruler over the province of Babylon and chief over its wise men.«mt:Daniel 2:48» Belshazzar proclaimed him third in the kingdom.«mt:Daniel 5:29» Under Darius the Mede he was thrown into a den of lions, and came out unharmed, saying that God had sent his angel and shut the lions' mouths.«mt:Daniel 6:16»«mt:Daniel 6:22»«mt:Daniel 6:23»{iD}

## Other Daniels

Ezekiel names a Daniel beside Noah and Job as a model of righteousness, and speaks of his wisdom.«mt:Ezekiel 14:14»«mt:Ezekiel 28:3» H. L. Ginsberg treats this as a different figure, a saint of great antiquity, and compares the Daniel of an epic found at Ugarit.{jD}

## Prophet or not

Josephus and Christian sources count him among the prophets, while the Talmud denies that he was one.{jDA}
"""

the=f"""**Thessalonica**, later Salonica or Saloniki, is a port city of Macedonia at the head of the Thermaic Gulf, and was the seat of one of the early Christian congregations.{iT}

[[picture 1]]

## The city

It is usually held that about 315 BC the Macedonian king Cassander enlarged the older town of Therma and renamed it after his wife, a daughter of Philip II, though it may instead have been a new foundation beside Therma. Under Rome it was the seat of the governor of Macedonia, and it was a principal station on the Via Egnatia, the highway from the Adriatic to the Hellespont.{iT}

## Paul's visit

Paul and Silas came there by way of Amphipolis and Apollonia. For three sabbaths Paul reasoned in the synagogue, and some Jews, many Greek worshipers and not a few leading women were persuaded.«mt:Acts 17:1»«mt:Acts 17:2»«mt:Acts 17:4» Opponents raised an uproar, dragged Jason and others before the city magistrates, the politarchs, and charged that they proclaimed another king, Jesus. The magistrates released them on security, and Paul and Silas left by night for Beroea.«mt:Acts 17:5»«mt:Acts 17:6»«mt:Acts 17:7»«mt:Acts 17:9»«mt:Acts 17:10»

## The politarchs

M. N. Tod notes that the title is not found in Greek literature but is confirmed by inscriptions from the city and its neighborhood.{iT}

## The congregation

To judge from Paul's two letters to it, which Tod counts as the earliest of his letters, the church was made up of Gentiles rather than Jews.{iT}
"""

nah=f"""**Nahash** was a king of the Ammonites in the time of Saul.«mt:1 Samuel 11:1»«mt:1 Samuel 12:12»

## Jabesh-gilead

He encamped against Jabesh-gilead, whose men offered to serve him under a covenant. He would agree only on condition of gouging out every right eye, as a reproach on all Israel. The elders asked for seven days to seek help. Saul came with the people in three companies and scattered the Ammonites.«mt:1 Samuel 11:1»«mt:1 Samuel 11:2»«mt:1 Samuel 11:3»«mt:1 Samuel 11:11» A later speech says that it was the threat from Nahash that led the people to ask for a king.«mt:1 Samuel 12:12»

## David

At the death of the king of Ammon, David sought to show kindness to his son Hanun, because Nahash had shown kindness to him; Hanun's princes took the envoys for spies.«mt:2 Samuel 10:1»«mt:2 Samuel 10:2»«mt:2 Samuel 10:3» A Shobi son of Nahash, from Rabbah of the Ammonites, later met David at Mahanaim.«mt:2 Samuel 17:27»{iN}

## One king or two

Josephus says that Nahash was killed in Saul's victory. W. W. Davies observes that this cannot be so if Hanun's father is the same man, though Hanun's father may have been a son or grandson of the first; commentators do not agree.{iN} The Encyclopaedia Judaica takes them to be one king with a long reign.{jN}

## Abigail's father

Abigail, sister of Zeruiah, is called a daughter of Nahash.«mt:2 Samuel 17:25» Davies considers the text hopelessly corrupt.{iN} The Encyclopaedia Judaica says that this Nahash might be the Ammonite king, but also reports the suggestion that the name is an intrusion and that "daughter of Jesse" should be read, with the Septuagint.{jN}
"""

pub([("gad","Gad the prophet","David's seer",gad,[("Prophet Gad before King David painting","The prophet Gad before David.")]),
("habakkuk","Habakkuk","The prophet who questioned God",hab,[("Donatello Habakkuk Zuccone statue","Donatello's statue of the prophet, called Lo Zuccone.")]),
("daniel","Daniel (Belteshazzar)","A Judean at the court of Babylon",dan,[("Briton Riviere Daniel's answer to the king","Daniel among the lions.")]),
("thessalonica","Thessalonica","The chief city of Roman Macedonia",the,[("Thessaloniki Roman forum ancient agora ruins","Remains of the Roman forum at Thessalonica.")]),
("nahash","Nahash the Ammonite","The king who besieged Jabesh-gilead",nah,[])])
