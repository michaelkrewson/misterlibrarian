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

nceM=cite('New Catholic Encyclopedia, "Matthew, Apostle, St." (J. A. Lefrançois)',EJ+'matthew-apostle-st')
mat=f"""**Matthew** was one of the twelve apostles of Jesus, a tax collector by trade. Tradition makes him the author of the first Gospel.{nceM}

[[picture 1]]

## The call

Jesus saw him sitting at the tax booth and said, "Follow me," and he got up and followed.«mt:Matthew 9:9» The first Gospel's list of the Twelve calls him "Matthew the tax collector."«mt:Matthew 10:3»

## Matthew and Levi

Mark and Luke tell of the same kind of call but name the man Levi, whom Mark calls son of Alphaeus.«mt:Mark 2:14»«mt:Luke 5:27» The New Catholic Encyclopedia concludes that, the three accounts relating one event, Matthew and Levi are one person, though the identification was questioned even in antiquity.{nceM}

## The dinner

A meal followed at which many tax collectors and sinners sat with Jesus; Luke says that Levi gave it in his house. When the Pharisees objected, Jesus answered that it is the sick who need a physician.«mt:Matthew 9:10»«mt:Matthew 9:11»«mt:Matthew 9:12»«mt:Luke 5:29»

[[picture 2]]

## Later traditions

Nothing is certainly known of his later work. Tradition has him preach first in Judea and then abroad, in lands variously given as Ethiopia, Persia or Parthia, and honours him as a martyr. His symbol as an evangelist is a winged man, and relics said to be his were found at Salerno in 1080.{nceM}

## About the sources

The reference work cited here is Catholic.
"""
ejC=cite('Encyclopaedia Judaica (2007), "Claudius" (L. Roth)',EJ+'claudiusdeg')
jeC=cite('The Jewish Encyclopedia (1906), "Claudius" (R. Gottheil and H. Vogelstein)',JE+'4403-claudius')
cla=f"""**Claudius** was Roman emperor from 41 to 54 CE. He is mentioned in the Acts of the Apostles.{jeC}«mt:Acts 11:28»«mt:Acts 18:2»

[[picture 1]]

## Accession

A nephew of the emperor Tiberius, he had been slighted for his feeble health and appearance. After Caligula was murdered a guardsman brought him out of hiding and he was proclaimed emperor. The Jewish king Agrippa I helped to win the senate's recognition.{jeC}

## The Jews

In return Claudius added Judea and Samaria to Agrippa's kingdom. He intervened in the conflict between Jews and pagans at Alexandria, confirmed the privileges of the Alexandrian Jews, and issued an edict of toleration for Jews throughout the empire.{jeC}

[[picture 2]]

## In Acts

A prophet from Jerusalem named Agabus foretold a great famine, which came in his time.«mt:Acts 11:27»«mt:Acts 11:28» Aquila and Priscilla had left Italy because Claudius had ordered all the Jews to depart from Rome.«mt:Acts 18:2»

## The expulsion

The details are obscure. Suetonius says that Claudius banished the Jews from Rome, where disputes between Jews and Christians had caused disturbances; the Encyclopaedia Judaica concludes that he either banished certain Jews or forbade them to meet, so that they left of their own accord.{ejC} The Jewish Encyclopedia of 1906 holds that there was a ban on meetings and no expulsion.{jeC} It is generally accepted that his aim was to keep the peace.{ejC}

## Death

He was poisoned, according to the same account, by his wife Agrippina, to secure the succession of her son Nero.{jeC}
"""
ejB=cite('Encyclopaedia Judaica (2007), "Bath-Sheba"',EJ+'bath-sheba')
bat=f"""**Bathsheba** was the wife of Uriah the Hittite, afterwards the wife of King David and the mother of Solomon.«mt:2 Samuel 11:3»«mt:2 Samuel 12:24»

[[picture 1]]

## David and Uriah

From his roof David saw her washing, sent messengers who took her, and lay with her; she conceived and sent word to him.«mt:2 Samuel 11:2»«mt:2 Samuel 11:4»«mt:2 Samuel 11:5» He arranged for Uriah to be placed where the fighting was fiercest and left to die.«mt:2 Samuel 11:15»«mt:2 Samuel 11:17» After her mourning David took her into his house. "But the thing that David had done was evil in the eyes of Jehovah."«mt:2 Samuel 11:27»

The child born of that union fell ill and died.«mt:2 Samuel 12:15»«mt:2 Samuel 12:18» David comforted her, and she bore Solomon.«mt:2 Samuel 12:24»

## Solomon's accession

Later, when Adonijah claimed the throne, she went to the aged king, with the prophet Nathan's backing, to remind him of his oath that Solomon should reign.{P('1 Kings',1)}

[[picture 2]]

## The king's mother

Under Solomon she was seated at his right hand. She brought him Adonijah's request to marry Abishag; Solomon saw in it a bid for the kingdom and swore that Adonijah had spoken it against his own life.«mt:1 Kings 2:19»«mt:1 Kings 2:21»«mt:1 Kings 2:22»«mt:1 Kings 2:23»

## Family

Her father is named as Eliam.«mt:2 Samuel 11:3» Some have identified him with the son of Ahithophel, and explained Ahithophel's desertion to Absalom as revenge; others reject this.{ejB}

## In tradition

Rabbinic legend held that she had been destined for David and that his fault lay in taking her too soon, and counted her among the women of valour.{ejB}
"""
ejA=cite('Encyclopaedia Judaica (2007), "Abimelech" (N. M. Sarna)',EJ+'abimelech-0')
abi=f"""**Abimelech** was a king of Gerar who appears in Genesis in dealings with both Abraham and Isaac.{ejA} The name joins the words for father and king, and can be read as saying that the divine Father is King, or that the divine King is Father.{ejA}

[[picture 1]]

## Sarah

Abraham said that Sarah was his sister, and Abimelech took her. God warned him in a dream. The king protested his innocence, "Lord, will you kill a nation even though righteous?", and God agreed that he had acted in integrity of heart.«mt:Genesis 20:2»«mt:Genesis 20:3»«mt:Genesis 20:4»«mt:Genesis 20:6» He returned her with gifts, and Abraham prayed for the healing of his household.«mt:Genesis 20:14»«mt:Genesis 20:17»

## The well

Later Abimelech and his commander Phicol asked Abraham for an oath of good faith. Abraham complained of a well that the king's servants had seized, and the two made a covenant.«mt:Genesis 21:22»«mt:Genesis 21:25»«mt:Genesis 21:27»

[[picture 2]]

## Isaac and Rebekah

In a later story Isaac, in Gerar, called Rebekah his sister. Abimelech, here called king of the Philistines, saw him caressing her, rebuked him and forbade anyone to touch them.«mt:Genesis 26:1»«mt:Genesis 26:7»«mt:Genesis 26:8»«mt:Genesis 26:11»

## Questions

Critical scholars have generally treated these stories, with a similar one in Genesis 12, where Sarai is passed off as a sister in Egypt, as variants«mt:Genesis 12:13»«mt:Genesis 12:15» of one tradition. The title "king of the Philistines" is held to be an anachronism, since the Philistines arrived later.{ejA}

## Another Abimelech

Gideon's son by a concubine in Shechem also bore the name; he killed his brothers and became king there.«mt:Judges 8:31»«mt:Judges 9:5»«mt:Judges 9:1»«mt:Judges 9:6»
"""
ejR=cite('Encyclopaedia Judaica (2007), "Miriam"',EJ+'miriam')
mir=f"""**Miriam** was the sister of Moses and Aaron, and is called a prophetess.«mt:Exodus 15:20»{ejR}

[[picture 1]]

## By the river

Tradition identifies her with the unnamed sister who watched over the infant Moses and offered Pharaoh's daughter a Hebrew nurse, bringing the child's own mother.«mt:Exodus 2:4»«mt:Exodus 2:7»«mt:Exodus 2:8»{ejR}

## At the sea

After the crossing{ejR} she took a timbrel and led the women in dancing, singing, "Sing to Jehovah, for he is highly exalted; the horse and its rider he has thrown into the sea."«mt:Exodus 15:20»«mt:Exodus 15:21»

[[picture 2]]

## The challenge to Moses

She and Aaron spoke against Moses over the Cushite woman he had married, and asked whether Jehovah had not spoken through them as well.«mt:Numbers 12:1»«mt:Numbers 12:2» Miriam was struck with a scaly disease, white as snow. Moses prayed for her healing, and she was shut outside the camp for seven days, while the people waited for her.«mt:Numbers 12:10»«mt:Numbers 12:13»«mt:Numbers 12:15»

## Death and memory

She died and was buried at Kadesh.«mt:Numbers 20:1» The prophet Micah names her with her brothers as one sent before Israel out of Egypt.«mt:Micah 6:4»

## In legend

Jewish legend tells that a well followed the Israelites through the desert on account of her merit.{ejR}
"""
pub([
("mat","Matthew the Apostle","The tax collector called by Jesus",mat,[("Calling of Saint Matthew Caravaggio","The calling of Matthew, by Caravaggio."),("Saint Matthew and the angel painting","Matthew writes, with the winged man at his side.")]),
("cla","Claudius (Roman emperor)","Emperor from 41 to 54",cla,[("Emperor Claudius bust","A bust of Claudius."),("Claudius proclaimed emperor Alma-Tadema","A guardsman finds Claudius, who is proclaimed emperor.")]),
("bat","Bathsheba","Wife of David, mother of Solomon",bat,[("Nathan rebukes David painting","Nathan rebukes David for taking Uriah's wife."),("Bathsheba before the aged David","Bathsheba before the aged David.")]),
("abi","Abimelech of Gerar","The king who dealt with Abraham and Isaac",abi,[("Abimelech restores Sarah to Abraham painting","Abimelech returns Sarah to Abraham."),("Isaac and Rebecca spied upon by Abimelech","Abimelech watches Isaac and Rebekah.")]),
("mir","Miriam","Prophetess, sister of Moses and Aaron",mir,[("Miriam dancing with timbrel painting","Miriam leads the women with her timbrel."),("Miriam shut out of the camp Tissot","Miriam is struck and shut out of the camp.")]),
])
