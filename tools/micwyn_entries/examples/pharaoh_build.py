import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
head='''The Pharaoh of the Exodus is the unnamed king of Egypt who, in the book of Exodus, refuses to let Israel go until plagues force him to, and then pursues them into the sea. The Bible never says which king he was, and there is no agreed answer.«ejP»«ejX»

[[picture 1]]

## The title

"Pharaoh" comes from an Egyptian expression meaning "the Great House." It first meant the royal palace, not the man; during the Eighteenth Dynasty it came to be used for the king, much as "the Sublime Porte" once meant the Turkish sultan.«ejP»«jeP» The Bible often uses it alone, as if it were a name.«ejP»

## In the story

Stephen's speech in Acts sums up the beginning: "another king arose over Egypt, who did not know Joseph."«mt:Acts 7:18» It is a king's daughter who takes the infant Moses from the Nile.«mt:Exodus 2:5» Years later Pharaoh seeks to kill Moses, who flees to Midian, and in time "the king of Egypt died."«mt:Exodus 2:15»«mt:Exodus 2:23» The opening chapter, with the forced labor and the order against the Hebrew infants, is not yet translated by Mister Translation.

Moses is sent back. Pharaoh answers, "Who is Jehovah, that I should obey his voice and let Israel go?"«mt:Exodus 3:10»«mt:Exodus 5:2»

## The hardened heart

The story gives the king's stubbornness more than one subject. Jehovah announces, "I will harden Pharaoh's heart."«mt:Exodus 7:3» Sometimes the heart simply "was hardened"; sometimes Pharaoh "made his heart heavy" himself, when he saw there was relief; and sometimes "Jehovah made strong the heart of Pharaoh."«mt:Exodus 7:13»«mt:Exodus 8:15»«mt:Exodus 9:12» Paul takes up the case in Romans, quoting: "For this very thing I raised you up, so that I might show in you my power."«mt:Romans 9:17»

## The last night and the sea

At midnight every firstborn in Egypt is struck, "from the firstborn of Pharaoh who sits on his throne to the firstborn of the captive," and the king calls for Moses and Aaron by night: "Rise up, go out from the midst of my people."«mt:Exodus 12:29»«mt:Exodus 12:31» Then he changes his mind and gives chase.«mt:Exodus 14:5»«mt:Exodus 14:8» The returning waters cover "all the army of Pharaoh," and the song at the sea says his chariots and army were cast into it.«mt:Exodus 14:28»«mt:Exodus 15:4» The narrative in Exodus does not say in so many words that the king himself drowned, and so Jewish legend could tell that he survived.«ejP»

## Which king?

**Ramesses II** is the popular choice for the oppressor. Exodus 1:11 has the Israelites building cities called Pithom and Raamses, and Ramesses II was a great builder in that region.«jeP»«jeX» **Merneptah**, his son, has then often been taken as the king of the departure. An inscription from his fifth year boasts over a people called Israel, the only Egyptian mention of them that the Jewish Encyclopedia knew.«jeP» Other proposals in older scholarship were **Seti II**, on the ground that Egypt under Merneptah was too strong for such an escape, and, less probably, **Amenhotep III or IV** of the Eighteenth Dynasty.«jeX»«jeP» Josephus had identified the Israelites much earlier with the **Hyksos**, foreign rulers expelled from Egypt, a view most scholars had given up by 1906.«jeX»

The Bible offers one figure for dating: Solomon began the temple "in the four hundred and eightieth year after the children of Israel went out of the land of Egypt."«mt:1 Kings 6:1» The Jewish Encyclopedia found the biblical dates much confused.«jeX»

## Is there a king to find?

The Encyclopaedia Judaica states that the current scholarly consensus, based on archaeology, holds the traditions of enslavement and exodus to be unhistorical. It observes that the book names neither Pharaoh, and that the case for Ramesses is weak: eleven kings bore that name, the city names may have been added by Egyptian Jews in the sixth century BCE or later, and Merneptah's inscription places Israel in Asia, not in Egypt.«ejX»

The Jewish Encyclopedia of 1906 took a middle position. It held that the story cannot be historical in all its details, that its numbers are fanciful and that the drowning of king and army is an exaggeration, but that a smaller group did leave Egypt and that Israel's own memory of living there should not be doubted.«jeX» Both positions are reported here; this entry does not settle between them.

## In rabbinic legend

The rabbis, writing with the sufferings of Jews in Roman Egypt behind them, mostly painted Pharaoh as wicked and vain. Yet Moses is told to treat him with the respect due to a king. And some said he did not drown, but lived to be king of Nineveh and led its repentance at Jonah's warning.«ejA» A saying in the Talmud has God silence the angels who wanted to sing while the Egyptians drowned: "The work of my hands is drowning in the sea, and you want to chant a song before me!"«ejA»

## In the Qur'an

Pharaoh (Fir'awn) claims to be a god and orders a tower built to reach the heavens. His own wife believes in the God of Moses. As the sea closes he declares his faith (10:90–92).«ejI»
'''
base='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
fixed={'ejP':'"Pharaoh," Alan Richard Schulman, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+base+'pharaoh',
'ejA':'"Pharaoh" (in the Aggadah), Moses Aberbach, *Encyclopaedia Judaica*, via Encyclopedia.com: '+base+'pharaoh',
'ejI':'"Pharaoh" (in Islam), Haïm Z\'ew Hirschberg, *Encyclopaedia Judaica*, via Encyclopedia.com: '+base+'pharaoh',
'ejX':'"Exodus, Book of," Moshe Greenberg and S. David Sperling, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+base+'exodus-book',
'jeP':'"Pharaoh," Emil G. Hirsch and Louis H. Gray, *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/12086-pharaoh',
'jeX':'"Exodus," *The Jewish Encyclopedia* (1906): https://www.jewishencyclopedia.com/articles/5939-exodus'}
build(head,fixed,"","Pharaoh of the Exodus","The unnamed king who would not let Israel go: his part in the story, the candidates, and why many scholars doubt there is one to find","pharaoh",pictures=[{"search":"Merneptah Stele Cairo Museum","caption":"Provisional."}])
