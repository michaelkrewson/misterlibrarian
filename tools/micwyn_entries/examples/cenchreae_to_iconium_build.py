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

def isb(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
iCe=isb('C/cenchreae','Cenchreae'); iCn=isb('C/cnidus','Cnidus','E. J. Banks'); iCo=isb('C/cos','Cos','J. E. Harry'); iDe=isb('D/derbe','Derbe','W. M. Calder'); iIc=isb('I/iconium','Iconium','W. M. Calder')

ce=f"""**Cenchreae** was the eastern seaport of Corinth, where someone had his head shorn because of a vow before Paul sailed for Syria, and the home of the servant of the congregation Phoebe.«mt:Acts 18:18»«mt:Romans 16:1»{iCe}

## In the Bible

Luke records that Paul sailed away for Syria, and with him Priscilla and Aquila, "having had his head shorn at Cenchreae, for he had a vow."«mt:Acts 18:18» Paul writes: "I commend to you Phoebe, our sister, who is also a servant of the congregation in Cenchreae".«mt:Romans 16:1»

## Cenchreae in the reference work

The International Standard Bible Encyclopedia describes a seaport of Corinth on the eastern side of the isthmus, and says that the King James Version incorrectly spells the name Cenchrea. The article takes it that Paul had his hair shorn there before sailing, and reasons that a local church must have been established there by Paul, since Phoebe, the deaconess of Cenchreae, was entrusted with the Epistle to the Romans and commended to its readers in the highest terms, with a charge to assist her in whatever matter she might need.{iCe}
"""

cn=f"""**Cnidus** was a city of Caria on the southwest tip of Asia Minor, off which the ship carrying Paul arrived with difficulty on the way to Rome.«mt:Acts 27:7»{iCn}

## In the Bible

On the voyage to Rome, Luke writes of "arriving off Cnidus, the wind not letting us go on".«mt:Acts 27:7»

## Cnidus in the reference work

E. J. Banks, in the International Standard Bible Encyclopedia, describes a city of Caria in the Roman province of Asia, at the end of a long narrow peninsula, now Cape Crio, that projects ninety miles into the sea and divides the Aegean from the Mediterranean, so that ships sailing along the south coast turn northward there. Banks says the city stood on the tip and on a small island joined to it, forming two harbors, one of which could be closed by a chain, and that it held the rank of a free city, with Jews there as early as the second century BC. Banks notes its ruins, with sea-walls, two theaters and an odeum, and its fame for a shrine of the goddess of love and the statue of that goddess by Praxiteles.{iCn}
"""

co=f"""**Cos** was a Greek island off the coast of Caria, with a capital of the same name, where Paul's ship called on the way from Miletus to Patara.«mt:Acts 21:1»{iCo}

## In the Bible

After taking leave of the Ephesian elders, Luke writes, "we made a straight run and came to Cos, and the next day to Rhodes, and from there to Patara".«mt:Acts 21:1»

## Cos in the reference work

J. E. Harry, in the International Standard Bible Encyclopedia, describes an island of the Sporades off the coast of Caria, mountainous in the south, identified with the modern Stanchio, famous for wine, wheat, ointments and silk. Harry says its capital possessed a famous hospital and medical school and was the birthplace of Hippocrates, with a plane tree in the town, over two thousand years old, called "the tree of Hippocrates". Harry adds that Cos was one of the six Dorian colonies, later one of the Jewish centers of the Aegean, that Herod the Great was among its benefactors, and that it appears in 1 Maccabees 15:23 as well as in Acts 21:1.{iCo}
"""

de=f"""**Derbe** was a city in the southeast of the Lycaonian plain, a frontier town of the Roman province of Galatia, visited by Paul and Barnabas after they fled from Lystra, and the home of Gaius, who traveled with Paul.«mt:Acts 14:6»«mt:Acts 14:20»«mt:Acts 20:4»{iDe}

## In the Bible

Paul and Barnabas fled "to the cities of Lycaonia, Lystra and Derbe".«mt:Acts 14:6» After Lystra, "on the next day he went out with Barnabas to Derbe."«mt:Acts 14:20» They preached there and made a considerable number of disciples.«mt:Acts 14:21» Among Paul's companions was "Gaius of Derbe".«mt:Acts 20:4»

## Derbe in the reference work

W. M. Calder, in the International Standard Bible Encyclopedia, writes that it may be regarded as highly probable that Paul passed through Derbe on Paul's third journey as well as the first and second, on the view, now accepted by the majority of English and American scholars, that the churches of Galatia were in South Galatia. Calder traces its history from the seat of Antipater, who entertained Cicero, to a frontier city and customs station after Laranda passed to Antiochus's kingdom in 37 to 41 AD, on a great Roman road to the Cilician Gates, and says that the title "Claudian" shows considerable importance and strong pro-Roman feeling. Calder reports that Sterrett fixed the site approximately and Ramsay placed it at Gudelisin, and explains that Paul's mission concentrated on the centers of Greco-Roman civilization, so that Paul went no farther across the frontier of the province. Calder reports Ramsay's point that Paul's omission of Derbe from the places of persecution in 2 Timothy 3:11 suggests that Paul's work there succeeded.{iDe}
"""

ic=f"""**Iconium** was a city on the border of Phrygia and Lycaonia, one of the chief cities in the south of the Roman province of Galatia, visited by Paul and Barnabas on the first journey and again later, where a great number of Jews and Greeks believed and then trouble drove the apostles to Lystra and Derbe.«mt:Acts 14:1»«mt:Acts 14:6»{iIc}

## In the Bible

After shaking off the dust of their feet at Antioch, the two apostles "went to Iconium".«mt:Acts 13:51» There, "it came about in Iconium that they went in together to the synagogue of the Jews and spoke in such a way that a great number of both Jews and Greeks believed."«mt:Acts 14:1» Timothy "was well spoken of by the brothers in Lystra and Iconium."«mt:Acts 16:2» Paul later recalls the "persecutions, sufferings, such as happened to me at Antioch, at Iconium, at Lystra".«mt:2 Timothy 3:11»

## Iconium in the reference work

W. M. Calder, in the International Standard Bible Encyclopedia, discusses whether Iconium belonged to Phrygia or Lycaonia: most ancient authorities, writing from the Roman provincial point of view, give it to Lycaonia, but Xenophon calls it the last city of Phrygia, and Acts 14:6, with its flight to the cities of Lycaonia, implies that the border ran between Iconium and Lystra. Calder adds that two inscriptions in the Phrygian language found at Iconium in 1910 show the language in use there for two centuries after Paul's visits. Calder describes it as a Hellenic city with a pro-Roman bias, given the title Claudiconium by Claudius and raised to a colony only by Hadrian, later capital of the province Lycaonia, and the modern Konia, the main trading center of the Lycaonian plain. Calder also notes that Paul's experiences there form part of the semi-historical legend of Thekla.{iIc}
"""
pub([("cenchreae","Cenchreae","Eastern seaport of Corinth",ce,[]),("cnidus","Cnidus","Caria's headland city",cn,[]),("cos","Cos","Island of Hippocrates",co,[]),("derbe","Derbe","Frontier city of Lycaonia",de,[]),("iconium","Iconium","City of Phrygia and Lycaonia",ic,[])])
