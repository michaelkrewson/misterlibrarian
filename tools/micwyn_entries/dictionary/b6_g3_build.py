from ld import *
import lemma

# chanan: Job 19:17 is a different verb (be loathsome) that shares Strong's 2603; drop it from this list.
_orig_hits = lemma.hits
def _hits_no_job(keys):
    H, forms, weak = _orig_hits(keys)
    if list(keys) == ['2603']:
        H = [x for x in H if (x[0], x[1], x[2]) != ('Job', 19, 17)]
    return H, forms, weak
lemma.hits = _hits_no_job

# kinnor
intro,md,N=every('*Kinnor*',['3658'],'is tagged in','')
body=f'''**Kinnor** (כִּנּוֹר) is the Hebrew word for a stringed instrument played with the hand: the lyre. Brown–Driver–Briggs gives "lyre".«bdb» Klein gives "harp" first, and "violin" as a later sense.«klein»

## At a glance

| | |
|---|---|
| Hebrew | כִּנּוֹר (*kinnor*) |
| Written in English | kinnor |
| Part of speech | masculine noun |
| Main meanings | lyre; harp |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

The meanings follow the Brown–Driver–Briggs lexicon and Klein.«bdb»«klein»

## The first instrument

The first mention is in Genesis 4:21, of Jubal, who "was the father of all who play the lyre and the pipe".«mt:Genesis 4:21» The word is named with the tambourine in Laban's complaint: "with tambourine and lyre".«mt:Genesis 31:27»

## Praise and feasting

The lyre is used in worship and in feasting. Isaiah describes the feasters: "there are lyre and harp, timbrel and pipe and wine at their feasts".«mt:Isaiah 5:12» The psalmist calls the people to "Give thanks to Jehovah with the lyre".«mt:Psalms 33:2» The last psalm calls for every instrument: "praise him with harp and lyre".«mt:Psalms 150:3»

## Later usage

Klein gives the related words in Aramaic, Syriac and Arabic, and says that the Greek word *kinura*, for a stringed instrument played with the hand, is a Hebrew loan word.«klein»
'''
pub('kinnor','Kinnor (Hebrew word)','The Hebrew word for the lyre, a stringed instrument: what it means and every verse',body,'כנור',intro,md)

# pala
intro,md,N=every('*Pala*',['6381'],'is tagged in','The noun *pele*, a wonder, has its own Strong\'s number and is not listed here. ')
body=f'''**Pala** (פָּלָא) is the Hebrew verb to be wonderful: to be so extraordinary that it is hard to do or to understand. Its noun, *pele* (פֶּלֶא), is the wonder itself.«bdb» Brown–Driver–Briggs gives the noun as "wonder", and "extraordinary, hard to be understood".«bdb»

## At a glance

| | |
|---|---|
| Hebrew | פָּלָא (*pala*); פֶּלֶא (*pele*, the noun) |
| Written in English | pala; pele |
| Part of speech | verb; masculine noun for the wonder |
| Main meanings | be wonderful; be too wondrous; wonder |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

The meanings follow the Brown–Driver–Briggs lexicon and Klein.«bdb»«klein»

## Too wondrous for God

The question of the promise to Abraham and Sarah is a question about wonder: "Is anything too wondrous for Jehovah?"«mt:Genesis 18:14» Jeremiah turns the same question into his prayer about the land: "no thing is too wondrous for you".«mt:Jeremiah 32:17» The root gives a sense of what is beyond human power.

## Wonderful works

The psalmist applies the word to God's works: "Wonderful are your works — and my soul knows it well".«mt:Psalms 139:14» Brown–Driver–Briggs notes that the noun *pele* is used of God's dealings with his people.«bdb»

## Later usage

Klein gives the noun *pele* as "wonder, marvel", and notes the Aramaic and Syriac words for a riddle built on the same root.«klein»
'''
pub('pala','Pala (Hebrew word)','The Hebrew verb to be wonderful, too marvellous to be done: what it means and every verse',body,'פלא',intro,md)

# chasid
intro,md,N=every('*Chasid*',['2623'],'is tagged in','')
body=f'''**Chasid** (חָסִיד) is the Hebrew adjective for a person who keeps the loyal love, *chesed*, and holds to it: kind, loyal, devout. Klein gives "kind, benevolent" and "pious, godly, devout", and says the word is related to *chesed*.«klein» Brown–Driver–Briggs gives "kind, pious", and notes that the word in the psalms means the active practice of kindness.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | חָסִיד (*chasid*) |
| Written in English | chasid |
| Part of speech | adjective, also used as a noun |
| Main meanings | kind; loyal; pious; devout |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

The meanings follow the Brown–Driver–Briggs lexicon and Klein.«bdb»«klein»

## Jehovah's loyal ones

The word is used of the people whom Jehovah keeps. "For Jehovah loves justice and will not forsake his loyal ones; they are kept forever".«mt:Psalms 37:28» Brown–Driver–Briggs notes that the word is used of God as well, in the Psalms and in Jeremiah.«bdb»

## Later usage

Klein lists the later sense of *Hasid*, the name of an eighteenth-century religious movement, and the Aramaic and Syriac forms, which mean "pious, graceful".«klein»
'''
pub('chasid','Chasid (Hebrew word)','The Hebrew word for a loyal, kind or devout person: what it means and every verse',body,'חסיד',intro,md)

# chanan
intro,md,N=every('*Chanan*',['2603'],'is tagged in','The name *Hanan* has its own Strong\'s number (2605) and is not listed. ')
body=f'''**Chanan** (חָנַן) is the Hebrew verb to show favour, to be gracious: to give a kindness freely, without being owed it. Klein gives "to show favor, be gracious", and then "had pity" and "granted amnesty".«klein» Brown–Driver–Briggs gives "show favour, be gracious".«bdb»

## At a glance

| | |
|---|---|
| Hebrew | חָנַן (*chanan*) |
| Written in English | chanan; chen (favour) |
| Part of speech | verb |
| Main meanings | show favour; be gracious; have pity |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

The meanings follow the Brown–Driver–Briggs lexicon and Klein.«bdb»«klein» A second verb, to be loathsome, appears once in Job 19:17 under the same Strong's number; it is a different word, and that verse is left out.«bdb»

## Jehovah's favour

Jehovah sets the terms of his favour: "I will show favor, and I will show mercy on whom I will show mercy".«mt:Exodus 33:19» The psalmist asks the same of him: "Be gracious to me, God, in keeping with your loyal-love".«mt:Psalms 51:1» David hopes, after the child's illness, "Who knows whether Jehovah will be gracious to me, so that the child lives?"«mt:2 Samuel 12:22»

## A blessing from God

People use the word as a blessing and as a prayer for another. Joseph greets his brother Benjamin: "God be gracious to you, my son".«mt:Genesis 43:29» Jacob tells Esau of the children "whom God has graciously given your servant".«mt:Genesis 33:5»

## Later usage

Klein gives "he made gracious, made favorable" and "he sought or implored favor" among the later senses of the verb.«klein»
'''
pub('chanan','Chanan (Hebrew word)','The Hebrew verb to show favour and be gracious: what it means and every verse',body,'חנן',intro,md)

# bor
intro,md,N=every('*Bor*',['953'],'is tagged in','')
body=f'''**Bor** (בּוֹר) is the Hebrew noun for a pit or cistern: a hole cut into the ground or rock to hold water, and sometimes a prison. Klein gives "cistern, pit", then "dungeon" and "grave".«klein» Brown–Driver–Briggs gives "pit, cistern, well".«bdb»

## At a glance

| | |
|---|---|
| Hebrew | בּוֹר (*bor*) |
| Written in English | bor |
| Part of speech | masculine noun |
| Main meanings | pit; cistern; dungeon; grave |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

The meanings follow the Brown–Driver–Briggs lexicon and Klein.«bdb»«klein»

## Joseph in the pit

The first story is the pit into which Joseph's brothers throw him. "And they took him and threw him into the pit; and the pit was empty — there was no water in it".«mt:Genesis 37:24» Brown–Driver–Briggs cites Genesis 37 first among the uses of the word.«bdb»

## The pit of tumult

The word stands for a place of danger. The psalmist is brought up "out of the pit of tumult, out of the miry clay".«mt:Psalms 40:2» Here the pit is a figure for the trouble from which Jehovah rescues him.

## Later usage

Klein gives the sense "dungeon" and "grave", and says the word comes from the word for a well and pit, *be'er*.«klein»
'''
pub('bor','Bor (Hebrew word)','The Hebrew word for a pit or cistern: what it means and every verse',body,'בור',intro,md)
