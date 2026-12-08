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
        build(body+CREDIT,{},"",t,s,n,[{"search":a,"caption":b} for a,b in pics])
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

M1=P("Matthew",1); J1=P("Jude",1)
ejU=cite('Encyclopaedia Judaica (2007), "Uriah" (D. Boyarin)',EJ+'uriah')
ejUa=cite('Encyclopaedia Judaica (2007), "Uriah," section "In the Aggadah"',EJ+'uriah')
uri=f"""**Uriah the Hittite** was one of David's warriors and the husband of Bathsheba. David had him killed in battle after taking his wife.«mt:2 Samuel 11:3»«mt:2 Samuel 11:15»«mt:2 Samuel 23:39»

[[picture 1]]

## The recall from the war

While Uriah was away with the army, David lay with Bathsheba, and she became pregnant.«mt:2 Samuel 11:4»«mt:2 Samuel 11:5» The king then summoned her husband from the front and told him to go down to his house.«mt:2 Samuel 11:6»«mt:2 Samuel 11:8» Uriah slept at the door of the king's house instead. The ark, Israel and Judah were in booths and Joab's men were camped in the open field, he said, and he would not go home to eat, drink and lie with his wife. Even when David made him drunk, he did not go.«mt:2 Samuel 11:9»«mt:2 Samuel 11:11»«mt:2 Samuel 11:13»

## Death

David wrote to Joab and sent the letter by Uriah's own hand: he was to be set where the fighting was strong and left to be struck down. He died when the men of the city came out against Joab.«mt:2 Samuel 11:14»«mt:2 Samuel 11:15»«mt:2 Samuel 11:17» After the mourning David took Bathsheba as his wife, and "the thing that David had done was evil in the eyes of Jehovah."«mt:2 Samuel 11:27» The prophet Nathan charged him with striking Uriah "with the sword of the sons of Ammon."«mt:2 Samuel 12:9» A later summary of David's reign names this affair as the one matter in which he turned aside.«mt:1 Kings 15:5» Matthew's genealogy calls Solomon's mother simply "the wife of Uriah."{M1}

## Origin and name

Uriah may have been one of the Jebusites who held Jerusalem before David, a people probably of Hittite origin. Other proposals derive his name from Hurrian, and one scholar has suggested that he was a high official, perhaps the intended successor, of the last Jebusite ruler. H. Gunkel, by contrast, regarded the whole story as legend.{ejU}

## In Jewish tradition

In rabbinic discussion Uriah was not a Hittite by descent but merely lived among Hittites. By refusing the king's command to go home he had made himself liable to death as a rebel, and David's sin lay in letting him die by an enemy's sword instead of putting him to death.{ejUa}
"""
naM=cite('The Catholic Encyclopedia (1910), "Mary of Cleophas" (H. Pope)',NA+'09748b.htm')
naB=cite('The Catholic Encyclopedia (1907), "The Brethren of the Lord" (F. Bechtel)',NA+'02767a.htm')
mar=f"""**Mary, the mother of James the younger and of Joses**, was one of the women who watched the crucifixion of Jesus from a distance. Matthew calls her "Mary the mother of James and Joseph."«mt:Mark 15:40»«mt:Matthew 27:56» The women there had followed Jesus from Galilee and served him.«mt:Matthew 27:55»

[[picture 1]]

## At the burial and the empty tomb

With Mary Magdalene she watched where the body was laid.«mt:Mark 15:47» When the Sabbath was over, she, Mary Magdalene and Salome bought spices to anoint it.«mt:Mark 16:1» Matthew speaks of "the other Mary" sitting with the Magdalene opposite the grave and coming with her to see it.«mt:Matthew 27:61»«mt:Matthew 28:1» Luke names "Mary the mother of James" among those who told the apostles what had happened.«mt:Luke 24:10»

## Identity

John places at the cross "Mary the wife of Clopas," listed after Jesus' mother and his mother's sister.«mt:John 19:25» The Catholic Encyclopedia holds that a comparison of the lists seems to identify her with the mother of James and Joses.{naM} A further argument takes Clopas to be the same man as Alphaeus, father of the apostle James, and this Mary to be a sister or sister-in-law of Jesus' mother; which of the two is left uncertain.{naB} The equation of the two men's names has been doubted on the ground that Luke uses both, and that the Greek forms are hard to derive from one another.{naM}

## The brothers of Jesus

Two of the men called Jesus' brothers are also named James and Joses.«mt:Mark 6:3» Catholic writers have argued from this that those brothers were this Mary's sons, and so relatives of Jesus rather than children of his mother. Most Protestant interpreters, by contrast, have taken the brothers to be sons of Mary and Joseph, while many Greek Fathers held them to be sons of Joseph by an earlier marriage.{naB}

## About the sources

The reference work cited here is Catholic.
"""
ejE=cite('Encyclopaedia Judaica (2007), "Enoch" (N. M. Sarna, S. D. Sperling and D. Flusser)',EJ+'enoch-0')
ejEi=cite('Encyclopaedia Judaica (2007), "Enoch," section "In Islam" (H. Z. Hirschberg)',EJ+'enoch-0')
ejEa=cite('Encyclopaedia Judaica (2007), "Enoch," section "In the Aggadah"',EJ+'enoch-0')
eno=f"""**Enoch**, son of Jared and father of Methuselah, stands seventh from Adam in the line of Seth. Instead of recording his death, Genesis says that "Enoch walked with God — and then he was not there, for God took him."«mt:Genesis 5:18»«mt:Genesis 5:21»«mt:Genesis 5:24»

[[picture 1]]

## In Genesis

He fathered Methuselah at 65 and then walked with God for 300 years, so that his days came to 365.«mt:Genesis 5:21»«mt:Genesis 5:22»«mt:Genesis 5:23» That is far short of the lives around him, and matches the number of days in the solar year. The brief notice seems to presuppose a fuller story now lost. Scholars have compared Mesopotamian figures: Enmeduranna, seventh king before the flood and close to the sun god, and Utuabzu, seventh of the sages, who ascended to heaven.{ejE}

## Later literature

Hebrews says that by faith he was taken up so that he did not see death.«mt:Hebrews 11:5» The letter of Jude quotes a prophecy of "Enoch, the seventh from Adam": "Look — the Lord came with his holy myriads," coming to execute judgment.{J1}

In Jewish writing of the Second Temple period Enoch learns God's mysteries and has access to the heavenly tablets. Books of Enoch survive in Ethiopic and Slavonic, and Aramaic fragments many of them corresponding to 1 Enoch, were found at Qumran.{ejE}

## Rabbinic and Islamic views

One strand of Jewish legend makes him ascend in a fiery chariot and become the angel Metatron. Third-century rabbis of the land of Israel, in part answering Christian use of the story, denied this and said God removed a wavering man before he could fall back into sin.{ejEa} Muslim commentators identify him with the prophet Idris of the Quran.{ejEi}

A different Enoch, son of Cain, gave his name to the city his father was building.«mt:Genesis 4:17»
"""
ejK=cite('Encyclopaedia Judaica (2007), "Kish"',EJ+'kish')
kis=f"""**Kish**, a man of the tribe of Benjamin, was the father of King Saul.«mt:1 Samuel 9:1»«mt:1 Samuel 9:2»«mt:Acts 13:21»

[[picture 1]]

## The lost donkeys

He was a son of Abiel and "a mighty man of valour."«mt:1 Samuel 9:1» When his she-donkeys strayed, he sent Saul with a servant to look for them.«mt:1 Samuel 9:3» The king is afterwards called "the son of Kish," as when people asked in surprise what had happened to him that he was prophesying.«mt:1 Samuel 10:11»«mt:1 Samuel 10:21»

## Family and burial

In Samuel, Kish was Saul's father and Ner, father of the commander Abner, was a son of Abiel.«mt:1 Samuel 14:50»«mt:1 Samuel 14:51» The books of Chronicles instead make Ner the father of Kish. The bones of Saul and Jonathan were eventually buried at Zela in Benjamin, in the grave of Kish, probably on the family's own land.«mt:2 Samuel 21:14»{ejK}

## Name

An Akkadian word meaning "given as a present," found in personal names, offers a likely explanation of the name.{ejK}
"""
ejM=cite('Encyclopaedia Judaica (2007), "Machir" (B. Oded)',EJ+'machir')
ejG=cite('Encyclopaedia Judaica (2007), "Gilead" (Y. Aharoni)',EJ+'gilead')
gil=f"""**Gilead**, son of Machir and grandson of Manasseh, is the ancestor of the clan of the Gileadites. He shares his name with the country east of the Jordan.«mt:Numbers 26:29»{ejG}

[[picture 1]]

## Genealogy

His sons head further clans of Manasseh.«mt:Numbers 26:30» Through his son Hepher came Zelophehad, whose five daughters asked for a holding because their father had no son, and were given one.«mt:Numbers 27:1»«mt:Numbers 27:4»«mt:Joshua 17:4»«mt:Joshua 17:3» The heads of the clan of Gilead's sons later objected to Moses that if the women married into other tribes, their land would pass out of their fathers' inheritance.«mt:Numbers 36:1»«mt:Numbers 36:3»

## Clan and country

Machir's sons captured Gilead and drove out the Amorites there, and Moses gave the land to Machir.«mt:Numbers 32:39»«mt:Numbers 32:40» Joshua says that Machir, "the father of Gilead," received Gilead and Bashan because he was a man of war.«mt:Joshua 17:1» In the Song of Deborah the name stands where a tribe might: "Gilead stayed beyond the Jordan."{P("Judges",5)} The song names Machir separately. One explanation of the sources is that the whole clan of Machir first lived west of the Jordan and that part of it later crossed over and became head of Gilead.{ejM}

## Jephthah's father

A man named Gilead also appears as the father of the warrior Jephthah, whose mother was a prostitute; the sons of this Gilead's wife drove Jephthah out.«mt:Judges 11:1»«mt:Judges 11:2»
"""
E=[
("uriah","Uriah the Hittite","Bathsheba's husband, killed at David's order",uri,[("David gives Uriah the letter painting","Uriah receives David's letter.")]),
("marymj","Mary (mother of James and Joses)","Witness of the crucifixion and burial",mar,[("Three Marys at the tomb painting","The women at the tomb.")]),
("enoch","Enoch (son of Jared)","The man whom God took",eno,[("God took Enoch Gerard Hoet","Enoch is taken up.")]),
("kish","Kish (father of Saul)","The Benjaminite whose donkeys strayed",kis,[("Samuel anoints Saul","Samuel anoints Saul, the son of Kish.")]),
("gileadm","Gilead (son of Machir)","Ancestor of the Gileadite clan",gil,[("Ajloun","Ajloun, east of the Jordan, in the country called Gilead.")]),
]
pub(E)
