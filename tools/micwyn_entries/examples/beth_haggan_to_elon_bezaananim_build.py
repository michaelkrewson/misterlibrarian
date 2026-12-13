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
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')


iBh=isb('B/beth-haggan','Beth-haggan'); iIb=isb('I/ibleam','Ibleam','W. Ewing')
bh=f"""**Beth-haggan**, *house of the garden*, names the point by whose way King Ahaziah of Judah fled from Jehu.«mt:2 Kings 9:27»{iBh}

## In the Bible

Ahaziah "fled by the way of the garden house," and Jehu pursued him, ordering that he too be struck in his chariot at the ascent of Gur, by Ibleam. Ahaziah fled on to Megiddo and died there.«mt:2 Kings 9:27»

## Name or description

English versions render the Hebrew words as "the garden house," but some take them to be a proper name, Beth-haggan. Its location is doubtful.{iBh} W. Ewing identifies Ibleam, a town on the route of the flight, with the ruin of Bel`ameh, about half a mile from Jenin.{iIb}
"""
iKe=isb('K/kenan','Kenan'); iCa=isb('C/cainan','Cainan'); iCh=isb('C/chronology-of-the-old-testament','Chronology of the Old Testament','Edward Mack')
ca=f"""**Cainan son of Arphaxad** is a name in the genealogy of Jesus in the Gospel of Luke, standing between Arpachshad and Shelah.«mt:Luke 3:35»«mt:Luke 3:36»{iCa}

## Absent from the Hebrew

In the Hebrew text of Genesis, Arpachshad is the father of Shelah, with no one between them.«mt:Genesis 11:12» The International Standard Bible Encyclopedia notes that Luke's Cainan is omitted both there and in the list of nations in Genesis 10:24.{iCa}

## The Greek Old Testament

The Septuagint, the Greek translation of the Old Testament, does insert a name between Arpachshad and Shelah at Genesis 11:12.{iCh} Edward Mack notes that this might be urged in support of the view that links were left out of the ancient lists, and holds it altogether reasonable to suppose that one name, or many, may have been omitted from the line of descent. Mack also observes that adding the 130 years the Septuagint gives to Kainan moves the date calculated for Adam's creation correspondingly earlier.{iCh}

## Another Cainan

The same Greek name stands again in the next verse of Luke's list, for the man Mister Translation calls Kenan.«mt:Luke 3:37»{iCa} Kenan was a son of Enosh, the son of Seth.{iKe}
"""
iEl=isb('E/eliezer','Eliezer','S. F. Hunter')
el=f"""**[Eliezer son of Dodavahu](https://mistertranslation.com/2-chronicles-20.html)** was a prophet from Mareshah who spoke against King Jehoshaphat of Judah over an alliance with the king of Israel.«mt:2 Chronicles 20:37»{iEl}

## The alliance

Jehoshaphat joined with Ahaziah king of Israel, who did wickedly, to build ships to go to Tarshish, and the ships were made in Ezion-geber.«mt:2 Chronicles 20:35»«mt:2 Chronicles 20:36»

## The prophecy

The prophet told Jehoshaphat, "Because you have joined yourself with Ahaziah, Jehovah has broken your works." The ships were broken and could not go to Tarshish.«mt:2 Chronicles 20:37»
"""
iEo=isb('E/elon-%281%29','Elon'); iAi=isb('A/aijalon','Aijalon','Edward Mack')
eo=f"""**Elon the Zebulunite** was one of the judges of Israel.«mt:Judges 12:11»{iEo}

## In the Bible

Elon judged Israel for ten years. When he died he was buried in [Aijalon](https://mistertranslation.com/judges-12.html), in the land of Zebulun.«mt:Judges 12:11»«mt:Judges 12:12» The site of this Aijalon is unknown; it is a different town from the better-known Aijalon northwest of Jerusalem.{iAi}

## The name

The Hebrew name *Elon* means *terebinth*.{iEo} It was also borne by a son of Zebulun, from whom the clan of the Elonites took its name.«mt:Genesis 46:14»«mt:Numbers 26:26»
"""
iZa=isb('Z/zaanannim-plain-or-oak-of','Zaanannim; Plain or Oak of','W. Ewing')
za=f"""**Elon-bezaananim** was a place near Kedesh where Heber the Kenite pitched his tent, and a point on the border of the tribe of Naphtali.{P("Judges",4)}{iZa}

## In the Bible

Heber had separated from the other Kenites and "pitched his tent as far as Elon-bezaananim, which is by Kedesh."{P("Judges",4)} The same place appears on Naphtali's border as "the oak in Zaanannim."«mt:Joshua 19:33»{iZa}

## The form of the name

W. Ewing argues that the two passages probably mean one place, and that the first syllable of *be-zaanannim* is not the Hebrew preposition but part of the name, which should therefore be read *Bezaanannim*.{iZa}

## Location

Ewing looks for it near Adami and Nekeb, on the southern border of Naphtali, and suggests that the name Khirbet Bessum, about 3 miles northeast of Mount Tabor, perhaps preserves an echo of it. In that case the Kedesh of the story may be the ruin of Qadish on the western shore of the Sea of Galilee.{iZa}
"""
pub([('beth-haggan','Beth-haggan',"The garden house on the way of Ahaziah's flight",bh,[]),
('cainan-son-of-arphaxad','Cainan Son of Arphaxad',"A name in Luke's genealogy",ca,[]),
('eliezer-son-of-dodavahu','Eliezer Son of Dodavahu',"The prophet of Jehoshaphat's broken ships",el,[]),
('elon-zebulunite','Elon the Zebulunite','A judge of Israel for ten years',eo,[]),
('elon-bezaananim','Elon-bezaananim',"The place of Heber's tent by Kedesh",za,[])])
