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
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iRo=isb('R/rome','Rome','George H. Allen'); jRo=ej('rome','Rome')
iPh=isb('P/phoenicia-phoenicians','Phoenicia; Phoenicians','H. Porter')
iSy=isb('S/syria-%281%29','Syria (1)','W. M. Christie'); jSy=ej('syria','Syria','Isaiah Gafni')
iJs=isb('J/josephus-flavius','Josephus; Flavius','R. M. Wenley'); jJs=ej('josephus-flavius','Josephus Flavius','Abraham Schalit')

ro=f"""**Rome** was the capital of the empire under which Jesus lived and the first Christians spread their message, standing on the Tiber about 15 miles from the Mediterranean.{iRo}

## In the Bible

Visitors from Rome were in Jerusalem at Pentecost.«mt:Acts 2:10» Paul met Aquila at Corinth after Claudius "had ordered all the Jews to depart from Rome".«mt:Acts 18:2» Paul wrote to "all those in Rome who are beloved of God",{P("Romans",1)} and Acts ends with Paul there, "proclaiming the kingdom of God" for two years.«mt:Acts 28:30»«mt:Acts 28:31»

## Rome and the Jews

The Encyclopaedia Judaica says that the first Jewish community in the city probably formed about the end of the second century BC, and that it was joined by prisoners whom Pompey brought from Judea.{jRo} Under Augustus it was recognized with privileges, including the right to send money to the temple in Jerusalem.{jRo} George H. Allen, in the International Standard Bible Encyclopedia, notes that Jews at Rome were known for winning converts, and that Latin writers of the age mention their observance of the Sabbath.{iRo}

## The Christians

Allen says that the date when Christianity reached Rome cannot be determined, though a community existed before Paul arrived.{iRo} The expulsion of the Jews under Claudius, probably in AD 49, which Suetonius connects with disturbances stirred up by one *Chrestus*, is commonly taken to show that Christian teaching had already reached the city.{iRo} In the second century, as the correspondence of Pliny and Trajan shows, being a Christian was itself punishable, but proceedings were to begin only on the charge of an accuser.{iRo}
"""

ph=f"""**Phoenicia** was the narrow coastland north of Israel, between the Lebanon range and the sea, whose chief cities were Tyre and Sidon.«mt:Mark 7:24»{iPh}

## In the Bible

Hiram of Tyre made a covenant with Solomon,«mt:1 Kings 5:12» who asked for cedars of Lebanon and for Sidonian woodcutters.«mt:1 Kings 5:6» Ahab married Jezebel, "daughter of Ethbaal king of the Sidonians".«mt:1 Kings 16:31» In the Gospel a Syrophoenician woman asks Jesus to help her daughter,«mt:Mark 7:26» and believers scattered after Stephen's death traveled "as far as Phoenicia".«mt:Acts 11:19»

## The land and the people

H. Porter, in the International Standard Bible Encyclopedia, explains that the name is Greek and connected with the date palm, and that in the Bible it appears only in Acts, the region being usually called the borders of Tyre and Sidon.{iPh} In the strict sense the country ran about 150 miles down to Mount Carmel and was at most 25 or 30 miles wide.{iPh} Porter identifies the Phoenicians with the Canaanites and judges from their language that they were Semitic.{iPh}

## Seafaring and the alphabet

Hemmed in by mountains, they turned to the sea, settling Cyprus and founding colonies far across the Mediterranean.{iPh} The ancients credited them with inventing the alphabet. Porter regards that as doubtful but gives them the merit of bringing it to the western world, and calls it their most important export.{iPh} The country never formed one state: each city had its own king, with Sidon or Tyre at times leading the others.{iPh}
"""

sy=f"""**Syria** was the region between the Taurus mountains, the Euphrates, the desert and the Mediterranean, called Aram in the Hebrew Bible.{iSy}

## In the Bible

David set garrisons "in Aram of Damascus".«mt:2 Samuel 8:6» Naaman commanded the army of the king of Aram.«mt:2 Kings 5:1» In the New Testament Jesus' fame went "into all Syria",«mt:Matthew 4:24» Quirinius was governing Syria at the time of the registration,«mt:Luke 2:2» and Paul "passed through Syria and Cilicia".«mt:Acts 15:41» It was at Antioch, the Syrian capital, that the disciples were first called Christians.«mt:Acts 11:26»

## The name

W. M. Christie, in the International Standard Bible Encyclopedia, says that the name is not found in the Masoretic text of the Old Testament; the Septuagint uses it for Aram.{iSy} It appears first in Herodotus, and seems to be an extension of Suri, an old Babylonian name for a district in northern Mesopotamia.{iSy}

## History

When the Hittite empire broke up, the Arameans formed a number of small states that often fought one another; Damascus soon became the leading one.{iSy} The country passed under Assyria, Babylonia and Persia, and after Alexander under the Greek kingdoms.{iSy} Rome made it a province with its capital at Antioch, and after the coming of Islam Damascus was for a time the capital of the new empire.{iSy}

## The Jews of Syria

Isaiah Gafni's section of the Encyclopaedia Judaica article says that in the Hellenistic period Syria was the administrative center of the Seleucid empire, with its capital at Antioch, and that Pompey conquered it in 64 BC.{jSy} Under Rome it was the eastern outpost against Parthia.{jSy} Jews were especially numerous there, above all at Antioch, and when the war against Rome began in AD 66 the Greeks of Damascus slaughtered the Jews of that city.{jSy}
"""

js=f"""**Josephus** (born about AD 37, died after 100) was a Jewish priest, commander in the war against Rome and afterward historian, whose works are among the chief sources for the Judea of New Testament times.{jJs}{iJs}

## Life

Born in Jerusalem to an aristocratic priestly family, he spent three years from the age of sixteen with an ascetic named Bannus.{jJs} In AD 64 he went to Rome to win the release of some priests, and succeeded with the help of the empress Poppaea.{jJs} At the outbreak of war in 66 he was appointed commander in Galilee.{jJs} When Jotapata fell in 67 he hid in a cave, contrived to be one of the last two left alive, and surrendered; he told Vespasian that greatness awaited him, and was spared.{jJs} He afterward took the family name of the Flavian emperors, was with Titus at the fall of Jerusalem, and lived out his life in Rome under imperial patronage.{iJs}

## Works

R. M. Wenley, in the International Standard Bible Encyclopedia, lists four: The Jewish War; The Antiquities of the Jews, a history from the beginning to AD 66 in twenty books; Against Apion, a defense of the Jewish faith against its detractors; and an autobiography.{iJs} Wenley finds The War credible on the whole except where it concerns the author's own part, and Against Apion the best of the four.{iJs} Abraham Schalit, in the Encyclopaedia Judaica, argues that The War was probably the price the emperor asked for freedom and property.{jJs}

## Where the works differ

Wenley calls Bannus an Essene.{iJs} Schalit says that Bannus belonged to one of the many sects of the time but not necessarily to the Essenes.{jJs}
"""

iEd=isb('E/eden','Eden','George Frederick Wright')
ed=f"""**Eden** is the land in which, according to Genesis, God planted the garden where the first human being was put.«mt:Genesis 2:8»{iEd}

## In the Bible

"And Jehovah God planted a garden in Eden, in the east".«mt:Genesis 2:8» A river flowed out of it and divided into four branches, the Pishon, the Gihon, the Tigris and the Euphrates.«mt:Genesis 2:10»«mt:Genesis 2:13»«mt:Genesis 2:14» After the expulsion, cherubim guarded "the way to the tree of life",«mt:Genesis 3:24» and Cain went to live in the land of Nod.«mt:Genesis 4:16» Ezekiel calls it "the garden of God",«mt:Ezekiel 28:13» and Revelation speaks of the tree of life "in the paradise of God".«mt:Revelation 2:7»

## The name

George Frederick Wright, in the International Standard Bible Encyclopedia, says that the word is probably derived from an Akkadian word for a plain, though its form suggests *delight*, so that it became a synonym for Paradise.{iEd}

## Where was it?

Wright reviews a wide range of proposals. Some naturalists fixed on Central Asia east of the Pamir, from which four great rivers flow.{iEd} Others place it in the Euphrates valley, either near the head of the Persian Gulf or just above Babylon, as Friedrich Delitzsch argued.{iEd} The identification of the rivers, and of the Cush around which the Gihon flows, is the difficulty in every case.{iEd} If a choice must be made, Wright finds that the site near the head of the Gulf combines the most probabilities.{iEd}
"""
pub([("rome","Rome","The capital of the empire",ro,[]),("phoenicia","Phoenicia","The coast of Tyre and Sidon",ph,[]),("syria","Syria","The land of Aram",sy,[]),("josephus","Josephus","Priest, commander and historian",js,[]),("eden","Eden","The land of the first garden",ed,[])])
