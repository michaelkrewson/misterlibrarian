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

def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
jMe=ej('medes-and-media','Medes and Media','Samuel Abramsky and S. David Sperling')
iEe=isb('E/ethiopian-eunuch','Ethiopian Eunuch','C. M. Kerr'); iSh=isb('S/shaaraim','Shaaraim','E. W. G. Masterman'); iDu=isb('D/dura','Dura','T. G. Pinches'); iMe=isb('M/media','Media','W. St. Clair Tisdall'); iTo=isb('T/topheth','Topheth','E. W. G. Masterman')

ee=f"""**The Ethiopian eunuch** was an official of Candace, queen of the Ethiopians, whom Philip met on the road from Jerusalem and baptized.«mt:Acts 8:27»{iEe}

## In the Bible

Luke describes "an Ethiopian man, a eunuch, a high official of Candace, queen of the Ethiopians, who was over all her treasure, who had come to Jerusalem to worship",«mt:Acts 8:27» returning in his chariot and "reading the prophet Isaiah."«mt:Acts 8:28» Philip asked, "Do you really know what you are reading?"«mt:Acts 8:30» Philip, "beginning from this Scripture, brought him the good news of Jesus."«mt:Acts 8:35» The eunuch said, "Look, water! What prevents me from being baptized?"«mt:Acts 8:36» and "both went down into the water, Philip and the eunuch, and he baptized him."«mt:Acts 8:38»

## The Ethiopian eunuch in the reference work

C. M. Kerr, in the International Standard Bible Encyclopedia, calls him treasurer at the court of Candace, not in full Jewish communion because he was a eunuch (compare Deuteronomy 23:1), and probably a proselyte at the gate. Kerr notes that the Isaiah text the eunuch read was the Septuagint, that Jerome and Eusebius place the baptism at Bethsura and some modern authorities near Gaza, and that the verse with his confession of faith is omitted by some texts, so that the Revised Version gives it only as a footnote. Kerr reads the eunuch's diligence in reading, earnestness in questioning Philip and promptness in asking for baptism as showing a lofty character.{iEe}
"""

sh=f"""**Shaaraim** ("two gates") was a town of Judah's lowland near Socoh and Azekah, and also the name of a town of Simeon.«mt:Joshua 15:36»{iSh}

## In the Bible

Judah's lowland cities include "Shaaraim, and Adithaim, and Gederah".«mt:Joshua 15:36» After David killed Goliath, "the slain of the Philistines fell on the way of Shaaraim, as far as Gath and as far as Ekron."«mt:1 Samuel 17:52» Simeon's towns include "Beth-lebaoth, and Sharuhen".«mt:Joshua 19:6»

## Shaaraim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, distinguishes two. The first is the Judahite town near Socoh and Azekah, which Masterman reports has been identified with Tell Zakariya or with Khirbet Saireh, calling both proposals hazardous. Masterman adds that the two gates of 1 Samuel 17:52 may, as the Septuagint implies, refer to the two Philistine strongholds themselves. The second is the Simeonite town of 1 Chronicles 4:31, called Sharuhen in Joshua 19:6 and Shilhim in Joshua 15:32, probably the fortress Sharhana on the road from Gaza to Egypt that Aahmes and Tahutmes III captured; Masterman says Tell esh-Sheriah has been proposed on philological grounds but does not suit the Egyptian data.{iSh}
"""

du=f"""**Dura** was the plain in the province of Babylon where Nebuchadnezzar set up his great image.«mt:Daniel 3:1»{iDu}

## In the Bible

Daniel says that Nebuchadnezzar "set it up in the plain of Dura, in the province of Babylon."«mt:Daniel 3:1»

## Dura in the reference work

T. G. Pinches, in the International Standard Bible Encyclopedia, reports Oppert's placing of the plain southeast of Babylon near mounds called Douair, where something like the base of a great statue was seen, and the view of others that it was part of Babylon within the great wall, perhaps a rampart named Lofty-defense. Pinches notes that a city Duru near Erech cannot be meant, that the Septuagint reads Deeira, suggesting Deru toward the Elamite border, and concludes that a plain of the rampart within Babylon seems the best rendering.{iDu}
"""

me=f"""**Media** was the highland country between the Caspian Sea and the Zagros range, the home of the Medes, who with the Persians received Babylon's kingdom.«mt:Daniel 5:28»{iMe}

## In the Bible

At Belshazzar's feast the word is, "your kingdom has been divided, and given to the Medes and Persians."«mt:Daniel 5:28»

## Media in the reference work

W. St. Clair Tisdall, in the International Standard Bible Encyclopedia, gives Media's bounds as the Caspian and the Zagros range, with Armenia on the north, Hyrcania and the Great Salt Desert on the east and Susiana on the south, its limits being indefinite in earlier times. Tisdall divides it into Atropatene in the north, now Azerbaijan, and Media Magna in the south, high and short of water, with the Nisaean Plain famous for its horses, and names its chief cities Ecbatana, Gazaea and Ragae, Mount Demavand reaching 18,600 feet and Lake Spauta, now Urmi.{iMe}

## Where the works differ

The International Standard Bible Encyclopedia (Tisdall) describes the land: its bounds, its two divisions and its cities. The Encyclopaedia Judaica (Abramsky and Sperling) treats the people and their history. It places the Medes in the mountainous region of Iran around Kermanshah and Hamadan, which is Ecbatana, and records Madai among the sons of Japheth (Genesis 10:2).«mt:Genesis 10:2» It follows the Medes through Assyrian campaigns, the revolt under Dayaukku, whom it identifies with Herodotus's Deioces, the empire under Cyaxares, and its fall to Cyrus, after which Media became part of the Persian empire and held an honored place there, as the pairing of Persia and Media in Esther and Daniel shows. Its closing caution is that Ecbatana has not been excavated, that no Median writing has been found, and that the literary sources are hard to reconcile with the archaeology.{jMe}
"""

to=f"""**Topheth** was a place in the valley of the son of Hinnom, outside Jerusalem, where child sacrifice was practiced and which Jeremiah said would be renamed the valley of slaughter.«mt:Jeremiah 7:31»{iTo}

## In the Bible

Jeremiah says, "they have built the high places of Topheth, which is in the valley of the son of Hinnom, to burn their sons and their daughters in the fire".«mt:Jeremiah 7:31» Jeremiah adds that "they will bury in Topheth for lack of place."«mt:Jeremiah 7:32» Jehovah says that "this place will no longer be called Topheth, or the valley of the son of Hinnom, but the valley of slaughter."«mt:Jeremiah 19:6»

## Topheth in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, gives the etymology as uncertain, most probably from a root for burning, "place of burning". Masterman records that Josiah defiled Topheth in his reforms (2 Kings 23:10) and places the site either at the lower end of the Valley of Hinnom near the traditional Akeldama or in the open ground where that valley joins the Kidron.{iTo}
"""
pub([("ethiopian-eunuch","Ethiopian eunuch","Official of Candace baptized by Philip",ee,[]),("shaaraim","Shaaraim","Towns of the two gates",sh,[]),("dura","Dura","Plain of Nebuchadnezzar's image",du,[]),("media","Media (land of the Medes)","Highland country of the Medes",me,[]),("topheth","Topheth","Site of child sacrifice in the valley of Hinnom",to,[])])
