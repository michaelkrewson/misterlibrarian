import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
G='«src:Galatians 4, Mister Translation|https://mistertranslation.com/galatians-4.html»'
head='''Sarah, first called Sarai, was the wife of Abraham and the mother of Isaac. Jewish tradition honors her as the first of the four matriarchs.«ej»

[[picture 1]]

## Family

She is introduced as Abram's wife, with the remark that she was barren.«mt:Genesis 11:29»«mt:Genesis 11:30» She travels with Terah's household from Ur to Haran and then with Abram to Canaan.«mt:Genesis 11:31»«je» Abraham later calls her his half-sister, "my father's daughter, though not my mother's daughter."«mt:Genesis 20:12» That is hard to square with the earlier verse that calls her Terah's daughter-in-law, and the difference is often put down to separate sources.«ej»

## Egypt and Gerar

In a famine Abram goes to Egypt and asks Sarai, because of her beauty, to say that she is his sister. She is taken into Pharaoh's house, and Jehovah strikes the household with plagues.«mt:Genesis 12:11»«mt:Genesis 12:13»«mt:Genesis 12:15»«mt:Genesis 12:17» A similar episode follows at Gerar with King Abimelech, who is warned in a dream.«je»

## Hagar

Still childless, Sarai gives Abram her slave-girl Hagar, hoping to be "built up through her."«mt:Genesis 16:2» When trouble follows, Sarai treats Hagar so harshly that she flees.«mt:Genesis 16:6» After her own son is born, Sarah demands, "Drive out this slave-woman and her son," and Hagar and Ishmael are sent away.«mt:Genesis 21:10»«je»

[[picture 2]]

## The promised son

God changes her name: "you shall not call her name Sarai, for Sarah is her name," and promises that kings of peoples will come from her.«mt:Genesis 17:15»«mt:Genesis 17:16» She is ninety.«je» Overhearing the promise of a son, she laughs to herself, then denies it out of fear.«mt:Genesis 18:12»«mt:Genesis 18:15» When Isaac is born she says, "Laughter God has made for me," a play on his name.«mt:Genesis 21:6»«ej»

## Death

Sarah dies at 127 at Kiriath-arba, that is Hebron. Abraham mourns her and buries her in the cave of Machpelah.«mt:Genesis 23:1»«mt:Genesis 23:2»«mt:Genesis 23:19»

## The name

"Sarah" is usually explained as "princess" or "chieftainess," though some scholars doubt that Sarai and Sarah are simply two forms of one name.«ej»

## In later scripture

Apart from Genesis the Hebrew Bible mentions her once, when Isaiah bids his hearers look to Abraham and to Sarah who bore them.«je» Paul speaks of "the deadness of Sarah's womb" and quotes the promise of her son.«mt:Romans 4:19»«mt:Romans 9:9» In Galatians he reads Hagar and the free woman as two covenants.'''+G+''' Hebrews names her in speaking of the faith by which the child was conceived,«mt:Hebrews 11:11» and the first letter of Peter holds her up to wives.«mt:1 Peter 3:6»

## In Jewish tradition

The rabbis identified her with Iscah, daughter of Haran, which makes her Abraham's niece. They praised her beauty and ranked her gift of prophecy above Abraham's. Her house stood open to guests, a light burned in it from one Sabbath eve to the next, and a cloud rested over her tent. One legend traces her death to the shock of hearing that Abraham had taken Isaac to be sacrificed.«ej»
'''+CREDIT
fixed={'ej':'"Sarah," Myra J. Siff, S. David Sperling and Aaron Rothkoff, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'sarah',
'je':'"Sarah (Sarai)," Emil G. Hirsch, Wilhelm Bacher, Jacob Zallel Lauterbach and others, *The Jewish Encyclopedia* (1906): '+JE+'13194-sarah-sarai'}
build(head,fixed,"","Sarah (wife of Abraham)","The first matriarch of Israel, mother of Isaac","sarah",pictures=[{'search': 'Sarah Abraham angels painting', 'caption': 'Abraham and his three visitors, from the studio of Frans Francken II.'}, {'search': 'Cave of the Patriarchs Hebron', 'caption': 'The Tomb of the Patriarchs at Hebron.'}])
