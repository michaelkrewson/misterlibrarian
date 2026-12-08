import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
D='«src:2 Samuel 1, Mister Translation|https://mistertranslation.com/2-samuel-1.html»'
head='''Jonathan was the eldest son of Saul, the first king of Israel, a commander in the wars with the Philistines and the sworn friend of David. Heir to the throne, he is shown accepting that his friend would be king instead. He died with his father on Mount Gilboa.«ej»«mt:1 Samuel 23:17»«mt:1 Samuel 31:2»

[[picture 1]]

The name means "Jehovah has given," and several other men in the Bible bear it.«ejN»

## Soldier

Early in Saul's reign Jonathan commands a thousand of the three thousand men kept under arms.«mt:1 Samuel 13:2» His blow against the Philistine garrison at Geba sets off the war.«mt:1 Samuel 13:3»«je» Later, without telling his father, he goes with only his armor-bearer against a Philistine outpost, saying that "nothing holds Jehovah back from saving by many or by few."«mt:1 Samuel 14:1»«mt:1 Samuel 14:6» He climbs up on hands and feet, and the enemy fall before him.«mt:1 Samuel 14:13»

That day Saul has bound the army by oath not to eat. Jonathan, who has not heard, tastes honey from the tip of his staff.«mt:1 Samuel 14:27» Saul is ready to put him to death, but the people ransom him: "Shall Jonathan die, who has worked this great salvation in Israel?"«mt:1 Samuel 14:45»

## Jonathan and David

"The soul of Jonathan was bound up with the soul of David, and Jonathan loved him as his own soul." The two make a covenant, and Jonathan gives David his robe, garments, sword, bow and belt.«mt:1 Samuel 18:1»«mt:1 Samuel 18:3»«mt:1 Samuel 18:4» The Encyclopaedia Judaica reads the gift as a subtle sign that he recognizes David's future rule.«ej»

When Saul turns against David, Jonathan pleads for him, and the king swears that David shall not die.«mt:1 Samuel 19:4»«mt:1 Samuel 19:6» The peace does not last. Saul rages at his son for choosing "the son of Jesse," warning that while David lives, Jonathan's kingdom will not be established.«mt:1 Samuel 20:30»«mt:1 Samuel 20:31» The friends part with kisses and tears, having sworn that Jehovah will stand between them and their offspring forever.«mt:1 Samuel 20:41»«mt:1 Samuel 20:42»

At their last meeting Jonathan goes to David in hiding and "strengthened his hand in God." "You will be king over Israel," he says, "and I will be second to you."«mt:1 Samuel 23:16»«mt:1 Samuel 23:17»

## Death and mourning

The Philistines strike down Jonathan and two of his brothers on Gilboa.«mt:1 Samuel 31:2» The bodies are hung on the wall of Beth-shan until valiant men from Jabesh take them down by night.«mt:1 Samuel 31:12»«mt:2 Samuel 21:12» David's lament says of father and son that "in their death they were not parted," and of Jonathan: "Your love to me was more wonderful than the love of women."'''+D+''' Later David has the bones of Saul and Jonathan buried in the family grave in the land of Benjamin.«mt:2 Samuel 21:12»«mt:2 Samuel 21:14»

## His son

Jonathan left a son, Mephibosheth, lamed as a child when his nurse fled with the news of the deaths.«mt:2 Samuel 4:4» For Jonathan's sake David restores Saul's land to him and gives him a place at the royal table.«mt:2 Samuel 9:1»«mt:2 Samuel 9:7»

## Literary and historical judgments

The Encyclopaedia Judaica observes that the books of Samuel idealize Jonathan, giving him no bad qualities, and cast him in familiar story patterns: the heroic prince, the unwitting breaker of an oath, the loyal friend. Yet it sees no reason to doubt that there really was a pact of friendship between him and David, although the stories around it are told to justify David's right to the throne.«ej»

## In rabbinic literature

The sages made the love of David and Jonathan the model of love that depends on no advantage and so never passes away.«ej»«je» One of them, however, remarked that Jonathan may have yielded because he saw the people flocking to David. Another saying blames him for not giving David bread when he sent him off, since two loaves would have spared the priests of Nob.«ej»
'''+CREDIT
fixed={'ej':'"Jonathan" (son of Saul), Jacob Liver, S. David Sperling and Elimelech Epstein Halevy, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'jonathan-0',
'ejN':'"Jonathan," Shlomo Balter, *Encyclopaedia Judaica*, via Encyclopedia.com: '+EJ+'jonathan',
'je':'"Jonathan, Jehonathan," Emil G. Hirsch, M. Seligsohn and Solomon Schechter, *The Jewish Encyclopedia* (1906): '+JE+'8760-jonathan-jehonathan'}
build(head,fixed,"","Jonathan (son of Saul)","Saul's heir, a daring soldier and David's sworn friend","jonathan",pictures=[{"search":"Rembrandt David and Jonathan Hermitage","caption":"Rembrandt's David and Jonathan: the two embrace at parting."}])
