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
iBi=isb('B/bildad','Bildad','John Franklin Genung'); iZo=isb('Z/zophar','Zophar','John Franklin Genung'); iBp=isb('B/baal-perazim','Baal-perazim','E. W. G. Masterman'); iBl=isb('B/beer-lahai-roi','Beer-lahai-roi','S. F. Hunter'); iBh=isb('B/baal-hazor','Baal-hazor'); jBp=ej('baal-perazim','Baal-Perazim','M. Avi-Yonah'); jBh=ej('baal-hazor','Baal-Hazor','M. Avi-Yonah')

bi=f"""**Bildad the Shuhite** was the second named of the three friends who came to Job and "sat with him on the ground seven days and seven nights".«mt:Job 2:11»«mt:Job 2:13»{iBi}

## In the Bible

The friends came "each from his place", and "Eliphaz the Temanite, and Bildad the Shuhite, and Zophar the Naamathite" agreed together to condole with Job and comfort him.«mt:Job 2:11» At the end Jehovah says to Eliphaz: "My anger is hot against you and against your two friends, for you have not spoken to me what is right".«mt:Job 42:7» Bildad is named again among those who "went, and did as Jehovah had spoken to them".«mt:Job 42:9» The reference work lists his three speeches as Job 8, 18 and 25.{iBi}

## Bildad in the reference work

John Franklin Genung, in the International Standard Bible Encyclopedia, takes the name to mean "Bel has loved" and Shuah to be an unknown place east or southeast of Palestine, or else a reference to Shuah, a son of Abraham by Keturah, and says that the name, compounded with Bel, the name of a Babylonian deity, would seem to represent the wisdom of the distant East. Genung says that Bildad's three speeches (Job 8, 18 and 25) largely echo Eliphaz with more vehemence, that Bildad is the first to attribute the calamity to actual wickedness, but indirectly, by accusing Job's children of sin to warrant their punishment, and that for support Bildad appeals to tradition and to a description of the precarious state of the wicked. The second speech presses the wicked man's woes in answer to Job's description of his own case, tacitly identifying Job with the wicked, and the third, brief and subdued, is a kind of closing shot repeating Eliphaz's idea of depravity and marks the final silencing of the friends.{iBi}
"""

zo=f"""**Zophar the Naamathite** was the third named of the three friends who came to Job, and he speaks twice, in Job 11 and 20.«mt:Job 2:11»{iZo}

## In the Bible

The three friends are named together: "Eliphaz the Temanite, and Bildad the Shuhite, and Zophar the Naamathite".«mt:Job 2:11» At the end, Zophar is among those who "went, and did as Jehovah had spoken to them".«mt:Job 42:9» The reference work gives his two speeches as Job 11 and 20.{iZo}

## Zophar in the reference work

John Franklin Genung, in the International Standard Bible Encyclopedia, takes Zophar to be from the tribe of Naamah, unknown otherwise, noting that since the other friends and Job are from lands outside Palestine it is not likely to be the Naamah of western Judah (Joshua 15:41). Genung says that Zophar speaks only twice (Job 11 and 20), and that by Zophar's silence the third time the writer seems to say that after Bildad's third speech the friends' arguments are exhausted. Genung calls Zophar the most impetuous and dogmatic of the three, stung by Job's presumption, in a key of reckless exaggeration, and the first to accuse Job directly of wickedness, saying Job's punishment is too good for Job (Job 11:6), while rebuking Job for trying to find out the secrets of God and, like the others, promising peace on condition of penitence. In the second speech Zophar presses the description of the wicked man's woes to the extreme, drawing from Job a contradiction made not in wrath but in dismay. Genung adds that Zophar seems designed to represent the wrong-headedness of the odium theologicum.{iZo}
"""

bp=f"""**Baal-perazim** ("lord of breakings through") was the place where David defeated the Philistines and named it for what he said of Jehovah's work against them.«mt:2 Samuel 5:20»{iBp}{jBp}

## In the Bible

David first inquired of Jehovah whether to go up against the Philistines.«mt:2 Samuel 5:19» David "came to Baal-perazim, and David struck them there", and said that Jehovah "has broken through my enemies before me, like a breach of waters."«mt:2 Samuel 5:20» "Therefore he called the name of that place Baal-perazim."«mt:2 Samuel 5:20»

## Baal-perazim in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, places the spot in or near the Valley of Rephaim, higher than Jerusalem, since David asked whether to go up against the Philistines (2 Samuel 5:20; 1 Chronicles 14:11). Masterman says the exact site is unknown, but that if the Vale of Rephaim is el Beka'a, the open valley between Jerusalem and Mar Elias, then Baal-perazim would probably be the mountains to the east near the "Mount of Evil Counsel", and that Mount Perazim of Isaiah 28:21 would appear to be the same spot.{iBp}

M. Avi-Yonah, in the Encyclopaedia Judaica, calls it a locality, perhaps an old Canaanite sanctuary, near Jerusalem, where David defeated the Philistines in their attempt to conquer Jerusalem, with the name explained as a play on words in 2 Samuel 5:20 and 1 Chronicles 14:11, and called Mount Perazim in Isaiah 28:21 where the same victory is referred to. Avi-Yonah lists proposed sites at the mountain of Sharafat, at Ramat Rahel and at Deir Abu Tor, the latter two supported by the mention of the valley of Rephaim in the same context.{jBp}

## Where the works differ

Both works connect Baal-perazim with the Valley of Rephaim and Mount Perazim. Masterman looks to the mountains east of the valley near the Mount of Evil Counsel, while Avi-Yonah lists Sharafat, Ramat Rahel and Deir Abu Tor.{iBp}{jBp}
"""

bl=f"""**Beer-lahai-roi** ("well of the Living One who sees me") was a spring in the wilderness where Hagar met the angel and where Isaac later lived, between Kadesh and Bered.«mt:Genesis 16:14»«mt:Genesis 25:11»{iBl}

## In the Bible

The angel of Jehovah found Hagar "by a spring of water in the wilderness — by the spring on the way to Shur."«mt:Genesis 16:7» "Therefore the well was called Beer-lahai-roi" — it lies between Kadesh and Bered.«mt:Genesis 16:14» Isaac "had come from the direction of Beer-lahai-roi, for he was dwelling in the land of the Negev",«mt:Genesis 24:62» and after Abraham's death "Isaac dwelt by Beer-lahai-roi."«mt:Genesis 25:11»

## Beer-lahai-roi in the reference work

S. F. Hunter, in the International Standard Bible Encyclopedia, calls it a fountain in the wilderness on the way to Shur, the scene of Hagar's theophany where Isaac dwelt for some time, in the Negeb between Kadesh and Bered. Hunter notes that Rowland identifies the well with the modern Ain Moilaihhi, about fifty miles south of Beersheba and twelve miles west of Ain Kadis, and that Cheyne thinks Hagar's native country was not Egypt but a north Arabian district called Mucri by the Assyrians.{iBl}
"""

bh=f"""**Baal-hazor** was a place beside Ephraim where Absalom had his sheep-shearers, and where he gave the feast at which Amnon was killed.«mt:2 Samuel 13:23»{iBh}{jBh}

## In the Bible

"Absalom had shearers at Baal-hazor, which is beside Ephraim".«mt:2 Samuel 13:23»

## Baal-hazor in the reference work

The International Standard Bible Encyclopedia describes the place as on the property of Absalom, where his sheep-shearers gathered, and says that the sheep-shearing was evidently the occasion of a festival attended by Absalom's brothers, during which Absalom brought about the death of Amnon in revenge for the outrage upon his sister. The article suggests that the place may be identified with Tell Asur, a mountain rising 3,318 feet above the sea, four miles northeast of Bethel.{iBh}

M. Avi-Yonah, in the Encyclopaedia Judaica, notes that a Greek version reads Tophraim, perhaps Ophrah, and that the place may be identical with the Hazor of Benjamin named in Nehemiah 11:33. Avi-Yonah favors Jebel al-Asur, the highest point of the central range of Mount Ephraim, 3,293 feet high, north of Bethel and near Ophrah, a view strengthened by the mention of Ramath-Hazor as a high observation point in the Genesis Apocryphon, and thinks Baal-Hazor possibly the "mountain of Azor" of 1 Maccabees 9:15, though that version is doubtful.{jBh}

## Where the works differ

Both works put it on a high mountain north of Bethel. They give different heights, 3,318 feet and 3,293 feet, and Avi-Yonah adds the Genesis Apocryphon evidence and the possible link with the Hazor of Benjamin and with 1 Maccabees 9:15.{iBh}{jBh}
"""
pub([("bildad","Bildad","Second of Job's three friends",bi,[]),("zophar","Zophar","Third of Job's three friends",zo,[]),("baal-perazim","Baal-perazim","Where David broke through the Philistines",bp,[]),("beer-lahai-roi","Beer-lahai-roi","Well where Hagar met the angel",bl,[]),("baal-hazor","Baal-hazor","Where Absalom held the sheep-shearing",bh,[])])
