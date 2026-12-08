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

E1=P("Ezekiel",1)
ejE=cite('Encyclopaedia Judaica (2007), "Ezekiel"',EJ+'ezekiel')
eze=f"""**Ezekiel** was a prophet, the son of Buzi, who was active among the Judean exiles in Babylonia. The book that bears his name records his visions and oracles.{E1}{ejE}

[[picture 1]]

## The call

In the fifth year of King Jehoiachin's exile, by the river Chebar in the land of the Chaldeans, the heavens were opened and he saw visions of God.{E1} The Chebar was a large canal that left the Euphrates near Babylon and passed through Nippur; the call is dated to 593 BCE, seven years before the final fall of Jerusalem.{ejE} Addressed as "son of man," he was sent to a rebellious people, given a scroll to eat that was sweet as honey, and made "a watchman for the house of Israel."«mt:Ezekiel 2:3»«mt:Ezekiel 3:2»«mt:Ezekiel 3:3»«mt:Ezekiel 3:17»

## Before the fall of Jerusalem

Elders of Judah sat before him in his house.«mt:Ezekiel 8:1» Most of the first twenty-four chapters announce the doom of Judah and Jerusalem, often through acted signs.{ejE} He was told that his wife would be taken from him and that he was not to mourn; she died that evening.«mt:Ezekiel 24:16»«mt:Ezekiel 24:17»«mt:Ezekiel 24:18» He also taught that "a son shall not bear the father's iniquity."«mt:Ezekiel 18:20»

## Restoration

After oracles against foreign nations, the book turns to hope.{ejE} God will himself shepherd his sheep«mt:Ezekiel 34:15» and give the people a new heart and a new spirit.«mt:Ezekiel 36:26» In a vision he is set down in a valley full of bones, which receive breath and stand up as a great army; the bones are "the whole house of Israel."«mt:Ezekiel 37:1»«mt:Ezekiel 37:10»«mt:Ezekiel 37:11» The book closes with a vision of a future temple and a city named "Jehovah is there."«mt:Ezekiel 40:2»«mt:Ezekiel 48:35»

[[picture 2]]

## Later influence

His first vision, of the divine chariot, became a foundation of Jewish mysticism, and rabbis restricted its study. Because some of his laws for the temple seem to contradict those of the Pentateuch, the book was very nearly left out of the canon. A tradition places his tomb at a village south of Hilla in central Iraq, long a place of pilgrimage.{ejE}
"""
ejG=cite('Encyclopaedia Judaica (2007), "Gilgal" (M. Avi-Yonah)',EJ+'gilgal')
gil=f"""**Gilgal** was where the Israelites camped after they crossed the Jordan, on the eastern edge of Jericho, and for long afterwards a sacred site.«mt:Joshua 4:19» The name points to a circle of large stones, and several places were called by it.{ejG}

[[picture 1]]

## Joshua's camp

There Joshua set up twelve stones taken from the Jordan.«mt:Joshua 4:20» The men born in the wilderness were circumcised,«mt:Joshua 5:5» and Jehovah said, "Today I have rolled away the reproach of Egypt from off you," from which the text explains the name.«mt:Joshua 5:2»«mt:Joshua 5:9» The Passover was kept there, and when the people ate the produce of the land the manna ceased.«mt:Joshua 5:10»«mt:Joshua 5:11»«mt:Joshua 5:12» Men from Gibeon came to the camp at Gilgal to seek a treaty.«mt:Joshua 9:3»«mt:Joshua 9:6»

## Samuel and Saul

Samuel judged Israel there on his yearly circuit,«mt:1 Samuel 7:16» and there the people made Saul king.«mt:1 Samuel 11:15» It was also at Gilgal that Saul, when Samuel had not come and the people were scattering, offered the burnt offering himself.«mt:1 Samuel 13:8»«mt:1 Samuel 13:9»

[[picture 2]]

## Later

The prophets Hosea and Amos denounced the worship carried on at Gilgal.{ejG}

## Location and other Gilgals

Eusebius placed it east of Jericho, and the Madaba mosaic map shows a church there containing the stones; Khirbet el-Mafjar and Khirbet el-Athala have been suggested as the site. Other places of the name appear in the Bible, among them one linked with Elijah and Elisha,«mt:2 Kings 2:1» which some scholars identify with the first and others place north of Ramallah.{ejG}
"""
ejT=cite('Encyclopaedia Judaica (2007), "Tamar" (H. L. Ginsberg and others)',EJ+'tamar-0')
ejT2=cite('Encyclopaedia Judaica (2007), "Tamar"',EJ+'tamar-0')
tam=f"""**Tamar** was the daughter-in-law of Judah, son of Jacob, and by him the mother of the twins Perez and Zerah.«mt:Genesis 38:6»«mt:Genesis 38:29»«mt:Genesis 38:30» The name means "date palm."{ejT2}

[[picture 1]]

## Twice widowed

Judah took her as wife for his firstborn, Er, who died. Er's brother Onan was told to raise up offspring for him, avoided doing so, and died as well.«mt:Genesis 38:6»«mt:Genesis 38:7»«mt:Genesis 38:8»«mt:Genesis 38:9»«mt:Genesis 38:10» Judah, fearing for his third son Shelah, sent her to wait in her father's house.«mt:Genesis 38:11»

## The pledge

When Shelah had grown and she had not been given to him, she put off her widow's clothes, veiled herself and sat on the road to Timnah. Judah took her for a prostitute and left with her, as pledge for a young goat, his seal, cord and staff.«mt:Genesis 38:14»«mt:Genesis 38:15»«mt:Genesis 38:17»«mt:Genesis 38:18»

## Vindication

Told three months later that she was pregnant, Judah ordered her to be burned. She sent him the pledges, and he admitted, "She is more righteous than I."«mt:Genesis 38:24»«mt:Genesis 38:25»«mt:Genesis 38:26» According to the Book of Ruth, King David descended from her son Perez.{ejT}

[[picture 2]]

## In Jewish tradition

The rabbis praise her modesty, and her readiness to die rather than shame Judah in public. Some made her a daughter of Shem and a prophet who knew she was to be the ancestor of David and of the Messiah.{ejT2}

## Others of the name

King David had a daughter Tamar, the sister of Absalom, who was violated by her half-brother Amnon; Absalom also had a daughter of the name.{ejT2}
"""
nceS=cite('Encyclopaedia Judaica (2007), "Samson" (M. J. Siff and others)',EJ+'samson-0')
sam=f"""**Samson** was a judge of Israel, of the tribe of Dan, famous for his great strength and his single-handed struggle with the Philistines.«mt:Judges 13:2»«mt:Judges 15:20» His story is told in Judges 13 to 16.{nceS}

[[picture 1]]

## Birth

An angel told the barren wife of Manoah of Zorah that she would bear a son who was to be "a Nazirite of God from the womb," never touched by a razor, and who would begin to save Israel from the Philistines.«mt:Judges 13:2»«mt:Judges 13:3»«mt:Judges 13:5»

## Exploits

On the way to Timnah«mt:Judges 14:5» he tore apart a young lion with nothing in his hand,«mt:Judges 14:6» and later set a riddle: "Out of the eater came something to eat, and out of the strong came something sweet."«mt:Judges 14:14» With the fresh jawbone of a donkey he struck down a thousand men.«mt:Judges 15:15»

[[picture 2]]

## Delilah and death

The Philistine lords paid Delilah, a woman he loved, to learn the secret of his strength. When he told her about his uncut hair, she had his head shaved; he was blinded, taken to Gaza and set to grind in prison.«mt:Judges 16:4»«mt:Judges 16:5»«mt:Judges 16:17»«mt:Judges 16:19»«mt:Judges 16:21» At the last he prayed for strength, pushed apart the two middle pillars of a house full of Philistines, and died with them. He had judged Israel twenty years.«mt:Judges 16:28»«mt:Judges 16:29»«mt:Judges 16:30»«mt:Judges 16:31» The letter to the Hebrews names him with Gideon, Barak, Jephthah, David and Samuel.«mt:Hebrews 11:32»

## Interpretation

His name contains the Hebrew word for sun, which has inspired theories that the stories are myth. The Encyclopaedia Judaica allows that some elements may come from heroic myths but judges that they are overwhelmingly folk tales of a superhuman hero's daring against a foreign oppressor. It also notes that unlike the other judges he never leads an army, and is said only to "begin" to save Israel.{nceS}
"""
jeA=cite('The Jewish Encyclopedia (1906), "Ai" (W. M. Muller)',JE+'1010-ai')
bp=cite('BiblePlaces.com, "Ai - Et-Tell"','https://www.bibleplaces.com/ettell/')
ai_=cite('Rabbi Daniel Rowe, "Fact Checking the Bible: The Lost City of Ai," Aish.com (2026)','https://aish.com/fact-checking-the-bible-the-lost-city-of-ai/')
ai=f"""**Ai** was a town in the hill country of Canaan, east of Bethel, whose capture is told in the Book of Joshua. The name probably means "the ruin."«mt:Genesis 12:8»«mt:Joshua 7:2»{jeA}

[[picture 1]]

## Abraham

Abram pitched his tent with Bethel to the west and Ai to the east, and built an altar there; he later returned to the place.«mt:Genesis 12:8»«mt:Genesis 13:3»

## Joshua

A first attack by about three thousand men failed, and some thirty-six were killed.«mt:Joshua 7:4»«mt:Joshua 7:5» In the second, an ambush entered the city when Joshua stretched out his javelin, and set it on fire.«mt:Joshua 8:18»«mt:Joshua 8:19» Twelve thousand people of Ai fell, and Joshua made the city "a mound forever," raising a heap of stones over its king.«mt:Joshua 8:25»«mt:Joshua 8:28»«mt:Joshua 8:29»

A town of the name, or one like it, appears again later: men of Bethel and Ai are listed among those who returned from the exile.{jeA}

[[picture 2]]

## The search for the site

Ai is usually identified with et-Tell, a large mound about a mile east of the village of Beitin.{ai_} Excavations showed that it was inhabited from about 3000 to 2400 BCE and again after 1200 BCE, and was empty in between, when the conquest would have to fall.{bp} Some scholars concluded that the story had been told to explain an ancient ruin; W. F. Albright suggested that the battle was really fought at Bethel.{ai_}

Another candidate is Khirbet el-Maqatir, a small fortified site about a kilometre west of et-Tell, excavated from 1995. Its excavators argue that its gate, signs of burning and pottery fit the account; critics dispute the dating and what the supposed gate was. Others have reported evidence from the period in new digging at et-Tell itself. The question is still debated.{ai_}
"""
pub([
("eze","Ezekiel (prophet)","Prophet among the exiles in Babylonia",eze,[("Prophet Ezekiel icon","The prophet Ezekiel."),("Vision of the valley of dry bones painting","The valley of dry bones.")]),
("gil","Gilgal","Israel's camp after crossing the Jordan",gil,[("Twelve stones from Jordan Joshua","The twelve stones set up after crossing the Jordan."),("Madaba map Jericho","The Madaba mosaic map near Jericho.")]),
("tam","Tamar (daughter-in-law of Judah)","Mother of Perez and Zerah",tam,[("Judah and Tamar painting","Judah and Tamar."),("Tamar pledge seal staff painting","Tamar with Judah's pledge.")]),
("sam","Samson","Judge of Israel and foe of the Philistines",sam,[("Samson and the lion painting","Samson and the lion."),("Samson destroys the temple Dore","Samson brings down the house of the Philistines.")]),
("ai","Ai (Canaanite city)","Town east of Bethel taken by Joshua",ai,[("Et-Tell Ai archaeological site","The mound of et-Tell."),("Joshua burns Ai Dore","The taking of Ai.")]),
])
