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

# Sons of the prophets
ejS=cite('Encyclopaedia Judaica (2007), "Prophets and Prophecy"',EJ+'prophets-and-prophecy')
jeS=cite('The Jewish Encyclopedia (1906), "Prophets and Prophecy" (E. G. Hirsch, J. F. McCurdy and J. Jacobs)',JE+'12389-prophets-and-prophecy')
sons=f"""The **sons of the prophets** were bands or guilds of prophets in ancient Israel, seen mostly in the stories of Elijah and Elisha. The Hebrew phrase, ''benei ha-nevi'im'', is also rendered "disciples of the prophets".{ejS}

[[picture 1]]

## Earlier bands

Bands of prophets already appear in the time of Samuel. Saul meets one coming down from a high place with harp, tambourine, flute and lyre, and prophesies among them, so that people ask, "Is Saul also among the prophets?"«mt:1 Samuel 10:5»«mt:1 Samuel 10:10»«mt:1 Samuel 10:11»

## Around Elijah and Elisha

There were groups at Bethel and Jericho, who knew beforehand that Elijah would be taken away.«mt:2 Kings 2:3»«mt:2 Kings 2:5» Fifty of them watched from a distance at the Jordan,«mt:2 Kings 2:7» and afterwards acknowledged Elisha: "The spirit of Elijah has come to rest on Elisha."«mt:2 Kings 2:15»

## How they lived

Some were married. The widow of one came to Elisha because a creditor was about to take her two children as slaves.«mt:2 Kings 4:1» At Gilgal they sat before Elisha and ate together in a time of famine.«mt:2 Kings 4:38»{ejS} When their dwelling grew too narrow they went to the Jordan to cut timber for a new one, and there Elisha made a borrowed iron axe head float.«mt:2 Kings 6:1»«mt:2 Kings 6:5»«mt:2 Kings 6:6»

[[picture 2]]

## Public acts

One of them, by a staged wounding, led the king of Israel to pronounce judgment on himself.«mt:1 Kings 20:35»«mt:1 Kings 20:40»«mt:1 Kings 20:41»«mt:1 Kings 20:42» Elisha sent another with a flask of oil to anoint Jehu,«mt:2 Kings 9:1» and one of the men with Jehu afterwards called the visitor a "madman."«mt:2 Kings 9:11»

## Assessment

The Jewish Encyclopedia regarded these guilds as the forerunners of the professional prophets of later times. It thought they arose to support the exclusive worship of Jehovah, were most active in times of national or religious danger, and in time declined into mere professionals.{jeS}
""".replace("''benei ha-nevi'im''","*benei ha-nevi'im*")
# Zerah
ejZ=cite('Encyclopaedia Judaica (2007), "Zerah"',EJ+'zerah')
zer=f"""**Zerah** was a son of Judah and Tamar, the twin brother of Perez, and the ancestor of the Zerahite clan of Judah.«mt:Numbers 26:20»{ejZ}

[[picture 1]]

## The birth

During the birth one child put out a hand, and the midwife tied a scarlet thread on it, saying, "This one came out first."«mt:Genesis 38:28» But he drew back his hand and his brother was born before him. The first was named Perez, "breach," and the child with the thread was named Zerah.«mt:Genesis 38:29»«mt:Genesis 38:30»

## The name

The origin of the name is uncertain. It may mean "rising sun" or "brightness," or possibly "crimson," which would connect it with the thread.{ejZ}

## The clan

Zerah is among those who came to Egypt with Jacob,«mt:Genesis 46:8»«mt:Genesis 46:12» and his clan is counted in the census taken on the plains of Moab.«mt:Numbers 26:3»«mt:Numbers 26:20» One of its members was Achan, who took from the devoted things and was stoned for it.«mt:Joshua 7:1»«mt:Joshua 7:25»«mt:Joshua 7:18»«mt:Joshua 7:24»

The Encyclopaedia Judaica notes that the story of the twins resembles that of Jacob and Esau, and suggests that it may recall a time when the clan of Zerah stood above that of Perez, before Perez displaced it.{ejZ}

## Others of the name

The Bible has other Zerahs, among them an Edomite chief, grandson of Esau,«mt:Genesis 36:13» a son of Simeon, a Levite, and Zerah the Cushite, named in Chronicles.{ejZ}
"""
# Geshur
jeG=cite('The Jewish Encyclopedia (1906), "Geshur, Geshurites" (E. G. Hirsch and M. Seligsohn)',JE+'6640-geshur-geshurites')
ges=f"""The **Geshurites** were the people of Geshur, a small state east of the Sea of Galilee, in the north of Bashan, next to the region of Argob and the lands of Aram.{jeG}{cite('New Catholic Encyclopedia, "Aramaeans"',EJ+'aramaeans')} The Bible also gives the same name to a quite different people in the far south.

[[picture 1]]

## In the conquest

Geshur marks the limit of Jair's conquest in Bashan.«mt:Deuteronomy 3:14» The land was allotted to the eastern half of Manasseh,{jeG} but Joshua records that the Israelites "did not dispossess the Geshurites or the Maacathites; but Geshur and Maacath have dwelt in the midst of Israel to this day."«mt:Joshua 13:13»

## The kingdom of Talmai

In David's time Geshur was an independent kingdom.{jeG} David married Maacah, daughter of its king Talmai, and she bore Absalom.«mt:2 Samuel 3:3» After having his half-brother Amnon killed,«mt:2 Samuel 13:28»«mt:2 Samuel 13:29» Absalom fled to his grandfather and stayed three years,«mt:2 Samuel 13:37»«mt:2 Samuel 13:38» until Joab brought him back to Jerusalem.«mt:2 Samuel 14:23» He later spoke of it as "Geshur in Aram."«mt:2 Samuel 15:8»

[[picture 2]]

## Where it was

The Jewish Encyclopedia placed Geshur on the plateau of the Leja, in the middle of the Hauran.{jeG} That was a judgment of 1906, and it puts the land farther east than the description just given.

## The southern Geshurites

A second group of this name lived in the desert between Philistia and Arabia.{jeG} Joshua lists them with the Philistine regions as land still to be taken,«mt:Joshua 13:2» and David raided them, along with the Gizrites and Amalekites, while he was living among the Philistines.«mt:1 Samuel 27:7»«mt:1 Samuel 27:8»
"""
# Tax collectors
nceT=cite('New Catholic Encyclopedia, "Publicans" (J. M. Dougherty)',EJ+'publicans')
jeP=cite('The Jewish Encyclopedia (1906), "Publican" (C. H. Toy and J. Jacobs)',JE+'12430-publican')
jeT=cite('The Jewish Encyclopedia (1906), "Tax-Gatherers" (J. Jacobs and I. Broydé)',JE+'14273-tax-gatherers')
tax=f"""**Tax collectors**, also called "publicans", gathered tolls and customs dues in the Roman world. In Judea and Galilee they were widely despised, and the Gospels often name them together with sinners.«mt:Matthew 9:10»

[[picture 1]]

## The system

Rome's governors collected the land and poll taxes themselves but leased out the customs duties, market tolls and similar charges.{jeT} The state usually auctioned such rights to rich contractors, who employed local agents to do the collecting. Strictly the contractors were the *publicani*; the men met in the Gospels are mostly their subordinates, who examined goods and set their value more or less as they pleased.{nceT}

## Why they were hated

Because the duties depended on the value placed on goods, the system invited extortion.{jeP} Jews had a further grievance: the collector served a foreign power at his neighbours' expense.{jeP}{nceT} Rabbinic law classed tax gatherers with robbers, disqualified them as judges and witnesses, and forbade taking their money as alms.{jeT}

## In the Gospels

Tax collectors came to John the Baptist for baptism«mt:Luke 3:2»«mt:Luke 3:3» and were told, "Collect nothing more than what you have been ordered to."«mt:Luke 3:12»«mt:Luke 3:13» Jesus called one from his tax booth to follow him: Levi in Mark and Luke,«mt:Mark 2:14»«mt:Luke 5:27» Matthew in the Gospel of Matthew.«mt:Matthew 9:9»«mt:Matthew 10:3» He ate with them, to the scandal of some,«mt:Mark 2:16» and was called "a friend of tax collectors and sinners."«mt:Matthew 11:19»

[[picture 2]]

In his parable of two men praying in the temple, it is the tax collector, asking only for mercy, who goes home justified rather than the Pharisee.«mt:Luke 18:13»«mt:Luke 18:14» Zacchaeus, a rich chief tax collector at Jericho,«mt:Luke 19:1» promised half his goods to the poor and fourfold repayment to anyone he had defrauded.«mt:Luke 19:2»«mt:Luke 19:8»

## Earlier tax farming

The practice was old in the land. Under the Ptolemies the taxes of each city were leased yearly to the highest bidder, and Joseph son of Tobiah held the revenues of the whole region for twenty-two years and grew very rich.{jeT}
"""
# Girgashites
ejG=cite('Encyclopaedia Judaica (2007), "Girgashites"',EJ+'girgashites')
jeGi=cite('The Jewish Encyclopedia (1906), "Girgashites" (E. G. Hirsch and M. Seligsohn)',JE+'6688-girgashites')
gir=f"""The **Girgashites** were one of the peoples the Bible lists as inhabiting Canaan before the Israelites. They are known almost only as a name in such lists.«mt:Deuteronomy 7:1»{ejG}

[[picture 1]]

## In the Bible

The table of nations makes "the Girgashite" a descendant of Canaan.«mt:Genesis 10:16» The name appears among the peoples whose land is promised to Abraham,«mt:Genesis 15:21» among the "many nations" that Israel is to displace,«mt:Deuteronomy 7:1» and in Joshua's assurance before the crossing of the Jordan.«mt:Joshua 3:10» No story of the conquest tells of a battle with them in particular, but Joshua's speech to the tribes at Shechem counts«mt:Joshua 24:1» them among those who fought at Jericho and were defeated.«mt:Joshua 24:11»{ejG} In Hebrew the name occurs only in the singular, with "the."{jeGi}

## Where they lived

The Bible does not say. The one thing the Jewish Encyclopedia found certain is that their land lay west of the Jordan.{jeGi} The first-century historian Josephus wrote that nothing but the name was then known of them.{jeGi}

## Possible origins

They have been identified, with no certainty, with the Qaraqisha, allies of the Hittites in their wars with Ramesses II. If that is right, they may have been among peoples who moved south from Anatolia when the Hittite empire fell about 1200 BCE. A personal name of similar form occurs in texts from Ugarit, though its connection with the people is unknown, and the ending of the name suggests a Hurrian origin.{ejG}
"""
pub([
("sons","Sons of the Prophets","The prophetic guilds around Elijah and Elisha",sons,[("Elisha floating axe head","Elisha makes the axe head float."),("Jehu anointed king","The anointing of Jehu.")]),
("zer","Zerah (son of Judah)","Tamar's twin who wore the scarlet thread",zer,[("Judah and Tamar painting","Judah and Tamar, the parents of Zerah.")]),
("ges","Geshurites","The little kingdom of Absalom's grandfather, and a southern namesake",ges,[("Kursi eastern shore Sea of Galilee","The eastern side of the Sea of Galilee."),("David and Absalom reconciliation","David reconciled with Absalom after his return from Geshur.")]),
("tax","Tax Collectors (Publicans)","The despised toll gatherers of the Gospels",tax,[("Caravaggio Calling of Saint Matthew","Caravaggio, The Calling of Saint Matthew."),("Pharisee and the Publican Tissot","The Pharisee and the tax collector.")]),
("gir","Girgashites","A people of Canaan known chiefly from lists",gir,[("Tell es-Sultan Jericho aerial","The mound of ancient Jericho, where Joshua's speech places them in battle.")]),
])
