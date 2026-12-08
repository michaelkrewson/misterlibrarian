import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
A='«src:Acts 1, Mister Translation|https://mistertranslation.com/acts-1.html»'
head='''Judas Iscariot was one of the twelve apostles of Jesus and the one who handed him over to the authorities who arrested him. The Gospels tell little about him beyond his call, his act and his death.«cath»«mt:Mark 3:19»

[[picture 1]]

## Name

Judas is the Greek form of the Hebrew name Judah.«east» "Iscariot" is usually explained as "man of Kerioth," a town in Judah named in Joshua 15:25. That would set him apart from the other apostles, who were Galileans.«cath»«je» Other derivations have been proposed.«cath» John calls him the son of Simon Iscariot.«mt:John 13:2»

## Among the Twelve

He stands in the lists of the apostles, always with a reference to what he later did.«cath»«mt:Matthew 10:4»«mt:Luke 6:16» In John, Jesus says, "Did I not choose you, the Twelve? And one of you is a devil," and the writer explains that he meant Judas.«mt:John 6:70»«mt:John 6:71» John alone says that Judas kept the group's money box and stole from it, and that it was he who complained when costly perfume was poured on Jesus instead of being sold for the poor.«mt:John 12:4»«mt:John 12:5»«mt:John 12:6»

## The agreement

Judas goes to the chief priests on his own initiative.«cath»«mt:Mark 14:10» Mark says that they promised him silver;«mt:Mark 14:11» Matthew has him ask what they will give and names the sum, thirty pieces of silver.«mt:Matthew 26:14»«mt:Matthew 26:15» Luke and John add a further cause: "Satan entered into Judas."«mt:Luke 22:3»«mt:John 13:2»

## The supper and the arrest

At the last meal Jesus announces that one of those present will hand him over, and says of that man that "it would have been better for him if that man had not been born."«mt:Matthew 26:23»«mt:Matthew 26:24» In Matthew, Judas asks, "Surely not I, Rabbi?"«mt:Matthew 26:25» In John, Jesus gives him a dipped piece of bread and tells him to act quickly; he goes out, "And it was night."«mt:John 13:26»«mt:John 13:27»«mt:John 13:30»

Knowing where Jesus often met his disciples, Judas leads an armed party there.«mt:John 18:2»«mt:John 18:3» In the first three Gospels the sign is a kiss.«cath»«mt:Matthew 26:48»«mt:Matthew 26:49» Luke records the reply: "Judas, do you hand over the Son of Man with a kiss?"«mt:Luke 22:48»

[[picture 2]]

## His death

There are two accounts. In Matthew, Judas regrets what he has done, brings back the money, says, "I sinned in handing over innocent blood," throws the silver into the sanctuary and hangs himself. The priests use it to buy the Potter's Field as a burial ground for strangers, which is therefore called the Field of Blood.«mt:Matthew 27:3»«mt:Matthew 27:4»«mt:Matthew 27:5»«mt:Matthew 27:7»«mt:Matthew 27:8» Acts says that Judas himself acquired a field with the money and that, falling headlong, he burst open; the field was called Akeldama, Field of Blood.'''+A+'''

Readers have long noticed the difference. Easton's dictionary harmonized the two by supposing that the rope or branch broke and the body fell,«east» and the Catholic Encyclopedia held that a field bought with his money could be called his.«cath» The Jewish Encyclopedia treats them as separate legends.«je» Papias, an early Christian writer, told a third: Judas swelled horribly and burst on his own land.«je»

Acts also speaks of the place he left; the apostles cast lots, and Matthias is counted with the eleven in his stead.'''+A+''' A prayer of Jesus in John speaks of the one who was lost as "the son of destruction."«mt:John 17:12»

## Why did he do it?

No answer commands agreement. John points to greed; the Jewish Encyclopedia suspected that this motive was a later addition, and suggested instead that Judas, a Judean among Galileans, was not impressed with Jesus' claim to be the Messiah and acted to save himself.«je» A modern theory holds that he expected no execution but wanted to force a crisis that would bring Jesus to power. The Catholic Encyclopedia rejected both that idea and the opposite one, that he had never been a real disciple, and saw in him a gradual failure and a warning.«cath» Easton thought that crime usually springs from many motives at once, and that there was no need to fix on one.«east»

## Later tradition

Irenaeus, writing against heresies, described a Gnostic group, the Cainites, who declared that Judas alone knew the truth and so "accomplished the mystery of the betrayal," and who produced a book they called the Gospel of Judas, which he dismissed as a fiction.«iren» Some of them held that he acted so that mankind could be redeemed.«cath» On the work of that name that survives, see [Gospel of Judas](https://micwyn.com/t/3480/gospel-of-judas).

The Arabic Infancy Gospel makes Judas possessed by Satan from childhood,«je» and Origen supposed that he hanged himself in order to find Jesus in the other world and ask his pardon.«cath» In the Middle Ages he became a stock figure of popular legend and the very type of wickedness.«je»

Bible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).
'''
fixed={'cath':'"Judas Iscariot," William Kent, *The Catholic Encyclopedia*, vol. 8 (1910): https://www.newadvent.org/cathen/08539a.htm',
'je':'"Judas Iscariot," Crawford Howell Toy and Kaufmann Kohler, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/9033-judas-iscariot',
'east':'"Judas," M. G. Easton, *Easton\'s Bible Dictionary* (1897), on Wikisource: https://en.wikisource.org/wiki/Easton%27s_Bible_Dictionary_(1897)/Judas',
'iren':'Irenaeus, *Against Heresies* 1.31.1: https://www.newadvent.org/fathers/0103131.htm'}
build(head,fixed,"","Judas Iscariot","The apostle who handed Jesus over: what the Gospels say, the two accounts of his death, and the long argument about why","judas",pictures=[{"search":"Giotto Kiss of Judas Scrovegni Chapel","caption":"Giotto's The Kiss of Judas: Judas wraps Jesus in his yellow cloak as armed men crowd around."},{"search":"Rembrandt Judas Returning the Thirty Pieces of Silver","caption":"Rembrandt's painting of Judas, on his knees, returning the silver to the priests."}])
