import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'

def P(book,ch): return f"«src:{book} {ch}, Mister Translation|https://mistertranslation.com/{book.lower().replace(' ','-')}-{ch}.html»"
def cite(t,url): return f"«src:{t}|{url}»"
NA='https://www.newadvent.org/cathen/'
def pub(E):
    for n,t,s,body,pics in E:
        build(body+(CREDIT if "mistertranslation.com" in body or "«mt:" in body else ""),{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        from linkback import splice; splice(n)
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))
def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')



iTn=isb('T/tanner','Tanner','James A. Patch'); iSi=isb('S/simon-%282%29','Simon (2)','S. F. Hunter')
st=f"""**Simon the tanner** was the man in Joppa with whom the apostle Peter lodged for a considerable time, in a house by the sea.«mt:Acts 9:43»«mt:Acts 10:6»

## In the book of Acts

Peter stayed "in Joppa for considerable days with a certain Simon, a tanner".«mt:Acts 9:43» Cornelius, a centurion at Caesarea, was told to send to Joppa for Peter: "this man is a guest with a certain Simon, a tanner, whose house is by the sea."«mt:Acts 10:1»«mt:Acts 10:5»«mt:Acts 10:6»«mt:Acts 10:32»

## A despised trade

James A. Patch writes that the Jews looked on tanning as an undesirable occupation, since at best it came with unpleasant smells and unattractive sights, and might even bring ceremonial uncleanness.{iTn} Patch imagines that Simon found among the disciples of Jesus a fellowship that had been denied him before, and that Peter made the way easier for him by choosing his house.{iTn}

## The house by the sea

S. F. Hunter says the house stood outside the city wall, because of the uncleanness of the trade in Jewish eyes and also for reasons of sanitation.{iSi} Patch adds that the tanneries of the Syrian coast in the writer's own day stood by the shore, so that the foul liquors could be drained off and salt water was at hand for washing the skins.{iTn}
"""

iUr=isb('U/uriah-uruah','Uriah; Uruah','Burton Scott Easton'); jUr=ej('uriah','Uriah')
ur=f"""**Uriah son of Shemaiah** was a prophet from Kiriath-jearim in the days of King Jehoiakim who spoke as Jeremiah did, and was put to death for it.«mt:Jeremiah 26:20»«mt:Jeremiah 26:23»{iUr}

## In the book of Jeremiah

Uriah prophesied against Jerusalem and the land "according to all the words of Jeremiah".«mt:Jeremiah 26:20» When the king sought to kill him, Uriah was afraid and fled to Egypt.«mt:Jeremiah 26:21» Jehoiakim sent Elnathan son of Achbor with other men to bring him back,«mt:Jeremiah 26:22» then struck him down with the sword and threw his body "into the graves of the common people".«mt:Jeremiah 26:23»

## Why the story is told

Burton Scott Easton observes that the account serves partly to show how great Jeremiah's own danger was, and partly to put on record the goodness of Ahikam, who protected Jeremiah.{iUr}

## The name

The name appears here in the longer form *Uriahu*, which was no doubt understood to mean *Jehovah is fire* or *light*.{jUr} It was borne by several others in the Bible, among them Uriah the Hittite, the husband of Bath-sheba, and a priest in the reign of Ahaz.{iUr}
"""

iJh=isb('J/jehoahaz','Jehoahaz','John Franklin Genung'); 
sh=f"""**Jehoahaz son of Josiah**, called Shallum by the prophet Jeremiah, was king of Judah for three months before he was deposed and carried to Egypt.«mt:Jeremiah 22:11»{iJh}

## His brief reign

After Josiah died in battle, "the people of the land" raised Jehoahaz to the throne, although he was a younger son.{iJh} John Franklin Genung suggests that they saw in him a better hope for the Davidic ideal than in his elder brother, the future Jehoiakim, whose tyrannical tendencies may already have been plain.{iJh} The book of Kings judges his reign evil; Chronicles passes no verdict.{iJh}

## Exile

Pharaoh Necho, then on an expedition toward Mesopotamia, put Jehoahaz in bonds at Riblah, later carried him to Egypt, made his brother Jehoiakim king, and laid a heavy fine on the land.{iJh} Jehoahaz died in Egypt.{iJh}

## Jeremiah's word

"Weep not for the dead", the prophet said, "and do not mourn him; weep bitterly for the one who goes away, for he will return no more, nor see the land of his birth."«mt:Jeremiah 22:10» Speaking of "Shallum son of Josiah", he said that the king would die in the place to which he had been exiled.«mt:Jeremiah 22:11»«mt:Jeremiah 22:12» Genung reads Jeremiah's words as sympathetic, a sign that the prophets had set store by the king.{iJh}
"""

iJo=isb('J/jonathan-%281%29','Jonathan (1)','David Francis Roberts'); jJo=ej('jonathan','Jonathan','Shlomo Balter')
jo=f"""**Jonathan son of Gershom** was priest to the tribe of Dan at its northern city, and the founder of a line of priests there that lasted until the exile of the land.«mt:Judges 18:30»

## In the book of Judges

A young Levite from Bethlehem in Judah, not named at first, came to the house of Micah in the hill country of Ephraim and agreed to be his priest for a yearly wage, a set of clothes and his keep.«mt:Judges 17:7»«mt:Judges 17:10» Danites moving north persuaded him that it was better to be priest to a tribe than to one man's house, and he went with them, taking Micah's sacred objects.«mt:Judges 18:19»«mt:Judges 18:20» They gave the captured city of Laish the name Dan, set up the carved image there, and Jonathan and his sons served as its priests.«mt:Judges 18:29»«mt:Judges 18:30» David Francis Roberts, like Shlomo Balter, takes this Jonathan to be the young Levite of the story.{iJo}{jJo}

## Moses or Manasseh

The traditional Hebrew text calls Gershom the son of Manasseh, but the letter *nun* that turns the name *Moses* into *Manasseh* is written raised above the line.{iJo} Roberts quotes the reason given by Rashi, "Because of the honor of Moses was the nun written so as to alter the name", and explains that it was thought undesirable for a descendant of Moses to have anything to do with images.{iJo} Balter likewise calls the added letter an apparent scribal insertion in deference to Moses.{jJo}

## What the story shows

Roberts finds the account important for the light it throws on early religion in Israel: it shows that there were priests who claimed descent from Moses as well as from Aaron.{iJo}
"""

iAb=isb('A/abijah','Abijah','Willis J. Beecher'); 
ab=f"""**Abijah son of Jeroboam** was a child of the first king of northern Israel who fell sick and died, mourned by all Israel.«mt:1 Kings 14:1»«mt:1 Kings 14:18»{iAb}

## The visit to Ahijah

When the boy fell ill, Jeroboam told his wife to disguise herself and go to Shiloh with bread, cakes and honey to ask the prophet Ahijah what would happen to him.«mt:1 Kings 14:2»«mt:1 Kings 14:3» Ahijah could no longer see, but Jehovah had told him who was coming, and at the sound of her feet he called her "wife of Jeroboam" and asked why she was disguising herself.«mt:1 Kings 14:4»«mt:1 Kings 14:5»«mt:1 Kings 14:6»

## The sentence

The prophet foretold the end of Jeroboam's house and told her that the child would die as soon as her feet came into the city.«mt:1 Kings 14:10»«mt:1 Kings 14:12» He alone of the family would be mourned and laid in a grave, "because in him something good toward Jehovah the God of Israel has been found".«mt:1 Kings 14:13» As she came to the threshold of the house in Tirzah, the boy died.«mt:1 Kings 14:17»

## The dynasty

Willis J. Beecher writes that with this child's death the hope of the dynasty perished.{iAb} He is not to be confused with Abijah king of Judah, the son of Rehoboam.{iAb}
"""
pub([('simon-the-tanner','Simon the Tanner',"Peter's host in the house by the sea at Joppa",st,[]),
('uriah-prophet','Uriah son of Shemaiah','The prophet Jehoiakim brought back from Egypt and killed',ur,[]),
('shallum-jehoahaz','Jehoahaz son of Josiah','The three-month king whom Jeremiah called Shallum',sh,[]),
('jonathan-son-of-gershom','Jonathan son of Gershom','The priest of the Danites',jo,[]),
('abijah-son-of-jeroboam','Abijah son of Jeroboam','The child for whom all Israel mourned',ab,[])])
