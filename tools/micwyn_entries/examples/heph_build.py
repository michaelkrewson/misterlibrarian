import os, sys
sys.path.insert(0, os.path.expanduser("~/projects/ml-ency-redirect/tools/micwyn_entries"))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
ISBE='https://www.internationalstandardbible.com/'
fixed={
'isbe':'"Hephzibah," *International Standard Bible Encyclopedia* (ed. J. Orr, 1939): '+ISBE+'H/hephzibah.html',
'jeh':'"Hephzi-bah," Emil G. Hirsch and M. Seligsohn, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/7580-hephzi-bah',
'jem':'"Manasseh," sect. 3, J. F. K. S., *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/10343-manasseh',
}
head='''**Hephzibah** is a Hebrew name meaning "my delight is in her." The Bible gives it to two bearers: the mother of King Manasseh of Judah, and Jerusalem itself, in Isaiah's promise that the city will be given a new name.«isbe»«jeh»

[[picture 1]]

## The queen mother

Second Kings introduces the king this way: "Manasseh was twelve years old when he began to reign, and he reigned fifty-five years in Jerusalem; and his mother's name was Hephzibah."«mt:2 Kings 21:1» The *Jewish Encyclopedia* calls her the queen of King Hezekiah and the mother of Manasseh.«jeh» ISBE gives the Septuagint spellings as Hopseiba, Hapseiba and Hophsiba.«isbe» The verse gives no other detail about her.

Her son's reign is told in dark terms: "he did what was evil in the eyes of Jehovah, like the abominations of the nations whom Jehovah drove out," and he "shed innocent blood, very much, until he had filled Jerusalem from end to end."«mt:2 Kings 21:2»«mt:2 Kings 21:16» The *Jewish Encyclopedia* article on Manasseh gives his reign as fifty-three years, "the longest recorded in the annals of Judah," where the text of Kings has fifty-five. It describes him as a boy of twelve at his father's death and a vassal of Assyria, and notes that the Chronicler says the Assyrians took him in chains to Babylon.«jem» See [Hezekiah](/t/5762/hezekiah).

## The new name of Zion

In the second use, the name is a promise. Isaiah 62 begins: "For Zion's sake I will not be silent, and for Jerusalem's sake I will not be still, until her righteousness goes out like brightness, and her salvation like a torch that burns. And nations will see your righteousness, and all kings your glory; and you will be called by a new name, which the mouth of Jehovah will name."«mt:Isaiah 62:1»«mt:Isaiah 62:2» Then the name is given: "It will no longer be said to you 'Forsaken,' and to your land it will no longer be said 'Desolate'; for you will be called 'My Delight Is in Her,' and your land 'Married'; for Jehovah delights in you, and your land will be married."«mt:Isaiah 62:4» The next verse completes the image: "as a bridegroom rejoices over a bride, your God will rejoice over you."«mt:Isaiah 62:5»

ISBE gives the meaning as "my delight is in her," and says the Septuagint translates the name in this verse as *Thelema emon*, "my delight."«isbe» The *Jewish Encyclopedia* says the name is to be borne by the restored Jerusalem "in token that God will not abandon it."«jeh» See [Zion](/t/5720/zion-the-holy-hill).
'''+CREDIT
if __name__=="__main__":
    build(head,fixed,"","Hephzibah (queen mother and name of Zion)","The mother of King Manasseh, and the new name promised to Jerusalem","heph",
      pictures=[{"search":"Jerusalem Old City skyline","caption":"The Old City of Jerusalem."}])
