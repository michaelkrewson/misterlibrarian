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

ejK=cite('Encyclopaedia Judaica (2007), "Kohath and Kohathites"',EJ+'kohath-heb-qhat-and-kohathites')
jeK=cite('The Jewish Encyclopedia (1906), "Kohath; Kohathites" (E. G. Hirsch and M. Seligsohn)',JE+'9412-kohath-foreignchars-v07p529001-jpg-foreignchars-kohathites')
koh=f"""**Kohath** was the second son of Levi and the grandfather of Aaron and Moses. His descendants, the Kohathites, were one of the three great divisions of the Levites.«mt:Exodus 6:16»«mt:Exodus 6:20»{jeK}

[[picture 1]]

## The man

Little is told of him personally.{ejK} He had four sons, Amram, Izhar, Hebron and Uzziel, and lived 133 years.«mt:Exodus 6:18»

## Bearers of the holy things

In the wilderness the Kohathites camped on the south side of the tabernacle and had charge of the ark, the table, the lampstand, the altars and the sacred vessels.«mt:Numbers 3:29»«mt:Numbers 3:31» The priests covered these first; the Kohathites then carried them, but were not to touch them on pain of death.«mt:Numbers 4:15» Other Levites were given wagons, but Kohath's sons carried their load on the shoulder.«mt:Numbers 7:9»{ejK}

[[picture 2]]

## Korah

Kohath's grandson Korah led a rising against Moses and Aaron.«mt:Numbers 16:1»«mt:Numbers 16:3»

## Later history

When the land was divided, the priestly Kohathites received thirteen towns and the rest of the clan ten.{ejK}{jeK} In the books of Chronicles Kohathites appear as singers and Temple servants from David's time onward, and Heman the singer was one of them.{ejK}

## In legend

Jewish legend praises the family's humility: although they were the aristocrats of their tribe, they carried the ark like ordinary slaves, walking backwards out of respect.{ejK}
"""
ejN=cite('Encyclopaedia Judaica (2007), "Nathan" (S. Abramsky)',EJ+'nathan')
nceN=cite('New Catholic Encyclopedia, "Nathan" (F. Buck)',EJ+'nathan-0')
nat=f"""**Nathan** was a prophet at the court of David and Solomon. He is the prophet who told David, "You are the man."«mt:2 Samuel 12:7»{ejN}

[[picture 1]]

## The house of David

When David wished to house the ark, Nathan at first told him to go ahead. That night he received a different message: it was David's offspring who would build the house, and God would make David's own house and throne firm for ever.«mt:2 Samuel 7:2»«mt:2 Samuel 7:3»«mt:2 Samuel 7:5»«mt:2 Samuel 7:13»«mt:2 Samuel 7:16»

## The poor man's lamb

After David took the wife of Uriah and had Uriah killed, Nathan told him of a rich man who seized a poor man's one ewe lamb. David angrily condemned the man, and so passed judgment on himself.«mt:2 Samuel 12:1»«mt:2 Samuel 12:5»«mt:2 Samuel 12:9» The prophet foretold that the sword would never leave David's house. When David confessed, he told him that his sin was taken away and he would not die.«mt:2 Samuel 12:10»«mt:2 Samuel 12:13»

[[picture 2]]

## Solomon's accession

When Adonijah claimed the throne, Nathan prompted Bathsheba to remind the aged king of his promise to her son, and came in while she was still speaking to support her.{P('1 Kings',1)} David ordered Solomon anointed, and Nathan took part with Zadok the priest.{P('1 Kings',1)}{ejN}

## Writings

Chronicles refers to a record by "Nathan the prophet" of the reigns of David and Solomon.{ejN}{nceN}

## Another Nathan

David also had a son named Nathan, through whom Luke traces the ancestry of Jesus.{P('Luke',3)}{nceN}
"""
nceQ=cite('New Catholic Encyclopedia, "Prisca (Priscilla) and Aquila" (M. Barbero)',EJ+'prisca-pricilla-and-aquila')
aqu=f"""**Aquila** was a Jewish tentmaker from Pontus who, with his wife **Priscilla** (called Prisca in Paul's letters), was among the closest of Paul's fellow workers. The two are always named together.{nceQ}

[[picture 1]]

## Corinth

They had lately come from Italy, because the emperor Claudius had ordered the Jews to leave Rome. Paul, who shared their trade, stayed and worked with them in Corinth.«mt:Acts 18:2»«mt:Acts 18:3»

## Ephesus

They sailed with Paul from Corinth.«mt:Acts 18:18» In Ephesus they heard Apollos, an eloquent preacher who knew only the baptism of John, took him aside and explained the way of God to him more accurately.«mt:Acts 18:24»«mt:Acts 18:26» A congregation met in their house there.{P('1 Corinthians',16)}{nceQ}

[[picture 2]]

## Rome

Writing to the Romans, Paul calls them his fellow workers, says that they "risked their own necks" for his life, and greets the congregation in their house.«mt:Romans 16:3»«mt:Romans 16:4»«mt:Romans 16:5» When or how they took that risk is not known. They are greeted once more in the second letter to Timothy.«mt:2 Timothy 4:19»{nceQ}

## Priscilla's place

Priscilla is usually named before her husband, which may mean that she was the more active of the two.{nceQ}

## Later tradition

Some archaeologists connect the church of Santa Prisca on the Aventine in Rome with the site of their house.{nceQ}

## About the sources

The reference work cited here is Catholic.
"""
ejZ=cite('Encyclopaedia Judaica (2007), "Jezebel"',EJ+'jezebel')
jeZ=cite('The Jewish Encyclopedia (1906), "Jezebel" (E. G. Hirsch and I. M. Price)',JE+'8675-jezebel')
jez=f"""**Jezebel** was a Sidonian princess who became the wife of Ahab, king of Israel. In the books of Kings she is the great enemy of Jehovah's prophets, and her name became a byword for a wicked woman.«mt:1 Kings 16:31»{ejZ}

[[picture 1]]

## Marriage and Baal

She was the daughter of Ethbaal, and her marriage sealed an alliance with Tyre. Ahab served Baal and built him an altar and a temple in Samaria.«mt:1 Kings 16:31»«mt:1 Kings 16:32»{ejZ} Her sons Ahaziah and Jehoram both reigned after their father.{jeZ}

## Against the prophets

She cut off the prophets of Jehovah, while Obadiah hid a hundred of them, fifty to a cave; prophets of Baal and of the Asherah ate at her table.«mt:1 Kings 18:4»«mt:1 Kings 18:19» After Elijah killed the prophets of Baal she swore to take his life, and he fled.«mt:1 Kings 19:1»«mt:1 Kings 19:2»«mt:1 Kings 19:3»

## Naboth's vineyard

When Naboth refused to sell Ahab his vineyard, she wrote letters in the king's name arranging for false witnesses to accuse Naboth, and he was stoned to death.«mt:1 Kings 21:7»«mt:1 Kings 21:8»«mt:1 Kings 21:10»«mt:1 Kings 21:13»{ejZ}

[[picture 2]]

## Death

Years later, as Jehu entered Jezreel, she painted her eyes, adorned her head and taunted him from a window. At his order she was thrown down. Those sent to bury her found only the skull, the feet and the palms of her hands.«mt:2 Kings 9:30»«mt:2 Kings 9:31»«mt:2 Kings 9:33»«mt:2 Kings 9:35» The Encyclopaedia Judaica dates the revolt to 841 BCE and suggests that her adornment may have been a gesture of defiance.{ejZ}

## Her name afterwards

Revelation uses "Jezebel" for a self-styled prophetess in Thyatira.«mt:Revelation 2:20»{ejZ} Jewish legend made her the instigator of Ahab's sins, yet also credited her with one virtue: she joined in mourning when a funeral passed.{ejZ}
"""
ejI=cite('Encyclopaedia Judaica (2007), "Ithamar"',EJ+'ithamar')
jeI=cite('The Jewish Encyclopedia (1906), "Ithamar" (E. G. Hirsch and M. Seligsohn)',JE+'8344')
ith=f"""**Ithamar** was the youngest of the four sons of Aaron and Elisheba, and one of the first priests of Israel.«mt:Exodus 6:23»«mt:Exodus 28:1»

[[picture 1]]

## After the death of his brothers

When Nadab and Abihu died by fire, Moses told Aaron and his two remaining sons, Eleazar and Ithamar, not to show the usual signs of mourning, and instructed them about the offerings.«mt:Leviticus 10:6»«mt:Leviticus 10:12» He was later angry with the two because a goat of the sin offering had been burned.«mt:Leviticus 10:16»

## Duties in the wilderness

The accounts of the tabernacle were drawn up by the Levites under his hand.«mt:Exodus 38:21» The Gershonites and the Merarites did their service in the tent of meeting under his direction.«mt:Numbers 4:28»«mt:Numbers 4:33»

[[picture 2]]

## His line

Eleazar, not Ithamar, was the designated successor to the high priesthood.{ejI} The priestly house of Eli apparently traced its descent to Ithamar.{ejI} The Jewish Encyclopedia accordingly describes the high priesthood as passing to Ithamar's family through Eli until Solomon removed Abiathar and it returned to the line of Eleazar.«mt:1 Kings 2:27»{jeI}

## In legend

Jewish tradition held that Ithamar was the third person to learn the Torah from Moses, after Aaron and Eleazar.{ejI}
"""
pub([
("koh","Kohath","Son of Levi, forefather of the bearers of the ark",koh,[("Levites carrying the Ark of the Covenant","The tribes of Israel on the march with the ark, in an old Dutch engraving."),("Tabernacle model Timna","A modern model of the tabernacle at Timna.")]),
("nat","Nathan the prophet","David's court prophet",nat,[("Nathan rebukes David painting","Nathan confronts David."),("Anointing of Solomon by Zadok and Nathan","The anointing of Solomon.")]),
("aqu","Aquila and Priscilla","Tentmakers and fellow workers of Paul",aqu,[("Paul Aquila and Priscilla tentmakers","Paul with Aquila and Priscilla."),("Santa Prisca Roma","The church of Santa Prisca in Rome.")]),
("jez","Jezebel","Sidonian princess and queen of Israel",jez,[("Jezebel and Ahab painting","Jezebel and Ahab."),("Death of Jezebel Dore","The death of Jezebel.")]),
("ith","Ithamar","Youngest son of Aaron",ith,[("Consecration of Aaron and his sons","Aaron and his sons are consecrated as priests."),("Tabernacle model Timna","A modern model of the tabernacle at Timna.")]),
])
