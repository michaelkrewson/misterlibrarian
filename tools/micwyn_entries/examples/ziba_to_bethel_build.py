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

ejZ=cite('Encyclopaedia Judaica (2007), "Ziba"',EJ+'ziba')
ejD=cite('Encyclopaedia Judaica (2007), "Dathan and Abiram" (Nahum M. Sarna)',EJ+'dathan-and-abiram')
ejDa=cite('Encyclopaedia Judaica (2007), "Dathan and Abiram," section "In the Aggadah"',EJ+'dathan-and-abiram')
ncL=cite('New Catholic Encyclopedia, "Lazarus" (E. May)',EJ+'lazarus')
ejA=cite('Encyclopaedia Judaica (2007), "Achan"',EJ+'achan')
jeA=cite('The Jewish Encyclopedia (1906), "Achan," section "In Rabbinical Literature" (Kaufmann Kohler)',JE+'727-achan')
ncB=cite('New Catholic Encyclopedia, "Bethel" (T. Kardong)',EJ+'bethel')
J1=P("Judges",1)

ziba=f"""**Ziba** was a servant of the house of Saul who became steward of Saul's land under King David and was later accused of slandering his master.«mt:2 Samuel 9:2»«mt:2 Samuel 9:9»«mt:2 Samuel 19:27»

[[picture 1]]

## Steward of Saul's land

When David asked whether anyone was left of Saul's house to whom he could show kindness, Ziba was summoned. He told the king of a son of Jonathan, lame in his feet, who was living in Lo-debar.«mt:2 Samuel 9:1»«mt:2 Samuel 9:3»«mt:2 Samuel 9:4» David gave all that had been Saul's to this son, Mephibosheth, and ordered Ziba, with his sons and servants, to work the ground for him. Ziba had fifteen sons and twenty servants.«mt:2 Samuel 9:9»«mt:2 Samuel 9:10»

## During Absalom's revolt

As David fled from Jerusalem, Ziba met him with saddled donkeys, bread, raisin clusters, summer fruit and wine.«mt:2 Samuel 16:1»{ejZ} Asked where his master was, he answered that Mephibosheth had stayed in Jerusalem, expecting to get back his father's kingdom. David at once gave Ziba everything that was Mephibosheth's.«mt:2 Samuel 16:3»«mt:2 Samuel 16:4» The Encyclopaedia Judaica remarks that kings customarily dealt so with a rebel's property.{ejZ}

## The divided field

When David came back, Ziba hurried over the Jordan ahead of him.«mt:2 Samuel 19:17» Mephibosheth, who had neither tended his feet nor washed his clothes since the king left, told David that his servant had deceived and slandered him.«mt:2 Samuel 19:24»«mt:2 Samuel 19:26»«mt:2 Samuel 19:27» David ruled, "you and Ziba divide the field." Mephibosheth replied that Ziba could take it all, since the king had come home in peace.«mt:2 Samuel 19:29»«mt:2 Samuel 19:30»

## Assessment

The Encyclopaedia Judaica takes Mephibosheth to have exposed Ziba's duplicity, and explains the divided ruling as the result of David's gratitude to Ziba on one side and belief in Mephibosheth's account on the other.{ejZ}
"""

dat=f"""**Dathan and Abiram**, sons of Eliab of the tribe of Reuben, were two men who defied Moses in the wilderness and were swallowed by the earth.«mt:Numbers 16:1»«mt:Numbers 16:12»«mt:Numbers 16:32»

[[picture 1]]

## The refusal

Their story is told together with the revolt of Korah the Levite.«mt:Numbers 16:1» When Moses sent for them they answered, "we will not come up." They charged that he had brought the people out of a land flowing with milk and honey to die in the wilderness, had given them no fields or vineyards, and was making himself a prince over them.«mt:Numbers 16:12»«mt:Numbers 16:13»«mt:Numbers 16:14» Moses, very angry, protested to Jehovah that he had not taken one donkey from them.«mt:Numbers 16:15»

## Their end

Moses went to them, followed by the elders, and told the congregation to move away from their tents. Dathan and Abiram stood at their tent entrances with their wives and children.«mt:Numbers 16:25»«mt:Numbers 16:26»«mt:Numbers 16:27» The ground split, and they went down alive to Sheol with their households and goods.«mt:Numbers 16:31»«mt:Numbers 16:32»«mt:Numbers 16:33»

## Remembered as a warning

Numbers 26 recalls them as men who fought against Moses and Aaron in Korah's company, and says that they "became a sign."«mt:Numbers 26:9»«mt:Numbers 26:10» Deuteronomy recalls how the earth swallowed them, and does not mention Korah.«mt:Deuteronomy 11:6»{ejD}

## In critical study

Nahum Sarna writes that modern scholars generally regard Numbers 16 as an editorial interweaving of two originally separate rebellions. He notes the argument that verses 12 to 15, together with verse 25 and what follows, form a continuous, self-contained unit, and that verses 12 to 15 do not mention Korah. Sarna thinks it not unlikely that their revolt was connected with the events by which Reuben lost its earlier leading position.{ejD}

## In Jewish tradition

Rabbinic lore treats the two as the model of stubborn troublemakers. It identifies them with the two quarrelling Israelites in Egypt, says that they informed on Moses to Pharaoh, and observes that in saying they would not come up they foretold their own end, for they went down.{ejDa}
"""

laz=f"""**Lazarus of Bethany**, brother of Mary and Martha, was a man whom Jesus raised from the dead after four days in the tomb.«mt:John 11:1»«mt:John 11:2»«mt:John 11:17»«mt:John 11:43»«mt:John 11:44» His story is told in the Gospel of John, and in no other Gospel.{ncL}

[[picture 1]]

## The name

The Greek name Lazaros rests on a shortened form of the Hebrew Eleazar, meaning "God has helped."{ncL}

## Illness and death

The sisters sent Jesus word: "the one you love is sick." He stayed two more days where he was, and then told his disciples plainly that Lazarus had died.«mt:John 11:3»«mt:John 11:7»«mt:John 11:6»«mt:John 11:14»

## The raising

Martha went out to meet Jesus before he reached the village, and he told her, "I am the resurrection and the life."«mt:John 11:20»«mt:John 11:25»«mt:John 11:30» He wept, and the onlookers remarked how he had loved Lazarus.«mt:John 11:35»«mt:John 11:36» The tomb was a cave closed by a stone. Jesus had the stone taken away and called, "Lazarus, come out!" The dead man came out with his hands and feet bound in wrappings.«mt:John 11:38»«mt:John 11:39»«mt:John 11:43»«mt:John 11:44»

## Afterward

Many who saw this believed. The chief priests and Pharisees convened the Sanhedrin, and from that day there was a plot to kill Jesus.«mt:John 11:45»«mt:John 11:47»«mt:John 11:53» Six days before the Passover Lazarus reclined at table with Jesus at a dinner in Bethany. Because many were believing on his account, the chief priests planned to kill him too.«mt:John 12:1»«mt:John 12:2»«mt:John 12:10»«mt:John 12:11» The New Catholic Encyclopedia finds no trustworthy evidence about his later life or death.{ncL}

## The place

The modern village of Bethany is called el-Azariyeh, from Lazarium, the name that Christians of the fourth century gave to the settlement that grew around the church built over the reputed tomb.{ncL}

## The other Lazarus

A parable in the Gospel of Luke gives the same name to a poor man who lay at a rich man's gate and after death was carried to Abraham's side.«mt:Luke 16:19»«mt:Luke 16:20»«mt:Luke 16:22» He is a different figure. In the Middle Ages he was venerated as Saint Lazarus, patron of beggars and lepers.{ncL}

## About the sources

The reference work cited here is Catholic.
"""

ach=f"""**Achan** son of Carmi, of the tribe of Judah, took goods from fallen Jericho that were under a sacred ban, and was put to death for it.«mt:Joshua 7:1»{ejA}«mt:Joshua 7:25»

[[picture 1]]

## The defeat at Ai

The offence is charged to the whole people: "the sons of Israel broke faith over the devoted things."«mt:Joshua 7:1» An attack on Ai then failed, with about thirty-six men killed, and Joshua fell on his face before the ark.«mt:Joshua 7:5»«mt:Joshua 7:6» He was told that Israel had sinned and could not stand before its enemies until the devoted thing was removed.«mt:Joshua 7:11»«mt:Joshua 7:13»

## Discovery and death

The people came forward by tribes, clans, households and then man by man, until Achan was taken.«mt:Joshua 7:14»«mt:Joshua 7:18» He confessed that he had coveted a mantle of Shinar, two hundred shekels of silver and a tongue of gold, and had hidden them in the ground inside his tent.«mt:Joshua 7:20»«mt:Joshua 7:21» He was brought with his sons and daughters, his animals, his tent and all he had to the Valley of Achor, where there was stoning and burning, and a great heap of stones was raised over him.«mt:Joshua 7:24»«mt:Joshua 7:25»«mt:Joshua 7:26»

## The name

The valley's name is explained as "Trouble," from Joshua's words, "Why have you troubled us?"«mt:Joshua 7:25»«mt:Joshua 7:26» The Encyclopaedia Judaica notes that the first book of Chronicles calls the man himself Achar, as the one who brought trouble on Israel.{ejA}

## In critical study

Because Joshua 7:25 speaks first of stoning "him" and then of stoning "them," using a different Hebrew verb, some have seen two sources in the account. It is widely read as a Judean story explaining the name of the valley and the heap of stones there; Y. Kaufmann instead classed it among cases that illustrate legal rulings.{ejA}

## In Jewish tradition

Some Jewish commentators, among them Rashi and Gersonides, held that only the animals were stoned along with Achan, and that his children were brought to watch and take warning.{jeA} The rabbis also held him up as a model of the penitent sinner, whose public confession saved him in the world to come.{jeA}
"""

bet=f"""**Bethel**, "house of God," was an ancient town and sanctuary north of Jerusalem, earlier called Luz.«mt:Genesis 28:19»{ncB} It has been identified with the village of Beitin.{ncB}

[[picture 1]]

## Abraham and Jacob

[[picture 2]]

Abram pitched his tent east of Bethel and built an altar to Jehovah there.«mt:Genesis 12:8» Jacob, after dreaming there of a stairway reaching to heaven, called it "the house of God" and "the gate of heaven," set up a stone as a pillar and gave it the name Bethel.«mt:Genesis 28:12»«mt:Genesis 28:17»«mt:Genesis 28:18»«mt:Genesis 28:19» He later returned at God's command and built an altar there.«mt:Genesis 35:1»«mt:Genesis 35:7» Deborah, Rebekah's nurse, was buried below Bethel.«mt:Genesis 35:8»

## Conquest and judges

The house of Joseph took the city after a man coming out of it showed them the way in; he was spared and went off to found another Luz.{J1} In the war against Benjamin the Israelites went up to Bethel to inquire of God.«mt:Judges 20:18» Samuel included it in his yearly circuit as judge.«mt:1 Samuel 7:16»

## Jeroboam's sanctuary

After the kingdom divided, Jeroboam set one of his two golden calves at Bethel and the other at Dan, appointed priests who were not Levites and held a feast of his own devising.«mt:1 Kings 12:28»«mt:1 Kings 12:29»«mt:1 Kings 12:31»«mt:1 Kings 12:33» A man of God from Judah cried out against the altar and foretold that a son of David's house, Josiah by name, would sacrifice its priests upon it.«mt:1 Kings 13:1»«mt:1 Kings 13:2»

## Later history

The prophets Amos and Hosea censured the worship at Bethel, and Josiah's destruction of sanctuaries outside Jerusalem took in its altar. The town escaped the Babylonian ravaging of 587 BC but declined during the exile. It prospered again in Hellenistic and Roman times and flourished until late in the Byzantine period.{ncB}

## Archaeology

Excavations were led by W. F. Albright and J. L. Kelso in 1934 and again by Kelso in the 1950s. They indicated that the site was occupied from about 2200 BC and that the Canaanite town was devastated toward the end of the thirteenth century BC.{ncB}

## About the sources

The reference work cited here is Catholic.
"""

pub([("ziba","Ziba","Steward of Saul's land under David",ziba,[("David and Mephibosheth","David and Mephibosheth, whose land Ziba farmed.")]),
("dathan","Dathan and Abiram","The Reubenites who would not come up",dat,[("Punishment of Korah Botticelli Sistine Chapel","Moses and the rebels.")]),
("lazarus","Lazarus of Bethany","The man raised after four days",laz,[("Raising of Lazarus Rembrandt","The raising of Lazarus.")]),
("achan","Achan","The man who took what was under the ban",ach,[("Achan Tissot","Achan, whose theft was traced by lot.")]),
("bethel","Bethel","The 'house of God' north of Jerusalem",bet,[("Beitin Bethel ruins photograph","Beitin, the village identified with Bethel."),("Jacob's dream ladder painting Bethel","Jacob's dream at Bethel.")])])
