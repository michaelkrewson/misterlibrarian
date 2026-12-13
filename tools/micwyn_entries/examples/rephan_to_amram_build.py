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

iCh=isb('C/chiun-%281%29','Chiun (1)','Max L. Margolis'); iAsg=isb('A/astrology','Astrology','E. W. Maunder')
re_=f"""**Rephan** is the name of a star god in the speech of Stephen in the book of Acts, where it stands for the *Kiyyun* of the Hebrew text of Amos.«mt:Acts 7:43»«mt:Amos 5:26»{iAsg}

## The two passages

Amos warns Israel: "And you will carry Sikkuth your king, and Kiyyun your images, the star of your god, which you made for yourselves."«mt:Amos 5:26» Stephen quotes the passage in its Greek form: "And you took up the tent of Moloch and the star of the god Rephan, the figures that you made to worship them; and I will move you beyond Babylon."«mt:Acts 7:43»

## The planet Saturn

Max L. Margolis writes that the Hebrew word should be read *kewan*, the Assyrian name by which, at least in late Babylonian times, the planet Saturn was meant; Margolis takes the vowels in the received text to have been modeled on a word of contempt.{iCh} On this reading Amos refers to a worship of Saturn that was in fashion in his day.{iCh}

E. W. Maunder judges the reference to Saturn certain, and offers two explanations of the difference between the names: that Rephan was an Egyptian name for the planet, used for that reason by the Greek translators, or that they misread the first letter of the word as *r* instead of *k*.{iAsg}
"""

iJa=isb('J/james','James','C. M. Kerr'); iAl=isb('A/alphaeus','Alphaeus','A. W. Fortune')
ja=f"""**James the son of Alphaeus** was one of the twelve apostles. He appears in each of the New Testament's lists of them.«mt:Matthew 10:3»{iJa}

## In the lists

Matthew and Mark name him next to Thaddaeus,«mt:Matthew 10:3»«mt:Mark 3:18» and Luke and Acts next to Simon the Zealot.«mt:Luke 6:15»{P("Acts",1)} His father's name distinguishes him from James the son of Zebedee.{iJa}

## Questions of identity

Levi the tax collector is also called "Levi son of Alphaeus".«mt:Mark 2:14» Some have concluded from this that Levi and James were brothers. C. M. Kerr, in the International Standard Bible Encyclopedia, allows that this is possible;{iJa} A. W. Fortune, in its article on Alphaeus, judges it improbable, since the two are never paired as other brothers among the apostles are.{iAl}

He is generally identified with James the younger (or James the Less), whose mother Mary stood watching the crucifixion.«mt:Mark 15:40»{iJa} Many have further identified Alphaeus with the Clopas of John 19:25, a view found as early as Chrysostom. Fortune finds that the steps of the argument cannot be proved, but concludes that it is quite probable the two are the same person.{iAl} Attempts to identify this James with James the brother of Jesus go further still.{iJa}

## Tradition

Later writings record that James was of the tribe of Gad, and that he was stoned for preaching Christ and buried by the sanctuary in Jerusalem.{iJa}
"""

iAb=isb('A/abel-beth-maacah','Abel-beth-maacah','Willis J. Beecher'); iBi=isb('B/bichri','Bichri')
jSh=ej('sheba-ben-bichri','Sheba ben Bichri','Harold Louis Ginsberg')
sh=f"""**Sheba son of Bichri** was a Benjaminite who led a revolt against King David.«mt:2 Samuel 20:1»{jSh}

## Background

The revolt grew out of a quarrel between the men of Israel and the men of Judah over which of them should bring the king home after the defeat of Absalom.«mt:2 Samuel 19:41»«mt:2 Samuel 19:43»{jSh} Ginsberg writes that Sheba belonged to the clan of Becher, a son of Benjamin,«mt:Genesis 46:21» and the name Bichri may itself mean a descendant of Becher.{jSh}{iBi}

## The revolt

Described as "a man of worthlessness", Sheba blew the horn and cried, "We have no portion in David, and no inheritance for us in the son of Jesse; every man to his tent, O Israel!"«mt:2 Samuel 20:1» The men of Israel went after him, while the men of Judah stayed with their king.«mt:2 Samuel 20:2» David told Amasa to muster Judah within three days, but Amasa was late.«mt:2 Samuel 20:4»«mt:2 Samuel 20:5» The king then told Abishai that Sheba would do them more harm than Absalom, and sent him in pursuit.«mt:2 Samuel 20:6» Joab went too, and on the way he killed Amasa.«mt:2 Samuel 20:10»{jSh}

## The siege

Sheba passed through the tribes of Israel to Abel-beth-maacah,«mt:2 Samuel 20:14» a city far to the north.{iAb} Joab's forces besieged it, raising a mound against the wall.«mt:2 Samuel 20:15» A wise woman called to Joab from the city,«mt:2 Samuel 20:16» and he told her that he wanted only one man, Sheba, whom he called "a man of the hill country of Ephraim".«mt:2 Samuel 20:21» She persuaded the people; they cut off Sheba's head and threw it over the wall to Joab, who sounded the horn and returned to Jerusalem.«mt:2 Samuel 20:22»
"""

jJe=ej('jeduthun','Jeduthun','Samuel Ephraim Loewenstamm')
je=f"""**Jeduthun** was a Levite, the head of one of the families of singers that David set apart for the music of worship.{jJe}

## In Chronicles

Jeduthun and Heman are named among those chosen to give thanks to Jehovah,«mt:1 Chronicles 16:41» with trumpets, cymbals and "instruments of the song of God", while the sons of Jeduthun were at the gate.«mt:1 Chronicles 16:42» A doorkeeper, Obed-edom son of Jeduthun, is named in the same passage.«mt:1 Chronicles 16:38»

David singled out his family among the Levites (1 Chronicles 25:1), and its playing and singing were regarded as inspired: Jeduthun is said to have prophesied with the harp in giving thanks and praise (1 Chronicles 25:3).{jJe} He is also called the king's seer (2 Chronicles 35:15).{jJe} In one list the name Ethan stands where Jeduthun would be expected (1 Chronicles 15:17), and one view holds that the two were the same person.{jJe}

## In the Psalms

The name appears in the headings of psalms, such as "For the leader, for Jeduthun"«mt:Psalms 39:1» and "For the leader, on Jeduthun".«mt:Psalms 62:1» How this use of the word is related to the man is obscure.{jJe}
"""

iAm=isb('A/amram','Amram','Edward Mack'); jJo=ej('jochebed','Jochebed','Nahum M. Sarna and S. David Sperling')
am=f"""**Amram** was a Levite, the son of Kohath and the father of Aaron, Moses and Miriam.«mt:Exodus 6:18»«mt:Numbers 26:59»{iAm}

## Family

Amram is listed first among the four sons of Kohath.«mt:Exodus 6:18»«mt:Numbers 3:19» He married Jochebed, "his father's sister", who bore him Aaron and Moses;«mt:Exodus 6:20» another list adds their sister Miriam.«mt:Numbers 26:59» A marriage with an aunt is forbidden in the law of Leviticus,«mt:Leviticus 18:12» and Sarna and Sperling observe that this agrees with other biblical traditions that trace important figures to unions of a prohibited kind.{jJo} He lived 137 years.«mt:Exodus 6:20» A clan of the Kohathites, the Amramites, bore his name.«mt:Numbers 3:27»

## The birth of Moses

The account of Moses' birth does not name the parents, saying only that "a man of the house of Levi went and took a daughter of Levi".«mt:Exodus 2:1»{jJo} The letter to the Hebrews praises their faith, saying that they hid the child for three months and were not afraid of the king's decree.«mt:Hebrews 11:23»

## A question of generations

The International Standard Bible Encyclopedia doubts that Amram was literally Kohath's son. Only four generations are named from Levi to Moses, against ten from Joseph to Joshua, and the Kohathites numbered 8,600 at the Exodus; the article therefore thinks it best to take Amram as a later descendant of Kohath.{iAm}
"""

pub([("rephan","Rephan (Kiyyun)","The star god named in Stephen's speech",re_,[]),
("james-son-of-alphaeus","James son of Alphaeus","One of the twelve apostles",ja,[]),
("sheba-son-of-bichri","Sheba son of Bichri","The Benjaminite who rebelled against David",sh,[]),
("jeduthun","Jeduthun","A Levite leader of the temple singers",je,[]),
("amram","Amram (father of Moses)","A Levite of the family of Kohath",am,[])])
