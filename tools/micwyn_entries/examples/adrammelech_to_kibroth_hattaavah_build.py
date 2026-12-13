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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)

jA=ej('adrammelech','Adrammelech','Yuval Kamrat and S. David Sperling')
ad=f"""**Adrammelech** is a name the Hebrew Bible gives to two figures: a god worshiped by settlers in Samaria, and a son of Sennacherib king of Assyria who helped to kill his father.{jA}

## The god of Sepharvaim

The book of Kings reports that the people of Sepharvaim, settled in Samaria after its fall, worshiped Adrammelech together with Anammelech (2 Kings 17:31).{jA} Kamrat and Sperling write in the Encyclopaedia Judaica that no Assyrian or Babylonian god is known by this name.{jA} An older proposal corrected it to Adad-melech, on the strength of inscriptions from Gozan that were thought to name a god Adad-Milki, but that reading now seems doubtful.{jA} The second part of the name is probably the Hebrew word for *king*, so that it could mean *the glorious one is king*; a connection with the god Molech cannot be ruled out.{jA}

## The son of Sennacherib

"And as he was bowing down in the house of Nisroch his god, Adrammelech and Sharezer his sons struck him with the sword; and they escaped to the land of Ararat. And Esarhaddon his son reigned in his place."«mt:2 Kings 19:37» Isaiah tells the same event (Isaiah 37:38).{jA}

Cuneiform evidence gives the killer's name as Arda-Mulissi, *servant of Mulissu*, Mulissu being the Assyrian name of the goddess Ninlil.{jA} The account follows directly on Sennacherib's return to Nineveh,«mt:2 Kings 19:36» but many years lay between the campaign against Judah, about 701 BC, and the king's death in 681 BC; the Encyclopaedia Judaica holds that the Bible draws the two together to show Isaiah's prophecy fulfilled.{jA}
"""

iAs=isb('A/asia','Asia','E. J. Banks')
asi=f"""**Asia**, in the New Testament, is the Roman province of that name, which took in most of western Asia Minor.{iAs}

## The province

The province included Mysia, Caria and part of Phrygia, several independent cities on the coast, the Troad, and apparently islands such as Lesbos, Samos, Patmos and Cos.{iAs} Its borders were vague even to the ancients and kept shifting.{iAs} Attalus III, king of Pergamum, left his kingdom to Rome in 133 BC, and the province was formed in 129 BC.{iAs} Pergamum was the first capital; under Augustus the seat of government moved to Ephesus, with Smyrna an important rival.{iAs}

The governor was a proconsul, chosen by lot by the Roman senate from former consuls, who seldom served more than a year.{iAs} A provincial assembly met each year under an officer called the asiarch.{iAs} In AD 285 the province was much reduced.{iAs}

## In the New Testament

People from Asia were among those in Jerusalem at Pentecost,«mt:Acts 2:9» and men from Asia disputed with Stephen.«mt:Acts 6:9» Paul and his companions were once "hindered by the Holy Spirit from speaking the word in Asia".«mt:Acts 16:6» Later Paul stayed two years at Ephesus, "so that all those living in Asia heard the word of the Lord".«mt:Acts 19:10» The silversmith Demetrius complained that Paul had persuaded a crowd in "nearly all Asia",«mt:Acts 19:26» while some of the Asiarchs, who were Paul's friends, urged him not to risk himself in the theater.«mt:Acts 19:31»

The first letter of Peter is addressed to exiles in several regions, Asia among them,{P("1 Peter",1)} and the book of Revelation to "the seven congregations in Asia".{P("Revelation",1)}
"""

iPa=isb('P/paddan-aram','Paddan-aram','W. M. Christie'); jeA=cite('Jewish Encyclopedia, "Aram-naharaim" (M. Jastrow, Jr., and G. A. Barton)',JE+'1701-aram-naharaim')
ar=f"""**Aram-naharaim**, literally *Aram of the two rivers*, is a Hebrew name for a region, somewhat ill-defined, in the lands around the Euphrates.«mt:Genesis 24:10»{jeA}

## In the Bible

Abraham's servant went to Aram-naharaim, to the city of Nahor, to find a wife for Isaac.«mt:Genesis 24:10» Balaam was hired from Pethor of Aram-naharaim to curse Israel.«mt:Deuteronomy 23:4» A king of Aram-naharaim ruled over Israel for eight years until Othniel delivered them.{P("Judges",3)} The heading of Psalm 60 speaks of David fighting with Aram-naharaim and Aram-zobah,«mt:Psalms 60:1» and there, as in 1 Chronicles 19:6, the name is used of the region beyond the Euphrates.{jeA} In the New Testament, Stephen says that the God of glory appeared to Abraham "when he was in Mesopotamia, before he settled in Haran".«mt:Acts 7:2»

## The two rivers

Jastrow and Barton report that the name suggested to the ancients the land between the Euphrates and the Tigris, while modern writers have proposed other pairs, such as the Euphrates and the Habur, or the Euphrates and the Orontes.{jeA} They think it likely that the Hebrew dual form is artificial, and that the country is the one the Egyptians called Naharin, *the land of the rivers*, which reached well to either side of the Euphrates.{jeA}

## Paddan-aram

Genesis also speaks of Paddan-aram: Isaac married Rebekah, daughter of Bethuel the Aramean of Paddan-aram,«mt:Genesis 25:20» and Jacob was later sent there to take a wife.«mt:Genesis 28:2» The International Standard Bible Encyclopedia explains that *paddan* appears in Assyrian word lists as an equivalent of *field*, so that the name would be *the field of Aram*, and that the ancient versions identify it with the district of Haran.{iPa}
"""

iBr=isb('B/brook-of-egypt-the','Brook of Egypt, The','M. G. Kyle')
br=f"""**The Brook of Egypt** is the desert watercourse that the Hebrew Bible names as the south-western limit of the land of Israel.«mt:Numbers 34:5»{iBr}

## The boundary

In the description of the land's borders, the line turns from Azmon to the Brook of Egypt and ends at the sea.«mt:Numbers 34:5»«mt:Joshua 15:4» The territory of Gaza reached to it,«mt:Joshua 15:47» and the great assembly at Solomon's festival came from as far as Lebo-hamath in the north to the Brook of Egypt in the south.«mt:1 Kings 8:65» Isaiah 27:12 also names it, and the covenant with Abram speaks, with a different Hebrew word, of the land *from the river of Egypt* to the Euphrates.«mt:Genesis 15:18»{iBr}

## Identification and course

The brook was not a stream of Egypt itself but a wady near the Egyptian borderland, usually identified with the Wadi el-Arish.{iBr} It comes down from the plateau of et-Tih in the Sinai peninsula and reaches the Mediterranean after a course of about 140 miles through desert.{iBr} Such wadis are usually dry, but after cloudbursts in the hills they can become raging rivers with little warning.{iBr}

M. G. Kyle observes that the Pentateuch calls the streams of Egypt by an Egyptian loanword but never uses it of this wady, and argues from the consistency that the writer knew Egyptian usage.{iBr}
"""

iKi=isb('K/kibroth-hattaavah','Kibroth-hattaavah')
ki=f"""**Kibroth-hattaavah** (*the graves of craving*) was a camp of the Israelites in the wilderness, named for those who died there after longing for meat.«mt:Numbers 11:34»

## The event

After the people complained about their food, a wind drove quail in from the sea and let them fall around the camp.«mt:Numbers 11:31» The people gathered them for two days and a night;«mt:Numbers 11:32» while the meat was still between their teeth, Jehovah struck them with a very great blow.«mt:Numbers 11:33» "And the name of that place was called Kibroth-hattaavah — the Graves of Craving — because there they buried the people who had craved."«mt:Numbers 11:34»

## In later passages

From Kibroth-hattaavah the people set out for Hazeroth.«mt:Numbers 11:35»«mt:Numbers 33:17» The list of the wilderness stages places it next after the wilderness of Sinai,«mt:Numbers 33:16» and the International Standard Bible Encyclopedia describes it as one day's journey from there.{iKi} Moses later recalls it with Taberah and Massah as a place where Israel provoked Jehovah.«mt:Deuteronomy 9:22»
"""

pub([("adrammelech","Adrammelech","A god of Sepharvaim, and a son of Sennacherib",ad,[]),
("asia-province","Asia (Roman province)","The province of western Asia Minor in the New Testament",asi,[]),
("aram-naharaim","Aram-naharaim","The land of the rivers, where Abraham's kindred lived",ar,[]),
("brook-of-egypt","The Brook of Egypt","The south-western border of the land",br,[]),
("kibroth-hattaavah","Kibroth-hattaavah","The wilderness camp called the graves of craving",ki,[])])
