# -*- coding: utf-8 -*-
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
iMo=isb('M/moresheth-gath','Moresheth-gath','H. Porter');
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
jMo=ej('moresheth-gath','Moresheth-Gath','Michael Avi-Yonah'); iZe=isb('Z/zedad','Zedad','W. M. Christie'); iEp=isb('E/epaenetus','Epaenetus','S. F. Hunter'); iAp=isb('A/apollonia','Apollonia','Marcus N. Tod'); iHe=isb('H/hethlon','Hethlon','W. M. Christie')

mo=f"""**Moresheth-gath** was a village in the lowland foothills of Judah, the home of the prophet Micah.{P("Micah",1)}{iMo}{jMo}

## In the Bible

The book begins, "The word of Jehovah that came to Micah of Moresheth in the days of Jotham, Ahaz and Hezekiah, kings of Judah".{P("Micah",1)} The prophet says, "you will give parting gifts to Moresheth-gath".{P("Micah",1)} Later it is recalled that "Micah the Morashtite prophesied in the days of Hezekiah king of Judah".«mt:Jeremiah 26:18»

## Moresheth-gath in the reference work

H. Porter, in the International Standard Bible Encyclopedia, says the name means "inheritance or possession of Gath", that it is mentioned only in Micah 1:14 and was the prophet's home, and that it was probably near Mareshah. Porter reports that Jerome puts it a little east of Eleutheropolis (Beit Jibrin), that Robinson found ruins of a village between one and two miles east of Beit Jibrin, and that it must have lain in the foothills between the hill country and the Philistine plain on the route from Jerusalem to Lachish, Gaza and Egypt, which fits Micah's familiarity with the towns of the Shephelah.{iMo}

Michael Avi-Yonah, in the Encyclopaedia Judaica, calls it a town of Judah in the Shephelah between Lachish and Achzib, where Micah was born (Micah 1:1, 14; Jeremiah 26:18). Avi-Yonah says Eusebius, Sozomen and Jerome identify it with a village, Birat Satia or Kiryat Satia, in the territory of Eleutheropolis (Bet Guvrin), that the Madaba Map shows a village Morasthi north of Eleutheropolis near a church of St. Micah, and that scholars have proposed a mound called Tell al-Judayda or a tell about four miles northeast of Bet Guvrin. Avi-Yonah adds that the Gath fortified by Rehoboam (2 Chronicles 11:8) has tentatively been identified with it.{jMo}

## Where the works differ

Both put the town in the Judean foothills near Eleutheropolis. H. Porter follows Jerome in placing it a little east of Beit Jibrin, near Mareshah, with ruins found by Robinson one to two miles east; the Encyclopaedia Judaica reports the Madaba Map's village north of the city and one modern proposal northeast of it, and says it lay between Lachish and Achzib. The Judaica also raises the possibility that it was Rehoboam's Gath, which the other article does not.{iMo}{jMo}
"""

ze=f"""**Zedad** was a place on the northern boundary of the land, named in the description of the border; its identification is disputed.«mt:Numbers 34:8»{iZe}

## In the Bible

The border from Mount Hor ran to the entrance of Hamath, "and the goings-out of the border shall be at Zedad."«mt:Numbers 34:8» Ezekiel's border runs "on the north side, from the Great Sea, the way of Hethlon, as far as the approach to Zedad".«mt:Ezekiel 47:15»

## Zedad in the reference work

W. M. Christie, in the International Standard Bible Encyclopedia, says the uncertainty of the reading has led to two identifications. Reading "Zerad", as van Kasteren does, gives Khirbet Serada in the Merj Ayun, west of the Hasbany branch of the Jordan, which Christie rejects because it would draw the ideal boundary much too far south. Reading "Zedad", with Dillmann, Wetzstein and Muehlau, makes it Sadad, a village on the road between Ribleh and Qaryetain, and Christie answers the objection that Sadad is too far east by noting that the references are to districts, not central towns.{iZe}
"""

ep=f"""**Epaenetus** was a Christian at Rome whom Paul greets as his beloved and as the firstfruits of Asia for Christ.«mt:Romans 16:5»{iEp}

## In the Bible

Paul writes, "Greet my beloved Epaenetus, who is the firstfruits of Asia for Christ."«mt:Romans 16:5»

## Epaenetus in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, says all that is known of Epaenetus is in this verse, gives the name as meaning "praised", and notes that the Received Text reads "Achaia" for "Asia", a reading Hunter ascribes to the influence of 1 Corinthians 16:15. Hunter takes Epaenetus to be one of the first Christians in the Roman province of Asia, and says the name figures in the debate whether Romans 16:3-16 was addressed to Ephesus (since Prisca, Aquila and Epaenetus are known to have lived in Asia), and answers that more than twenty others in the list are not known to have been in Asia and that Prisca and Aquila had lived in Rome. Hunter adds that an inscription found at Rome names an Epenetus of Ephesus.{iEp}
"""

ap=f"""**Apollonia** was a town of Macedonia on the Via Egnatia, between Amphipolis and Thessalonica, through which Paul and his companions passed, apparently without staying.«mt:Acts 17:1»{iAp}

## In the Bible

Luke writes that, "having journeyed through Amphipolis and Apollonia, they came to Thessalonica, where there was a synagogue of the Jews."«mt:Acts 17:1»

## Apollonia in the reference work

Marcus N. Tod, in the International Standard Bible Encyclopedia, places Apollonia in the district of Mygdonia, a little south of Lake Bolbe on the Via Egnatia, about thirty Roman miles from Amphipolis and thirty-eight from Thessalonica, a day's journey from the former. Tod says its foundation may be about 432 BC, with coins from the fourth century BC, that Paul and Silas passed through it from Philippi to Thessalonica without apparently staying, and that the name seems to survive in the modern Pollina.{iAp}
"""

he=f"""**Hethlon** is the name in Ezekiel's description of the northern boundary of the land, "the way of Hethlon", whose exact place is uncertain.«mt:Ezekiel 47:15»{iHe}

## In the Bible

Ezekiel gives the border of the land "on the north side, from the Great Sea, the way of Hethlon, as far as the approach to Zedad".«mt:Ezekiel 47:15»

## Hethlon in the reference work

W. M. Christie, in the International Standard Bible Encyclopedia, says that Hethlon is associated with Zedad on the northern boundary in Ezekiel 47:15 and 48:1 but not named in Numbers 34:8. Christie reports that van Kasteren and Buhl identify it with Adlun on the river Qasmiyeh, according to their view of the boundary, but judges that a much better fit with the other border towns is Heitala, northeast of Tripoli, so that the "way of Hethlon" would be the Eleutherus valley between Homs and the Mediterranean.{iHe}
"""
pub([("moresheth-gath","Moresheth-gath","Home village of Micah",mo,[]),("zedad","Zedad","Place on the northern boundary",ze,[]),("epaenetus","Epaenetus","First convert of Asia",ep,[]),("apollonia","Apollonia","Town on the Via Egnatia",ap,[]),("hethlon","Hethlon","The way of Hethlon on the northern border",he,[])])
