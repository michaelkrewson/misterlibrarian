import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
J='«src:Judges 5, Mister Translation|https://mistertranslation.com/judges-5.html»'
head='''Machir was the son of Manasseh and grandson of Joseph, and the ancestor of one of the most important clans of the tribe of Manasseh, closely tied to the land of Gilead east of the Jordan.«ej»

[[picture 1]]

## Family

Genesis says that the sons of Machir "were also born on Joseph's knees,"«mt:Genesis 50:23» which some scholars read as a sign that Joseph adopted them.«je» Numbers names one clan for Manasseh at this level, the Machirites, and says that "Machir fathered Gilead."«mt:Numbers 26:29» Other passages give Manasseh further sons, and Chronicles says that Machir's mother was an Aramaean.«ej» The daughters of Zelophehad, who were granted their father's inheritance, traced their line through Gilead to Machir.«mt:Numbers 27:1»«mt:Numbers 27:7»

## Gilead and Bashan

The sons of Machir capture Gilead and drive out its Amorites, and Moses gives it to Machir.«mt:Numbers 32:39»«mt:Numbers 32:40»«mt:Deuteronomy 3:15» Joshua calls him "a man of war," who therefore had Gilead and Bashan.«mt:Joshua 17:1» Another passage gives that eastern land to "half of the sons of Machir."«mt:Joshua 13:31»

[[picture 2]]

## The Song of Deborah

In the song, "from Machir came down the commanders."'''+J+''' The song names Machir where one would expect Manasseh, which suggests that the clan stood for the whole tribe, perhaps while it still lived west of the Jordan.«ej»«je» That sits awkwardly with the accounts of a conquest of Gilead in the time of Moses. A common explanation is that the clan first lived west of the river and that part of it crossed eastward later.«ej»«je»

## Machir son of Ammiel

A second Machir lived in David's time at Lo-debar, east of the Jordan.«je» Mephibosheth, Jonathan's son, was living in his house when David sent for him.«mt:2 Samuel 9:4» Later, when David fled from Absalom to Mahanaim, this Machir was among those who brought bedding and food for the king's weary people.«mt:2 Samuel 17:27»«mt:2 Samuel 17:28»«mt:2 Samuel 17:29»
'''+CREDIT
fixed={'ej':'"Machir," Bustanay Oded, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'machir',
'je':'"Machir," Joseph Jacobs and E. I. Nathans, *The Jewish Encyclopedia* (1906): '+JE+'10242-machir'}
build(head,fixed,"","Machir","Manasseh's son, and the clan that took Gilead","machir",pictures=[{'search': 'Ajloun hills', 'caption': 'The hills of Ajloun in Jordan, part of ancient Gilead.'}, {'search': 'Yarmouk River valley', 'caption': 'The valley of the Yarmuk, in the lands east of the Jordan.'}])
