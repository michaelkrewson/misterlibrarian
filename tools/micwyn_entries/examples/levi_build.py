import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
N='«src:Numbers 1, Mister Translation|https://mistertranslation.com/numbers-1.html»'
head='''Levi was the third son of Jacob and Leah and the ancestor of the tribe of Levi, which was set apart for the service of the sanctuary. Its members who were not priests are the Levites; the priests descended from Aaron belonged to the same tribe.«ej»

[[picture 1]]

## Name

Leah explains the name at his birth: "Now this time my husband will be joined to me."«mt:Genesis 29:34» The wordplay is on a Hebrew verb for being attached.«ej»

## The man

Little is told of him. To avenge the honor of their sister Dinah, Simeon and Levi take their swords, enter the city of Shechem and kill every male.«mt:Genesis 34:25» Jacob complains that they have made him hated in the land; they answer, "Should he treat our sister like a prostitute?"«mt:Genesis 34:30»«mt:Genesis 34:31» Jacob's last words return to the deed: "Cursed be their anger, for it is fierce … I will divide them in Jacob and scatter them in Israel."«mt:Genesis 49:5»«mt:Genesis 49:7»

His sons were Gershon, Kohath and Merari, and he lived 137 years.«mt:Exodus 6:16» Through Amram and Jochebed his line produced Aaron and Moses.«je»«mt:Exodus 6:20»

## The tribe

When Israel makes the golden calf, Moses calls for those on Jehovah's side, and the sons of Levi rally to him and kill about three thousand people.«mt:Exodus 32:26»«mt:Exodus 32:28» God takes the Levites as his own in place of the firstborn of Israel.«mt:Numbers 3:12» They are to carry and guard the tabernacle and are counted apart from the other tribes.'''+N+'''«ej»

They receive no territory. Instead they have the tithes, in return for their service,«mt:Numbers 18:21»«mt:Numbers 18:23» and forty-eight towns with pasture land among the other tribes.«mt:Numbers 35:7» "Jehovah is his inheritance."«mt:Deuteronomy 10:9» The blessing of Moses praises Levi's loyalty and gives the tribe the Urim and Thummim, the teaching of the law and the offerings on the altar.«mt:Deuteronomy 33:8»«mt:Deuteronomy 33:9»«mt:Deuteronomy 33:10» Malachi speaks of God's covenant with Levi.«mt:Malachi 2:4»

[[picture 2]]

## Priests and Levites

The books of Exodus, Leviticus and Numbers set the sons of Aaron above the other Levites, who assist them; Deuteronomy regards all Levites as fit to serve in the sanctuary. The Encyclopaedia Judaica concludes that in the time of the first temple the line between priests and Levites was not clearly kept, and that it became fixed after the return from exile. Chronicles shows Levites as singers, gatekeepers, treasurers, officials and judges.«ej»

## In the New Testament

The letter to the Hebrews argues that Levi, whose descendants collect tithes, himself paid a tithe to Melchizedek through his ancestor Abraham, and that another priesthood than the Levitical was therefore to be expected.«mt:Hebrews 7:5»«mt:Hebrews 7:9»«mt:Hebrews 7:11»

## In later Jewish writings

Works outside the Bible exalted Levi. In the Testaments of the Twelve Patriarchs he sees visions of the heavens, and angels invest him as priest; the Book of Jubilees has his grandfather Isaac foretell the greatness of his house. The Jewish Encyclopedia connects this picture of a warrior priest with the age of the Hasmonean ruler John Hyrcanus.«je»

The rabbis said that the tribe of Levi alone kept circumcision and avoided idolatry in Egypt, and that Jacob's "scattering" was fulfilled when Levites became teachers everywhere. Some of their stories are less kind: one makes Simeon and Levi the ones who proposed killing Joseph.«ej»
'''+CREDIT
fixed={'ej':'"Levi," Samuel Abramsky and Harry Freedman, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'levi',
'je':'"Levi," Joseph Jacobs, M. Seligsohn and Kaufmann Kohler, *The Jewish Encyclopedia* (1906): '+JE+'9800-levi'}
build(head,fixed,"","Levi (son of Jacob, and his tribe)","The son of Jacob whose descendants became the priests and Levites of Israel","levi",pictures=[{"search":"Gerard Hoet Simeon and Levi slay Shechemites","caption":"An engraving of Simeon and Levi's attack on Shechem."},{"search":"James Tissot The Golden Calf","caption":"James Tissot's painting of the golden calf."}])
