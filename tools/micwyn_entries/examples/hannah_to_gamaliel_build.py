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

ejH=cite('Encyclopaedia Judaica, "Hannah" (Y. M. Grintz)',EJ+'hannah')
ejJp=cite('Encyclopaedia Judaica, "Jephthah" (H. L. Ginsberg and N. M. Sarna)',EJ+'jephthah')
ejJa=cite('Encyclopaedia Judaica, "Jael" (N. M. Sarna and S. D. Sperling)',EJ+'jael')
ejS=cite('Encyclopaedia Judaica, "Sisera" (R. G. Boling)',EJ+'sisera')
ejG=cite('Encyclopaedia Judaica, "Gamaliel, Rabban"',EJ+'gamaliel-rabban')
ejHa=cite('Encyclopaedia Judaica, "Hannah", section "In the Aggadah"',EJ+'hannah')
ejJg=cite('Encyclopaedia Judaica, "Jephthah", section "In the Aggadah"',EJ+'jephthah')
ejJm=cite('Encyclopaedia Judaica, "Jephthah", section "In the Arts" (B. Bayer)',EJ+'jephthah')
S1=P("1 Samuel",1); J4=P("Judges",4); J5=P("Judges",5)

han=f"""**Hannah** was the wife of Elkanah and the mother of the prophet Samuel.{ejH}{S1}

[[picture 1]]

## Childlessness

Elkanah had two wives. Peninnah had children and Hannah had none, and her rival provoked her year by year as they went up to the house of Jehovah, so that she wept and would not eat.{S1}

## The vow

She prayed and vowed that if she were given a son she would give him to Jehovah all the days of his life. Only her lips moved, and the priest Eli thought she was drunk. "I have drunk no wine or strong drink," she answered, "but I have poured out my soul before Jehovah." Eli told her to go in peace.{S1}

## Samuel

She bore a son and named him Samuel. When she had weaned him she brought him to Eli at Shiloh and lent him to Jehovah for as long as he lived.{S1} She then prayed, beginning "My heart exults in Jehovah."«mt:1 Samuel 2:1» Each year she brought him a little robe, and she went on to bear three sons and two daughters.«mt:1 Samuel 2:19»«mt:1 Samuel 2:21»

## Later reading

The Encyclopaedia Judaica compares her story with those of other childless women who late in life bore sons marked out to be leaders, and says that her prayer served as the model for Mary's song in Luke.{ejH} Jewish tradition counts her among the seven prophetesses.{ejHa}
"""

jep=f"""**Jephthah** was a warrior from Gilead who judged Israel for six years and defeated the Ammonites.«mt:Judges 11:1»«mt:Judges 12:7»

[[picture 1]]

## Outcast and commander

He was the son of Gilead by a prostitute, and his half-brothers drove him out. In the land of Tob "empty men" gathered to him.«mt:Judges 11:1»«mt:Judges 11:2»«mt:Judges 11:3» When the Ammonites made war, the elders of Gilead fetched him, and he agreed on condition that he be their head if he won.«mt:Judges 11:5»«mt:Judges 11:9»«mt:Judges 11:11»

## The vow

Before the battle he vowed that whatever came out of his house to meet him on his return would be Jehovah's, and that he would offer it up as a burnt offering.«mt:Judges 11:30»«mt:Judges 11:31» The one who came out was his daughter, his only child, with timbrels and dances. She asked for two months to weep on the mountains with her companions; then she returned, "and he did to her as he had vowed." It became a custom for the daughters of Israel to commemorate her four days a year.«mt:Judges 11:34»«mt:Judges 11:37»«mt:Judges 11:39»«mt:Judges 11:40»

## Victory and war with Ephraim

Jehovah gave the Ammonites into his hand, and they were subdued.«mt:Judges 11:32»«mt:Judges 11:33»

The men of Ephraim complained that they had not been called to the fight. At the fords of the Jordan the Gileadites tested fugitives with the word "Shibboleth," killing those who said "Sibboleth"; forty-two thousand of Ephraim fell.«mt:Judges 12:1»«mt:Judges 12:5»«mt:Judges 12:6»

## Judgments on him

Rabbinic tradition counted him among the least worthy of the judges and condemned his vow, holding that he could have been released from it.{ejJg} The story has since drawn many writers, painters and composers; it was the subject of Handel's last work.{ejJm}
"""

sis=f"""**Sisera** was the commander of the army of Jabin, a Canaanite king, who was defeated by Barak and killed by Jael.{J4}

[[picture 1]]

## The commander

He lived at Harosheth-goiim and had nine hundred iron chariots, and Israel was cruelly oppressed for twenty years.{J4}

## Defeat

At the brook Kishon his forces were thrown into confusion before Barak, and he got down from his chariot and fled on foot.{J4} The Song of Deborah says that the stars fought against him and the Kishon swept them away.{J5}

## Death

He took refuge in the tent of Jael, whose husband's house was at peace with Jabin. She gave him milk and covered him, and as he slept she drove a tent peg into his temple.{J4} The song pictures his mother watching at the window and asking why his chariot is so long in coming.{J5}

## Name and town

Robert G. Boling notes that the name is not at all Semitic in character, and suggests that its closest likenesses are among Illyrian names. A site near Hazor has been suggested for Harosheth, but he judges one at the southern edge of the plain of Esdraelon the most probable, and infers that the town may have belonged to one of the newly arrived Sea Peoples.{ejS} Descendants of a Sisera appear later in the lists of the Nethinim.{ejS}
"""

jae=f"""**Jael** was the wife of Heber the Kenite. She killed Sisera, the Canaanite commander, after his army was routed.{J4}{ejJa}

[[picture 1]]

## In the tent

Deborah had told Barak that Jehovah would sell Sisera into the hand of a woman.{J4} Fleeing on foot, Sisera came to Jael's tent, for there was peace between his king and Heber's house. She invited him in, gave him milk and covered him. While he slept she took a tent peg and a hammer and drove the peg into his temple. When Barak came in pursuit, she showed him the body.{J4}

## In the song

The Song of Deborah blesses her: "Blessed above women is Jael." Its account of the death differs somewhat from the prose.{J5}{ejJa}

## Questions

The Encyclopaedia Judaica reads the killing as a switch of loyalty by Heber's clan, which had apparently been allied to Jabin, back to Israel. It also notes that an earlier mention of a Jael in the song does not seem to refer to the same person, and that the name, meaning "wild goat," appears in Ugaritic texts as a man's.{ejJa}{J5}
"""

gam=f"""**Gamaliel** the Elder was a Pharisee and a teacher of the law, honored by all the people, who lived in the first half of the first century, a grandson of Hillel.{ejG}«mt:Acts 5:34»

[[picture 1]]

The Encyclopaedia Judaica calls him president of the Sanhedrin.{ejG}

## Before the Sanhedrin

When the apostles stood before the Sanhedrin, Gamaliel, "a teacher of the law honored by all the people," had them put outside and advised the council to leave them alone, citing the movements of Theudas and of Judas the Galilean, which had come to nothing. "If this plan or this work is from people," he said, "it will be overthrown." But if it was from God, they would not be able to overthrow them. The council was persuaded, though it had the apostles flogged before releasing them.«mt:Acts 5:34»«mt:Acts 5:36»«mt:Acts 5:37»«mt:Acts 5:38»«mt:Acts 5:39»«mt:Acts 5:40»

## Teacher of Paul

Paul described himself to a Jerusalem crowd as brought up in that city at the feet of Gamaliel.«mt:Acts 22:3»

## In Jewish tradition

He is remembered for letters to Jews in Galilee, the south and the lands of the exile about tithes and the leap year, and for rulings made for the benefit of humanity, many on behalf of women, among them one allowing a widow to remarry on the testimony of a single witness to her husband's death.{ejG} The sages said that when he died "the glory of the Torah ceased."{ejG} His grandson, Gamaliel of Jabneh, is a different person.{ejG}
"""

pub([("hannah","Hannah (mother of Samuel)","The woman who prayed for a son at Shiloh",han,[("Hannah praying Eli painting","Hannah and Eli.")]),
("jephthah","Jephthah","A judge of Israel and his vow",jep,[("Jephthah daughter meeting painting","Jephthah's daughter comes out to meet him.")]),
("sisera","Sisera","The commander who fled to Jael's tent",sis,[("Tissot Sisera fleeing","Sisera in flight.")]),
("jael","Jael","The woman who killed Sisera",jae,[("Jael portrait painting tent peg","Jael, with hammer and peg.")]),
("gamaliel","Gamaliel the Elder","The Pharisee who urged restraint",gam,[("Gamaliel rabbi engraving","Gamaliel.")])])
