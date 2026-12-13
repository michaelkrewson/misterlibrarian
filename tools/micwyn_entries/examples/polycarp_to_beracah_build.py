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
        j=open(n+".md").read(); print(n,len(j),j.count("[[picture"),len(pics),j.count("«"))

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)

def na(i,t,who): return cite('Catholic Encyclopedia, "'+t+'" ('+who+')',NA+i+'.htm')

cP=na('12219b','St. Polycarp','F. J. Bacchus, 1911')
pc=f"""**Polycarp** (died about AD 155) was bishop of Smyrna in Asia Minor and one of the chief links between the age of the apostles and the later church.{cP}

## Sources

What is known of him comes chiefly from the letters of Ignatius of Antioch, from Polycarp's own letter to the Philippians, from passages in Irenaeus, and from a letter of the church at Smyrna describing his death.{cP} F. J. Bacchus, in the Catholic Encyclopedia, follows Lightfoot in judging a later life ascribed to Pionius worthless as history.{cP}

## A link with the apostles

Irenaeus, who had seen Polycarp while still a boy, recalled where he used to sit and how he spoke of his time with John and with others who had seen the Lord.{cP} According to Irenaeus, Polycarp had been taught by the apostles and appointed by them bishop of Smyrna.{cP} In old age he visited Rome under bishop Anicetus. The two disagreed about the date for keeping Easter, and neither persuaded the other, but they parted in peace.{cP} Irenaeus also tells that when Marcion asked to be recognized, Polycarp answered that he recognized *the first-born of Satan*.{cP}

## His letter

His letter to the Philippians answered a request from that church, which had asked for words of exhortation and for copies of the letters of Ignatius.{cP} It is made up largely of passages from the gospels and apostolic writings. Its genuineness was once disputed, but Bacchus calls it one of the best attested documents of antiquity.{cP}

## Martyrdom

During a persecution Polycarp withdrew to a farm outside the city, where he was found when a slave, under torture, disclosed the place. He declined to flee.{cP} In the stadium the proconsul urged him to curse Christ, and he replied: *Fourscore and six years have I served Him, and he has done me no harm. How then can I curse my King that saved me?*{cP} The fire made a wall round him and left him unharmed, so an executioner was ordered to stab him. The body was then burned, and the Christians gathered his bones.{cP}

The year turns on when Statius Quadratus was proconsul of Asia. Bacchus weighs 155 against 166 and concludes that 155 must be approximately correct.{cP}
"""

cI=na('08130b','St. Irenaeus','A. Poncelet, 1910')
ir=f"""**Irenaeus** was bishop of Lyons in Gaul in the later second century and a Father of the Church, known above all for his work against heresies.{cI}

## Life

Information about him is scarce. He was born in the Roman province of Asia or near it, in the first half of the second century; proposed dates range from 115 to 142.{cI} While very young he saw and heard Polycarp, bishop of Smyrna.{cI}

During the persecution under Marcus Aurelius he was a priest of the church at Lyons, and in 177 or 178 its clergy sent him to Rome with a letter to bishop Eleutherius concerning Montanism.{cI} On his return he succeeded the martyr Pothinus as bishop.{cI} In 190 or 191 he interceded with bishop Victor of Rome for the churches of Asia Minor that had been excommunicated over their date for keeping Easter.{cI} He must have died about the end of the second century or the start of the third; A. Poncelet, in the Catholic Encyclopedia, thinks it not very probable that he died a martyr.{cI}

## Writings

He wrote in Greek, and none of his works survives complete in the original.{cI} The chief one, usually called *Against Heresies*, is a treatise in five books directed mainly against Gnosticism. It survives whole in an early Latin translation whose faithfulness Poncelet considers beyond doubt, and is a major source for the Christian literature of the first two centuries.{cI} A second work, the *Proof of the Apostolic Preaching*, known from an Armenian translation, sets out to confirm believers by showing the truth of the gospel from the prophecies of the Old Testament.{cI} Other works are known only from fragments or from mention by later writers.{cI}
"""

cJ=na('08580c','St. Justin Martyr','J. Lebreton, 1910')
ju=f"""**Justin Martyr** (about AD 100 to about 165) was a Christian teacher and defender of the faith in the second century, who wrote in defense of Christians and died a martyr.{cJ}

## Life

Justin was born in Palestine, in a town founded under the emperor Vespasian near the site of ancient Shechem, to a family that appears to have been pagan.{cJ} He studied philosophy with a Stoic, a follower of Aristotle, a Pythagorean and finally a Platonist. While still drawn to Plato, he says, an old man he met by the seashore persuaded him that knowledge of God had to come from the prophets.{cJ} He also writes that the fearlessness of Christians facing death convinced him that the charges against them could not be true.{cJ} His conversion came about AD 130, and he later taught in Asia Minor and at Rome.{cJ}

## Writings

Jules Lebreton, in the Catholic Encyclopedia, counts three surviving works as certainly his: two *Apologies*, addressed to Roman authorities in defense of Christians, and the *Dialogue with Trypho*, a long discussion with a Jewish opponent about the law, Christ and the Christians.{cJ} The first *Apology* was written about 153 to 155; Lebreton regards the second as an appendix to it.{cJ} The first also gives an early description of Christian worship, including baptism, the Eucharist and the observance of Sunday.{cJ}

## Death

Justin was condemned at Rome by the prefect Rusticus, with six companions, about AD 165. The account of the trial records their refusal to sacrifice to the gods, after which they were beheaded.{cJ}
"""

iRl=isb('R/ramath-lehi','Ramath-lehi','W. Ewing')
le=f"""**Lehi** (*jaw*) was a place in Judah where, according to the book of Judges, Samson struck down a thousand Philistines with the jawbone of a donkey.«mt:Judges 15:9»«mt:Judges 15:15»{iRl}

## In the story of Samson

The Philistines camped in Judah and spread out at Lehi.«mt:Judges 15:9» When Samson, bound, was brought there, they came shouting to meet him, the spirit of Jehovah rushed on him, and the ropes melted from his arms.«mt:Judges 15:14» He found a fresh jawbone, killed a thousand men with it,«mt:Judges 15:15» and when he threw it away called the place Ramath-lehi.«mt:Judges 15:17»

Very thirsty, he called to Jehovah, who split open a hollow at Lehi so that water came out. He drank and revived, and named the spring En-hakkore.«mt:Judges 15:18»«mt:Judges 15:19»

## Name and place

Ewing explains Ramath-lehi as the *height of Lehi*, and suggests that the name Lehi may have come from a real or imagined likeness of the site to a jawbone.{iRl} The place may have been in the Wadi es-Sarar, not far from Zorah and Timnah, but the evidence does not allow a certain identification.{iRl}
"""

iVb=isb('B/beracah-valley-of','Beracah, Valley of','E. W. G. Masterman')
vb=f"""**The Valley of Beracah** (*blessing*) was the place where King Jehoshaphat and the people of Judah gave thanks after their enemies had been destroyed.«mt:2 Chronicles 20:26»{iVb}

## In Chronicles

Forces from Moab and Ammon came against Jehoshaphat.«mt:2 Chronicles 20:1» The people of Judah went out into the wilderness of Tekoa,«mt:2 Chronicles 20:20» and when they reached the watchtower of the wilderness they saw only the fallen bodies of the enemy.«mt:2 Chronicles 20:24» After three days spent gathering the spoil,«mt:2 Chronicles 20:25» "on the fourth day they assembled in the valley of Beracah, for there they blessed Jehovah; therefore the name of that place was called the valley of Beracah to this day."«mt:2 Chronicles 20:26» They then returned to Jerusalem with joy.«mt:2 Chronicles 20:27»

## Location

In the Wadi Arrub there is a ruin called Breikut, and the valley near it bears the same name. It lies on the main road from Hebron to Jerusalem, not far from Tekoa, and E. W. G. Masterman judges that it suits the narrative well.{iVb}
"""

pub([("polycarp","Polycarp","Bishop of Smyrna and martyr",pc,[]),
("irenaeus","Irenaeus of Lyons","Second-century bishop and writer against heresies",ir,[]),
("justin-martyr","Justin Martyr","Second-century Christian apologist",ju,[]),
("lehi","Lehi (place)","The place of Samson's victory with a jawbone",le,[]),
("valley-of-beracah","The Valley of Beracah","Where Judah gave thanks under Jehoshaphat",vb,[])])
