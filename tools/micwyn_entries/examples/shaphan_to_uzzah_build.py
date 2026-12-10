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
iSh=isb('S/shaphan','Shaphan','H. J. Wolf'); jSh=ej('shaphan','Shaphan','Y. Kamrat')
iTh=isb('T/theudas','Theudas','C. M. Kerr'); jTh=ej('theudas','Theudas','I. Gafni')
iHi=isb('H/hiel','Hiel','W. N. Stearns'); jHi=ej('hiel','Hiel','H. L. Ginsberg')
iHe=isb('H/heman','Heman','E. B. Pollard'); jHe=ej('heman','Heman','Y. M. Grintz')
iUz=isb('U/uzza-uzzah','Uzza; Uzzah','D. F. Roberts'); jUz=ej('uzzah','Uzzah')

sh=f"""**Shaphan** (Hebrew, "rock badger" or "coney") was the scribe of King Josiah of Judah, who read the newly found book of the law to the king, and the head of a family that stood by the prophet Jeremiah in the last decades of the kingdom.«mt:2 Kings 22:3»«mt:2 Kings 22:8»{iSh}{jSh}

## In the Bible

In Josiah's eighteenth year, "the king sent Shaphan son of Azaliah son of Meshullam, the scribe, to the house of Jehovah",«mt:2 Kings 22:3» The high priest Hilkiah told him, "The book of the instruction I have found in the house of Jehovah", and "gave the book to Shaphan, and he read it."«mt:2 Kings 22:8» The king gave orders to five named men, Hilkiah, Ahikam son of Shaphan, Achbor son of Micaiah, Shaphan the scribe and Asaiah,«mt:2 Kings 22:12» and Hilkiah, Ahikam, Achbor, Shaphan and Asaiah went to Huldah the prophetess.«mt:2 Kings 22:14» The next generation is named repeatedly: "the hand of Ahikam son of Shaphan was with Jeremiah, so that he was not given into the hand of the people to be put to death";«mt:Jeremiah 26:24» Jeremiah's letter to the exiles went "by the hand of Elasah son of Shaphan";«mt:Jeremiah 29:3» and in Ezekiel's vision of the elders "Jaazaniah son of Shaphan" stood among them.«mt:Ezekiel 8:11»

## Shaphan in the reference works

H. J. Wolf, in the International Standard Bible Encyclopedia, says the name is an old totem clan name, as W. R. Smith proposed. Wolf describes Shaphan as Josiah's scribe, who received the law book from Hilkiah and read it to the king, and one of those sent to Huldah, and father of Ahikam, who protected Jeremiah; of Elasah, who carried Jeremiah's letter; and of Gemariah, who tried in vain to prevent Jehoiakim from burning the roll. Wolf identifies Micaiah and Gedaliah, the governor of Judah after 586 BC, as grandsons. Wolf lists separately a second Shaphan, "perhaps" the father of the Jaazaniah of Ezekiel 8:11.{iSh}

Y. Kamrat, in the Encyclopaedia Judaica, calls Shaphan's family one of the most influential, and pro-Babylonian, in the last days of Judah. Kamrat lists the same sons and adds that Gemariah's chamber at the Temple gate was where the scribe Baruch read Jeremiah's scroll to the people in Jehoiakim's reign, that Micaiah told the officials, who warned Baruch to hide and pleaded with the king not to burn the scroll, and that Jeremiah was put under the guardianship of Shaphan's grandson Gedaliah, whom the Babylonians made governor.{jSh}

## The family

The two works give the same sons for the scribe, Ahikam, Elasah and Gemariah. They differ over Jaazaniah: Wolf lists a second Shaphan, perhaps his father, while Kamrat lists Jaazaniah among the scribe's sons and says only that he is mentioned among the elders seen by Ezekiel.{iSh}{jSh}
"""

th=f"""**Theudas** was a leader of a failed popular movement in Judea in the first century, named once in the New Testament, in Gamaliel's speech to the Sanhedrin, and also described in the writings of the historian Josephus.«mt:Acts 5:36»{iTh}{jTh}

## In the Bible

In the book of Acts the Pharisee Gamaliel warns the Sanhedrin about the apostles, giving the case of earlier risings.«mt:Acts 5:34» "Theudas rose up, saying he himself was somebody, and a number of men, about four hundred, attached themselves to him; he was killed, and all who obeyed him were dispersed and came to nothing."«mt:Acts 5:36» Gamaliel goes on to speak of Judas the Galilean: "After this man, Judas the Galilean rose up in the days of the registration".«mt:Acts 5:37»

## Theudas in the reference works

C. M. Kerr, in the International Standard Bible Encyclopedia, says the name is a contraction of Theodorus, "the gift of God," and that Gamaliel cited the failure of Theudas as typical of movements inspired "not of God, but of men." Kerr notes that a rising under a Theudas is also described by Josephus, but dated about 44 or 45 AD, later than the speech of Gamaliel (before 37 AD). Kerr gives the two theories most in favor: that the two writers refer to different men named Theudas, among many insurrections in the period, or that a later reviser inserted the reference in Acts with inaccurate historical knowledge (Weiss).{iTh}

I. Gafni, in the Encyclopaedia Judaica, describes a false prophet in Judea under the procurator Cuspius Fadus (44–46) who, according to Josephus, persuaded the masses to gather their possessions and follow him to the Jordan, where at his command the river would part. Gafni says Acts gives the number as 400, that Fadus sent cavalry, killing or capturing many of the followers, and that Theudas was caught and beheaded and his head sent to Jerusalem. Gafni notes discrepancies between Josephus and Acts: Josephus dates the event to 45–46 CE, while Acts has Gamaliel allude to Theudas several years earlier, and Acts places Judah the Galilean (died 6 CE) after Theudas, whereas Josephus follows the Theudas account with the crucifixion of Judah's sons. Gafni concludes that Josephus appears to be correct.{jTh}

## The two accounts

Both works date Josephus's Theudas to the mid-first century and note that Gamaliel's speech comes earlier. Kerr sets out two ways of reconciling this; Gafni judges Josephus the more accurate and does not mention the theory of a second Theudas.{iTh}{jTh}
"""

hi=f"""**Hiel** was a man of Bethel who, in the reign of Ahab of Israel, rebuilt Jericho, setting its foundation and gates at the cost of his two sons, according to the word spoken by Joshua.«mt:1 Kings 16:34»«mt:Joshua 6:26»{iHi}{jHi}

## In the Bible

"In his days Hiel the Bethelite built Jericho. At the cost of Abiram his firstborn he laid its foundation, and at the cost of Segub his youngest he set up its gates, according to the word of Jehovah which he spoke by the hand of Joshua son of Nun."«mt:1 Kings 16:34» The word referred to is Joshua's oath: "Cursed before Jehovah is the man who rises up and rebuilds this city, Jericho."«mt:Joshua 6:26»

## Hiel in the reference works

W. N. Stearns, in the International Standard Bible Encyclopedia, reads the text as saying that Hiel sacrificed his two sons, a custom Stearns describes as prevalent among primitive peoples to ward off ill luck from a city's inhabitants, and reports numerous instances brought to light in the excavations of Gezer. Stearns compares the story of Abraham and Isaac and the offering of an eldest son in 2 Kings 3:27.«mt:2 Kings 3:27»{iHi}

H. L. Ginsberg, in the Encyclopaedia Judaica, explains the name as "the [divine] brother, or kinsman, is God." Ginsberg notes that the Hebrew verb for "build" with a town as its object commonly means to build walls or fortifications, but that no city walls of that period have been found at the site, only a granary, so the verse may refer to a fortified public building. Ginsberg says it has been suggested that Hiel offered his sons as foundation sacrifices, but that this cannot have applied to more than the firstborn and is not the natural implication of either passage; both passages imply that the sons died one after the other, in order of birth, in the course of the work, as the writer's fulfillment of Joshua's curse.{jHi}

## The sons' deaths

The two works differ on the central question. Stearns reads the deaths as deliberate sacrifices; Ginsberg reads them as successive deaths understood by the writer as the curse's fulfillment.{iHi}{jHi}
"""

he=f"""**Heman** is the name of a Levite singer and seer in the service of David, with fourteen sons who assisted in the temple music, and of a wise man whom Solomon surpassed; the reference works differ on whether these are one man or two.«mt:1 Kings 4:31»{iHe}{jHe}

## In the Bible

Of the wise men, the book of Kings says Solomon "was wiser than every man — than Ethan the Ezrahite, and Heman, and Calcol, and Darda, the sons of Mahol";«mt:1 Kings 4:31» The singer is named in the Chronicles, including the leaders of the temple music in 1 Chronicles 15:17 and 25:5 and the genealogy of 1 Chronicles 6, and a heading of Psalm 88 names Heman the Ezrahite, while 1 Chronicles 2:6 lists a Heman among the sons of Zerah.{iHe}{jHe}

## Heman in the reference works

E. B. Pollard, in the International Standard Bible Encyclopedia, distinguishes two men. One is a musician and seer, a Levite and Kohathite, son of Joel and grandson of the prophet Samuel, whom David appointed a leader of the temple singing, with 14 sons and 3 daughters who assisted in the chorus, and who is called "the king's seer in matters of God." The other is one of the noted wise men before or about the time of Solomon, one of the three sons of Mahol and also called a son of Zerah; Pollard says Psalm 88, inscribed to Heman the Ezrahite, is probably to be connected with this second man.{iHe}

Y. M. Grintz, in the Encyclopaedia Judaica, calls Heman an orchestral leader whom Chronicles relates through Samuel to the Levite families of Korah and Kohath. Grintz says he first worshiped with Jeduthun at the high place at Gibeon, that David arranged to transfer him to Jerusalem, where he directed his sons in the music, and that 1 Chronicles 25 reflects the rise of the Hemanites at the expense of the Asaphites in Second Temple times. Grintz notes that the heading of Psalm 88, which names Heman the Ezrahite, ties him to the sons of Korah, as Chronicles does for the singer, whereas 1 Kings 5:11 (4:31 in English numbering) names him with Ethan the Ezrahite, Calcol and Darda as sons of Mahol, and only 1 Chronicles 2:6 places them in the family of Zerah. Of the theories advanced to reconcile this, Grintz judges most probable that Ezrahite is the same as Zarhi, that Heman the Ezrahite was the father of the singers and was related to the sons of Korah, and that the sons of Heman are the sons of Korah to whom a series of psalms is ascribed.{jHe}

## One man or two

The works differ on whether the Ezrahite is a separate man. Pollard distinguishes the singer from the Ezrahite of the wise men and Psalm 88; Grintz treats Heman the Ezrahite as the father of the singers.{iHe}{jHe}
"""

uz=f"""**Uzzah** was a man who accompanied the ark of God on the cart when David first tried to bring it up from the house of Abinadab, and who died when he took hold of it at the threshing floor of Nacon.«mt:2 Samuel 6:3»«mt:2 Samuel 6:6»«mt:2 Samuel 6:7»{iUz}{jUz}

## In the Bible

"And they set the ark of God on a new cart, and carried it from the house of Abinadab on the hill; and Uzzah and Ahio, the sons of Abinadab, were driving the new cart."«mt:2 Samuel 6:3» At the threshing floor of Nacon, "Uzzah put out his hand to the ark of God and took hold of it, for the oxen let it slip".«mt:2 Samuel 6:6» and "the anger of Jehovah burned against Uzzah, and God struck him down there for the error; and he died there beside the ark of God."«mt:2 Samuel 6:7» David "called that place Perez-uzzah, to this day".«mt:2 Samuel 6:8» and "was not willing to remove the ark of Jehovah to himself, into the city of David; and David turned it aside to the house of Obed-edom the Gittite."«mt:2 Samuel 6:10»

## Uzzah in the reference works

D. F. Roberts, in the International Standard Bible Encyclopedia, writes that on the corrected text, with the help of the Septuagint, Uzzah walked beside the ark while Ahio went in front, and that the word for what happened to the oxen is variously rendered. Roberts prefers the rendering "rashness" (the Revised Version margin) to "error" in 2 Samuel 6:7 but says that word is doubtful: the words are lacking in the Septuagint (Codex Vaticanus), 1 Chronicles 13:10 has a different reading, and the Hebrew word is otherwise unknown. Roberts adds that older commentators saw a breach of the Pentateuchal rules for the ark, which Roberts says are generally believed not to have been known in David's time. Roberts concludes that Uzzah's act led to an accident of some kind that David regarded as inauspicious, so that he stopped the journey. Roberts lists other bearers of the name, including a garden of Uzza where Manasseh and Amon were buried, a Merarite, a Benjamite, and the head of a family of temple servants who returned from Babylon.{iUz}

The Encyclopaedia Judaica entry on Uzzah, unsigned, calls him the son of Abinadab, and says that he and his brother Ahio drove the cart from Baalah (or Kiriath-jearim) to the threshing floor of Nacon (called Chidon in Chronicles), where the oxen stumbled and Uzzah died after putting out his hand to steady the ark. The Judaica's explanation is that Uzzah apparently violated the sacrosanct nature of the ark; David left the ark at the house of Obed-edom the Gittite and did not venture to bring it to Jerusalem until three months later. The Judaica adds that Josephus makes Abinadab and his sons Levites.{jUz}

## Interpretations

The two works part on why Uzzah died. Roberts reads the narrative as an accident that David took for an ill omen, and doubts the older explanations; the Judaica says Uzzah apparently violated the ark's sacred character.{iUz}{jUz}
"""

pub([("shaphan","Shaphan","Josiah's scribe and father of Jeremiah's protectors",sh,[]),
("theudas","Theudas","Leader of a failed rising in first-century Judea",th,[]),
("hiel","Hiel","Bethelite who rebuilt Jericho under Ahab",hi,[]),
("heman","Heman","Temple singer and seer; wise man of Solomon's time",he,[]),
("uzzah","Uzzah","Died beside the ark on the way to Jerusalem",uz,[])])
