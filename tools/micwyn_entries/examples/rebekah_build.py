import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Rebekah was the wife of Isaac and the mother of Esau and Jacob. She was the daughter of Bethuel, granddaughter of Abraham's brother Nahor, and sister of Laban.«mt:Genesis 24:15»«mt:Genesis 24:29»

## The well

Abraham, who did not want his son to marry a Canaanite, sent his servant back to his homeland to find a wife.«ej» At the spring the servant saw Rebekah, "very beautiful to look at,"«mt:Genesis 24:16» who gave him a drink and then offered to draw water for his camels until they had finished.«mt:Genesis 24:19» Asked whether she would go with the man, she answered, "I will go."«mt:Genesis 24:58» Her family sent her off with the wish that she would "become thousands of ten thousands."«mt:Genesis 24:60» Isaac took her into his mother Sarah's tent, "and he loved her."«mt:Genesis 24:67»

[[picture 1]]

## The twins

For years she had no children, until Jehovah answered Isaac's prayer.«mt:Genesis 25:21»«ej» When the children struggled inside her she went to inquire of Jehovah and was told, "Two nations are in your womb," and "the elder will serve the younger."«mt:Genesis 25:22»«mt:Genesis 25:23» Isaac loved Esau, "but Rebekah loved Jacob."«mt:Genesis 25:28»

In Gerar, Isaac, afraid that he might be killed on account of her beauty, said that she was his sister.«mt:Genesis 26:7»«je»

## The blessing

When the aged Isaac was about to bless Esau, Rebekah arranged for Jacob to get the blessing in his place. When Jacob feared being found out,«mt:Genesis 27:12» she told him, "Your curse be on me, my son."«mt:Genesis 27:13»«ej» Then, as Esau threatened his brother's life, she urged Jacob to flee to Laban in Haran.«mt:Genesis 27:43»«ej» To Isaac she spoke instead of her loathing at the thought of Jacob marrying one of the local women.«mt:Genesis 27:46»

[[picture 2]]

Genesis does not record her death, only that she was buried with Isaac in the family cave of Machpelah.«mt:Genesis 49:31»«ej»«je»

## Later interpretation

Paul cites the oracle about her twins, given before they had done anything good or bad, as showing that God's choice does not rest on works.«mt:Romans 9:10»«mt:Romans 9:11»«mt:Romans 9:12»

Rabbinic writers praised her as righteous although she came from a family they regarded as wicked, and called her a prophetess who knew by the holy spirit what Isaac had told Esau. They disagreed about her age at marriage, giving figures from three years upward.«ej»«je»
'''+CREDIT
fixed={'ej':'"Rebekah," Nahum M. Sarna, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'rebekah',
'je':'"Rebekah," Emil G. Hirsch and others, *The Jewish Encyclopedia* (1906): '+JE+'12610-rebekah'}
build(head,fixed,"","Rebekah","Wife of Isaac, mother of Esau and Jacob","rebekah",pictures=[{'search': 'Rebecca and Eliezer at the well', 'caption': "An artist's picture of Rebekah at the well."}, {'search': 'Isaac blessing Jacob painting', 'caption': "An artist's picture of Isaac blessing Jacob."}])
