import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Rachel was the younger daughter of Laban, the beloved wife of Jacob and the mother of Joseph and Benjamin. She is one of the four matriarchs of Israel.«je» Her name means "ewe."«je»

[[picture 1]]

## At the well

Jacob first sees her arriving with her father's sheep. He rolls the stone from the well, waters the flock, kisses her and weeps.«mt:Genesis 29:6»«mt:Genesis 29:10»«mt:Genesis 29:11» She "was beautiful in form and lovely to look at," and he offers seven years' work for her, which "seemed to him but a few days, because of his love for her."«mt:Genesis 29:17»«mt:Genesis 29:18»«mt:Genesis 29:20»

## Rachel and Leah

On the wedding night Laban substitutes her elder sister Leah. Jacob then receives Rachel as well, in return for seven more years, and loves her more than Leah.«mt:Genesis 29:25»«mt:Genesis 29:28»«mt:Genesis 29:30» Leah bears sons while Rachel is barren. "Give me children, or else I die!" she tells Jacob, and gives him her maidservant Bilhah so that she may have children through her.«mt:Genesis 29:31»«mt:Genesis 30:1»«mt:Genesis 30:3» She bargains with Leah for the mandrakes that Reuben has found.«mt:Genesis 30:14»«mt:Genesis 30:15» At last "God remembered Rachel," and she bears Joseph.«mt:Genesis 30:22»«mt:Genesis 30:23»«mt:Genesis 30:24»

## The household gods

When the family leaves Laban, Rachel steals her father's teraphim, his household images. Not knowing this, Jacob declares that whoever has them shall not live. Rachel hides them in a camel saddle, sits on it, and says she cannot rise.«mt:Genesis 31:19»«mt:Genesis 31:32»«mt:Genesis 31:34»«mt:Genesis 31:35»

[[picture 2]]

## Death and burial

On the road from Bethel she dies giving birth to her second son. She names him Ben-oni, and his father calls him Benjamin.«mt:Genesis 35:16»«mt:Genesis 35:18» She is buried "on the way to Ephrath — that is, Bethlehem," and Jacob sets up a pillar over the grave.«mt:Genesis 35:19»«mt:Genesis 35:20» The first book of Samuel mentions Rachel's tomb "in the territory of Benjamin."«mt:1 Samuel 10:2»

## Remembered

The elders of Bethlehem wish that Ruth may be "like Rachel and like Leah, the two of whom built the house of Israel."«mt:Ruth 4:11» Jeremiah hears "Rachel weeping for her sons" as they are lost to exile,«mt:Jeremiah 31:15» and Matthew applies the words to the children killed at Bethlehem.«mt:Matthew 2:16»«mt:Matthew 2:18»

## In rabbinic tradition

The rabbis told that Jacob, expecting Laban to cheat, had agreed on secret signs with Rachel, and that she gave the signs to Leah to spare her sister disgrace. Her envy, many said, was not of Leah's sons but of Leah's goodness. Some held that she took the teraphim to turn her father from idolatry, others to hide the family's flight, and many traced her early death to Jacob's unwitting curse. In one legend, when Israel was led into captivity, Rachel rose from her grave and pleaded for them, citing her own self-denial toward her sister, and God promised that they would return.«je»
'''+CREDIT
fixed={'je':'"Rachel," Emil G. Hirsch, M. Seligsohn and others, *The Jewish Encyclopedia* (1906): '+JE+'12521-rachel'}
build(head,fixed,"","Rachel (wife of Jacob)","The mother of Joseph and Benjamin","rachel",pictures=[{'search': 'Jacob and Rachel at the well painting', 'caption': "An artist's picture of Jacob and Rachel at the well."}, {'search': "Rachel's Tomb Bethlehem photograph", 'caption': "A wall painting in Bethlehem showing Rachel's Tomb."}])
