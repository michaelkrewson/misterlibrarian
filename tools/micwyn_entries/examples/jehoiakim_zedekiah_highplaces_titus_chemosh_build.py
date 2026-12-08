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

# Jehoiakim
ejK=cite('Encyclopaedia Judaica (2007), "Jehoiakim" (J. Liver and S. D. Sperling)',EJ+'jehoiakim')
jko=f"""**Jehoiakim** was king of Judah from 609 to 598 BCE, a son of Josiah who held his throne first as a vassal of Egypt and then of Babylon.{ejK}

[[picture 1]]

## Accession

Pharaoh Neco put him on the throne after capturing his younger brother Jehoahaz, who had reigned three months, and changed his name from Eliakim to Jehoiakim as a mark of his subjection. Egypt also imposed a heavy tribute, which the king raised by taxing the people.{ejK}

## Between two powers

In 605 Babylon defeated Egypt at Carchemish and took control of Syria and Palestine. Jehoiakim submitted, served Babylon for three years and then rebelled.{ejK}

[[picture 2]]

## Jeremiah's charges

The book of Jeremiah denounces him for building a great house, panelled in cedar and painted vermilion, by making people work without wages.«mt:Jeremiah 22:13»«mt:Jeremiah 22:14»«mt:Jeremiah 22:18» When the prophet Uriah spoke against Jerusalem and fled to Egypt, the king had him brought back and killed him.«mt:Jeremiah 26:20»«mt:Jeremiah 26:23» Jeremiah also tells how the king, as a scroll of the prophet's words was read to him, cut it up and burned it.{cite('The Jewish Encyclopedia (1906), "Jehoiakim" (E. G. Hirsch and others)',JE+'8562-jehoiakim')} The story is set against Josiah's very different response to the book found in the temple.{ejK}

## Death

Jeremiah foretold that he would have "the burial of a donkey," dragged out beyond the gates.«mt:Jeremiah 22:19» Kings says that he "slept with his fathers," which suggests a peaceful death, while Chronicles says that Nebuchadnezzar bound him to carry him to Babylon.{ejK} The siege that his rebellion brought on ended in 597, with the surrender and exile of his son Jehoiachin.{ejK}

## In rabbinic legend

Later Jewish tradition made him a figure of extreme and defiant wickedness who was denied an honourable burial.{ejK}
"""
# Zedekiah
ejZ=cite('Encyclopaedia Judaica (2007), "Zedekiah"',EJ+'zedekiah')
zdk=f"""**Zedekiah** was the last king of Judah, reigning from about 597 to 586 BCE, until Babylon destroyed Jerusalem and the Temple.{ejZ}

[[picture 1]]

## A vassal king

He was a son of Josiah, born Mattaniah. Nebuchadnezzar made him king at twenty-one in place of his nephew Jehoiachin and gave him his new name.{ejZ} Ezekiel describes a king of the royal line bound by covenant and oath, over "a low kingdom, not lifting itself up."«mt:Ezekiel 17:13»«mt:Ezekiel 17:14» Circles in Judah still hoped for the return of the exiled Jehoiachin.{ejZ}

## Rebellion

For some years he was loyal. Envoys of neighbouring states met in Jerusalem in about his fourth year to discuss revolt, but nothing came of it. The final rebellion broke out in 589 or 588, apparently with Egyptian support.{ejZ} Ezekiel condemns him for sending to Egypt for horses and troops.«mt:Ezekiel 17:15»

## Zedekiah and Jeremiah

With Babylon attacking, he sent to Jeremiah, hoping for a miracle.«mt:Jeremiah 21:1»«mt:Jeremiah 21:2» The Bible shows him as irresolute: inclined to listen to the prophet, who urged surrender, but afraid of his own officials. Jewish tradition praised him for having Jeremiah rescued from the mire.{ejZ}

## The fall of Jerusalem

[[picture 2]]

An Egyptian force made the Babylonians lift the siege for a time, but they returned. Letters on potsherds found at Lachish reflect the strain of these last days. The city was breached in his eleventh year.{ejZ} He fled, was captured near Jericho and brought to Nebuchadnezzar at Riblah, where his sons were killed before his eyes; he was then blinded and sent in chains to Babylonia, where he died.{ejZ}
"""
# High places
jeH=cite('The Jewish Encyclopedia (1906), "High Place" (E. G. Hirsch)',JE+'7688-high-place')
hp=f"""A **high place** (Hebrew *bamah*, plural *bamot*) was a local place of sacrifice in ancient Israel and its neighbours. The word at first meant something raised, whether a natural height or a built platform.{jeH}

[[picture 1]]

## What they were

Many stood on hills near towns, but the Bible also speaks of them in valleys and cities; the Jewish Encyclopedia argued from this that a high place was a structure and not simply a hilltop. Standing stones and sacred poles were often set beside them, and some had buildings.{jeH} Moab had them too: the word appears in the inscription of its king Mesha.{jeH}

## Accepted worship

In early stories sacrifice at a high place is ordinary. When Saul goes looking for Samuel, he is told that the people have a sacrifice on the high place that day and are waiting for the seer to bless it.«mt:1 Samuel 9:11»«mt:1 Samuel 9:12»«mt:1 Samuel 9:13» Kings explains that the people sacrificed at high places "because a house had not been built for the name of Jehovah," and that Solomon went to Gibeon, "the great high place."«mt:1 Kings 3:2»«mt:1 Kings 3:4»

[[picture 2]]

## Condemnation

The law orders the destruction of the places where the nations served their gods and tells Israel to seek the one place that Jehovah chooses.«mt:Deuteronomy 12:2»«mt:Deuteronomy 12:5» Solomon built high places for foreign gods,«mt:1 Kings 11:7» and Jeroboam made "a house of high places" with priests who were not Levites.«mt:1 Kings 12:31» Even a king judged faithful, Asa, did not remove them.«mt:1 Kings 15:14»

The Jewish Encyclopedia concluded that the high places of Jehovah were originally legitimate and were banned only late in the history of Judah, under the influence of the prophets, because Canaanite practices had corrupted their worship.{jeH} It describes bamot with priests at Dan and Bethel in the northern kingdom. In Judah, Hezekiah is credited with the first step against them, but they were in use again under his successors; Josiah tried to put an end to them, not with complete success.{jeH}
"""
# Titus
nceT=cite('New Catholic Encyclopedia, "Titus, St." (R. G. Boucher)',EJ+'titus-st')
tit=f"""**Titus** was a Gentile Christian who was a companion and helper of the apostle Paul. One of the letters in the New Testament is addressed to him. He is not mentioned in Acts.{nceT}

[[picture 1]]

## At Jerusalem

Paul took him to Jerusalem and records that "not even Titus, who was with me, a Greek, was compelled to be circumcised."{P('Galatians',2)}

## Corinth

At Corinth, where he took over from Timothy, Titus restored obedience and reconciled the church to Paul.{nceT} Paul writes that, having failed to find him at Troas, Paul went on anxiously to Macedonia,{P('2 Corinthians',2)} and that he was comforted when Titus arrived with news of the Corinthians' longing for him.{P('2 Corinthians',7)} Titus also took charge of the collection there for the church in Jerusalem, and returned to complete it "of his own accord."{P('2 Corinthians',8)}

[[picture 2]]

## Crete and after

The letter to Titus calls him "my true child according to a common faith" and says that he was left in Crete to put things in order and appoint elders in every town.{P('Titus',1)} Paul asks him to join him at Nicopolis,«mt:Titus 3:12» and a later notice has him gone to Dalmatia.«mt:2 Timothy 4:10»

## Tradition

Tradition says that he later lived in Crete and died there aged ninety-three. His relics were later moved from Gortyna to Venice. His feast is 6 February.{nceT}

## About the sources

The reference work cited here is Catholic.
"""
# Chemosh
ejC=cite('Encyclopaedia Judaica (2007), "Chemosh" (B. Oded)',EJ+'chemosh')
jeC=cite('The Jewish Encyclopedia (1906), "Chemosh" (M. Jastrow Jr. and G. A. Barton)',JE+'4296-chemosh')
che=f"""**Chemosh** was the chief god of the Moabites, a neighbouring people of ancient Israel.{ejC}

[[picture 1]]

## In the Bible

An old poem calls the Moabites "people of Chemosh."«mt:Numbers 21:29» Solomon built a high place for him on the mountain facing Jerusalem,«mt:1 Kings 11:7» which according to biblical tradition stood until Josiah desecrated it.{ejC} In a dispute over land, Jephthah asks, "Will you not possess what Chemosh your god gives you to possess?"«mt:Judges 11:24» Since he is speaking to the Ammonites, whose god was Milcom,«mt:1 Kings 11:33» this has puzzled readers.{ejC}

## The Mesha Stele

[[picture 2]]

Chemosh is also known from outside the Bible, above all from the inscription of Mesha, king of Moab. There Chemosh was angry with his people and let them become vassals of Israel, then sent Mesha to fight and win it back.{jeC} Mesha credits him with the victories, built him a high place at Dibon and devoted the Israelite town of Nebo to him with part of the spoil.{ejC}

## Nature of the god

Some scholars have seen him as a god of war; others, from a Mesopotamian list that equates him with Nergal, as a god of the underworld. The origin of his name is unknown.{ejC}

## Sacrifice

When Mesha, king of Moab, saw that a war against him was too strong, he offered his firstborn son on the city wall, and Israel withdrew.«mt:2 Kings 3:4»«mt:2 Kings 3:26»«mt:2 Kings 3:27» The verse does not name the god; the Jewish Encyclopedia took it as showing that human sacrifice could be offered to Chemosh in a crisis.{jeC}
"""
pub([
("jko","Jehoiakim","The king of Judah who burned Jeremiah's scroll",jko,[("Jehoiakim burns the scroll","The king burns Jeremiah's scroll."),("Babylonian Chronicle tablet British Museum Nebuchadnezzar","A tablet of the Babylonian Chronicle.")]),
("zdk","Zedekiah (king of Judah)","The last king of Judah",zdk,[("Lachish letters","One of the Lachish letters, written in the last days of Judah."),("Zedekiah blinded","The punishment of Zedekiah.")]),
("hp","High Places (Bamot)","The local shrines of Israel and why they were banned",hp,[("Tel Dan altar","The sacred precinct at Tel Dan."),("Gezer standing stones","Standing stones at Gezer.")]),
("tit","Titus (companion of Paul)","Paul's envoy to Corinth and Crete",tit,[("Saint Titus","Saint Titus."),("Basilica of Saint Titus Gortyna","The ruined church of Saint Titus at Gortyna, Crete.")]),
("che","Chemosh","The national god of Moab",che,[("Dhiban Jordan","The site of Dibon in Jordan."),("Mesha Stele Louvre","The Mesha Stele in the Louvre.")]),
])
