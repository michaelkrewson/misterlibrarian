import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
G='«src:Galatians 4, Mister Translation|https://mistertranslation.com/galatians-4.html»'
head='''Ishmael was Abraham's first son, born to Hagar, the Egyptian slave-girl of Sarah, when Abraham was 86.«mt:Genesis 16:15»«mt:Genesis 16:16»«ej» He is regarded as the ancestor of the Ishmaelites and, in later tradition, of Arabs, and Islam honors him as a prophet.«ej»

## Birth

Sarai, having no children, gave her slave-girl to Abram.«mt:Genesis 16:2» After Hagar conceived, there was trouble between the two women, and Hagar fled from harsh treatment.«mt:Genesis 16:6»«ej» The angel of Jehovah found her in the wilderness, told her to return, and said to name the child Ishmael, "for Jehovah has heard your affliction."«mt:Genesis 16:7»«mt:Genesis 16:9»«mt:Genesis 16:11» The name means "God hears."«ej» The angel also said that he would be "a wild donkey of a man — his hand against all."«mt:Genesis 16:12»

## Promise and circumcision

God promised Abraham that Ishmael would father twelve princes and become a great nation, while saying that the covenant would be with Isaac.«mt:Genesis 17:20»«mt:Genesis 17:21» He was circumcised at thirteen.«mt:Genesis 17:25»

## Sent away

[[picture 1]]

After Isaac was born, Sarah saw Hagar's son laughing and demanded that mother and son be driven out, so that he would not inherit with Isaac.«mt:Genesis 21:9»«mt:Genesis 21:10» God told Abraham to listen to her.«mt:Genesis 21:12» In the wilderness of Beersheba, when the water ran out,«mt:Genesis 21:15» "God heard the voice of the boy," and Hagar was shown a well.«mt:Genesis 21:14»«mt:Genesis 21:17»«mt:Genesis 21:19» He grew up in the wilderness, became an archer, lived in Paran and married a woman from Egypt.«mt:Genesis 21:20»«mt:Genesis 21:21»

## Descendants and death

Ishmael joined Isaac in burying Abraham.«mt:Genesis 25:9» Genesis lists his twelve sons, beginning with Nebaioth and Kedar, as "twelve chieftains according to their tribes."«mt:Genesis 25:13»«mt:Genesis 25:16» He died at 137.«mt:Genesis 25:17» Esau married his daughter Mahalath.«mt:Genesis 28:9»

[[picture 2]]

## In Jewish and Christian writing

Paul reads the two sons of Abraham, one of the slave-girl and one of the free woman, as a figure,«ej» and says that the one born according to the flesh persecuted the other.'''+G+''' Rabbinic writers mostly judged Ishmael harshly, yet held that he repented before Abraham's death.«je»«ej»

## In Islam

The Quran calls him a messenger and a prophet who was true to his promise (19:55).«je» He is also presented as one of the founders of the worship at the Kaaba in Mecca. The Quran's account of the son offered in sacrifice was read by Muhammad as concerning Ishmael, according to the *Encyclopaedia Judaica*, though Muslim traditionalists were divided on which son was meant.«ej» Arab genealogists made him the forefather of the northern Arabs.«ej»
'''+CREDIT
fixed={'ej':'"Ishmael," Yehuda Elitzur and others, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'ishmael',
'je':'"Ishmael," Isidore Singer and others, *The Jewish Encyclopedia* (1906): '+JE+'8251-ishmael'}
build(head,fixed,"","Ishmael (son of Abraham)","Abraham's first son, by Hagar","ishmael",pictures=[{'search': 'Hagar and Ishmael in the wilderness painting', 'caption': "An artist's picture of Hagar and Ishmael in the wilderness."}, {'search': 'Negev desert landscape', 'caption': 'Desert country in the Negev.'}])
