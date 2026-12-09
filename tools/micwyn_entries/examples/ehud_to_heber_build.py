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
iEh=isb('E/ehud','Ehud','F. K. Farr'); iBa=isb('B/barak','Barak','S. Cohon'); iSh=isb('S/shamgar','Shamgar','E. D. Isaacs'); iDe=isb('D/delilah','Delilah','W. J. Beecher'); iHe=isb('H/heber','Heber','E. B. Pollard')
jEh=ej('ehud','Ehud'); jBa=ej('barak','Barak','Y. M. Grintz'); jSh=ej('shamgar','Shamgar','N. M. Sarna'); jDe=ej('delilah','Delilah','N. M. Sarna'); jEhD=ej('delilah','Delilah'); jHe=ej('heber','Heber')
Jg3=P("Judges",3); Jg4=P("Judges",4); Jg5=P("Judges",5)

ehu=f"""**Ehud** was the left-handed Benjaminite, son of Gera, whom Jehovah raised up as a deliverer of Israel from Eglon king of Moab.{Jg3}{iEh}{jEh}

## In the book of Judges

"Jehovah strengthened Eglon king of Moab against Israel, because they had done what was evil in the eyes of Jehovah."{Jg3} "Jehovah raised up for them a deliverer, Ehud son of Gera the Benjaminite, a man left-handed. The sons of Israel sent tribute by his hand to Eglon king of Moab."{Jg3} "Ehud made himself a sword with two edges, a cubit long, and strapped it under his clothing on his right thigh."{Jg3}

Of Ehud's attack on Eglon the book says: "Ehud reached out with his left hand, took the sword from his right thigh, and thrust it into his belly."{Jg3} "Ehud escaped while they delayed. He passed beyond the carved stones and got away to Seirah."{Jg3} "When he came, he blew a ram's horn in the hill country of Ephraim, and the sons of Israel came down with him from the hill country, with him at their head."{Jg3} "They struck down about ten thousand Moabites at that time."{Jg3} "So Moab was subdued that day under the hand of Israel, and the land had rest eighty years."{Jg3}

## Ehud in the reference works

F. K. Farr says Ehud gained access alone to the presence of Eglon under pretense of a secret errand connected with the payment of Israel's tribute, concealed a sword on his right side and thrust the king through, then locked the doors of the upper chamber behind him, escaped, and with the Israelites overcame Moab at the fords of the Jordan. Farr adds that the name occurs again in the Benjamite genealogy of 1 Chronicles 7:10.{iEh}

The Encyclopaedia Judaica says that if the Gera of 1 Chronicles 8:3, a son of Bela, Benjamin's firstborn, is the same person as Ehud's father, Ehud belonged to one of the chief families of the tribe. It says Ehud is not actually called a judge, although he is usually numbered among the judges, and that his victory ended Moabite rule over Israel for several generations.{jEh}
"""

bar=f"""**Barak** was the son of Abinoam, from Kedesh in Naphtali, whom the prophetess Deborah summoned to command Israel's forces against Sisera.{Jg4}{iBa}{jBa}

## In the book of Judges

"Deborah, a prophetess, the wife of Lappidoth, was judging Israel at that time."{Jg4} "She sent and summoned Barak son of Abinoam from Kedesh in Naphtali."{Jg4} Barak said to her: "If you will go with me, I will go; but if you will not go with me, I will not go."{Jg4} She said that the road he was taking would not bring him honor, "for Jehovah will sell Sisera into the hand of a woman."{Jg4}

"Barak called Zebulun and Naphtali together to Kedesh, and ten thousand men went up at his heels; and Deborah went up with him."{Jg4} "Jehovah threw Sisera and all his chariots and all his camp into confusion before Barak, by the sword; and Sisera got down from his chariot and fled on foot."{Jg4} "Then Deborah and Barak son of Abinoam sang on that day."{Jg5}

## Barak in the reference works

S. Cohon says Barak, with an army of 10,000 men, went with Deborah to the summit of Mount Tabor. Cohon notes that Judges 4:10 draws them all from Zebulun and Naphtali, while Judges 5:13-18 adds Benjamin, Machir and Issachar to the faithful tribes, and says the wooded slopes protected the Israelites against the Canaanite chariots. Cohon says that under heavy rainfall the plain became a morass in which the heavy-armed troops could not move, and that the little stream Kishon was filled with chariots, horses and Canaanites. Cohon says Barak pursued Sisera and found him killed by Jael in her tent.{iBa}

Y. M. Grintz says Barak appears to have been well known as a capable military leader before Deborah encouraged him to go to battle, that no biblical datum describes him before or after the war, and that he is neither portrayed as endowed with the spirit of the Lord nor described as a judge. Grintz adds that some medieval commentators identified Barak with Lappidoth, Deborah's husband, because of a possible similarity in meaning between the names, but says the context does not bear this out.{jBa}
"""

sha=f"""**Shamgar** was the son of Anath, named in the book of Judges as one who struck down six hundred Philistines with an oxgoad and delivered Israel.{Jg3}{iSh}{jSh}

## In the book of Judges

"After him came Shamgar son of Anath, who struck down six hundred Philistines with an oxgoad, and he too delivered Israel."{Jg3} The Song of Deborah says: "In the days of Shamgar son of Anath, in the days of Jael, the roads were deserted, and the travellers walked the crooked paths."{Jg5}

## Shamgar in the reference works

E. D. Isaacs calls Shamgar one of the judges, who came after Ehud and before Deborah, calls the oxgoad his improvised weapon, and says this is the first mention of the Philistines as troublesome neighbors of Israel. Isaacs reports a tradition in Josephus that Shamgar died in the year he became judge. Isaacs lists objections some writers have raised: that Judges 5 mentions no deliverance, that the name resembles that of a Hittite king and "Anath" that of a Syrian goddess, that the deed resembles Samson's, and that some Greek manuscripts and other versions place the verse after the account of Samson. Isaacs says none of these is necessarily inconsistent with the traditional account.{iSh}

N. M. Sarna says nothing is given about Shamgar's tribe, the time he lived or how long his influence lasted, and that it is not said that he judged Israel, nor are his death or burial recorded. Sarna says the name appears to be Hurrian, perhaps meaning "[the god] Shimike gave," that Anath was a Canaanite goddess's name or may refer to a Canaanite town in Galilee, and that it is therefore uncertain whether Shamgar was an Israelite. Sarna says some scholars take him for a foreign oppressor, a view Sarna calls highly unlikely because the Song of Deborah pairs him with Jael, who is clearly pro-Israelite. Sarna adds that his adventure resembles Samson's, that he may in fact have belonged to the time of Samson, and that the Philistines did not yet constitute a threat to Israel at the time of Deborah.{jSh}
"""

dli=f"""**Delilah** was the woman of the valley of Sorek whom Samson loved, and whom the lords of the Philistines pressed to find the source of his strength.{iDe}{jDe}

## In the book of Judges

"After this he loved a woman in the valley of Sorek, whose name was Delilah."«mt:Judges 16:4» The lords of the Philistines came up to her and said: "Entice him, and see where his great strength lies, and how we can overpower him, so that we may bind him to afflict him."«mt:Judges 16:5» Each of the lords promised her eleven hundred pieces.«mt:Judges 16:5»

Delilah said to Samson: "Tell me, please, where your great strength lies, and with what you could be bound to afflict you."«mt:Judges 16:6» He told her at last: "No razor has ever touched my head, for I have been a Nazirite of God from my mother’s womb."«mt:Judges 16:17» "When Delilah saw that he had told her all his heart, she sent and called the lords of the Philistines."«mt:Judges 16:18» "She made him sleep on her knees, called a man, and shaved off the seven locks of his head; and she began to afflict him, and his strength left him."«mt:Judges 16:19» "The Philistines seized him and gouged out his eyes; they brought him down to Gaza and bound him with bronze fetters, and he became a grinder in the prison house."«mt:Judges 16:21»

## Delilah in the reference works

W. J. Beecher says Delilah was presumably a Philistine, though that is not expressly stated, and that she is not spoken of as Samson's wife. Beecher says the Philistines paid her a tremendously high price, that the account shows beauty, personal charm, mental ability, self-command and nerve, qualities to be admired even while she is utterly disapproved, and that the name may mean "dainty one."{iDe}

N. M. Sarna says the narrative does not make clear whether Delilah was herself a Philistine, and does not suggest that she was married to Samson or treacherously motivated from the first. Sarna gives two plausible explanations of the name: "temptress," from an Arabic root meaning "to entice," or a shortened name akin to the Akkadian Dalil Ishtar, meaning "praises" or "majesty" of Ishtar.{jDe}

The Encyclopaedia Judaica reports that in the aggadah the rabbis connect the name with the Hebrew dalal, "to enfeeble," because she enfeebled Samson's strength, his actions and his determination (Numbers Rabbah 9:24).{jEhD}
"""

heb=f"""**Heber the Kenite** was the husband of Jael, who had separated himself from the other Kenites and pitched his tent near Kedesh, where Sisera fled.{Jg4}{iHe}{jHe}

## In the book of Judges

"Now Heber the Kenite had separated himself from the Kenites, from the descendants of Hobab, Moses' father-in-law, and had pitched his tent as far as Elon-bezaananim, which is by Kedesh."{Jg4} "Sisera fled on foot to the tent of Jael, wife of Heber the Kenite; for there was peace between Jabin king of Hazor and the house of Heber the Kenite."{Jg4} The Song of Deborah says: "Blessed above women is Jael, wife of Heber the Kenite; above women in the tent may she be blessed."{Jg5}

## Heber in the reference works

E. B. Pollard says the separation of Heber from the main body of the Kenites accounts for his tent being near Kedesh, says Jael deceptively slew Sisera, captain of the army of Jabin, a Canaanite king, and lists other men and clans named Heber: a member of the tribe of Asher, a head of a clan of Judah and father or founder of Soco, a Benjamite, and the Heber of Luke 3:35 in the King James Version, which Pollard says is better read Eber.{iHe}

The Encyclopaedia Judaica says the Kenites descended from Hobab dwelt in the Negev among the Amalekites, and says Heber son of Beriah son of Asher was among those who accompanied Jacob to Egypt and gave his name to an Asherite clan. The Encyclopaedia Judaica gives the name as meaning "community," while Pollard gives "associate" or, possibly, "enchanter."{jHe}{iHe}
"""
pub([("ehud","Ehud","The left-handed Benjaminite who delivered Israel from Moab",ehu,[]),
("barak","Barak son of Abinoam","The commander summoned by Deborah",bar,[]),
("shamgar","Shamgar","The son of Anath who struck down six hundred Philistines",sha,[]),
("delilah","Delilah","The woman of Sorek whom Samson loved",dli,[]),
("heber-the-kenite","Heber the Kenite","The husband of Jael",heb,[])])
