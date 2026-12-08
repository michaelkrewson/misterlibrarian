import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mk import *
CREDIT="\nBible quotations in this entry are from [Mister Translation](https://mistertranslation.com/).\n"
EJ='https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/'
JE='https://www.jewishencyclopedia.com/articles/'
head='''Og was the king of Bashan, a region east of the Jordan, whom Israel defeated in the time of Moses. The Bible remembers him as the last of the Rephaim, a race of giants, and is especially interested in the size of his bed.«ej»«mt:Deuteronomy 3:11»

[[picture 1]]

## Kingdom

He lived at Ashtaroth and Edrei and ruled Mount Hermon, Salcah and all Bashan as far as the territory of Sihon.«mt:Joshua 12:4»«mt:Joshua 12:5» Ashtaroth was apparently his capital.«ej»

## Defeat

Og comes out to meet Israel in battle at Edrei. Moses is told not to fear him and to treat him as he treated Sihon,«mt:Numbers 21:33»«mt:Numbers 21:34» and Israel leaves him no survivor and takes his land.«mt:Numbers 21:35» Deuteronomy adds that sixty cities were taken, the whole region of Argob, "fortified cities, with high walls, gates, and bars."«mt:Deuteronomy 3:4»«mt:Deuteronomy 3:5» The land went to half of the tribe of Manasseh, to the sons of Machir.«mt:Deuteronomy 3:13»«mt:Joshua 13:31»

## The iron bed

"For only Og king of Bashan remained of the remnant of the Rephaim. Look — his bed was a bed of iron. Is it not in Rabbah of the sons of Ammon? Nine cubits was its length, and four cubits its width, by the cubit of a man."«mt:Deuteronomy 3:11»

## History

The Encyclopaedia Judaica suggests that Og's realm was one of the remaining Hyksos kingdoms, or possibly a state founded by Amorites who moved into the area during the struggle between Egypt and the Hittites in the 13th century BCE. His defeat is remembered in later books and in Psalms 135 and 136.«ej»

## In legend

Rabbinic storytellers enlarged the giant enormously. Born before the Flood, he survived it: in one telling he sat on a ladder outside the ark and was fed through a hole after promising to serve Noah, in another the water reached only to his ankles. He was the fugitive who told Abraham of Lot's capture, hoping that Abraham would die in battle and leave Sarah free. At the feast for Isaac's weaning he boasted that he could crush the child with a finger, and was condemned to live to see Abraham's countless descendants and fall to them.«je»«ej»

His death is the most famous tale. Og tore up a mountain to hurl on the camp of Israel; insects bored through it as he carried it on his head, so that it dropped around his neck; and Moses, himself ten cubits tall, took an axe as long, leapt ten cubits, and reached only as high as Og's ankle, which was enough.«je» It was also told that a gravedigger once chased a deer three miles inside one of Og's bones.«je»
'''+CREDIT
fixed={'ej':'"Og," Josef Segal, *Encyclopaedia Judaica* (2nd ed., 2007), via Encyclopedia.com: '+EJ+'og',
'je':'"Og," Emil G. Hirsch, E. Schreiber, Wilhelm Bacher and Jacob Zallel Lauterbach, *The Jewish Encyclopedia* (1906): '+JE+'11672-og'}
build(head,fixed,"","Og (king of Bashan)","The giant king of Bashan, his iron bed and the legends that grew around him","og",pictures=[{"search":"Og's bed Johann Balthasar Probst","caption":"An engraving of Og's great bed."}])
