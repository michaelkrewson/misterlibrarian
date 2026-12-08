import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Laban, called "the Aramean," was the son of Bethuel, the brother of Rebekah and the father of Leah and Rachel. He was thus both uncle and father-in-law to Jacob.«ej»«je»

## Rebekah's marriage

When Abraham's servant came seeking a wife for Isaac, Laban ran out to meet him,«mt:Genesis 24:29» and he took a leading part in the negotiations over his sister.«ej»

## Jacob in his household

Years later Jacob fled to him. Laban ran to meet his sister's son, embraced him and brought him home.«mt:Genesis 29:13» Jacob offered seven years' service for Rachel.«mt:Genesis 29:18» At the end of them Laban gave him Leah instead, and in the morning Jacob asked, "Why then have you deceived me?"«mt:Genesis 29:23»«mt:Genesis 29:25» Laban gave him Rachel too, for another seven years' work.«mt:Genesis 29:27»

[[picture 1]]

Laban admitted that Jehovah had blessed him for Jacob's sake.«mt:Genesis 30:27» They agreed that Jacob's wages would be animals of certain markings, and Laban at once removed such animals from the flock.«ej»«mt:Genesis 30:35» Jacob nevertheless grew richer than his employer.«ej» He later complained that Laban had changed his wages ten times in twenty years.«mt:Genesis 31:41»

## Pursuit and covenant

Jacob left with his family, and Rachel took her father's teraphim.«mt:Genesis 31:19» Laban pursued and overtook them in the hill country of Gilead, after God had warned him in a dream to speak to Jacob "neither good nor bad."«mt:Genesis 31:23»«mt:Genesis 31:24» He searched the tent but did not find the teraphim, on which Rachel was sitting.«mt:Genesis 31:34»

[[picture 2]]

The two made a covenant and raised a heap of stones,«mt:Genesis 31:44»«mt:Genesis 31:46» which Laban called Jegar-sahadutha and Jacob called Galeed.«mt:Genesis 31:47» Laban said, "May Jehovah watch between me and you."«mt:Genesis 31:49» He kissed "his sons and his daughters," blessed them and went home.«mt:Genesis 31:55»

## Interpretation

Some scholars read the stories of Jacob and Laban as reflecting relations between Israelites and Arameans, and the covenant as explaining an old boundary agreement between the two peoples.«ej» In both his appearances Laban comes across as greedy and crafty.«ej» Rabbinic writers went further, playing on "Aramean" to call him a cheat and identifying him with Beor, the father of Balaam.«ej»«je»
'''+CREDIT
fixed={'ej':'"Laban," Bustanay Oded, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'laban',
'je':'"Laban," Emil G. Hirsch and others, *The Jewish Encyclopedia* (1906): '+JE+'9568-laban'}
build(head,fixed,"","Laban","Rebekah's brother and Jacob's father-in-law","laban",pictures=[{'search': 'Jacob Rachel Leah Laban', 'caption': "Hendrick ter Brugghen's Jacob Reproaching Laban."}, {'search': 'Laban searching for his household gods painting', 'caption': "An artist's picture of Laban searching for his household gods."}])
