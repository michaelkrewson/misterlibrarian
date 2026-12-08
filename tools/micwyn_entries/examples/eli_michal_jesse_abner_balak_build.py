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

ejE=cite('Encyclopaedia Judaica (2007), "Eli"',EJ+'eli')
jeE=cite('The Jewish Encyclopedia (1906), "Eli" (E. G. Hirsch and E. König)',JE+'5572-eli')
eli=f"""**Eli** was the priest of Jehovah's sanctuary at Shiloh in the time of the judges, the guardian of the boy Samuel, and a judge of Israel for forty years.«mt:1 Samuel 4:18»{ejE}

[[picture 1]]

## Hannah's prayer

Eli watches Hannah praying silently at the sanctuary, takes her for drunk and rebukes her. When she explains, he sends her away in peace with the wish that God grant her request.{P('1 Samuel',1)} After Samuel's birth she brings the boy to serve under him, and Eli blesses the parents with the hope of more children.«mt:1 Samuel 2:20»

## His sons

Eli's sons Hophni and Phinehas were "sons of worthlessness" who did not know Jehovah.«mt:1 Samuel 2:12» They treated the offering with contempt,«mt:1 Samuel 2:17» and lay with the women who served at the tent of meeting. Their old father remonstrated with them, but they would not listen.«mt:1 Samuel 2:22»«mt:1 Samuel 2:25» A man of God accused Eli of honouring his sons above God,«mt:1 Samuel 2:29» and foretold that both would die on one day.«mt:1 Samuel 2:34»

## The call of Samuel

When the boy Samuel three times mistook God's call for Eli's, Eli understood who was calling and told him how to answer.«mt:1 Samuel 3:8»«mt:1 Samuel 3:9» The message was judgment on Eli's house, because he had not restrained his sons.«mt:1 Samuel 3:13» Eli received it with resignation: "He is Jehovah; let him do what is good in his eyes."«mt:1 Samuel 3:18»

## His death

Defeated by the Philistines, Israel lost the ark, and Hophni and Phinehas were killed.«mt:1 Samuel 4:11» Eli, ninety-eight and blind, sat waiting by the gate. At the mention of the ark he fell backward from his seat, broke his neck and died.«mt:1 Samuel 4:15»«mt:1 Samuel 4:18»

## The house of Eli

His family remained priests. Abiathar, who survived Saul's massacre of the priests at Nob and served David, was his descendant, and when Solomon removed Abiathar from office the narrator saw in it the fulfilment of the word against Eli's house.«mt:1 Kings 2:27»{ejE}

## Ancestry

The Bible does not give Eli's descent. The Jewish Encyclopedia traces him to Ithamar, Aaron's son, by way of Abiathar's line;{jeE} the Encyclopaedia Judaica calls that a later speculation, notes a rival tradition tying him to Eleazar, and observes that his sons have Egyptian names.{ejE}

## In rabbinic tradition

The rabbis weighed the scene with Hannah: Eli was right to reprove what he took for sin, and Hannah was right to answer an unjust charge, and Eli therefore owed her the blessing he then gave.{ejE} One teaching held that Phinehas did not himself sin but failed to stop his brother.{ejE}
"""

ejM=cite('Encyclopaedia Judaica (2007), "Michal" (Samuel Abramsky)',EJ+'michal')
jeM=cite('The Jewish Encyclopedia (1906), "Michal" (J. Jacobs and J. S. Raisin)',JE+'10792-michal')
mic=f"""**Michal** was the younger daughter of King Saul and the first wife of David.«mt:1 Samuel 14:49»

[[picture 1]]

## Marriage to David

"Michal, Saul's daughter, loved David."«mt:1 Samuel 18:20» Saul agreed to the match, meaning her to be a snare to him and hoping that he would fall to the Philistines.«mt:1 Samuel 18:21» David brought the foreskins of two hundred Philistines, and Saul gave him Michal as his wife.«mt:1 Samuel 18:27»

## The window

When Saul sent men to watch David's house and kill him in the morning, Michal warned him and let him down through the window.«mt:1 Samuel 19:11»«mt:1 Samuel 19:12» She laid the household image (*teraphim*) in the bed with goats' hair at its head and told the messengers he was sick.«mt:1 Samuel 19:13»«mt:1 Samuel 19:14» Confronted by her father, she said David had threatened her.«mt:1 Samuel 19:17»

## Given away and taken back

Saul gave her to Palti son of Laish.«mt:1 Samuel 25:44» Years later David made her return a condition of dealing with Abner.«mt:2 Samuel 3:13» She was taken from Paltiel, who followed her weeping until Abner sent him back.«mt:2 Samuel 3:15»«mt:2 Samuel 3:16» The demand was at least partly political: a daughter of Saul as David's wife would help win over the northern tribes.{ejM}

## The ark

Seeing David leap and whirl before the ark as it came into the city, she despised him,«mt:2 Samuel 6:16» and met him with biting words about how he had uncovered himself before the maidservants.«mt:2 Samuel 6:20» David answered that Jehovah had chosen him above her father and all his house.«mt:2 Samuel 6:21» "And Michal daughter of Saul had no child to the day of her death."«mt:2 Samuel 6:23»

## A textual puzzle

A later passage speaks of five sons of Michal by Adriel.«mt:2 Samuel 21:8» Adriel was the husband of her elder sister Merab, and some ancient versions read Merab here.{ejM}

## In rabbinic tradition

The rabbis compared Michal's loyalty to Jonathan's: he saved David outside the palace and she within it. They held that her marriage to Palti was unlawful and never consummated, and said she wore phylacteries. Her childlessness they explained as punishment for her rebuke of David.{ejM} One tradition has her spend her later years raising Merab's children.{jeM}
"""

ejJ=cite('Encyclopaedia Judaica (2007), "Jesse" (S. E. Loewenstamm and S. D. Sperling)',EJ+'jesse')
jeJ=cite('The Jewish Encyclopedia (1906), "Jesse" (E. G. Hirsch and B. Pick)',JE+'8613-jesse')
jes=f"""**Jesse** of Bethlehem was the father of King David and the grandson of Boaz and Ruth.«mt:Ruth 4:17»«mt:Ruth 4:22»

[[picture 1]]

## Samuel's visit

Jehovah sends Samuel to anoint a king from among the sons of Jesse the Bethlehemite.«mt:1 Samuel 16:1» Seven pass before him and none is chosen.«mt:1 Samuel 16:10» The youngest is out with the flock; he is sent for, and Samuel anoints him in the midst of his brothers.«mt:1 Samuel 16:11»«mt:1 Samuel 16:13»

## In Saul's time

Jesse had eight sons and was already old in Saul's day.«mt:1 Samuel 17:12» He sends David to the army camp with food for his brothers, the errand that brings David to Goliath.«mt:1 Samuel 17:17» When David is a fugitive he places his father and mother in the care of the king of Moab,«mt:1 Samuel 22:3» the last that is heard of Jesse.{jeJ} His wealth was chiefly in sheep,{jeJ} and his standing and descent suggest that he also held land.{ejJ}

## "Son of Jesse"

Enemies used the phrase with contempt, as the northern tribes did when they broke with David's house: "No inheritance in the son of Jesse!"«mt:1 Kings 12:16»{jeJ}

## The root of Jesse

Isaiah made the name a sign of hope: "a shoot will come out of the stump of Jesse," and "the root of Jesse" will stand as a banner for the peoples.{P('Isaiah',11)} Paul quotes the line of the nations' hope.«mt:Romans 15:12»

## In rabbinic tradition

The rabbis made Jesse a teacher of the Torah to great crowds, and listed him among four people who died untouched by any sin of their own, only because death had been decreed for all.{ejJ} One tradition says that the Moabites treacherously killed him, which was used to justify David's later severity to Moab.{ejJ}
"""

ejA=cite('Encyclopaedia Judaica (2007), "Abner" (Gustav Yaacob Ormann)',EJ+'abner')
abn=f"""**Abner**, son of Ner, was the commander of Saul's army and, after Saul's death, the power behind his son Ish-bosheth. He was a close kinsman of Saul:«mt:1 Samuel 14:50» the wording allows him to be Saul's uncle or cousin, and the sources differ.{ejA}

[[picture 1]]

## Under Saul

He is with Saul when David goes out against Goliath, and says he does not know whose son the youth is.«mt:1 Samuel 17:55» Later David creeps into Saul's camp, takes the king's spear and water jug, and taunts Abner for failing to guard his lord.«mt:1 Samuel 26:15»«mt:1 Samuel 26:16»

## Kingmaker

After the defeat in which Saul died, Abner brought Ish-bosheth to Mahanaim and made him king over Israel,«mt:2 Samuel 2:8»«mt:2 Samuel 2:9» while Judah followed David.{ejA}

## Asahel

In the war that followed, Joab's swift brother Asahel pursued him and would not turn aside. After twice urging him to stop, Abner struck him with the butt of his spear and killed him.«mt:2 Samuel 2:19»«mt:2 Samuel 2:22»«mt:2 Samuel 2:23»

## The break with Ish-bosheth

Ish-bosheth accused him of going in to Saul's concubine Rizpah, an act that could signal a claim to the throne.«mt:2 Samuel 3:7»{ejA} Furious,«mt:2 Samuel 3:8» Abner opened talks with David, who required first that Michal be restored to him.«mt:2 Samuel 3:13»

## Murder and mourning

Joab drew him aside in the gate of Hebron and stabbed him, "for the blood of Asahel his brother."«mt:2 Samuel 3:27» David ordered public mourning, walked behind the bier, wept at the grave and fasted,«mt:2 Samuel 3:31»«mt:2 Samuel 3:35» and the people understood that the killing was not his doing.«mt:2 Samuel 3:37» "A prince and a great man has fallen this day in Israel."«mt:2 Samuel 3:38» On his deathbed David charged Solomon with Joab's crime,«mt:1 Kings 2:5» and Joab's death was justified by it.«mt:1 Kings 2:32» The Encyclopaedia Judaica notes that Joab was also removing a rival, since David had probably promised Abner the chief command.{ejA}

## In rabbinic tradition

Abner became a giant of great strength and the son of the medium of En-dor. The rabbis counted him pious and learned, but held that he deserved his death: he could have wounded Asahel instead of killing him, and he had not stopped the slaughter of the priests of Nob, though he refused to carry it out.{ejA} A tradition places his tomb in Hebron near the cave of Machpelah.{ejA}
"""

ejB=cite('Encyclopaedia Judaica (2007), "Balak"',EJ+'balak')
jeB=cite('The Jewish Encyclopedia (1906), "Balak"',JE+'2397-balak')
bal=f"""**Balak**, son of Zippor, was the king of Moab who hired the seer Balaam to curse Israel. He is the first king of Moab whose name is known.{ejB}

[[picture 1]]

## Fear

Balak saw what Israel had done to the Amorites,«mt:Numbers 22:2» and Moab dreaded so numerous a people, which would "lick up everything around us, as an ox licks up the greenery of the field."«mt:Numbers 22:3»«mt:Numbers 22:4» He sent to Pethor for Balaam: "I know that the one you bless is blessed, and the one you curse is cursed."«mt:Numbers 22:5»«mt:Numbers 22:6» When the first embassy failed he sent grander princes with promises of great honour.«mt:Numbers 22:15»«mt:Numbers 22:17» Balaam answered that a house full of silver and gold would not let him go beyond the word of Jehovah.«mt:Numbers 22:18»

## The curses that became blessings

Balak took Balaam to a height from which he could see part of the people.«mt:Numbers 22:41» "What have you done to me?" he cried. "I took you to hex my enemies, and look — you have altogether blessed them!"«mt:Numbers 23:11» After the third blessing he struck his hands together in anger and told Balaam to go home unrewarded.«mt:Numbers 24:10»«mt:Numbers 24:11» Each then went his way.«mt:Numbers 24:25»

## Remembered elsewhere

Joshua's speech says that Balak "fought against Israel" by summoning Balaam.«mt:Joshua 24:9» Jephthah, by contrast, asks whether Balak ever fought them.«mt:Judges 11:25» Micah recalls what Balak devised as an occasion to know the righteous acts of Jehovah.«mt:Micah 6:5» Revelation says that Balaam taught Balak to put a stumbling block before Israel.«mt:Revelation 2:14»

## In rabbinic tradition

The rabbis made Balak a skilled sorcerer and a former vassal of Sihon who took his place. He promised Balaam much and gave little, as the godless do, in contrast with Abraham, who promised a morsel and served a feast. Some said that the woman killed by Phinehas was his daughter.{jeB}

## Scholarship

The story is drawn from two old strands of the Pentateuch. It may rest on a historical incident, and in any case is a very early witness to hostility between Moab and Israel; its aim is to show that Israel had Jehovah's favour from the start.{jeB}
"""

pub([("eli","Eli (priest at Shiloh)","The priest who raised Samuel",eli,[("Copley Samuel relating to Eli the judgments of God","John Singleton Copley's painting of Samuel telling Eli of the judgment on his house.")]),
("mic","Michal","Saul's daughter and David's wife",mic,[("Michal lets David escape from the window","Michal lets David down from a window.")]),
("jes","Jesse (father of David)","The Bethlehemite and the root of Jesse",jes,[("Michelangelo Jesse David Solomon lunette","Michelangelo's Sistine Chapel lunette of Jesse, David and Solomon, whose names are on the tablet.")]),
("abn","Abner","Saul's commander",abn,[("Joab kills Abner","Joab kills Abner.")]),
("bal","Balak","The king of Moab who hired Balaam",bal,[("Balaam blessing the Israelites","Balaam blesses Israel as Balak looks on.")])])
