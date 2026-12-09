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
iH=isb('H/haggai','Haggai','George L. Robinson'); iE=isb('E/elkanah','Elkanah','F. K. Farr'); iA=isb('A/achsah','Achsah','Willis J. Beecher'); iR=isb('A/archelaus','Archelaus'); iM=isb('M/malchus','Malchus','C. M. Kerr')
jH=ej('haggai','Haggai','Y. M. Grintz and S. D. Sperling'); jE=ej('elkanah','Elkanah','S. E. Loewenstamm'); jA=ej('achsah','Achsah'); jR=ej('archelaus','Archelaus','Abraham Schalit')
H1=P("Haggai",1); S1=P("1 Samuel",1); J1=P("Judges",1)

hag=f"""**Haggai** was a Hebrew prophet whose messages in 520 BC urged the people of Judah, returned from exile, to rebuild the temple in Jerusalem.{H1}{iH}

## The first message

In the second year of King Darius he addressed Zerubbabel, the governor, and Joshua, the high priest. He asked whether it was a time to live in paneled houses while the house of Jehovah lay in ruins, and traced poor harvests and drought to the neglect. The leaders and people obeyed and began work in the same month.{H1}

## Encouragement

To those who thought the new building as nothing beside the old he gave the word to be strong, and the promise: "Greater shall be the latter glory of this house than the former."«mt:Haggai 2:3»«mt:Haggai 2:4»«mt:Haggai 2:9»

## Zerubbabel

His last message{iH} told Zerubbabel that Jehovah would overthrow kingdoms and make him like a signet.«mt:Haggai 2:21»«mt:Haggai 2:22»«mt:Haggai 2:23» George L. Robinson reports that Wellhausen took this as making Zerubbabel the Messiah, but thinks it enough to see a restoring of Zerubbabel to the position that his grandfather Jehoiachin had lost.{iH} The Encyclopaedia Judaica likewise holds that it is probably inaccurate to call the vision messianic in any utopian sense.{jH}

## The man

Little is known of him. Many infer from his question about who had seen the former glory that he had seen the first temple himself and was therefore old.«mt:Haggai 2:3»{iH} The book of Ezra names him with Zechariah in connection with the rebuilding.{iH}
"""

elk=f"""**Elkanah** son of Jeroham was the husband of Hannah and father of Samuel.{S1}

## His family

He came from Ramathaim-zophim in the hill country of Ephraim and had two wives, Hannah and Peninnah; only Peninnah had children. Year by year he went up to Shiloh to worship, and he gave Hannah a double portion, for he loved her. When she wept he asked her, "Am I not better to you than ten sons?"{S1}

## Samuel

Hannah then bore Samuel. Elkanah agreed that she should stay at home until the child was weaned and could be brought to remain before Jehovah.{S1} Afterwards Eli would bless the couple on their yearly visits, and Hannah had three more sons and two daughters.«mt:1 Samuel 2:19»«mt:1 Samuel 2:20»«mt:1 Samuel 2:21»{iE}

## Descent

The first book of Samuel calls him an Ephraimite, while the genealogies in Chronicles trace his line to Levi. S. E. Loewenstamm takes the latter to mean Levites who lived in Mount Ephraim, and notes that some read "Ephraimite" as pointing to descent from Ephrath, whose line belongs to Bethlehem. He also suggests that the Levite descent may possibly have been added later, on account of Samuel's priestly service.{jE}
"""

ach=f"""**Achsah** was the daughter of Caleb, who was given in marriage to Othniel and who asked her father for springs of water.«mt:Joshua 15:17»«mt:Joshua 15:19»

## The offer

Caleb promised her to whoever captured Kiriath-sepher. Othniel son of Kenaz took it and received her as his wife.«mt:Joshua 15:16»«mt:Joshua 15:17» The story is told again in Judges.{J1}

## The request

On coming to Othniel she urged him to ask her father for a field. She slid down from her donkey, and when Caleb asked what she wanted she said: "Give me a blessing; since you have given me the land of the Negev, give me also springs of water." He gave her the upper and the lower springs.«mt:Joshua 15:18»«mt:Joshua 15:19»

## Background

The Encyclopaedia Judaica understands the story as describing how Othniel and the families of Kenaz settled in a region belonging to Caleb.{jA} The name probably means "anklet".{iA}{jA}
"""

arc=f"""**Archelaus**, son of Herod the Great and Malthace, ruled Judea, Samaria and Idumea from 4 BC until the Romans deposed him in AD 6.{iR}{jR}

## Succession

Herod's fourth will named him king, subject to the approval of Augustus. Before he could leave for Rome, unrest broke out at Passover, and the troops he used against it killed about 3,000 people. A delegation from Judea asked the emperor to end Herodian rule. Augustus gave him the territory with the title of ethnarch, promising that of king if he ruled well.{jR}

## Rule

Abraham Schalit writes that he suppressed opposition with great cruelty, replaced high priests, built the town of Archelais and a palace at Jericho, and gave further offense by marrying Glaphyra, his stepbrother's widow.{jR}

## In the Gospel of Matthew

Joseph, on hearing that Archelaus was reigning over Judea in place of Herod, was afraid to go there and withdrew to Galilee.«mt:Matthew 2:19»«mt:Matthew 2:21»«mt:Matthew 2:22»

## Exile

After a further complaint Augustus removed him and exiled him to Vienne in Gaul. Judea was placed under a procurator. He died in exile about AD 16.{jR}
"""

mal=f"""**Malchus** was the slave of the high priest whose right ear Simon Peter cut off at the arrest of Jesus.«mt:John 18:10»{iM}

## In the four Gospels

Only John names both the slave and Peter.«mt:John 18:10» The other three tell of the blow without either name.«mt:Matthew 26:51»«mt:Mark 14:47»«mt:Luke 22:50» Jesus told Peter to sheathe his sword.«mt:John 18:11» Luke alone relates that Jesus touched the ear and healed him.«mt:Luke 22:51»{iM}

## A relative

Later one of the high priest's slaves, a relative of the man Peter had wounded, challenged Peter with having been in the garden.«mt:John 18:26»

## Interpretation

C. M. Kerr identifies the high priest as Caiaphas and infers from the healing that the ear had not been entirely severed.{iM}
"""

pub([("haggai","Haggai (prophet)","A prophet of the rebuilding",hag,[]),
("elkanah","Elkanah (father of Samuel)","Husband of Hannah",elk,[]),
("achsah","Achsah","Caleb's daughter",ach,[]),
("archelaus","Archelaus (son of Herod)","Ethnarch of Judea",arc,[]),
("malchus","Malchus (high priest's slave)","The man whose ear was healed",mal,[])])
