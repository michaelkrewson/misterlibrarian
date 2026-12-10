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
iSa=isb('S/salamis','Salamis','M. N. Tod'); iMy=isb('M/myra','Myra','E. J. Banks'); iPt=isb('P/patara','Patara','E. J. Banks'); iGa=isb('G/gabbatha','Gabbatha','E. W. G. Masterman'); iZo=isb('Z/zoar','Zoar','George Frederick Wright')

sa=f"""**Salamis** was the chief town on the east coast of Cyprus, where Barnabas and Paul landed and proclaimed the word of God in the synagogues of the Jews.«mt:Acts 13:5»{iSa}

## In the Bible

Luke writes that, "being in Salamis, they were proclaiming the word of God in the synagogues of the Jews."«mt:Acts 13:5» They "also had John as an attendant."«mt:Acts 13:5» Barnabas later "took Mark along and sailed away to Cyprus".«mt:Acts 15:39»

## Salamis in the reference work

M. N. Tod, in the International Standard Bible Encyclopedia, places the town on the east coast of Cyprus about three miles north of Famagusta, near the river Pediaeus, with a good harbor, the most populous and flourishing town of the island in the Hellenic and Roman periods, its chief cult that of Salaminian Zeus. Tod gives its tradition as a foundation by Teucer after the fall of Troy and its history under kings and Persians, the naval battles of 449 and 306 BC, and Egyptian rule until the Roman annexation of 58 BC. Tod says the apostles sailed from Seleucia and landed at the harbor nearest the Syrian coast, that the plural "synagogues" points to a large Jewish community, and that Luke gives no indication of the length or success of the visit. Tod adds that tradition makes Barnabas a martyr there under Nero, that the Jews of Cyprus rose in revolt in 116 AD, after which the town was almost depopulated and finally ruined by earthquakes in 332 and 342, and that it was rebuilt as Constantia and destroyed by the Saracens in 647.{iSa}
"""

my=f"""**Myra** was a city of Lycia, a little inland from the coast, where Paul's ship put in and the centurion moved the prisoners to an Alexandrian grain ship bound for Italy.«mt:Acts 27:5»«mt:Acts 27:6»{iMy}

## In the Bible

Luke writes: "having sailed across the open sea along Cilicia and Pamphylia, we came down to Myra of Lycia."«mt:Acts 27:5» "And there the centurion, finding a ship of Alexandria sailing to Italy, put us on board it."«mt:Acts 27:6»

## Myra in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, says that Myra lay about two and a half miles from the coast on a hill formed by the openings of two valleys, was at first less important than the neighboring Patara, but later became a prominent port for ships from Egypt and Cyprus, and was made capital of the province by Theodosius II. Banks adds that it was famed as the seat of worship of an Asiatic deity whose name is no longer known, that Nicholas, a bishop and patron saint of sailors, is said to have been buried on the road to the port Andraki, and that the ruins, called Dembre, include a well-preserved theater and many rock-hewn tombs.{iMy}
"""

pt=f"""**Patara** was a coast city of Lycia with an excellent harbor, where Paul and his company took a ship for Phoenicia.«mt:Acts 21:1»{iPt}

## In the Bible

After leaving Miletus, "we made a straight run and came to Cos, and the next day to Rhodes, and from there to Patara".«mt:Acts 21:1»

## Patara in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, says that because of its excellent harbor many coast trading ships stopped at Patara, which became an important and wealthy port of entry to the towns of the interior. Banks reports coins from 440 BC, its joining of the Lycian league in 168 BC, its enlargement by Ptolemy Philadelphus, who renamed it Arsinoe for his wife, and its celebrated oracle of Apollo, which spoke only during the six winter months. Banks says that Patara was the home of a bishop and the birthplace of Nicholas, though Nicholas was a saint and bishop of neighboring Myra, and that the ruins, called Gelemish, include a triumphal arch inscribed "Patara the Metropolis of the Lycian Nation", with a harbor long since choked with sand.{iPt}
"""

ga=f"""**Gabbatha** was the name, in Hebrew, of the Stone Pavement where Pilate sat on the judgment seat when he brought Jesus out for sentence.«mt:John 19:13»{iGa}

## In the Bible

The Gospel says that when Pilate heard these words, "he brought Jesus outside and sat down on the judgment seat, at a place called the Stone Pavement — in Hebrew, Gabbatha."«mt:John 19:13»

## Gabbatha in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, takes the name to be probably a Greek transcription of the Aramaic for "height" or "ridge", and describes a tradition that places the Praetorium at the Antonia, with the triple Roman arch near it associated with the "Ecce Homo" scene, and that identifies a large area of Roman pavement, in blocks about four feet by three and a half and two feet thick, near that arch as Gabbatha. Masterman judges it quite improbable that the Praetorium was there and almost certain that the Greek word means a mosaic pavement, such as was common in those days, concluding that the site is irretrievably lost.{iGa}
"""

zo=f"""**Zoar** ("little") was the town to which Lot escaped from Sodom, formerly called Bela, named for its littleness; its site near the Dead Sea is not firmly settled.«mt:Genesis 19:20»«mt:Genesis 19:22»{iZo}

## In the Bible

Lot said of it: "this town is near enough to flee to, and it is a little one. Let me escape there".«mt:Genesis 19:20» He answered, "I have granted you this favor too: I will not overthrow the town of which you have spoken."«mt:Genesis 19:21» And "Therefore the name of the town was called Zoar."«mt:Genesis 19:22» It is named among the cities of the plain, "the king of Bela (that is, Zoar)."«mt:Genesis 14:2» Lot saw the plain of the Jordan, "well watered everywhere," "all the way to Zoar."«mt:Genesis 13:10» Moses sees the land "as far as Zoar."«mt:Deuteronomy 34:3»

## Zoar in the reference work

George Frederick Wright, in the International Standard Bible Encyclopedia, says that the location of Zoar has much to do with that of the cities of the plain, and that it is a city of Moab in Isaiah 15:5 and Jeremiah 48:4, where the Septuagint reads Zoar. Wright reports the traditional location at the south end of the Dead Sea, with Josephus placing the sea as far as "Zoar of Arabia", Eusebius locating the sea between Jericho and Zoar, and the Arabian geographers naming it Zughar or Sughar, an important station on the trade route. Wright suggests, if the Vale of Siddim is at the south end of the sea, a site at the base of the mountains of Moab east of Wady Ghurundel, where a well-watered oasis remains, while Robinson would put it on the northeast corner of el-Lisan. Conder, who holds that the Vale of Siddim is at the north end, looks favorably on W. H. Birch's identification with Tell Shaghur, a mile east of Beth-haram, though Conder acknowledges that the name is more like the Christian Segor.{iZo}
"""
pub([("salamis","Salamis","Chief town of eastern Cyprus",sa,[]),("myra","Myra","Lycian port of the grain ship",my,[]),("patara","Patara","Lycian port with an oracle",pt,[]),("gabbatha","Gabbatha","The Stone Pavement",ga,[]),("zoar","Zoar","Town Lot escaped to",zo,[])])
