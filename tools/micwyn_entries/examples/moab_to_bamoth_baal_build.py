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


iAm=isb('A/ammon-ammonites','Ammon; Ammonites','H. Porter'); iMo=isb('M/moab-moabites','Moab; Moabites','H. Porter')
ma=f"""**Moab and Ammon** were Israel's two kindred nations east of the Jordan and the Dead Sea, traced in Genesis to the two daughters of Lot.«mt:Genesis 19:36»{iMo}{iAm}

## Origin

After Lot's daughters became pregnant by their father, the elder bore a son named Moab and the younger a son named Ben-Ammi, the fathers of the Moabites and the children of Ammon.«mt:Genesis 19:36»«mt:Genesis 19:37»«mt:Genesis 19:38» H. Porter writes that the Moabites were a Semitic people akin to the Hebrews, as shown both by this descent and by their language, which on the evidence of the Moabite Stone was practically the same as Hebrew.{iMo} Porter explains the Old Testament name of the Ammonites, *children of my people*, in the same sense of relatives.{iAm}

## The two lands

Moab was the high tableland east of the Dead Sea, about 50 miles long and 30 wide, cut by deep gorges such as that of the Arnon.{iMo} The Ammonites lived east of the Dead Sea and the Jordan, between the Arnon and the Jabbok, though the Amorites had taken part of that land from them before the Hebrews arrived.{iAm}

## Kinship and hostility

Israel was told not to harass Moab or the sons of Ammon, because Jehovah had given their lands to the sons of Lot as a possession.«mt:Deuteronomy 2:9»«mt:Deuteronomy 2:19» The later history was one of repeated conflict: Porter recounts that the Ammonites oppressed the Israelites in the days of Jephthah, calls their conduct in the days of Saul and David particularly shameful, and notes that they joined the Moabites in an attack on Jehoshaphat.{iAm}
"""
iPh=isb('P/philippi','Philippi','M. N. Tod')
pj=f"""**The Philippian jailer** was the keeper of the prison in Philippi where Paul and Silas were held, who was baptized with all his household after an earthquake opened its doors.«mt:Acts 16:23»«mt:Acts 16:33»

## The night in the prison

The magistrates had Paul and Silas beaten with rods, and after many blows they were thrown into prison with an order to the jailer to keep them securely. He put them in the inner prison with their feet in the stocks.«mt:Acts 16:22»«mt:Acts 16:23»«mt:Acts 16:24» About midnight, as Paul and Silas were praying and singing, a great earthquake shook the foundations, opened all the doors and loosed everyone's bonds.«mt:Acts 16:25»«mt:Acts 16:26» Waking to see the doors open and supposing the prisoners had escaped, the jailer drew his sword to kill himself, but Paul called out, "Do yourself no harm, for we are all here!"«mt:Acts 16:27»«mt:Acts 16:28»

## His question

Trembling, he fell down before them and asked, "what must I do to be saved?" They answered, "Believe on the Lord Jesus, and you will be saved, you and your household."«mt:Acts 16:29»«mt:Acts 16:30»«mt:Acts 16:31» He washed them of the blows, was baptized with all who were his, set a table before them and rejoiced.«mt:Acts 16:33»«mt:Acts 16:34»

## The next day

M. N. Tod relates what followed: in the morning the magistrates sent their officers to the jailer with orders to release the two men, and Paul refused to be dismissed in that way, since as Roman citizens they were legally exempt from scourging.{iPh}
"""
iCe=isb('C/centurion','Centurion','T. Nicol')
ct=f"""**The centurion of Capernaum** was a Roman officer who asked Jesus to heal a member of his household, a *boy* in Matthew and a *slave* in Luke, and whose faith Jesus praised above any he had found in Israel.«mt:Matthew 8:5»«mt:Matthew 8:10»

## The rank

A centurion was the commander of a hundred men, more or less, in a Roman legion, whose ordinary duties were to drill them, inspect their arms, food and clothing, and command them in camp and field.{iCe} T. Nicol observes that the centurions of the Gospels and Acts are shown by the writers in a favorable light.{iCe}

## In Matthew

In Matthew the centurion comes to Jesus himself and says that his boy lies paralysed at home.«mt:Matthew 8:5»«mt:Matthew 8:6» When Jesus offers to come, he answers, "Lord, I am not worthy that you should come in under my roof; but only say it with a word, and my boy will be healed", reasoning from his own experience of giving and receiving orders.«mt:Matthew 8:8»«mt:Matthew 8:9» Jesus marvelled and said that many would come from east and west to recline with Abraham, Isaac and Jacob, and the boy was healed in that hour.«mt:Matthew 8:10»«mt:Matthew 8:11»«mt:Matthew 8:13»

## In Luke

Luke tells that the centurion sent elders of the Jews, who pleaded that he deserved help because he loved their nation and had built their synagogue.«mt:Luke 7:3»«mt:Luke 7:4»«mt:Luke 7:5» As Jesus drew near, the officer sent friends to say that he was not worthy to have him under his roof; the slave was found in good health when they returned.«mt:Luke 7:6»«mt:Luke 7:10»
"""
iBm=isb('B/baal-meon','Baal-meon','W. Ewing')
bm=f"""**Beth-baal-meon** was a town of the tableland east of the Dead Sea, assigned to the tribe of Reuben and later counted among the cities of Moab.«mt:Joshua 13:17»{iBm}

## Names

The town appears under several forms: *Baal-meon*, *Beth-baal-meon*, *Beth-meon* and *Beon*.{iBm} Among the towns the Reubenites built were "Nebo, and Baal-meon — their names changed".«mt:Numbers 32:38» Joshua's list of Reuben's cities names Beth-baal-meon with Dibon and Bamoth-baal.«mt:Joshua 13:17»

## In Moabite hands

King Mesha of Moab names it on the Moabite Stone as a place he fortified, and Jeremiah 48:23 lists it as Beth-meon among Moab's cities.{iBm}

## The site

W. Ewing reports that Eusebius describes it as a large village near the hot springs of Callirrhoe, 9 miles from Heshbon. This points to the ruins of Ma'in, about 4 miles southwest of Madeba, though the remains now visible there are no older than Roman times.{iBm}
"""
iBb=isb('B/bamoth-bamoth-baal','Bamoth; Bamoth-baal')
bb=f"""**Bamoth-baal**, *the high places of Baal*, was the height in Moab to which King Balak took Balaam to see the people of Israel.«mt:Numbers 22:41»{iBb}

## In the Bible

"Balak took Balaam and brought him up to Bamoth-baal, and from there he saw the edge of the people."«mt:Numbers 22:41» The town is also listed among the cities given to Reuben.«mt:Joshua 13:17»

## Related names

The place is probably the same as Bamoth, a station on Israel's march north of the Arnon,«mt:Numbers 21:19» and King Mesha speaks on the Moabite Stone of having rebuilt a Beth-bamoth.{iBb}
"""
pub([('moab-ammon','Moab and Ammon',"Israel's two kindred nations east of the Jordan",ma,[]),
('philippian-jailer','The Philippian Jailer','Baptized with his household after the earthquake',pj,[]),
('centurion-of-capernaum','The Centurion of Capernaum','An officer whose faith Jesus marvelled at',ct,[]),
('beth-baal-meon','Beth-baal-meon','A town of Reuben that Moab held',bm,[]),
('bamoth-baal','Bamoth-baal','The height from which Balaam first saw Israel',bb,[])])
