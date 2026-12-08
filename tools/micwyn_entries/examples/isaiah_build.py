import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
O='«src:Isaiah 1, Mister Translation|https://mistertranslation.com/isaiah-1.html»'
M='«src:Matthew 1, Mister Translation|https://mistertranslation.com/matthew-1.html»'
head='''Isaiah, son of Amoz, was a prophet in Jerusalem in the second half of the eighth century BCE, from about 740 to 700. The book that bears his name has sixty-six chapters; modern scholarship almost unanimously holds that chapters 40 to 66 come from a later time. His name means "salvation of Jehovah."«ej»

[[picture 1]]

## Life

The book opens by dating his vision to the reigns of Uzziah, Jotham, Ahaz and Hezekiah, kings of Judah.'''+O+''' His father is otherwise unknown, though a rabbinic tradition made him the brother of King Amaziah.«ej» Isaiah was married, to a woman called "the prophetess," and had children with symbolic names, one of them Shear-jashub, "a remnant will return."«je»«mt:Isaiah 7:3»

His call came "in the year that King Uzziah died." He saw the Lord on a high throne with attendants crying "Holy, holy, holy is Jehovah of armies," and when the voice asked "Whom shall I send," he answered, "Here I am; send me."«mt:Isaiah 6:1»«mt:Isaiah 6:3»«mt:Isaiah 6:8»

## Isaiah and the kings

He lived while Assyria's conquests threatened both Israelite kingdoms. When Israel and Damascus attacked Judah to force it into an alliance against Assyria, he urged King Ahaz to stay calm. Ahaz instead paid tribute to Assyria for help, which in Isaiah's view bought safety now at the price of disaster later. Under Hezekiah he warned against relying on Egypt, and for three years went barefoot and stripped as a sign of what Assyria would do to Egypt and Nubia. When Sennacherib besieged Jerusalem in 701, he encouraged Hezekiah not to surrender and foretold that the city would not be taken. The siege was lifted.«ej»

[[picture 2]]

## His message

Isaiah saw that the prosperity of his early years rested on oppression: bribed courts, orphans without defenders, small farmers pushed off their land. He did not reject the temple, but held that sacrifice from violent hands was worthless.«ej» "Learn to do good; seek justice; set the oppressed right."'''+O+'''

The Encyclopaedia Judaica sums up his teaching as the holiness of God; trust in God rather than in political schemes; Jerusalem as God's city, to which the nations will one day come; a just king to come; the survival of a remnant; and the priority of right conduct over ritual.«ej» The coming ruler is a "shoot" from "the stump of Jesse," under whom the wolf will live with the lamb.«mt:Isaiah 11:1»«mt:Isaiah 11:6» Another oracle names a child "Wonderful Counselor, Mighty God, Father of Eternity, Prince of Peace."«mt:Isaiah 9:6»

## The book and its authors

By about 180 BCE the book was already known in its present form, and a Dead Sea scroll contains all sixty-six chapters. Traditional Jewish and Christian readers treated it as one prophet's work, though the medieval commentator Abraham ibn Ezra hinted that chapters 40 to 66 were not his. From the late eighteenth century critics argued the point openly. The unknown author of the later chapters is called Second (Deutero-) Isaiah and is dated near 540 BCE, as the Persian king Cyrus was about to take Babylon; many scholars also separate chapters 56 to 66 as a Third Isaiah.«ej»

The later chapters speak to exiles. They begin "Comfort, comfort my people," call for a road for Jehovah in the wilderness, and insist that Israel's God alone directs history and is using Cyrus to free his people.«mt:Isaiah 40:1»«mt:Isaiah 40:3»«ej»

## The Servant

Four passages in the later chapters are called the Servant Songs. The servant is to be "a light of nations,"«mt:Isaiah 49:6» and in the last song he is "pierced from our transgressions."«mt:Isaiah 53:5» Who he is has produced an enormous literature. Most scholars, according to the Encyclopaedia Judaica, identify him with Israel, perhaps also with an individual who represents the people.«ej»

## In the New Testament

The New Testament treats the whole book as Isaiah's.«ej» John the Baptist is the voice crying in the wilderness;«mt:Matthew 3:3» Jesus reads from an Isaiah scroll at Nazareth;«mt:Luke 4:17» and Philip begins from the Servant passage to tell an Ethiopian official about Jesus.«mt:Acts 8:27»«mt:Acts 8:32»«mt:Acts 8:35» Matthew applies the sign of Immanuel to the birth of Jesus, quoting it with the word "virgin."'''+M+''' The Hebrew has a word for a young woman,«mt:Isaiah 7:14» and the difference has long been argued over; see [the discussion of the word *almah*](https://micwyn.com/t/10/one-hebrew-word-in-isaiah-7-14-what-does-almah-do-elsewhere).

## His death

The Bible does not report it. Later works say that he was sawn in two under King Manasseh. In one Talmudic telling he hid inside a cedar, which was sawn through. The tradition consistently has him martyred, and the Encyclopaedia Judaica compares the mention in Hebrews of people "sawn in two."«ej»«mt:Hebrews 11:37» The rabbis ranked him next to Moses and valued him especially as the prophet of consolation.«je»

## In art and music

Christian art made him one of the most pictured prophets because of the passages read as foretelling Jesus' birth; the "Jesse tree" grew from his words. Michelangelo painted him on the Sistine ceiling. The first part of Handel's *Messiah* draws so heavily on the book, beginning with "Comfort ye," that it has been called almost an Isaiah oratorio.«ej»
'''+CREDIT
fixed={'ej':'"Isaiah," Theodore Friedman, Bathja Bayer and others, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'isaiah',
'je':'"Isaiah," Emil G. Hirsch, Thomas Kelly Cheyne and others, *The Jewish Encyclopedia* (1906): '+JE+'8235-isaiah'}
build(head,fixed,"","Isaiah (prophet)","The prophet of Jerusalem and the book that carries his name","isaiah",pictures=[{'search': 'Michelangelo prophet Isaiah Sistine Chapel', 'caption': "Michelangelo's Isaiah on the ceiling of the Sistine Chapel."}, {'search': 'Great Isaiah Scroll Ch53', 'caption': 'The Great Isaiah Scroll from Qumran, at chapter 53.'}])
