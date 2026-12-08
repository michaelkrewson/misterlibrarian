import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Noah, son of Lamech, is the hero of the flood story in Genesis. He builds the ark, saves his family and the animals, and becomes the ancestor of all people after the flood.«nce»

[[picture 1]]

## Name

At his birth Lamech says, "This one will comfort us in our work, and in the painful toil of our hands, from the ground Jehovah has cursed."«mt:Genesis 5:29» The name sounds like the Hebrew word for rest, while the explanation uses a word for comfort or relief.«nce»

## The ark

In a corrupt world "Noah found favor in the eyes of Jehovah." He was "a righteous man, blameless in his generation," who walked with God.«mt:Genesis 6:8»«mt:Genesis 6:9» He is told to make an ark of gopher wood, sealed with pitch, 300 cubits long, 50 wide and 30 high, with three decks.«mt:Genesis 6:14»«mt:Genesis 6:15»«mt:Genesis 6:16» One passage has him take pairs of the animals, while another asks for seven pairs of every clean animal.«mt:Genesis 7:2»«je»

The ark comes to rest "on the mountains of Ararat."«mt:Genesis 8:4» Noah sends out a raven and then a dove, which at last returns with a freshly plucked olive leaf.«mt:Genesis 8:11»«je»

[[picture 2]]

## The covenant

Noah's first act on dry ground is to build an altar and offer sacrifice, and Jehovah resolves never again to strike down every living thing.«mt:Genesis 8:20»«mt:Genesis 8:21» Meat may now be eaten, but not with its blood, and human life is protected: "Whoever sheds human blood, by humans his blood will be shed."«mt:Genesis 9:4»«mt:Genesis 9:6» The sign of the covenant is the bow in the clouds.«mt:Genesis 9:13»

## The vineyard

Noah is "the first to plant a vineyard." He drinks and lies uncovered in his tent. Ham sees him and tells his brothers; Shem and Japheth cover him without looking.«mt:Genesis 9:20»«mt:Genesis 9:21»«mt:Genesis 9:22»«mt:Genesis 9:23» Waking, Noah curses not Ham but Ham's son Canaan, and blesses Shem and Japheth.«mt:Genesis 9:25»«mt:Genesis 9:26»«mt:Genesis 9:27» He dies at 950.«mt:Genesis 9:29»

## Sources of the story

Scholars have long read the Genesis account as woven from two older traditions, usually called the Priestly and the Yahwist, which differ on details such as the number of animals and the length of the flood. The vineyard story is thought to have been separate from the flood account at first.«nce» A Babylonian flood story has its own hero, and may have been a source of the biblical narrative.«je»

## In later books

Ezekiel names Noah with Daniel and Job as a model of righteousness.«mt:Ezekiel 14:14» Isaiah recalls "the waters of Noah" as the pattern of a sworn promise.«mt:Isaiah 54:9» In the New Testament the days of Noah illustrate how suddenly the end will come;«mt:Matthew 24:37»«mt:Matthew 24:39» Hebrews presents him as an example of faith;«mt:Hebrews 11:7» and the second letter of Peter calls him "a herald of righteousness."«mt:2 Peter 2:5»

## In Jewish and Islamic tradition

The rabbis disagreed about how righteous Noah was: some held that he was good only by comparison with a very wicked generation, others that in a better age he would have been better still. In legend he warns his neighbors for years while he builds, and during the year in the ark he hardly rests for feeding the animals.«je» Islamic tradition counts him among the great prophets, and the Quran tells of him often.«je»
'''+CREDIT
fixed={'nce':'"Noah," J. E. Jensen, *New Catholic Encyclopedia*, via Encyclopedia.com: '+EJ+'noah',
'je':'"Noah," Emil G. Hirsch, Wilhelm Bacher, M. Seligsohn and others, *The Jewish Encyclopedia* (1906): '+JE+'11571-noah'}
build(head,fixed,"","Noah (patriarch)","The builder of the ark and second father of humankind","noah",pictures=[{'search': "Edward Hicks Noah's Ark", 'caption': "Edward Hicks's painting of the animals entering the ark."}, {'search': 'Mount Ararat', 'caption': 'Mount Ararat. Genesis says the ark came to rest on the mountains of Ararat.'}])
