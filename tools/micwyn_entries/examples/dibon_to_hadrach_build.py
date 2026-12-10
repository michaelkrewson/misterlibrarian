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

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iDi=isb('D/dibon-dibon-gad','Dibon; Dibon-gad','W. Ewing'); jDi=ej('dibon','Dibon','Y. Aharoni and S. Gibson')
iSu=isb('S/shushan','Shushan','T. G. Pinches'); jSu=ej('shushan','Shushan','M. Avi-Yonah')
iBe=isb('B/bethphage','Bethphage','E. W. G. Masterman'); jBe=ej('bethphage','Bethphage','M. Avi-Yonah and S. Gibson')
iHz=isb('H/hazeroth','Hazeroth'); jHz=ej('hazeroth','Hazeroth','M. Avi-Yonah')
iHa=isb('H/hadrach','Hadrach'); jHa=ej('hadrach','Hadrach','M. Avi-Yonah')

di=f"""**Dibon** was an important city of Moab north of the Arnon, on the King's Highway; the Israelites camped there on the way to the plains of Moab, the tribe of Gad built it, and the Moabite king Mesha made it his capital; the Mesha Stele was found there.«mt:Numbers 33:45»«mt:Numbers 32:34»«mt:Joshua 13:17»{iDi}{jDi}

## In the Bible

Israel's itinerary reads: "they journeyed from Iyim, and camped in Dibon-gad."«mt:Numbers 33:45» In the song about Sihon's conquest, "Heshbon has perished — as far as Dibon".«mt:Numbers 21:30» "The children of Gad built Dibon, and Ataroth, and Aroer",«mt:Numbers 32:34» while the tableland list that includes Heshbon and "all its cities that are in the tableland" continues with "Dibon".«mt:Joshua 13:17» The reference works also cite the oracles of Isaiah and Jeremiah that name Dibon as a Moabite city, and a post-exilic Dibon in Judah named in Nehemiah.

## Dibon in the reference works

W. Ewing, in the International Standard Bible Encyclopedia, writes that Dibon was a city of Moab taken by the Amorites, given to the tribe of Gad (whence the name Dibon-gad) but reckoned to Reuben in the book of Joshua, and that it changed hands several times between Moab and Israel along with other cities north of the Arnon. Ewing says that Mesha claims it on the Moabite Stone, and that the form Dimon in Isaiah may have been given to resemble the Hebrew word for "blood." Ewing identifies it with the modern Dhiban, about 4 miles north of Aroer, on the line of the old Roman road, says the ruins on two adjacent knolls are of no importance, and notes that the Moabite Stone was found near Dibon. Ewing lists as a second Dibon a town in Judah occupied after the exile, perhaps the same as Dimonah, unidentified.{iDi}

Y. Aharoni and S. Gibson, in the Encyclopaedia Judaica, place the city in the Moabite tableland north of the Arnon on the King's Highway, and identify it with modern Dhiban, 13 miles (21 km) east of the Dead Sea and 3 miles (5 km) north of the Arnon. They report that the Mesha Stele was discovered at Dibon in 1868, that Mesha called himself "the Dibonite," and that after his rebellion against Israel (about 850 BC) he built the "Qarhoh," apparently the main citadel, with a high place to Chemosh, god of Moab. The entry says Dibon came under Assyrian domination in 731 BC, paying tribute to Tiglath-pileser III, and fell in 582 BC at the time of the revolt against Nebuchadnezzar. Excavations from the 1950s, directed by Fred V. Winnett and later William H. Morton with A. D. Tushingham, found levels from the Early Bronze Age through the Moabite period and the Nabatean, Roman, Byzantine and Umayyad periods, including a Moabite palace with an adjoining sanctuary and a sequence of sacred buildings: a Roman temple on a Nabatean temple's foundations and a Byzantine church beside them. The entry also says Dibon was an important place under the Nabateans and that Eusebius calls it a big village near the Arnon, and gives the post-exilic Dibon of Nehemiah as probably the same as Dimonah in the Negev district of Judah.{jDi}

## Location

The two works agree on Dhiban as the site and on the second, Judahite Dibon, which both connect with Dimonah. They give different reference points for the position: Ewing says about 4 miles north of Aroer, while Aharoni and Gibson say 3 miles north of the Arnon.{iDi}{jDi}
"""

su=f"""**Susa** (Hebrew *Shushan*) was the capital of Elam and one of the capitals of the Persian Empire, in the southwest of modern Iran, on a river that Pinches calls the Kerkha and Avi-Yonah the Shaur, and the setting of the book of Esther and of Daniel's vision of the Ulai.«mt:Daniel 8:2»{P("Esther",1)}{P("Nehemiah",1)}{iSu}{jSu}

## In the Bible

The books of Esther and Nehemiah place events in "Susa the citadel": King Ahasuerus "sat on the throne of his kingdom, which was in Susa the citadel,"{P("Esther",1)} and the account of the king's banquet names "all the people who were found in Susa the citadel".{P("Esther",1)} Nehemiah says, "I was in Susa the citadel",{P("Nehemiah",1)} when he received news of Jerusalem. In Daniel's vision, "I was in Susa the citadel, which is in the province of Elam",«mt:Daniel 8:2» by the watercourse Ulai. Mordecai is introduced in the story as a Jewish man who "was in Susa the citadel".«mt:Esther 2:5»

## Susa in the reference works

T. G. Pinches, in the International Standard Bible Encyclopedia, identifies the city with the modern Shush in southwestern Persia, a series of ruin mounds, calls the ancient etymologies "city of lilies" or "of horses" probably worthless, and reports Sayce's proposal that the name means "the old" city. Pinches describes ruins covering about 2,000 hectares, divided by French explorers into the citadel mound of the Achemenian period, the Royal City with the Apadana and the remains of the palace of Darius and his successors, and artisans' districts. Pinches lists the monuments found there, including the stele of Naram-Sin, the obelisk inscribed with the laws of Hammurabi, and other objects carried off from Babylonia by an Elamite king, and says Shushan was captured and destroyed by the Assyrian king Assur-bani-apli about 640 BC, recovered, and became the summer residence of the Persian kings and the home of Ahasuerus and Queen Esther.{iSu}

M. Avi-Yonah, in the Encyclopaedia Judaica, describes an acropolis mound of 450 by 250 m and a "royal city" with a keep, excavated from 1851-52 by Loftus and Williams, then by Dieulafoy and, from 1897, by de Morgan and others for the French mission to Persia, with the earliest remains from the fourth millennium BC. Avi-Yonah says Shushan became the capital of Elam about 3000 BC, passed to the Akkadians and to Ur III, was the capital of a powerful Elamite kingdom from 1350 to 1150 BC, and was destroyed in 645 BC by Ashurbanipal. Avi-Yonah adds that the city was taken by Cyrus, chosen by Darius I as winter residence and as the start of the royal road to Sardis, that Darius' palace was destroyed by fire under Artaxerxes I and rebuilt under Artaxerxes II Mnemon, and that Alexander arranged there in 324 BC a mass marriage of Macedonians with Asiatic women. Under the Seleucids and Parthians, Avi-Yonah says, it was a Greek city called Seleukeia on the Eululaios; the Sassanid king Shapur II destroyed and rebuilt it, and the city resisted the Arabs in 638. Avi-Yonah reports the tomb called Nabi Danyal, a Jewish quarter, the estimate of about 7,000 Jews and 14 synagogues by Benjamin of Tudela in about 1167, and the name Shushan for the eastern gate of the Temple in Jerusalem, in a citation from the Talmudic literature.{jSu}

## Dates and accounts

The two works agree that the Persian kings used Susa as a residence and that the Assyrians destroyed it under Ashurbanipal, though they differ: Pinches calls it the summer residence and Avi-Yonah says Darius chose it as a winter residence, and Pinches dates the destruction about 640 BC while Avi-Yonah says 645 BC. Pinches stresses the monuments found and the city's gods; Avi-Yonah adds the later Seleucid, Sassanid and Jewish history.{iSu}{jSu}
"""

be=f"""**Bethphage** was a village on the Mount of Olives near Jerusalem, named in the Gospels as the place where Jesus sent two disciples ahead when he drew near the city before his entry.«mt:Matthew 21:1»«mt:Mark 11:1»«mt:Luke 19:29»{iBe}{jBe}

## In the Bible

All three accounts name it on the approach to Jerusalem. Jesus drew near "to Jerusalem and came to Bethphage, at the Mount of Olives",«mt:Matthew 21:1» "to Bethphage and Bethany, at the Mount of Olives",«mt:Mark 11:1» and "Bethphage and Bethany",«mt:Luke 19:29» and sent two disciples from there.

## Bethphage in the reference works

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the name as Aramaic for "place of young figs" and places the village near the Mount of Olives and the road from Jerusalem to Jericho, mentioned together with Bethany. Masterman says that Talmudic passages place it near but outside Jerusalem, at the Sabbatical distance limit east of the city and surrounded by a wall, that medieval Bethphage lay between the summit and Bethany, and that the site is now enclosed by the Roman Catholics. Masterman judges it most probable that the New Testament village occupied the summit itself, where the village of Kefr et Tur stands, and more probable than the suggestion that Abu Dis is the site.{iBe}

M. Avi-Yonah and S. Gibson, in the Encyclopaedia Judaica, describe a village on the Mount of Olives in the immediate vicinity of Jerusalem, named for green figs, surrounded by a wall in ancient times, and marking the eastern confines of Jerusalem in the Second Temple period. They say a church existed there in the Byzantine period and that pilgrims used it as a last stop on the way to Jerusalem, that the Crusaders put up many buildings, notably the Chapel of the Savior, and that the site is identified with a village, apparently et-Tur, on the southern of the three hills of the Mount of Olives. They add that an ancient tradition places the burial of the prophetess Huldah there, and that excavations uncovered the lower part of a largely rock-hewn Byzantine building used as an oil press.{jBe}

## Location

The two works agree on the wall, the Talmudic boundary role and the connection with figs, and both appear to name the same modern village (Kefr et Tur in Masterman's spelling), though Masterman places it on the summit and Avi-Yonah and Gibson on the southern of the three hills.{iBe}{jBe}
"""

hz=f"""**Hazeroth** was a camp of the Israelites in the wilderness after Kibroth-hattaavah, where the people stopped before moving on to the wilderness of Paran; the name is also borne by a place on the Samaria ostraca.«mt:Numbers 11:35»«mt:Numbers 12:16»«mt:Numbers 33:17»{iHz}{jHz}

## In the Bible

"From Kibroth-hattaavah the people set out for Hazeroth".«mt:Numbers 11:35» There "Miriam spoke against Moses — and Aaron — on account of the Cushite woman he had taken",«mt:Numbers 12:1» and afterward "the people set out from Hazeroth, and camped in the wilderness of Paran."«mt:Numbers 12:16» The itinerary repeats the order: "they journeyed from Kibroth-hattaavah, and camped in Hazeroth",«mt:Numbers 33:17» and "they journeyed from Hazeroth, and camped in Rithmah."«mt:Numbers 33:18» The opening words of Deuteronomy list the place again: "Hazeroth and Di-zahab".{P("Deuteronomy",1)}

## Hazeroth in the reference works

The International Standard Bible Encyclopedia entry (unsigned) gives the Hebrew *chatseroth* the meaning "enclosures" and calls the place a camp of the Israelites, the third from Sinai. It identifies Hazeroth with 'Ain Chadrah ("spring of the enclosure"), 30 miles northeast of Jebel Musa, on the way to the Arabah.{iHz}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it the second station on the journey eastward from Mount Sinai to Ezion-geber, between Kibroth-hattaavah and Rithmah in the wilderness of Paran. Avi-Yonah says its identification depends on the location of Mount Sinai: those who accept the traditional Jebel Musa identify Hazeroth with an oasis northwest of Dhahab, while others who place Sinai at another mountain locate Hazeroth at another spring of the same name near it; the Jebel Musa option appears to match the spring 'Ain Chadrah that the International Standard Bible Encyclopedia names. Avi-Yonah adds that a Hazeroth is mentioned on the Samaria ostraca among the places paying tribute of wine and oil to Samaria in the time of the Israelite kingdom, possibly a village 3 miles (5 km) north of Shechem.{jHz}

## Count and site

The works differ on the order: the International Standard Bible Encyclopedia counts Hazeroth as the third camp from Sinai, while the Encyclopaedia Judaica counts it as the second. They agree in tying the site to a spring near the route from Sinai, though the Judaica entry makes the site depend on the location of Sinai.{iHz}{jHz}
"""

ha=f"""**Hadrach** was a land and city in Syria, named once in the Bible together with Damascus, Hamath, Tyre and Sidon, and attested in Assyrian documents and an inscription of Zakir, king of Hamath, of the eighth century BC.«mt:Zechariah 9:1»{iHa}{jHa}

## In the Bible

The oracle opens: "A burden: the word of Jehovah is in the land of Hadrach, and Damascus is its resting place".«mt:Zechariah 9:1» The reference works group the land with Hamath, Tyre and Sidon.{iHa}{jHa} The Encyclopaedia Judaica adds that some scholars emend a phrase in Ezekiel's description of the northern border, which the verse gives as "the way of Hethlon",«mt:Ezekiel 47:15» to read Hadrach-Hethlon.{jHa}

## Hadrach in the reference works

The International Standard Bible Encyclopedia entry (unsigned) says "the land of Hadrach" is mentioned only once in Scripture, grouped with Damascus, Hamath, Tyre and Sidon, and may safely be identified with the Hatarikka of the Assyrian inscriptions, against which Assur-dan III made expeditions in his first year (772 BC), eighth and eighteenth years. It adds that the name also appears in inscriptions of Tiglath-pileser III, and says they place it in the north of Lebanon.{iHa}

M. Avi-Yonah, in the Encyclopaedia Judaica, says the identification of this city in Syria is established by the biblical reference in Zechariah. Avi-Yonah says the city Hazrak is mentioned in an inscription of Zakir, king of Hamath, about 780 BC, who captured it and resisted a coalition of northern kings, that the Assyrians stormed it three times in the eighth century before Tiglath-pileser III conquered it about 738 BC and made it an Assyrian province, and that an Assyrian governor is found there in 689 BC. Since Hadrach appears in Assyrian documents with Mount Saua, Avi-Yonah says, scholars locate the land between the valley of Unqi in the north, Hamath in the south and the Orontes in the west; the site of the city is disputed, most likely Kharake near Mu'arat e-Nu'aman. Avi-Yonah adds a Talmudic note that places Hadrach near Damascus, a medieval seat of a Gaon and his yeshivah called Hadrach, and the later reports of travelers of the sixteenth and seventeenth centuries.{jHa}

## Location

The International Standard Bible Encyclopedia gives the Assyrian form Hatarikka, and the Encyclopaedia Judaica the Hazrak of Zakir's inscription. They locate it differently: the International Standard Bible Encyclopedia reports the inscriptions placing it in the north of Lebanon, while the Encyclopaedia Judaica places the land between Unqi, Hamath and the Orontes and calls the city's site disputed.{iHa}{jHa}
"""

pub([("dibon","Dibon","The Moabite capital of King Mesha",di,[]),
("susa","Susa","The Elamite and Persian capital of Esther and Nehemiah",su,[]),
("bethphage","Bethphage","The village on the Mount of Olives",be,[]),
("hazeroth","Hazeroth","The wilderness camp before Paran",hz,[]),
("hadrach","Hadrach","The Syrian land named in Zechariah",ha,[])])
