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


iAn=isb('A/andronicus','Andronicus','H. E. Jacobs'); cCh=cite('John Chrysostom, Homily 31 on Romans','https://www.newadvent.org/fathers/210231.htm')
ju=f"""**Junia** is greeted by Paul, with Andronicus, as one of those "outstanding among the apostles".«mt:Romans 16:7»

## In the letter to the Romans

"Greet Andronicus and Junia, my relatives and my fellow prisoners, who are outstanding among the apostles, and who were in Christ before me."«mt:Romans 16:7»

## Woman or man

The name in this verse has been read both as a woman's name, *Junia*, and as a man's, *Junias*. John Chrysostom, preaching on the passage, took the person for a woman, exclaiming at the devotion of a woman "that she should be even counted worthy of the appellation of apostle".{cCh} H. E. Jacobs, writing in the International Standard Bible Encyclopedia, uses the man's form, Junias.{iAn}

## Outstanding among the apostles

Jacobs says the phrase may mean that the two were held in high esteem by the Twelve, or that they were reckoned among the apostles, in the wider sense in which the word covers traveling missionaries. On that reading Andronicus was one of the most prominent and successful missionaries of the early church.{iAn} Chrysostom read it in the second way, since to be apostles at all was a great thing, and to be of note among them greater still.{cCh}

## Companions of Paul

They had become Christians before Paul, and like him had suffered imprisonment, though when and where can only be guessed.{iAn}
"""
iOp=isb('O/old-prophet-the','Old Prophet, The','David Francis Roberts')
mg=f"""**The man of God from Judah** was an unnamed prophet who came to Bethel to cry out against the altar of King Jeroboam, and who was killed by a lion for disobeying the command he had been given.«mt:1 Kings 13:1»«mt:1 Kings 13:24»{iOp}

## The word against the altar

As Jeroboam stood on the altar, the man of God declared that a son of the house of David, "Josiah by name", would sacrifice on it the priests of the high places.«mt:1 Kings 13:1»«mt:1 Kings 13:2»

## The test

He had been told not to eat or drink there and not to return by the way he came.«mt:1 Kings 13:16»«mt:1 Kings 13:17» An old prophet of Bethel persuaded him to come back by claiming a message from an angel; "He lied to him."«mt:1 Kings 13:18» At table the word of Jehovah came that his corpse would not reach the grave of his fathers, and on the road a lion killed him, then stood beside the body without eating it or harming the donkey.«mt:1 Kings 13:21»«mt:1 Kings 13:22»«mt:1 Kings 13:24»«mt:1 Kings 13:28»

## Name and purpose

Josephus calls him Jadon.{iOp} David Francis Roberts holds that the central point of the story is that God punishes disobedience even in a man of God.{iOp}
"""
op=f"""**The old prophet of Bethel** was the man who drew the man of God from Judah into disobedience and afterward buried him in his own grave.«mt:1 Kings 13:11»«mt:1 Kings 13:30»{iOp}

## The story

Hearing from his son what the visitor had done, the old prophet rode after him, found him under a terebinth and invited him home.«mt:1 Kings 13:11»«mt:1 Kings 13:14»«mt:1 Kings 13:15» Refused, he said that he too was a prophet and that an angel had told him to bring the man back, which was a lie.«mt:1 Kings 13:18» At table a true word came to him, announcing the penalty.«mt:1 Kings 13:20»«mt:1 Kings 13:21»

## The grave

After the lion had killed his guest, he brought back the body, mourned him with the cry "Alas, my brother!" and told his sons to bury him beside the man when he died.«mt:1 Kings 13:29»«mt:1 Kings 13:30»«mt:1 Kings 13:31» He gave as his reason that the word spoken against the altar at Bethel would surely come to pass.«mt:1 Kings 13:32»

## Judgments on him

David Francis Roberts observes that he is not the chief figure of the narrative. Roberts judges the request severely all the same: the old prophet, having caused the other's ruin, planned to protect his own bones under cover of his victim's, as happened when King Josiah spared the grave.{iOp}

## Historical character

Roberts reports that Benzinger reads the account as a *midrash*, an edifying story developed from a Scripture theme, while Kittel and Benzinger also think it possible that it rests on a historical incident.{iOp}
"""
iGe=isb('G/genealogy-of-jesus-christ-the','Genealogy of Jesus Christ, The','Louis Matthews Sweet')
he=f"""**Heli** is named in Luke's genealogy of Jesus as the father of Joseph.«mt:Luke 3:23»

## In Luke

Jesus was about thirty when he began, "being the son — as was supposed — of Joseph, of Heli".«mt:Luke 3:23»

## The difficulty

Matthew's genealogy gives Joseph's father as Jacob, Luke's as Heli.{iGe} Louis Matthews Sweet argues that Joseph may easily have been, and in Sweet's view undoubtedly was, legally the son and heir of both.{iGe}

## A link with Mary

Scholars have been divided over whether Luke's list is Joseph's, as it appears, or Mary's. Sweet puts forward, as a supposition, that Luke gives the point where the lines of Joseph and Mary, who were akin, meet; this would fit a Talmudic reference to Mary as the daughter of Heli. Sweet judges that nothing of real weight can be urged against it except that it is too simple, and that its simplicity is precisely its recommendation.{iGe}
"""
iJu=isb('J/justus','Justus','S. F. Hunter')
tj=f"""**Titius Justus** was a worshiper of God in Corinth whose house, next door to the synagogue, received Paul.«mt:Acts 18:7»{iJu}

## In Acts

"And moving on from there he went into the house of a man named Titius Justus, one worshiping God, whose house was adjoining the synagogue."«mt:Acts 18:7»

## The name

The manuscripts differ: some give *Justus* alone, others *Titus Justus* or *Titius Justus*.{iJu} One suggestion, cited from Cheyne, is that these are corruptions of *Tertius Justus*, and that he was the Tertius of Romans 16:22.{iJu}

## His place in Corinth

S. F. Hunter judges that he was probably a Roman citizen, who could help the apostle reach the better class of the city, and that while Paul went on lodging with Aquila and Priscilla, he made this house his own synagogue.{iJu}
"""
pub([('junia','Junia','Greeted as outstanding among the apostles',ju,[]),
('man-of-god-from-judah','The Man of God from Judah','The prophet who cried out against the altar at Bethel',mg,[]),
('old-prophet-of-bethel','The Old Prophet of Bethel','He lied to a fellow prophet, then buried him',op,[]),
('heli','Heli, Father of Joseph',"A name in Luke's genealogy of Jesus",he,[]),
('titius-justus','Titius Justus',"Paul's host beside the synagogue at Corinth",tj,[])])
