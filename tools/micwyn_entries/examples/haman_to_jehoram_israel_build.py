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
iHm=isb('H/haman','Haman','John Urquhart'); jHm=ej('haman','Haman','B. Porten and S. D. Sperling'); jHmA=ej('haman','Haman','Y. M. Grintz'); jHmI=ej('haman','Haman','H. Z. Hirschberg')
iMo=isb('M/mordecai','Mordecai','John Urquhart'); jMo=ej('mordecai','Mordecai','B. Porten'); jMoA=ej('mordecai','Mordecai')
iEs=isb('E/esther','Esther','John Urquhart'); jEs=ej('esther','Esther'); jEsA=ej('esther','Esther','E. E. Halevy')
iJe=isb('J/jehoram-joram','Jehoram; Joram','S. K. Mosiman'); jJe=ej('jehoram','Jehoram')
iPi=isb('P/pithom','Pithom','C. R. Conder'); jPi=ej('pithom','Pithom','Alan Richard Schulman')

hm=f"""**Haman** was the chief minister of the Persian king Ahasuerus in the book of Esther, the son of Hammedatha the Agagite, who plotted to destroy all the Jews of the empire and was himself hanged on the tree he had prepared.«mt:Esther 3:1»«mt:Esther 7:10»{iHm}{jHm}

## In the Bible

The king "made Haman the son of Hammedatha the Agagite great, and lifted him up".«mt:Esther 3:1» The king's servants at the gate bowed to him, "but Mordecai would not kneel, and would not bow down."«mt:Esther 3:2» Haman then "sought to destroy all the Jews who were in all the kingdom of Ahasuerus".«mt:Esther 3:6» He cast a lot (pur) to fix the day, and secured the king's consent to a decree of extermination; Esther invited the king and Haman to two banquets and at the second named him as the enemy. In the end "they hanged Haman on the tree that he had prepared for Mordecai".«mt:Esther 7:10» The Encyclopaedia Judaica adds that his ten sons were hanged after him, and that the later decree permitting the Jews to defend themselves lies behind the festival of Purim.{jHm}

## Haman in the reference works

John Urquhart, in the International Standard Bible Encyclopedia, calls Haman a Persian noble and vizier of the empire under Xerxes. Urquhart holds that Mordecai could not give a Persian grandee the prostration that custom required, and that Haman's wrath grew until the death of one man seemed too small a price.{iHm}

B. Porten and S. D. Sperling, in the Encyclopaedia Judaica, describe the same court official and note that the name has been connected with the Elamite high god Huban or Humman. The name of the father, Hammedatha, appears in almost identical form in the Elephantine papyri as Haumadatha, the name of a Persian military commander in the Jewish colony there.{jHm}

## "The Agagite"

The two works disagree about what the title means. Urquhart rejects the old rabbinic view that Haman descended from Agag, king of Amalek: Urquhart reads 1 Samuel 15:33 as showing that Agag was the last of his house, asks why descendants would be called Agagites and not Amalekites, and points to an inscription of Sargon that names a country Agazi, adjacent to Media, and quoting the Assyriologist M. Oppert that the name of Haman, like that of his father, belongs to the Medo-Persian.«mt:1 Samuel 15:33»{iHm}

Porten and Sperling take the opposite view. They hold that the author of Esther meant "the Agagite" to say that Haman descended from Saul's opponent Agag, so that anyone told Mordecai was a Jew would understand why he would not bow, and that the author was less interested in linking Persians to Amalekites than in connecting the present enemy with the traditional one. They add that the Septuagint and the Additions to Esther replace "Agagite" with "Bugaean" or "Macedonian".{jHm}

## In later tradition

Y. M. Grintz, in the Aggadah section of the Encyclopaedia Judaica, says the Midrashim (the great midrash on Esther, the Second Targum and others) present Haman as a foe of Israel typical of the times of their writers, and that Haman continued to be regarded as the prototype of the enemy of the Jews, so that it became the custom to make a loud noise in the synagogue to drown out his name at the Purim reading.{jHmA}

H. Z. Hirschberg, in the same article, adds that the Koran makes Haman one of the foremost advisers of Pharaoh, who built a tower for his master, a different figure under the same name.{jHmI}
"""

mo=f"""**Mordecai** was a Jew of Susa, the guardian of Esther, who uncovered a plot against King Ahasuerus, refused to bow to Haman, and rose to be the king's chief minister; the day of Jewish victory was remembered as his.«mt:Esther 2:5»«mt:Esther 2:7»«mt:Esther 3:2»{iMo}{jMo}

## In the Bible

The book introduces him as "A Jewish man was in Susa the citadel, and his name was Mordecai, son of Jair, son of Shimei, son of Kish, a Benjaminite".«mt:Esther 2:5» He raised his orphaned cousin Hadassah, that is Esther, and "took her as his own daughter."«mt:Esther 2:7» While he sat in the king's gate, two of the king's eunuchs, Bigthan and Teresh, planned an attack on the king; Mordecai told Esther, who passed the word on, and the matter was recorded in the royal annals.«mt:Esther 2:21» When Haman was raised above the other officials, "Mordecai would not kneel, and would not bow down."«mt:Esther 3:2» He urged Esther to go to the king. The book ends with his appointment as vizier and with the days of Purim.

## Mordecai in the reference works

John Urquhart, in the International Standard Bible Encyclopedia, writes that Mordecai's great-grandfather Kish was carried to Babylon with Jeconiah, that neither Mordecai's father nor Mordecai chose to return when the way to Palestine was open, and that Mordecai was employed in the palace at Susa, where the timely discovery of the plot won the notice of Xerxes and led to Mordecai's becoming grand vizier. Urquhart records that many have thought Mordecai the author of the book of Esther, notes that 2 Maccabees 15:36 calls the festival "the day of Mordecai", and mentions Lord Arthur Hervey's suggestion that Mordecai is the Matacas or Natacas whom the Greek historian Ctesias describes as the powerful minister of Xerxes.{iMo}

B. Porten, in the Encyclopaedia Judaica, treats two biblical men of the name; the second is the Mordecai of Susa. Porten reads Kish as a name known otherwise only as the father of King Saul, so that the implication is descent from Saul, and explains that Mordecai, sitting in the king's gate, was one of the king's consultants. Porten argues that Mordecai's refusal to bow is often explained on religious grounds, but that Judaism enjoins respect for high officials, and that the narrator takes it for granted that everyone knew of the perpetual feud between Jews and Amalekites. The same article notes that a cuneiform tablet from about the change of reign from Darius I to Xerxes names an official Marduka, whom some scholars have identified with Mordecai, {jMo}

The Aggadah section of the same article, which is unsigned, records the tradition that makes Mordecai a prophet, sometimes identified with Malachi, and explains his name as "pure myrrh".{jMoA}

## Where the works differ

Both works make Mordecai the rescuer of the king and the minister who gained power at the end. On the reason for the refusal to bow they give different accounts: Porten points to the feud with Amalek, which Haman's title "the Agagite" recalls,{jMo} while Urquhart, in the separate article on Haman, says that Mordecai, being a Jew, could not render the prostration that Persian custom required of a great official.{iHm}
"""

es=f"""**Esther**, also called Hadassah, was a Jewish orphan of Susa who became queen of Persia in place of Vashti and, at risk of her life, appealed to the king to save her people from Haman's decree.«mt:Esther 2:7»«mt:Esther 2:17»{iEs}{jEs}

## In the Bible

Her cousin Mordecai was "the guardian of Hadassah, that is Esther", and "took her as his own daughter" when her father and mother died.«mt:Esther 2:7» After Vashti's removal, "the king loved Esther more than all the women", and he "made her queen in place of Vashti."«mt:Esther 2:17» She did not reveal her people or kindred, as Mordecai had told her, until the second banquet.«mt:Esther 2:10» Mordecai's message to her included the words "who knows whether for a time like this you have come to the kingdom?"«mt:Esther 4:14» She went to the king unsummoned, invited him and Haman to two banquets, named Haman as the enemy at the second, and the decree was turned: Haman was hanged on the tree prepared for Mordecai.«mt:Esther 7:10»

## Esther in the reference works

John Urquhart, in the International Standard Bible Encyclopedia, describes her as an orphan raised at Susa by Mordecai, who "seems to have held a position among the lower officials of the royal palace", chosen from the most beautiful virgins gathered from all the provinces, and bound forever to the record of her people's deliverance. Urquhart takes the name Esther to come from a word for "a star", against the Hebrew Hadassah, "a myrtle", suggests the change may point to the style of her beauty, and calls her a woman of clear judgment, magnificent self-control and noble self-sacrifice. Urquhart adds that nothing more is known of her than the book records.{iEs}

The Encyclopaedia Judaica's article calls her a daughter of Abihail, an exile at Susa, whose name probably comes from the Old Persian word for a star, and notes that she is called Hadassah once, as with the double names of the heroes of Daniel. The article summarises the story: her going in to the king unsummoned, the banquets, the revelation of her origin, and Haman's fall.{jEs}

E. E. Halevy, in the Aggadah section of the same article, makes her a descendant of King Saul, born to a father who died soon after her conception and a mother who died at her birth, and says that the sages counted her among the four most beautiful women in the world.{jEsA}

## Where the works differ

Both derive the name Esther from a word meaning star. They differ on how the two names relate: Urquhart speaks of a change of name from Hadassah, which may point to the style of her beauty,{iEs} while the Judaica article speaks of a double name, as with the heroes of Daniel.{jEs}
"""

je=f"""**Jehoram of Israel** was the son of Ahab, king of Israel at Samaria for twelve years, remembered for the war against Moab, for the Syrian wars, and for the death at Jehu's hand that ended the house of Omri.«mt:2 Kings 3:1»«mt:2 Kings 9:24»{iJe}{jJe}

## In the Bible

The book of Kings says that "Jehoram son of Ahab reigned over Israel in Samaria in the eighteenth year of Jehoshaphat king of Judah, and he reigned twelve years."«mt:2 Kings 3:1» It judges that he did evil in the eyes of Jehovah, "only not like his father and like his mother; and he removed the standing stone of Baal that his father had made."«mt:2 Kings 3:2» He marched with Jehoshaphat of Judah and the king of Edom against Mesha of Moab; the campaign ended when the king of Moab sacrificed his firstborn son on the wall, and "there was great fury against Israel".«mt:2 Kings 3:27» He is called Joram in the account of his death: "Jehu filled his hand with the bow and struck Joram between his arms".«mt:2 Kings 9:24»

## Jehoram in the reference works

S. K. Mosiman, in the International Standard Bible Encyclopedia, makes Jehoram the ninth king of Israel, son of Ahab and Jezebel and successor to his brother, who died childless, and dates his accession to 853 BC. Mosiman sees duplicity in the removal of the pillar of Baal, reading it as a pose of reform over a secret worship, and notes that the Moabite Stone shows Moab tributary to Israel from the days of Omri and in revolt in Ahab's time. Mosiman reads the sacrifice of Mesha's son as turning the tide, so that the allies returned home without a lasting advantage, explains the two dates of 2 Kings 1:17 and 3:1 as the work of the compiler of Kings, who wished to place all of Elisha's acts in this reign, and describes frequent Syrian raids, a siege of Samaria raised by a sudden flight, the probable recovery of Ramoth-gilead by Jehoram, and the defense of it against Hazael, in which Jehoram was wounded and went to Jezreel, where Jehu conspired against him.{iJe}

The Encyclopaedia Judaica puts his reign at 850/1 to 842 BCE, or possibly 853 to 842, and sets out the problem of dating: 2 Kings 3:1 places his accession in the eighteenth year of Jehoshaphat, while 2 Kings 1:17 places it in the second year of Jehoram of Judah. The article resolves it by supposing that Jehoram of Judah ruled jointly with his father, or that Jehoshaphat's years are counted from his sole rule, and adds that those who take the first view hold that Jehoram of Israel reigned only nine or ten years, not twelve. It reads the end of the Moabite war as the Moabites, excited by their king's sacrifice, defeating the allies and freeing themselves permanently, treats the Syrian alliance as broken by the death of Ben-Hadad in 843 and the rise of Hazael, and says that Jehoram removed the pillar of the Tyrian Baal, de-emphasising his mother's cult and allaying the people's dissatisfaction, while permitting Elisha and the other prophets to act freely. The article notes that several scholars find Jehoram of Israel mentioned in the Aramaic inscription attributed to Hazael that was found in the north of the land.{jJe}

## Where the works differ

The works differ on how to read the reform and on the length of the reign. They differ in four places. Mosiman treats the removal of Baal's pillar as double-dealing, while the Judaica article reads it as a de-emphasis of a foreign cult that allayed the people's dissatisfaction. For the dates of 2 Kings 1:17 and 3:1, Mosiman points to a double chronology produced by the compiler, while the Judaica article proposes a co-regency. Mosiman holds to twelve years from 853 BC, while the Judaica article allows nine or ten if the co-regency is taken. On Ramoth-gilead, Mosiman has Jehoram recover and then defend the city, while the Judaica article has Jehoram attempt to capture it.{iJe}{jJe}
"""

pi=f"""**Pithom** was an Egyptian city, one of the two store-cities, with Raamses, that the Israelites built for Pharaoh, and the Egyptian name is read as Per Atum, "house of the god Atum".{P("Exodus",1)}{iPi}{jPi}

## In the Bible

Pithom is named once, in the account of the oppression in Egypt: the Egyptians set chiefs of forced labor over Israel, and the people built store-cities for Pharaoh, Pithom and Raamses.{P("Exodus",1)} The same chapter describes their hard service in mortar and bricks.{P("Exodus",1)}

## Pithom in the reference works

C. R. Conder, in the International Standard Bible Encyclopedia, gives the Egyptian as Pa-tum, "city of the setting sun", and notes that Champollion had read it as a Coptic phrase for a narrow place. Conder reports that in 1885 the excavator Naville found a Roman milestone showing that Heroopolis stood at Tell el Maskhutah in the Wady Tumeilat, with walls and texts of the worship of the god Tum, none older than Rameses II, and a statue naming a "Recorder of Pithom"; that Brugsch placed Heroopolis at a different name and linked it with Pa-Khetam; and that the Patoumos of Herodotus stood some thirty miles farther west, near Bubastis. Conder concludes that there were apparently several places of the name and that the popular argument dating the Exodus to the time of Merneptah, from Pithom's site, is very hazardous.{iPi}

Alan Richard Schulman, in the Encyclopaedia Judaica, gives Per Atum as "House of the god Atum" and notes that the identification with Tell el-Maskhutah has been accepted for many years, although nothing shows that the town there was called Pithom earlier than the 22nd Dynasty. Schulman points to a 19th-Dynasty text, Papyrus Anastasi IV, naming the "pools of Per-Atum of Merneptah which are in Tjeku", and to an alternative site at Tell er-Ratabeh. Schulman calls the most convincing view the reading of Per as the lands under a god's temple, so that Per Atum could mean Heliopolis (On in the Bible), and suggests that the Beth-Shemesh of Jeremiah 43:13 is a Hebrew translation of Per Atum.{jPi}

## Location

Both works start from Tell el-Maskhutah, the site that Naville's excavation favored. Conder keeps it as one of several candidates, with Herodotus's Patoumos farther west; Schulman allows it and Tell er-Ratabeh and prefers Heliopolis.{iPi}{jPi}
"""

pub([("haman","Haman","Persian minister in the book of Esther",hm,[]),("mordecai","Mordecai","Guardian of Esther, vizier of Ahasuerus",mo,[]),("esther","Esther","Jewish queen of Persia",es,[]),("jehoram-of-israel","Jehoram of Israel","Son of Ahab, king of Israel",je,[])])
