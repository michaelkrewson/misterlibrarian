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
jRa=ej('rab-shakeh','Rab-Shakeh','S. David Sperling'); jBe=ej('behemoth','Behemoth','Jehuda Feliks and Theodor H. Gaster')
iJu=isb('J/jesus-justus','Jesus Justus','John Rutherfurd'); iGe=isb('G/gethsemane','Gethsemane','E. W. G. Masterman'); iAr=isb('A/aristobulus','Aristobulus','M. O. Evans'); iRa=isb('R/rabshakeh','Rabshakeh','Walter G. Clippinger'); iBe=isb('B/behemoth','Behemoth','Alfred Ely Day')

ju=f"""**Jesus Justus** ("Jesus who is called Justus") was a Jewish believer who joined Aristarchus and Mark in sending greetings from Paul's imprisonment, named in only one verse.«mt:Colossians 4:11»{iJu}

## In the Bible

Paul writes of "Jesus who is called Justus, those who are of the circumcision; these alone are fellow workers for the kingdom of God, and they have become a comfort to me."«mt:Colossians 4:11» The next greeting is, "Luke the beloved physician greets you, and Demas."«mt:Colossians 4:14»

## Jesus Justus in the reference work

John Rutherfurd, in the International Standard Bible Encyclopedia, says nothing more is known of him than that he was a Jew by birth, a convert, and one of Paul's intimate friends during the first Roman imprisonment. Rutherfurd reads the verse as showing that, when most Jewish Christians at Rome held aloof from Paul, only Aristarchus, Mark and Jesus Justus remained his fellow workers among them, and that the failure was of the Jewish section of the church, since Luke, who was not a Jew, is named separately in Colossians 4:14.{iJu}
"""

ge=f"""**Gethsemane** was an olive grove or garden across the Kidron, on the Mount of Olives, where Jesus went with his disciples on the night of his arrest.«mt:Matthew 26:36»{iGe}

## In the Bible

Matthew writes, "Then Jesus comes with them to a place called Gethsemane."«mt:Matthew 26:36» Mark writes, "they come to a place whose name is Gethsemane".«mt:Mark 14:32» John says Jesus "went out with his disciples across the winter-stream of the Kidron, where there was a garden".«mt:John 18:1» Luke says he went "as was his custom, to the Mount of Olives",«mt:Luke 22:39» and "was withdrawn from them about a stone's throw".«mt:Luke 22:41»

## Gethsemane in the reference work

E. W. G. Masterman, in the International Standard Bible Encyclopedia, derives the name probably from the Aramaic for "oil press" and notes the different words used for it: a "place" in Matthew and Mark, a "garden" in John. Masterman says it was across the Kidron and on the Mount of Olives, and conjectures that it was a spot where Jesus habitually lodged. Masterman describes the traditional site, some fifty yards east of the Kidron bridge, as a walled enclosure with eight old olive trees that cannot date from the time of Jesus, since Titus cut down the trees near Jerusalem, and judges that the traditional site may be near the correct one but cannot be exact, since the hillside has changed. Masterman suggests the secluded olive grove half a mile farther up the valley must more resemble the original.{iGe}
"""

ar=f"""**Aristobulus** is the name of a household in Rome, not of a man Paul greets by name: "those of the household of Aristobulus".«mt:Romans 16:10»{iAr}

## In the Bible

Paul writes: "Greet Apelles, the approved one in Christ. Greet those of the household of Aristobulus."«mt:Romans 16:10»

## Aristobulus in the reference work

M. O. Evans, in the International Standard Bible Encyclopedia, lists five men of the name, four outside Paul's letter: two Maccabean rulers, a grandson who was the last of that family, and a Jewish teacher of Ptolemy VII. For the Aristobulus of Romans 16:10 Evans says he was probably a grandson of Herod and brother of Herod Agrippa, a man of great wealth and intimate with the emperor Claudius. Evans reports Lightfoot's suggestion that the household were his slaves and that, on his death, they had become the property of the emperor yet kept the name of their former master.{iAr}
"""

ra=f"""**Rabshakeh** was the Assyrian officer sent with an army to demand the surrender of Jerusalem in Hezekiah's reign.«mt:2 Kings 19:4»{iRa}

## In the Bible

Hezekiah's officers are told to say to Isaiah, "Perhaps Jehovah your God will hear all the words of Rabshakeh, whom the king of Assyria his master sent to taunt the living God".«mt:2 Kings 19:4» "And Rabshakeh returned and found the king of Assyria fighting against Libnah, for he had heard that he had set out from Lachish."«mt:2 Kings 19:8»

## Rabshakeh in the reference work

Walter G. Clippinger, in the International Standard Bible Encyclopedia, explains the title as "chief" plus a word meaning "cupbearer" in Aramaic, which came to mean chief officer. Clippinger retells his demand at the upper pool, where Hezekiah's representatives Eliakim, Shebnah and Joah asked him to speak in the Syrian language and not in the Jews' language, and he answered more loudly, mocking Hezekiah's trust in Egypt as a bruised reed and in Jehovah as vain, while the people on the wall "held their peace". Clippinger infers that he spoke perhaps three languages and calls him a man of dauntless courage, an insolent spirit and a disregard for the truth.{iRa}

## Where the works differ

Both trace the title to a cupbearer or butler. The Encyclopaedia Judaica (Sperling) adds that Akkadian texts show the official in charge of territories, fourth in line from the king in the Assyrian eponym succession, and that the Middle Assyrian palace staff included a butler, so that the title was originally chief butler, comparable to the English chamberlain; the International Standard Bible Encyclopedia (Clippinger) instead dwells on what the Rabshakeh said and on his character.{iRa}{jRa}
"""

be=f"""**Behemoth** is the great land animal described in Job, whose identity has been taken most often as the hippopotamus.«mt:Job 40:15»{iBe}

## In the Bible

God says, "Look now at Behemoth, which I made with you; it eats grass like the ox."«mt:Job 40:15» "Look now: its strength is in its loins, and its power in the muscles of its belly."«mt:Job 40:16» "Under the lotus trees it lies, in the cover of reed and marsh."«mt:Job 40:21»

## Behemoth in the reference work

Alfred Ely Day, in the International Standard Bible Encyclopedia, says the Hebrew looks like the plural of behemah, "beast", though some take it as Egyptian for "water ox", which Cheyne and others deny. Day reports that it has been understood as the rhinoceros and the elephant, but holds that the description applies on the whole very well to the hippopotamus of the Nile, in its great size, its grass-eating, its hide and its streams. Day adds that fossil hippopotamus remains are found over most of Europe, so that it may have lived in Palestine early, and refers readers to Cheyne for the explanation of Behemoth and Leviathan as mythical creatures.{iBe}

## Where the works differ

Both report the identification with the hippopotamus. The Encyclopaedia Judaica (Feliks and Gaster) reads the description as an existing animal with legendary details added, notes that skeletal remains of the hippopotamus have been found near the Yarkon River, and traces Behemoth in later Jewish literature as a mythical creature, the land counterpart of Leviathan, to be served at a banquet for the righteous. The International Standard Bible Encyclopedia (Day) weighs the rhinoceros and the elephant before choosing the hippopotamus, cites fossil remains across Europe, and leaves the mythical reading to Cheyne.{iBe}{jBe}
"""
pub([("jesus-justus","Jesus Justus","Fellow worker of Paul",ju,[]),("gethsemane","Gethsemane","Garden across the Kidron",ge,[]),("aristobulus","Aristobulus","Household greeted in Romans 16",ar,[]),("rabshakeh","Rabshakeh","Assyrian officer at Jerusalem",ra,[]),("behemoth","Behemoth","The great beast of Job",be,[])])
