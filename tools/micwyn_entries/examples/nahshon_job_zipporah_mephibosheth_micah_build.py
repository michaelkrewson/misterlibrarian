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

ejN=cite('Encyclopaedia Judaica (2007), "Nahshon"',EJ+'nahshon')
nah=f"""**Nahshon** son of Amminadab was the leader of the tribe of Judah in the wilderness, and an ancestor of King David.«mt:Numbers 2:3»«mt:Ruth 4:20»«mt:Ruth 4:22»

[[picture 1]]

## Leader of Judah

He was named to stand for Judah and assisted Moses in numbering the people.{P('Numbers',1)}{ejN} At the dedication of the tabernacle he presented his offering on the first day, ahead of the other leaders,«mt:Numbers 7:12»{ejN} and when the camp moved, Judah's division set out first with him over it.«mt:Numbers 10:14»

## Family

His sister Elisheba married Aaron.«mt:Exodus 6:23» His line runs through Boaz to David,«mt:Ruth 4:21»«mt:Ruth 4:22» and so appears in Matthew's genealogy of Jesus.{P('Matthew',1)}

## Into the sea

A well-known Jewish legend tells that at the Red Sea Nahshon alone obeyed Moses and walked into the waves before they had parted, trusting that the miracle would come, and that his tribe followed him. For this, in that telling, the kingship was given to Judah.{ejN}

[[picture 2]]

## The other version

Another account says that all the tribes competed to be first and that Benjamin leapt in before Judah. The Encyclopaedia Judaica notes that the version praising Nahshon is attributed to Tarfon of the early second century, and suggests that it was probably meant to encourage rebellion as the way to win back Judah's kingship.{ejN}
"""
nceB=cite('New Catholic Encyclopedia, "Job, Book of" (P. W. Skehan)',EJ+'job-book-0')
ceB=cite('The Catholic Encyclopedia (1910), "Job" (J. Hontheim)',NA+'08413a.htm')
job=f"""**Job** is the central figure of the biblical book that bears his name: a man of the land of Uz, "blameless and upright," whose sufferings raise the question why the innocent suffer.{P('Job',1)}{nceB}

[[picture 1]]

## The test

He had seven sons, three daughters and great herds, and was greater than all the people of the east.{P('Job',1)} In a scene in heaven the Accuser asked whether Job feared God for nothing, and was allowed to strip him of what he had.{nceB} In a single day raiders, fire and a great wind took his livestock, his servants and his children.{P('Job',1)} Job tore his robe and said, "Jehovah gave and Jehovah has taken; may the name of Jehovah be blessed."{P('Job',1)}

## The debate

The prose opening gives way to poetry. Job curses the day of his birth. His friends Eliphaz, Bildad and Zophar argue that his misfortunes must be due to some fault; he insists that he has done nothing to deserve them. Another speaker, Elihu, then intervenes.{nceB}

[[picture 2]]

## The answer and the end

Jehovah answers Job out of a storm.«mt:Job 38:1» Job replies that he had heard of God, "but now my eye has seen you."«mt:Job 42:5» God then tells the friends that they have not spoken rightly of him, as Job has.«mt:Job 42:7» Job's fortunes are restored twofold, he has seven sons and three daughters again, and he dies "old and full of days."«mt:Job 42:10»«mt:Job 42:13»«mt:Job 42:17»

## Elsewhere in the Bible

Ezekiel names him with Noah and Daniel as an example of righteousness,«mt:Ezekiel 14:14» and James speaks of "the endurance of Job."«mt:James 5:11»

## Did he live?

Many regard the whole story as an invented parable. The Catholic Encyclopedia holds that there was a real man and a kernel of fact, to which the poet added much of his own.{ceB}

## About the sources

The reference works cited here are Catholic.
"""
ejZ=cite('Encyclopaedia Judaica (2007), "Zipporah"',EJ+'zipporah')
zip_=f"""**Zipporah** was the wife of Moses, a daughter of the priest of Midian.«mt:Exodus 2:21»

[[picture 1]]

## At the well

Moses, having fled Egypt, defended the priest's seven daughters from shepherds and watered their flock. Their father, here called Reuel, took him in and gave him Zipporah.«mt:Exodus 2:15»«mt:Exodus 2:16»«mt:Exodus 2:17»«mt:Exodus 2:18»«mt:Exodus 2:21» Elsewhere her father is called Jethro.«mt:Exodus 18:2» She bore two sons, Gershom and Eliezer.«mt:Exodus 2:22»«mt:Exodus 18:4»

## The night on the road

On the way to Egypt, at a lodging place, Jehovah sought to put to death a man the text calls only "him." Zipporah cut off her son's foreskin with a flint, touched it to his feet and said, "Surely you are a bridegroom of blood to me," and he was let alone.«mt:Exodus 4:24»«mt:Exodus 4:25»«mt:Exodus 4:26» The Encyclopaedia Judaica takes the man in danger to be Moses.{ejZ}

[[picture 2]]

## Rejoining Moses

She had at some point been sent away. After the exodus Jethro brought her and the two boys to Moses in the wilderness.«mt:Exodus 18:2»«mt:Exodus 18:5»

## The Cushite woman

Miriam and Aaron later spoke against Moses on account of "the Cushite woman" he had married.«mt:Numbers 12:1» Some rabbis identified her with Zipporah.{ejZ}

## In legend

Jewish legend praises her piety and beauty, and tells that she fed Moses for ten years while her father held him in a pit.{ejZ}
"""
ejM=cite('Encyclopaedia Judaica (2007), "Mephibosheth"',EJ+'mephibosheth')
mep=f"""**Mephibosheth** was the son of Jonathan and grandson of Saul, lame in both feet, whom David brought to eat at his own table.«mt:2 Samuel 9:6»«mt:2 Samuel 9:13»

[[picture 1]]

## The fall

He was five when news came of the deaths of Saul and Jonathan.{ejM} His nurse snatched him up to flee, and in her haste he fell and was lamed.«mt:2 Samuel 4:4»

## At David's table

David later asked whether anyone of Saul's house was left to whom he could show kindness for Jonathan's sake. He restored Saul's land to Mephibosheth, set the servant Ziba to farm it, and gave him a place at the royal table.«mt:2 Samuel 9:1»«mt:2 Samuel 9:7»«mt:2 Samuel 9:10» Besides loyalty to Jonathan, David may have wished to keep the heir of the old dynasty under his eye.{ejM}

## Ziba's accusation

When David fled during Absalom's revolt, Ziba met him with provisions and said that his master had stayed behind hoping to regain the kingdom. David gave Ziba all Mephibosheth's property.«mt:2 Samuel 16:1»«mt:2 Samuel 16:3»«mt:2 Samuel 16:4»{ejM} On the king's return Mephibosheth came to meet him, unwashed and untrimmed, and said that his servant had deceived and slandered him. David ordered the land divided; Mephibosheth answered, "Let him take it all."«mt:2 Samuel 19:24»«mt:2 Samuel 19:27»«mt:2 Samuel 19:29»«mt:2 Samuel 19:30»

## Spared

When others of Saul's descendants were given up to death, David spared him because of his oath to Jonathan.«mt:2 Samuel 21:7»{ejM} Another man of the same name, also of Saul's family, appears in that chapter.«mt:2 Samuel 21:8»

## The name

In Chronicles he is called Merib-baal. The Encyclopaedia Judaica explains the Samuel form, with the word for "shame," as a deliberate replacement for *baal*, "lord," which later readers disliked as the name of a pagan god.{ejM}
"""
ejC=cite('Encyclopaedia Judaica (2007), "Micah" (H. Cazelles and S. D. Sperling)',EJ+'micah')
mic=f"""**Micah** of Moresheth was a prophet of Judah in the later eighth century BCE, and the book named for him is one of the twelve Minor Prophets.{P('Micah',1)}{ejC}

[[picture 1]]

## The man and his time

The book dates him to the reigns of Jotham, Ahaz and Hezekiah.{P('Micah',1)} His home, Moresheth-Gath near Lachish, lay in a region that suffered in the wars of those years.{ejC}

## Against the powerful

He condemned those who lie awake planning wrong, then seize fields and houses.«mt:Micah 2:1»«mt:Micah 2:2» He attacked rulers who judge for a bribe, priests who teach for a price and prophets who divine for silver, and foretold that "Zion will be plowed as a field."«mt:Micah 3:11»«mt:Micah 3:12»

## Remembered by name

When Jeremiah was threatened with death, some of the elders recalled that Micah had said this, and that King Hezekiah had not put him to death.«mt:Jeremiah 26:11»«mt:Jeremiah 26:17»«mt:Jeremiah 26:18»«mt:Jeremiah 26:19»

[[picture 2]]

## Famous passages

The book looks to a day when nations will "beat their swords into plowshares," a passage also found in Isaiah.«mt:Micah 4:3»{ejC} It names Bethlehem as the town from which a ruler will come, words that Matthew applies to the birth of Jesus.«mt:Micah 5:2»«mt:Matthew 2:6» And it sums up what God requires: "to do justice, and to love kindness, and to walk modestly with your God."«mt:Micah 6:8»

## Composition

Scholars generally agree that the book has an eighth-century core containing some of Micah's own words, but its unity and the date of its parts are debated.{ejC} The prophet is not the same as Micaiah son of Imlah, who appears in the book of Kings.{ejC}
"""
pub([
("nah","Nahshon","Leader of Judah in the wilderness",nah,[("Crossing of the Red Sea painting","The Israelites after the crossing of the Red Sea."),("Tabernacle model Timna","A modern model of the tabernacle at Timna.")]),
("job","Job (biblical figure)","The man of Uz whose sufferings test the meaning of justice",job,[("Job on the dung heap painting","Job in his affliction."),("William Blake Lord answering Job whirlwind","The Lord answers Job from the whirlwind, by William Blake.")]),
("zip","Zipporah","The wife of Moses",zip_,[("Moses and the daughters of Jethro painting","Moses with the daughters of the priest of Midian."),("Circumcision of the son of Moses by Zipporah","A page of a medieval Hebrew manuscript with scenes from the life of Moses.")]),
("mep","Mephibosheth (son of Jonathan)","Saul's grandson at David's table",mep,[("Mephibosheth","Mephibosheth comes before David, in an old woodcut.")]),
("mic","Micah (prophet)","The prophet from Moresheth",mic,[("Prophet Micah painting","The prophet Micah."),("Tel Lachish","Tel Lachish, near Micah's home region.")]),
])
