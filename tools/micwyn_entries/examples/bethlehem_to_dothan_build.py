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
def ej(slug,t,who=None): return cite('Encyclopaedia Judaica, "'+t+'"'+(' ('+who+')' if who else ''),EJ+slug)
iBl=isb('B/bethlehem','Bethlehem','E. W. G. Masterman'); jBl=ej('bethlehem','Bethlehem','M. Avi-Yonah, E. Orni and S. Gilboa')
iBs=isb('B/bethsaida','Bethsaida','W. Ewing'); jBs=ej('bethsaida','Bethsaida','M. Avi-Yonah and S. Gibson')
iCp=isb('C/capernaum','Capernaum','W. Ewing'); jCp=cite('New Catholic Encyclopedia, "Capernaum" (S. Musholt and the editors)',EJ+'capernaum')
iBy=isb('B/bethany','Bethany','E. W. G. Masterman'); jBy=ej('bethany','Bethany','M. Avi-Yonah')
iDo=isb('D/dothan','Dothan','W. Ewing'); jDo=ej('dothan','Dothan','E. H. E. Lass and D. M. Master')
Ru1=P("Ruth",1); Mk1=P("Mark",1); Jn1=P("John",1)

bet=f"""**Bethlehem** is a town in the hill country of Judah, about five miles south of Jerusalem, the home of Ruth and Boaz and of David's family and, in the Gospels, the birthplace of Jesus.«mt:1 Samuel 17:12»«mt:Matthew 2:1»{iBl}{jBl}

## In the Bible

Of Rachel: "And Rachel died, and was buried on the way to Ephrath — that is, Bethlehem."«mt:Genesis 35:19» When Naomi and Ruth arrived from Moab, when the two arrived at Bethlehem, "all the town was stirred over them."{Ru1} Of David: "Now David was the son of this Ephrathite of Bethlehem in Judah, whose name was Jesse."«mt:1 Samuel 17:12» Samuel went there to anoint one of Jesse's sons, and "the elders of the city came trembling to meet him."«mt:1 Samuel 16:4» A Philistine garrison once held the town while David was in the stronghold, and he longed for water: "Who will give me water to drink from the cistern of Bethlehem, which is at the gate?"«mt:2 Samuel 23:14»«mt:2 Samuel 23:15» Three of his mighty men "broke through the camp of the Philistines, and drew water from the cistern of Bethlehem, which was at the gate," but David "would not drink it, and poured it out to Jehovah."«mt:2 Samuel 23:16»

The prophet Micah addresses the town: "And you, Bethlehem Ephrathah, little to be among the thousands of Judah, from you one will come out to me to be ruler in Israel."«mt:Micah 5:2» Matthew places the birth of Jesus there: "Now when Jesus had been born in Bethlehem of Judea in the days of Herod the king,"«mt:Matthew 2:1» and has the chief priests and scribes, asked by Herod where the Christ was to be born, answer from the prophet: "And you, Bethlehem, land of Judah, are by no means least among the rulers of Judah."«mt:Matthew 2:6» Luke has Joseph going up from Nazareth "to the city of David which is called Bethlehem, because he was of the house and family line of David."«mt:Luke 2:4»

## Bethlehem in the reference works

E. W. G. Masterman describes Bethlehem as a town on a spur running east from the watershed, about 2,350 feet above sea level, just off the main road to Hebron, with fertile surroundings of cornfields, fig and olive yards and vineyards and no strong spring of its own, so that its people have long drawn on the aqueduct from Solomon's Pools and on rock-cut cisterns. Masterman lists the biblical notices: Salma, son of Caleb, as "father of Bethlehem" (1 Chronicles 2:51); the burial of Rachel; the Levites of Judges 17 and 19; Ruth; David; Asahel's burial in his father's tomb at Bethlehem; Rehoboam's fortification of the town; and the return of Bethlehemites after the exile. Masterman writes that after David's time Bethlehem "would appear to have sunk into insignificance" until Micah's prophecy. Masterman adds that because Hadrian devastated the town and set up a grove to Adonis there, veneration of the Nativity site must reach back before AD 132, that Constantine founded a basilica over the cave around AD 330, and that the church, enlarged by Justinian, remains the town's chief attraction. Masterman also distinguishes a second Bethlehem in Zebulun (Joshua 19:15), probably the home of the judge Ibzan, now a small village about seven miles northwest of Nazareth.{iBl}

M. Avi-Yonah writes that Bethlehem may be mentioned in the el-Amarna letters of the fourteenth century BC, and that together with its neighboring towns it became the center of the tribe of Judah, settled by a clan claiming descent from Perez, son of Tamar and Judah, among whose descendants were Boaz and Jesse. Avi-Yonah says Samuel's sacrifice at David's anointing suggests Bethlehem may have been a center for the worship of the Lord, and that some of the assassins of Gedaliah came from the neighborhood (Jeremiah 40:8). Jews inhabited the town until the time of Bar Kokhba; Avi-Yonah says that in AD 135 a Roman garrison was stationed there and that a gentile population later built a temple of Adonis (Tammuz) in a grove at the edge of the city. Avi-Yonah writes that the early Christians identified Jesus' birthplace with Bethlehem on the basis of Micah, that the cave east of the city is first mentioned by Justin Martyr and by Origen's time already matched its present position, that Helena built a church over it, that Justinian rebuilt that church after it was destroyed in the Samaritan uprising of 529, and that Jerome settled in Bethlehem in the fifth century and built a monastery there, assisted in his Latin translation by Jewish scholars who apparently lived in nearby villages.{jBl}

On the modern town, E. Orni and S. Gilboa give a population of 8,000 in 1947, three quarters of them Christian, and 14,439 in the 1967 census, 53.9% Muslim and 46.1% Christian; they give 21,673 for 1997, and say that sections of the Church of the Nativity are maintained by the Greek Orthodox and the Catholics, and that farming, trade and tourism are the town's mainstays.{jBl}
"""

bsd=f"""**Bethsaida** ("house of fishing") was a fishing village near the mouth of the Jordan on the northeast shore of the Sea of Galilee, the home of Philip, Andrew and Peter, and the scene of a healing of a blind man; which of the nearby sites it occupied, and whether there were one Bethsaida or two, are disputed.«mt:Luke 9:10»«mt:Mark 8:22»{Jn1}{iBs}{jBs}

## In the Bible

John says: "Now Philip was from Bethsaida, the town of Andrew and Peter,"{Jn1} and a later passage of John calls it "Bethsaida of Galilee."«mt:John 12:21» Jesus names it in a woe: "Woe to you, Chorazin! Woe to you, Bethsaida! For if the mighty works that were done in you had been done in Tyre and Sidon, they would have repented long ago in sackcloth and ashes."«mt:Matthew 11:21» Luke says that when the apostles returned, Jesus "withdrew privately to a town called Bethsaida."«mt:Luke 9:10» Mark has the healing there: "And they come to Bethsaida. And they bring him a blind man and beg him to touch him."«mt:Mark 8:22» After the feeding of the crowd, Jesus "made his disciples get into the boat and go ahead of him to the other side, toward Bethsaida."«mt:Mark 6:45»

## Bethsaida in the reference works

M. Avi-Yonah and S. Gibson write that Bethsaida lay near the mouth of the Jordan in the Second Temple period, that Philip the son of Herod renamed it Julias in AD 30 in honor of Livia-Julia, wife of Augustus and mother of Tiberius, made it his second capital and was buried there in AD 34, and that Nero later presented it to Agrippa II. They say nineteenth-century scholars proposed et-Tell, a large mound inland and not far from the Jordan's mouth, that Schumacher offered el-Araj and el-Mesadiyeh as alternatives, and that new excavations by Rami Arav and his associates at et-Tell uncovered Early Bronze remains, a well-fortified city of the later Israelite period with a gate and a carved stele, and a large public building of bit hilani type, with a Hellenistic-period fishing village and poorly preserved remains from the time of Jesus.{jBs}

W. Ewing separates two places. The first lay east of the Jordan in a "desert place" (grazing ground), the site of the feeding of the multitude, and is probably the village Philip raised to a city as Julias, named, in Ewing's account, for Julia the daughter of Augustus, which Josephus places in Lower Gaulonitis. Ewing locates the first at et-Tell, a ruin more than a mile from the sea, and notes Schumacher's suggestion that el-Araj, close to the lake, may have been the fishing village with et-Tell the princely residence. The second, "Bethsaida of Galilee," Ewing places close to Capernaum, perhaps at the fishing site of Ain et-Tabigha, because Peter and Andrew lived in Capernaum and are named as from Bethsaida.{iBs}

Ewing sets out the case on both sides of the question whether the Gospels mean one Bethsaida or two. For two, Ewing cites Josephus's statement that Bethsaida lay in Lower Gaulonitis, not in Galilee, Mark's and John's agreement that the boat from the feeding was bound for the "other side," toward Bethsaida in one and Capernaum in the other, and the plausibility of a place-name repeating in a country where names often do. Against two, Ewing reports the argument that Galilee reached around the lake and that medieval travelers notice only one Bethsaida, and answers each in turn.{iBs}
"""

cap=f"""**Capernaum** was a town on the northwest shore of the Sea of Galilee that served as the center of much of Jesus' ministry, and the place that the Gospels record him warning of judgment. In the Bible it is named only in the Gospels, and its exact site has been a matter of dispute.«mt:Matthew 4:13»«mt:Matthew 11:23»{iCp}{jCp}

## In the Bible

Matthew: "And leaving Nazara he came and settled in Capernaum beside the sea, in the districts of Zebulun and Naphtali."«mt:Matthew 4:13» Mark places a Sabbath synagogue teaching there: "And they went into Capernaum. And immediately on the Sabbath he entered the synagogue and taught,"{Mk1} and, on leaving the synagogue, "they went into the house of Simon and Andrew, with James and John."{Mk1} Jesus' warning: "And you, Capernaum, will you be exalted to heaven? You will go down to Hades. For if the mighty works that were done in you had been done in Sodom, it would have remained until this day."«mt:Matthew 11:23»

## Capernaum in the reference works

W. Ewing says that Capernaum is not mentioned outside the Gospels, that Jesus made it the main center of his activity for much of his public ministry, and lists the events the Gospels set there: the calling of fishermen and of the tax collector, the healings of the centurion's son, of Simon Peter's mother-in-law and of the paralytic, the casting out of an unclean spirit, and the discourse on the bread of life in the synagogue. Ewing gathers from the Gospels that it was a city of considerable importance, a customs station and the residence of a high officer of the king, garrisoned by a detachment of Roman soldiers whose commander built the people a synagogue. Ewing notes that Josephus twice mentions it, once as the "village" to which he was carried after a fall from his horse (a reference Ewing calls doubtful, since the name as it stands is Kepharnomon, which Niese corrects), and once for a fountain by the plain of Gennesaret.{iCp}

On the site, Ewing weighs Tell Hum, a ruin on the lake shore nearly two and a half miles west of the Jordan's mouth, against Khan Minyeh, about two and a half miles farther west. Ewing reports the evidence for each: Eusebius's placing of Chorazin two miles from Capernaum and early pilgrims for Tell Hum; the Gospels' description, a fountain matching Josephus's, and Arculf's account for Khan Minyeh; and R. A. S. Macalister's finding of Roman-period pottery at Tell Hum but nothing older than the Arab period at Khan Minyeh, which Ewing says, if confirmed, disposes of the claim of Khan Minyeh. Ewing adds that important Roman remains have also been found between the ruined khan and the sea, and that the Roman period covers a long span: if the city at Tell Hum had not yet arisen in the days of Christ, Musholt says, those who dispute its claim need not show which city the ruins represent.{iCp}

The New Catholic Encyclopedia (S. Musholt and the editors) identifies Capernaum with Tell Hum, derives the name from Aramaic or late Hebrew for "village of Nahum," and counts sixteen references in the Gospels. It reports nineteen seasons of Franciscan excavation between 1968 and 1986, following an expedition by Gaudenzio Orfali in 1921; the chief find was a limestone synagogue dated between the second and fifth centuries AD, with an older structure beneath it that may be the remains of the synagogue where Jesus taught, and an octagonal church probably built on the traditional site of Peter's house.{jCp}
"""

bth=f"""**Bethany** is a village under two miles east of Jerusalem on the Mount of Olives road to Jericho, the home of Mary, Martha and Lazarus in John's Gospel. A different place, "Bethany beyond the Jordan," is named in John 1.«mt:John 11:1»«mt:Mark 11:1»{iBy}{jBy}

## In the Bible

John: "Now a certain man was sick, Lazarus, from Bethany, the village of Mary and her sister Martha,"«mt:John 11:1» and "Now Bethany was near Jerusalem, about fifteen stadia away."«mt:John 11:18» Mark has Jesus approach Jerusalem "to Bethphage and Bethany, at the Mount of Olives."«mt:Mark 11:1» Of the Passover week: "Six days before the Passover, Jesus came to Bethany, where Lazarus was, whom Jesus had raised from the dead."«mt:John 12:1»

## Bethany in the reference works

E. W. G. Masterman says the village lay fifteen furlongs from Jerusalem on the road to Jericho, that it may be called the Judean home of Jesus since he appears to have preferred lodging there to lodging in Jerusalem, and that the Gospels set there the raising of Lazarus and the feast at the house of Simon. Masterman identifies it with el-Azariyeh ("the place of Lazarus"), a village on the southeast slope of the Mount of Olives where a traditional tomb of Lazarus is shown, with some remains of medieval buildings and older rock-cut tombs. Masterman adds that a second place, "Bethany beyond the Jordan" (John 1:28, called Bethabara in the King James Version), is unknown; Masterman reports Grove's suggestion of Beth-nimrah, modern Tell Nimrin, and says the traditional site is the ford east of Jericho.{iBy}

M. Avi-Yonah gives the Hebrew forms Bet Aniyya and Bet Hananyah and writes that the Byzantines built a church and monastery there at the end of the fourth century, named after Lazarus, which is the source of the Arabic name; that the crusaders altered the church, which was destroyed in the sixteenth century; and that excavations in 1949–53 uncovered Second Temple-period buildings and tombs, oil presses and cisterns, including a cistern with Christian Greek graffiti on its plastered walls.{jBy}
"""

dot=f"""**Dothan** was a walled city in the hill country north of Shechem, where Joseph found his brothers pasturing their flocks before he was sold to Ishmaelites, and where the prophet Elisha's servant saw the mountain filled with horses and chariots of fire.«mt:Genesis 37:17»«mt:2 Kings 6:17»{iDo}{jDo}

## In the Bible

In Genesis, a man told Joseph that his brothers "have moved on from here", having said they would go to Dothan, and "Joseph went after his brothers and found them at Dothan."«mt:Genesis 37:17» Joseph was drawn up out of the pit and sold "to the Ishmaelites"«mt:Genesis 37:28» for twenty pieces. In Elisha's day the king of Aram, one of whose servants told him that Elisha was reporting his private words to the king of Israel,«mt:2 Kings 6:12» was told "Look, he is in Dothan,"«mt:2 Kings 6:13» and sent "horses and chariots and a heavy force; and they came by night and surrounded the city."«mt:2 Kings 6:14» Elisha answered his frightened attendant: "Do not be afraid, for those who are with us are more than those who are with them."«mt:2 Kings 6:16» Then Elisha prayed, and "Jehovah opened the eyes of the young man, and he saw — and look, the mountain was full of horses and chariots of fire all around Elisha."«mt:2 Kings 6:17»

## Dothan in the reference works

W. Ewing says the name means "two wells" or "two cisterns," identifies the place with Tell Dothan, about five miles southwest of Jenin on the ancient road from Gilead across Esdraelon to the coast and Egypt, and notes there two cisterns, a copious spring, traces of old buildings, and excellent pasture in the surrounding plain.{iDo}

E. H. E. Lass and D. M. Master place the city in the northern part of Manasseh near a north–south pass through the Carmel range, and give its location as Tell Dothan, three miles south of Jenin. They say that J. P. Free of Wheaton College excavated there from 1953 to 1960, and that a final-report series began in 2005. The excavators found a large Early Bronze city wall, Late Bronze family tombs among the richest in the region, an exposure from the later Israelite period of seven four-room houses, an industrial area with evidence of smelting, weaving and oil and wine production, and a large administrative building with dozens of identically sized storage jars. They report that radiocarbon analysis dates a violent destruction of the Israelite-period city to the end of the ninth century BC, after which the tell was used as a cemetery once Assyria had conquered the region.{jDo}
"""

pub([("bethlehem","Bethlehem","The town of Ruth, David and the Nativity",bet,[]),
("bethsaida","Bethsaida","The fishing village by the mouth of the Jordan",bsd,[]),
("capernaum","Capernaum","Jesus' base on the Sea of Galilee",cap,[]),
("bethany-near-jerusalem","Bethany (near Jerusalem)","The village of Mary, Martha and Lazarus",bth,[]),
("dothan","Dothan","Where Joseph was sold and Elisha was surrounded",dot,[])])
