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
body=f'''**Kinnor** (כִּנּוֹר) is the Hebrew word for a stringed instrument played by hand, the lyre. Brown–Driver–Briggs defines it as a lyre, a "stringed instrument used for popular as well as sacred music".«bdb» Klein gives "harp" and "violin" for it, and says that the Greek *kinura* is a Hebrew loan word.«klein»

## At a glance

| | |
|---|---|
| Hebrew | כִּנּוֹר (*kinnor*) |
| Written in English | kinnor |
| Part of speech | masculine noun |
| The first instrument | Jubal, father of those who play lyre and pipe |
| Skill and healing | a man who knows how to play the lyre |
| Feasting and mirth | with tambourine and lyre at feasts |
| Worship | played before Jehovah, in song and in the psalms |
| Silence and sorrow | the lyres hung up; the lyre stilled |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## The first instrument

The word first appears in the account of Cain's descendants. Jubal "was the father of all who play the lyre and the pipe".«mt:Genesis 4:21» Brown–Driver–Briggs gives this pairing of lyre and pipe at the head of its list.«bdb»

## Skill and the court

The lyre belongs to people with a trained hand. Saul's servants say, "seek a man who knows how to play the lyre; and it shall be, when the evil spirit of God is on you, that he shall play with his hand, and it will be good for you".«mt:1 Samuel 16:16» Brown–Driver–Briggs renders the phrase as "a man skilled in playing on the lyre".«bdb»

## Feasting and mirth

The lyre is the instrument of a party. Laban asks, "so that I might have sent you away with joy and songs, with tambourine and lyre?"«mt:Genesis 31:27» Isaiah's complaint: "And there are lyre and harp, timbrel and pipe and wine at their feasts; but the deed of Jehovah they do not look at".«mt:Isaiah 5:12» Job says of the wicked, "They lift up their voice with tambourine and lyre, and rejoice at the sound of the pipe".«mt:Job 21:12» Brown–Driver–Briggs calls it a "token of merriment".«bdb»

It can be a street instrument too: "Take a lyre, go round the city, forgotten prostitute!"«mt:Isaiah 23:16» Brown–Driver–Briggs reads that as a picture of Tyre.«bdb»

## Worship

In worship the lyre usually accompanies song. A band of prophets comes down "with harp and tambourine and flute and lyre before them".«mt:1 Samuel 10:5» David and Israel make merry "with lyres and with harps and with timbrels".«mt:2 Samuel 6:5» Brown–Driver–Briggs counts the word chiefly in Chronicles and the Psalms for this use.«bdb» The psalmist says, "Give thanks to Jehovah with the lyre".«mt:Psalms 33:2» "with timbrel and lyre let them make music to him".«mt:Psalms 149:3» And near the end of the Psalter: "Praise him with harp and lyre".«mt:Psalms 150:3»

## Silence and sorrow

The lyre also marks what is lost. In exile the singers say, "On the poplars in its midst we hung up our lyres".«mt:Psalms 137:2» Isaiah says, "stilled the gladness of the lyre".«mt:Isaiah 24:8» Ezekiel says of Tyre, "the sound of your lyres will be heard no more".«mt:Ezekiel 26:13» And Isaiah's own lament uses the instrument as a picture of grief: "my insides moan like a lyre for Moab".«mt:Isaiah 16:11»

## Later usage

Jastrow gives "lute, cithern" for the later word, and records that the kinnor of the Temple was seven-stringed.«jastrow»
'''
pub('kinnor','Kinnor (Hebrew word)','The Hebrew word for the lyre, a stringed instrument: what it means and every verse',body,'כנור',intro,md)

# pala
intro,md,N=every('*Pala*',['6381'],'is tagged in','The noun *pele*, a wonder, has its own Strong\'s number and is not listed here. ')
body=f'''**Pala** (פָּלָא) is the Hebrew verb for what is extraordinary: so wonderful, or so hard, that it goes past ordinary measure. Klein gives "to be extraordinary, be difficult; to be wonderful".«klein» Its noun, *pele* (פֶּלֶא), is the wonder itself, and Brown–Driver–Briggs calls it "extraordinary, hard to be understood".«bdb»

## At a glance

| | |
|---|---|
| Hebrew | פָּלָא (*pala*); פֶּלֶא (*pele*, the noun) |
| Written in English | pala; pele |
| Part of speech | verb; masculine noun for the wonder |
| Too hard, too wondrous | a matter beyond judgment; a thing too wonderful to grasp |
| Wonderful, marvellous | works, kindnesses and acts that amaze |
| Acting wonderfully | to do wonders, said of God |
| A special vow | a vow set apart from the ordinary |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

Klein numbers the senses of the first verb: was extraordinary, was difficult; was wonderful, was marvelous.«klein»

## Too wondrous, too hard

The verb first describes something beyond reach. "Is anything too wondrous for Jehovah?"«mt:Genesis 18:14» Jeremiah prays, "no thing is too wondrous for you".«mt:Jeremiah 32:17» Moses applies the word to the law's difficult cases: "If a matter is too wondrous for you to judge".«mt:Deuteronomy 17:8» And a proverb says, "Three things are too wonderful for me, and four I do not know".«mt:Proverbs 30:18» The commandment itself, Moses says, "is not too hard for you, and it is not far off".«mt:Deuteronomy 30:11»

## Wonderful and marvellous

The same verb says that something is wonderful. "Wonderful are your works — and my soul knows it well".«mt:Psalms 139:14» "This came from Jehovah; it is marvellous in our eyes".«mt:Psalms 118:23» In another stem it is turned against God by Job: "you show yourself wondrous against me".«mt:Job 10:16» Klein gives for this stem "he showed himself marvelous", and names this same verse.«klein»

## To do wonders

When God is the subject, the verb is the verb of wonders. "So I will stretch out my hand and strike Egypt with all my wonders that I will do in its midst".«mt:Exodus 3:20» "Blessed be Jehovah God, the God of Israel, who alone does wonders".«mt:Psalms 72:18» "I will tell of all your wonders".«mt:Psalms 9:1» "Sing to Jehovah a new song, for he has done wonders".«mt:Psalms 98:1» Job says that God "does great things, and there is no searching out; wonders, without number".«mt:Job 5:9» Isaiah gives the line "I will go on doing wonders with this people, wonder after wonder".«mt:Isaiah 29:14» Klein gives "he made wonderful, acted wonderfully" for this use.«klein»

In Manoah's story the offering is made on the rock, and "he did a wonder, while Manoah and his wife were watching".«mt:Judges 13:19» And Joshua tells the people to get ready, "for tomorrow Jehovah will do wonders in your midst".«mt:Joshua 3:5»

## A special vow

Klein lists a second verb of the same spelling that means to distinguish, to make special, and he says it occurs in the Bible only in the phrase for a special vow.«klein» Moses speaks to Israel about "when a man makes a special vow, valuing persons to Jehovah".«mt:Leviticus 27:2» The Nazirite is one who "makes a special vow".«mt:Numbers 6:2» And a burnt-offering or a sacrifice is offered "to fulfil a special vow".«mt:Numbers 15:3»

## The noun *pele*

Brown–Driver–Briggs gives the noun *pele* two groups of uses: wonder as something extraordinary and hard to understand, and wonder as God's acts of judgment and redemption.«bdb» The noun has its own number in the tagged text and is not in the verse list below.

## The noun and its relatives

Klein gives the noun *pele* as "wonder, marvel", and relates it to the Aramaic and Syriac words for a riddle.«klein»
'''
pub('pala','Pala (Hebrew word)','The Hebrew verb to be wonderful, too marvellous to be done: what it means and every verse',body,'פלא',intro,md)

# chasid
intro,md,N=every('*Chasid*',['2623'],'is tagged in','')
body=f'''**Chasid** (חָסִיד) is the Hebrew word for a person marked by *chesed*, loyal love: kind, loyal, devout. Klein gives "kind, benevolent" and "pious, godly, devout", and relates it to *chesed*.«klein» Brown–Driver–Briggs gives "kind, pious", and says the word denotes the active practice of *chesed*, kindness.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | חָסִיד (*chasid*) |
| Written in English | chasid |
| Part of speech | adjective, also used as a noun |
| Kind, loyal | of a person who shows kindness; of God |
| The loyal one | the individual pious person |
| His loyal ones | the faithful people of Jehovah, chiefly in the Psalms |
| Not loyal | a nation without loyalty |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

Klein lists three senses: kind, benevolent; pious, godly, devout; and a member of the Hasidic movement of about 1750.«klein»

## Kind, loyal

The first sense is of how one treats others. "With the loyal you show yourself loyal; with the blameless hero you show yourself blameless".«mt:2 Samuel 22:26» Brown–Driver–Briggs puts this under "kind", of man.«bdb» It is also said of God: "Righteous is Jehovah in all his ways, and loyal in all his works".«mt:Psalms 145:17» The lexicon notes that the word is used of God in only two places, this and one in Jeremiah.«bdb»

## The loyal one

Brown–Driver–Briggs gives a second group in which the word names the pious person, the godly man, in the singular.«bdb» "But know that Jehovah has set apart the loyal one for himself".«mt:Psalms 4:3» The cry of a time of decline is, "Save, Jehovah, for the loyal one has come to an end".«mt:Psalms 12:1» Micah says the same: "The loyal one has perished from the land, and there is no one upright among humans".«mt:Micah 7:2» And Moses blesses Levi: "Your Thummim and your Urim belong to your loyal one".«mt:Deuteronomy 33:8»

## Jehovah's loyal ones

In the plural the word is most at home in the Psalms. "Sing to Jehovah, you his loyal ones, and give thanks at the memorial of his holiness".«mt:Psalms 30:4» "Love Jehovah, all you his faithful ones".«mt:Psalms 31:23» "For Jehovah loves justice and will not forsake his loyal ones; they are kept forever".«mt:Psalms 37:28» "You who love Jehovah, hate evil; he keeps the lives of his loyal ones".«mt:Psalms 97:10» "Costly in the eyes of Jehovah is the death of his loyal ones".«mt:Psalms 116:15» The hymn that ends the Psalter's songs gathers them: "his praise in the assembly of the loyal ones".«mt:Psalms 149:1» "Let the loyal ones exult in glory".«mt:Psalms 149:5» Brown–Driver–Briggs notes that this plural sense is found "only in Psalter and chiefly, if not entirely, in late Psalms".«bdb» Outside the Psalms, Hannah's song has the word too, which the reading tradition takes as a plural: "The feet of his faithful ones he guards".«mt:1 Samuel 2:9»

## A nation that is not loyal

The psalmist asks to be judged "against a nation that is not loyal".«mt:Psalms 43:1» Brown–Driver–Briggs reads this as "ungodly", the one use of the word as a plain adjective of a people.«bdb»

## Later usage

Brown–Driver–Briggs observes that in the Maccabean age a party called the pious took its name from this word.«bdb» Klein lists the later *Hasid* of the movement of about 1750, and the Aramaic and Syriac forms, which mean "pious, graceful".«klein»
'''
pub('chasid','Chasid (Hebrew word)','The Hebrew word for a loyal, kind or devout person: what it means and every verse',body,'חסיד',intro,md)

# chanan
intro,md,N=every('*Chanan*',['2603'],'is tagged in','The name *Hanan* has its own Strong\'s number (2605) and is not listed. ')
body=f'''**Chanan** (חָנַן) is the Hebrew verb to show favour, to be gracious: to give a kindness freely, without being owed it. Klein gives "to show favor, be gracious", and under it "had pity" and "he granted amnesty".«klein» Brown–Driver–Briggs gives "show favour, be gracious", and divides the entry into favour shown by people, favour shown by God, and the reflexive stem, to seek or implore favour.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | חָנַן (*chanan*) |
| Written in English | chanan |
| Part of speech | verb |
| Favour shown by God | to bestow favour; to redeem; to give |
| Favour shown by people | to the poor and needy; by considering and sparing |
| Implore favour | to plead with God or with another person |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

Klein lists the senses of the basic stem: showed favor, was gracious, had pity; and granted amnesty.«klein» The noun *chen*, favour or grace, is a separate word and is not in the verse list below. A second verb in Job 19:17, to be loathsome, shares the same Strong's number and is a different word, so that verse is left out.«bdb»

## Jehovah's favour

Jehovah sets the terms of his favour at Sinai: "And I will show favor to whom I will show favor, and I will show mercy on whom I will show mercy".«mt:Exodus 33:19» The priestly blessing asks it: "Jehovah make his face shine on you, and be gracious to you".«mt:Numbers 6:25» The psalmist asks it of God: "Be gracious to me, God, in keeping with your loyal-love".«mt:Psalms 51:1» "Be gracious to me and hear my prayer".«mt:Psalms 4:1» A song of ascents says, "so our eyes are toward Jehovah our God, until he shows us favor".«mt:Psalms 123:2» Brown–Driver–Briggs puts these under favour shown "in the bestowal of redemption from enemies, evils, and sins".«bdb»

Isaiah says, "Jehovah waits to be gracious to you".«mt:Isaiah 30:18» And in the psalm that asks for the law: "graciously give me your law".«mt:Psalms 119:29» Brown–Driver–Briggs counts that verse among the bestowal of favours.«bdb»

## Gifts and blessings between people

The verb is also what a person says of a gift. Jacob answers Esau's question: "The children whom God has graciously given your servant".«mt:Genesis 33:5» And he presses his gift: "for God has dealt graciously with me, and I have everything".«mt:Genesis 33:11» Joseph's blessing to his brother is "God be gracious to you, my son".«mt:Genesis 43:29»

## Showing favour to the poor

Brown–Driver–Briggs gives a separate group, favour shown by people "in dealing with the poor, needy, and orphans".«bdb» "The wicked borrows and does not repay, but the righteous is gracious and gives".«mt:Psalms 37:21» "He who is gracious to the needy honors him".«mt:Proverbs 14:31» And "He who is gracious to the poor lends to Jehovah".«mt:Proverbs 19:17»

## Not showing favour

The verb is also what is withheld. The law of the conquest says, "You shall cut no covenant with them, and show them no favour".«mt:Deuteronomy 7:2» Moses warns of a nation that "will not show favour to a boy".«mt:Deuteronomy 28:50» Brown–Driver–Briggs calls this "by considering and sparing".«bdb»

## To implore favour

The reflexive stem turns the verb round, so that it means to ask for grace. Brown–Driver–Briggs gives it as "seek or implore favour", of man and of God.«bdb» Joseph's brothers remember "the distress of his soul when he pleaded with us".«mt:Genesis 42:21» Moses says, "And I pleaded with Jehovah at that time".«mt:Deuteronomy 3:23» And a psalmist writes, "to Adonai I pleaded for grace".«mt:Psalms 30:8»

## A hope that came too late

David's servants find him calm after the child dies, and he gives the reason in words he had said while the child was still alive: "I fasted and wept; for I said: Who knows whether Jehovah will be gracious to me, so that the child lives?"«mt:2 Samuel 12:22»

## Klein's other senses

Klein also lists the stem "he made gracious, made favorable" and the stem "he sought or implored favor", and "was graceful".«klein»
'''
pub('chanan','Chanan (Hebrew word)','The Hebrew verb to show favour and be gracious: what it means and every verse',body,'חנן',intro,md)

# bor
intro,md,N=every('*Bor*',['953'],'is tagged in','')
body=f'''**Bor** (בּוֹר) is the Hebrew noun for a pit or cistern: a hole dug or hewn out of the ground or rock to hold water, and then a hole that holds a prisoner or a dead person. Klein gives "cistern, pit", "dungeon" and "grave".«klein» Brown–Driver–Briggs gives "pit, cistern, well", and arranges the entry under cistern, pit, dungeon and the pit of the grave.«bdb»

## At a glance

| | |
|---|---|
| Hebrew | בּוֹר (*bor*) |
| Written in English | bor |
| Part of speech | masculine noun |
| Cistern | a hewn tank for water |
| Pit | a pit dug in the ground; Joseph's pit |
| Dungeon | a pit used as a prison |
| The pit of the grave | those who go down to the pit |
| Verses in the tagged Hebrew Bible | {N} (listed at the end of this entry) |

## A cistern

The first sense is a water store cut into the ground. "hewn cisterns that you did not hew" is one of the gifts of the promised land.«mt:Deuteronomy 6:11» A proverb says, "Drink water from your own cistern, and flowing water from the midst of your own well".«mt:Proverbs 5:15» Isaiah uses the picture of Abraham's line: "look to the rock from which you were hewn, and to the hollow of the pit from which you were dug".«mt:Isaiah 51:1»

## A pit

A bor can be a pit dug for a purpose, and an open one is a hazard. "If a man opens a pit, or digs a pit and does not cover it, and an ox or a donkey falls into it".«mt:Exodus 21:33» Brown–Driver–Briggs puts this under "pit", with the verbs to open and to dig.«bdb»

## Joseph in the pit

Joseph's pit is the bor most readers know: his brothers threw him into it. "come, let us kill him and throw him into one of the pits".«mt:Genesis 37:20» "And they took him and threw him into the pit; and the pit was empty — there was no water in it".«mt:Genesis 37:24» Brown–Driver–Briggs cites this pit under "pit", and notes that a pit with no water is the sort that serves as a prison.«bdb»

## A dungeon

A dry bor becomes a prison. Joseph says in Egypt, "I have done nothing that they should put me in the pit".«mt:Genesis 40:15» Later Pharaoh's men "hurried him out of the pit".«mt:Genesis 41:14» Isaiah says of the judgment on the powers above, "as prisoners are gathered into a pit, and shut up in a dungeon".«mt:Isaiah 24:22» And Zechariah says, "I have sent out your prisoners from the pit with no water in it".«mt:Zechariah 9:11»

## The pit of the grave

The same word is used for the grave in poetry and in late writing. Brown–Driver–Briggs gives the pit of the grave, with the set phrase of those going down to the pit.«bdb» "Do not be deaf to me, lest you be silent toward me and I become like those going down to the pit".«mt:Psalms 28:1» "Jehovah, you brought my soul up from Sheol; you kept me alive, from going down to the pit".«mt:Psalms 30:3» And "I am counted with those who go down to the pit".«mt:Psalms 88:4» Isaiah says to the king of Babylon, "Yet you will be brought down to Sheol, to the far reaches of the pit".«mt:Isaiah 14:15» Ezekiel speaks of graves "set in the far reaches of the pit".«mt:Ezekiel 32:23» And a proverb says, "A man burdened with the blood of a life will flee to the pit".«mt:Proverbs 28:17»

## The pit as a figure of trouble

The psalmist is brought "up out of the pit of tumult, out of the miry clay".«mt:Psalms 40:2» Brown–Driver–Briggs gives this phrase as a figure of calamity.«bdb»

## Related words

Klein says the word is a form of *be'er*, a well or pit.«klein» A different, rare Hebrew verb of the same spelling means to choose or examine, and occurs once, in Ecclesiastes 9:1.«klein»
'''
pub('bor','Bor (Hebrew word)','The Hebrew word for a pit or cistern: what it means and every verse',body,'בור',intro,md)
