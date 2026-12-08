import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
J='«src:Judges 1, Mister Translation|https://mistertranslation.com/judges-1.html»'
head='''Simeon was the second son of Jacob and Leah and the ancestor of the Israelite tribe that bore his name.«ej»

[[picture 1]]

## Birth and name

Leah names him with the words "Because Jehovah has heard that I am unloved, he has given me this one too."«mt:Genesis 29:33» The name is connected with the Hebrew verb for hearing.«ej»

## Shechem

After their sister Dinah is violated by Shechem son of Hamor, Simeon and Levi take their swords, kill every male in the city and bring Dinah out.«mt:Genesis 34:25»«mt:Genesis 34:26» Jacob protests that they have made him "a stench to the inhabitants of the land"; they answer, "Should he treat our sister like a prostitute?"«mt:Genesis 34:30»«mt:Genesis 34:31» On his deathbed Jacob returns to it: "Simeon and Levi are brothers; weapons of violence are their swords," and he declares that he will divide them and scatter them in Israel.«mt:Genesis 49:5»«mt:Genesis 49:7»

[[picture 2]]

## Hostage in Egypt

When the brothers come to Egypt for grain, Joseph takes Simeon from among them and binds him before their eyes, to be held until they bring Benjamin.«mt:Genesis 42:24»«ej» Genesis lists six sons of Simeon, the last of them "Shaul the son of the Canaanite woman."«mt:Genesis 46:10»

## The tribe

Judah invites "Simeon his brother" to fight alongside him, and together they take Zephath, renamed Hormah.'''+J+''' The tribe's land lay inside Judah's, in the south, because Judah's portion was too large for it.«mt:Joshua 19:1»«mt:Joshua 19:9» Its towns included Beersheba, in country suited to herding.«ej»

The tribe shrank: the census in Numbers counts 59,300 at first and 22,200 later.«jeT» Chronicles says that its families "did not multiply" like those of Judah,«mt:1 Chronicles 4:27» yet also records that five hundred Simeonites went to Mount Seir, struck the surviving Amalekites and settled there.«mt:1 Chronicles 4:42»«mt:1 Chronicles 4:43» Zimri, killed with a Midianite woman in the affair of Baal-peor, was a Simeonite chief.«mt:Numbers 25:14»

Simeon is missing from the blessing of Moses and from the song of Deborah. No judge came from the tribe, and under the monarchy its territory was part of the kingdom of Judah.«ej» The Jewish Encyclopedia of 1906 concluded that the tribe was of mixed origin and was fused with Judah at an early date.«jeT» In the book of Revelation it still appears among the tribes, with twelve thousand sealed.«mt:Revelation 7:4»«mt:Revelation 7:7»

## In later tradition

Jewish legend gave Simeon great strength and a terrifying voice, and often made him the brother most hostile to Joseph, the one who threw him into the pit; this explained why Joseph chose him as hostage. Another reason offered was that Joseph wanted to separate him from Levi, so that the two could not do to Egypt what they had done to Shechem.«jeS» A writing called the Testament of Simeon, by contrast, has him repent of his envy.«jeS» Rabbinic sayings also held that beggars and elementary schoolteachers descended from Simeon.«ej»
'''+CREDIT
fixed={'ej':'"Simeon," Bustanay Oded and Moses Aberbach, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'simeon',
'jeS':'"Simeon," Joseph Jacobs, M. Seligsohn and Wilhelm Bacher, *The Jewish Encyclopedia* (1906): '+JE+'13676-simeon',
'jeT':'"Simeon, Tribe of," Emil G. Hirsch, Caspar Levias and Wilhelm Bacher, *The Jewish Encyclopedia* (1906): '+JE+'13677-simeon-tribe-of'}
build(head,fixed,"","Simeon (son of Jacob)","Jacob's second son, and the tribe that was absorbed into Judah","simeon",pictures=[{'search': 'Simeon Levi Shechem', 'caption': 'An old engraving of Simeon and Levi killing the men of Shechem.'}, {'search': 'Tel Beersheba', 'caption': 'The ancient mound of Tel Beersheba in the south.'}])
