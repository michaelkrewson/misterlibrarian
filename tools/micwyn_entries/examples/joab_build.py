import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''Joab was David's nephew and the commander of his army: a skilled and loyal general who three times killed a man the king had reason or wish to keep alive, and who was himself killed at the altar on Solomon's order.«ej»«je»

[[picture 1]]

## Family and office

The name means "Yhwh is father."«ej» Joab was one of "the three sons of Zeruiah," David's sister, with Abishai and Asahel.«mt:2 Samuel 2:18»«ej» "Joab son of Zeruiah was over the army."«mt:2 Samuel 8:16» Chronicles says he won the post by being first to attack at the capture of Jerusalem, though the narrative of Samuel already shows him leading David's men earlier, at Hebron.«ej»

## Abner

In a fight at the pool of Gibeon, Abner, commander for Saul's house, killed the swift Asahel with the butt of his spear.«mt:2 Samuel 2:23» Joab broke off the pursuit that day.«mt:2 Samuel 2:28» Later, when Abner had come to terms with David, Joab drew him aside in the gate of Hebron "and struck him there in the belly, and he died — for the blood of Asahel his brother."«mt:2 Samuel 3:27» David declared himself innocent and called down a curse on Joab's house, but did not dismiss him.«mt:2 Samuel 3:28»«mt:2 Samuel 3:29»«ej» The Encyclopaedia Judaica notes that the killing also removed a rival for the command.«ej»

## The general

Joab led David's wars in Ammon and Edom. Facing Ammonites and their allies he told his brother, "Be strong, and let us be strong for our people and for the cities of our God."«mt:2 Samuel 10:12» In Edom "he struck every male," staying six months.«mt:1 Kings 11:15»«mt:1 Kings 11:16» When the Ammonite capital Rabbah was about to fall, he sent for David to take it himself, "lest I take the city, and my name be called over it."«mt:2 Samuel 12:28»

During that siege David wrote to him, by Uriah's own hand, to set Uriah in the front of the battle and draw back, "that he may be struck down and die."«mt:2 Samuel 11:14»«mt:2 Samuel 11:15» Joab carried it out.«je»

## Absalom

Knowing that "the king's heart was toward Absalom," Joab arranged, through a wise woman of Tekoa, for the banished prince to be brought home.«mt:2 Samuel 14:1»«je» When Absalom rebelled, Joab stayed with David. The king ordered, "Gently for me, for the young man," but Joab found Absalom caught in a tree and drove three rods into his heart.«mt:2 Samuel 18:5»«mt:2 Samuel 18:14» He then told the grieving king bluntly to go out and speak to his troops, or not a man would stay with him that night.«mt:2 Samuel 19:7»

## Amasa and the census

David offered Joab's post to Amasa, who had commanded the rebels.«mt:2 Samuel 19:13»«je» On the next campaign Joab greeted him, "Is it peace with you, my brother?", took him by the beard as if to kiss him, and ran him through.«mt:2 Samuel 20:9»«mt:2 Samuel 20:10»

When David ordered a census, it was Joab who objected: "why does my lord the king delight in this thing?"«mt:2 Samuel 24:3»

## Death

In the struggle for the succession Joab backed Adonijah.«ej» On his deathbed David told Solomon what Joab had done to Abner and Amasa: "do not let his gray head go down to Sheol in peace."«mt:1 Kings 2:5»«mt:1 Kings 2:6» Joab "fled to the Tent of Jehovah, and took hold of the horns of the altar."«mt:1 Kings 2:28» Solomon had him struck down there nonetheless, saying that this removed from his father's house the guilt of blood shed without cause, and "he was buried in his own house in the wilderness."«mt:1 Kings 2:31»«mt:1 Kings 2:34»

## A critical reading

The Jewish Encyclopedia's critical section argues that the narrative works to shield David and Solomon by painting Joab as moved by private revenge. David, it says, had as strong a reason as Joab to be rid of Abner; Amasa may well have been suspected of disloyalty; and Absalom's death is left out of David's final charge because Solomon could hardly be shown avenging it. In this view Joab was a loyal, willing and unscrupulous instrument of his master.«je» The Encyclopaedia Judaica, for its part, calls the decision to kill Absalom probably wise, if unsentimental.«ej»

## In rabbinic legend

The rabbis made Joab the ideal general: without him David could not have given himself to study, and without David's study Joab would not have won his wars.«je» "His house in the wilderness" was read to mean a house as open as the wilderness, where anyone could eat.«je» In their account he was tried before execution, acquitted over Abner, since he had avenged a brother, and condemned over Amasa.«je»«ej» One tale has him leap the wall of Jerusalem by means of a cypress that David bent down for him.«ej»
'''
fixed={'ej':'"Joab," Bustanay Oded, S. David Sperling and Elimelech Epstein Halevy, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/joab',
'je':'"Joab," Emil G. Hirsch, M. Seligsohn and Solomon Schechter, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/8684-joab'}
build(head,fixed,"","Joab","David's nephew and army commander: loyal general, killer of Abner, Absalom and Amasa, and himself killed at the altar","joab",pictures=[{"search":"Joab kills Amasa painting","caption":"Provisional."}])
