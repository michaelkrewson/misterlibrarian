# The French edition: choices, word list and plan

Status: live since 2026-12-25. Which chapters exist is whatever is in `source/fr/`. `build.py` runs `build_fr.py` before the sitemap. Two sessions translate: the New Testament and Genesis 1 in one, the Old Testament from Genesis 2 in the other.

- Text: `source/fr/genesis-1.html`, `source/fr/john-1.html`
- Build: `python3 build_fr.py` (writes only `*.fr.html` and `verses-fr/`, which the search reads)
- Front page, contents, search and introductions: `source/fr/pages/`, `search-fr.js`
- Check: `python3 tools/check_fr.py ~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json` (every quotation against the real verse; verse numbers, anchors, Hebrew/Greek and
- Links to chapters that are French now: `python3 tools/fr_links.py` lists the "(en anglais)" links that can point at the French page (page and anchor exist; note links wait for notes). Add page names or `--nt` to limit it, `--write` to apply, then build. Run it before publishing new chapters or notes. Do not write "déjà sur ces pages" asides.
  words of Jesus against the English source; verses that match a French Bible word for word)

## Adding chapters (the batch method)

One batch is one or two chapters (about 130 verses at most), on its own branch and PR.

1. Branch from a fresh `origin/main`.
2. `python3 tools/fr_chapter.py show genesis-2` (the English page's name without `.html`) prints each verse with the Hebrew or Greek; `{…}` marks the words of Jesus.
3. Translate from our English, checking each verse against the Hebrew or Greek. One verse per line in a text file, `⟦…⟧` where `show` had `{…}`.
4. `python3 tools/fr_chapter.py make genesis-2 verses.txt "what happens in the chapter"` writes `source/fr/genesis-2.html`. There is nothing to register: `build_fr.py` reads the chapters from `source/fr/`, and each file's first line is its `<!-- desc: ... -->`. The file says the notes are still to come and has no note links.
5. By hand in that file: first-mention links whose Micwyn entry has a French copy, written `{jesus}`, `{moise}`, `{philippe}`, `{nazareth}` (see `build_fr.py`).
6. `python3 tools/fr_shelf_add.py GEN 2` (book code as in `build_fr.USFM`) puts the chapter's French Bibles on the private shelf.
**Wording check** (every chapter, before it is published): read the chapter's English notes and list each place they defend a
wording or reject another. The French verse must carry that choice; matching the English verse by sense is not enough (John 3:16
« a tant aimé » slipped through that way). Where French cannot carry it, keep the sense and say so in the French note (for a chapter
with no French notes yet, record it under "Choices French carries differently" below). Familiar verses are the riskiest.

7. `python3 build_fr.py && python3 tools/check_fr.py ~/projects/misterlibrarian/source/shelf/fr/fr_shelf.json` must end `ALL OK`. Read the verses it reports as identical to a French Bible: short ones are expected, long ones get reworded.
8. `python3 -c "import build; build.build_sitemap(); build.check_canonicals()"`.
9. Look at the page on a desktop and a phone width.
10. Commit, `git fetch && git merge origin/main` (if it moved, rebuild and check again; never hand-merge a generated file), push, PR, merge, and check the live page.

Add new recurring terms to the word list below (add rows; don't rewrite the other session's).

What has bitten so far:

- The English sometimes departs from its own printed Hebrew or Greek (a different subject, a sentence in the neighbouring verse, a missing red-letter span). Report it to Central Command; don't edit the English here.
- The `⟦…⟧` count must equal the English spans, even where the English missed one.
- `check_fr.py` compares the Hebrew and Greek lines and the verse ids with the English, so copy them exactly, skipped verse numbers included.
- Psalm headings and poetry have not been through this yet.
- French Bibles count a Psalm's heading as verse 1, so their number is often one higher than ours (our Psalm 69:9 is their 69:10).

Notes: `python3 tools/fr_chapter.py notes john-2 notes.html` adds them to a verses-only chapter (same note ids as the English; the note
links are copied from it). Quote French Bibles as `[[LSG,DBY 4|…]]` or `[[LSG PSA 69:10|…]]`; `check_fr.py` verifies every one, after
`fr_shelf_add.py` has put that chapter on the shelf (it also takes the TMN from the downloaded editions when they are there). The Semeur
Bible is on hand for Genesis 1 and John 1 only; later notes leave it out. `{m}` is the Mister tag. A chapter whose notes
quote no TMN leaves the TMN out of its introduction too (Genesis 2 on, written where those editions are not on hand).

## Choices that affect every page

| Choice | Decision | Why |
|---|---|---|
| Divine name | **Jéhovah** (Michael, 2026-12-24) | Matches Jehovah in English and Jehová in Spanish. Most Protestant French Bibles print the title « l'Éternel »; the TMN prints Jéhovah. |
| The name in the New Testament | Jéhovah where *kyrios* is plainly the God of Israel, « Seigneur » where it is Jesus or open | The English rule, unchanged. |
| Quoting « l'Éternel » | Avoid it inside a quotation when a shorter quotation makes the point. Never change it inside a quotation. | Keeps one name on our pages and keeps quotations exact. |
| *Logos* | **la Parole**, not « le Verbe » | The everyday word, and it echoes « Et Dieu dit ». It is feminine: « elle » in John 1:2–4, then « il » from verse 10, where the Greek pronoun turns masculine. |
| tu / vous | By number only: one person is « tu », several are « vous ». No polite « vous » in Scripture. Notes and menus address the reader as « vous ». | The Greek and Hebrew mark number, not politeness. It shows the change from one to many in John 1:50–51, which English hides. |
| Story tense | Passé simple for narrative; passé composé in speech; Greek presents stay present | The normal French written style. |
| Book names | Protestant tradition: Ésaïe, Ézéchiel, Osée, Aggée, Actes, Apocalypse | Same as Segond, Darby, Ostervald and Martin. |
| Jésus Christ | No hyphen | Christ is a title. |
| Quotation marks | « … », and “ … ” inside them | French usage. |
| Numbers in verses | Verse by verse as the English has them: figures where it has figures (Genesis 5), words where it has words (« quatre cents ans »). And the divine name only where the text has it: « il dit » stays « il dit ». | The page shows the two side by side. |
| Spacing | Type plain spaces and straight apostrophes. The build adds the no-break spaces and curly apostrophes. | One rule, in one place. |
| Humanity | **l'homme** for *adam*, « les hommes » for *anthrōpoi* | The traditional wording of the French Bibles. The note on Genesis 1:26 says it means male and female. |
| The Jewish authorities | « les autorités juives » where the authorities are meant; « les Juifs » for the people, a festival or a custom | Same rule as English. |
| Site name | La Traduction Mister | |
| File names | `<page>.fr.html`; the front page will be `fr.html` | |
| Links to other chapters | Plain text until the French chapter exists | No French reader is sent to an English page by surprise. |
| Links to Micwyn | Only entries with a current French copy, with `?lang=fr` | So far Jésus, Moïse, Philippe and Nazareth. |

## The French versions in the notes

Public domain: **LSG** Segond 1910, **DBY** Darby, **OST** Ostervald, **MAR** Martin 1744. **CRA** is the
néo-Crampon Libre (© 2022 Fraternité de Tibériade, Creative Commons BY-SA 4.0), a modernised Catholic translation. Short quotations only: **BDS** Semeur, **TMN 1995** and **TMN 2018** (cited
separately because they often differ).

Two of our digital copies are not the old printings. The Darby text is the publisher's 2024 revision, and the list of versions
on each page says so. The Ostervald text reads as modernised; its source gives no year, so the pages give none.

## Word list

| Hebrew / Greek | French | Note |
|---|---|---|
| bereshit / en archē | au commencement | same words in both books |
| shamayim | les cieux (1:1), le ciel (1:8 on) | singular and plural of one French word |
| tohu vavohu | informe et vide | « tohu-bohu » now means noise and mess |
| tehom | l'abîme | |
| ruach Elohim | l'Esprit de Dieu | |
| rachaf | planer | |
| hivdil | séparer | every time |
| qara l- | nommer | |
| yom echad … yom hashishi | jour un, un deuxième jour … le sixième jour | follows the Hebrew article |
| raqia | voûte | |
| yabbashah / miqveh | le sec / le rassemblement | |
| vayehi-khen | Et il en fut ainsi | |
| tadshe deshe | verdoyer de verdure | keeps the wordplay |
| min | espèce | not the biological term |
| me'orot | luminaires | |
| mo'adim | temps fixés | |
| mashal / radah / kavash | gouverner / régner sur / soumettre | three verbs, kept apart |
| sharats | grouiller | |
| nefesh chayah | être vivant | |
| of | créature volante | includes bats and insects |
| tanninim | grandes bêtes marines | |
| behemah / remes / chayyat ha'arets | bétail / bêtes rampantes / animaux sauvages | |
| hineh / ide | voici | |
| adam / anthrōpos | l'homme / l'homme, les hommes | humanity, male and female |
| egeneto | venir à l'existence, venir, devenir | the repeated verb of the prologue |
| katalambanō | saisir | both senses: seize and understand |
| martyria, martyreō | témoin, témoigner, témoignage | |
| tekna / huios | enfants / Fils | |
| skēnoō | planter sa tente | |
| monogenēs | unique | |
| ho christos (in Jewish speech) | le Messie | |
| hiereis | prêtres | not « sacrificateurs » |
| en hydati | dans l'eau | |
| airō | enlever | |
| menō | demeurer | every time |
| pneuma hagion without the article | de l'esprit saint | lower case, like our English « holy spirit »; with the article, l'Esprit saint |
| dolos | ruse | links John 1:47 to Genesis 27:35 |
| eklektos | l'Élu | |
| amēn amēn | Amen, amen | |
| toledot | les générations | « Voici les générations de… », every time |
| adamah / erets | le sol / la terre | kept apart |
| adam and ish | l'homme | French cannot keep them apart; the notes on Genesis 2:23 will say so |
| nishmat chayyim / nefesh chayah | souffle de vie / être vivant | |
| ezer kenegdo | une aide qui lui corresponde | |
| arum (3:1) | rusé | the pun with « nus » does not carry over |
| itsavon | peine | Genesis 3:16–17, 5:29; « le cœur peiné » at 6:6 |
| Proper names | as in Segond, simplified: Hénoc, Lémec, Énosh, Koush, Pishon, Guihon | |
| mabbul / tevah / berit | le déluge / l'arche / l'alliance | |
| shachat (Genesis 6) | ruiner | the earth is ruined, so God will ruin it |
| olah | holocauste | |
| slave-girl, slave-woman / maidservant | esclave / servante | The English keeps them apart and names slavery plainly (Genesis 16:1; 17:9 note) |
| "very, very much" | beaucoup, beaucoup / très, très | The doubled word is kept (Genesis 17:2, 6, 20) |
| "go, you yourself" (lekh-lekha) | pars — toi-même — | The pair at Genesis 12:1 and 22:2 echo each other; « va de ton pays » is not French |
| justice / righteousness (mishpat / tsedaqah) | le droit / la justice | Genesis 18:19 and 18:25 echo each other |
| chesed (loyal love, steadfast love) | bonté | with emet, « bonté et fidélité » |
| Psalm headings | « Au chef de chœur ; avec instruments à cordes. Psaume de David. » | inside verse 1, as in English |
| Selah / Sheol | Sélah / le Shéol | |
| the wicked / workers of iniquity | les méchants / les artisans d'iniquité | |
| his anointed | son oint | |
| enosh (mortal) | le mortel | |
| kavod / hadar, hod | gloire / splendeur, majesté | kept apart |
| nabal (the fool) | l'insensé | |
| tamim (blameless, whole) | irréprochable ; intègre | |
| rock (tsur) / crag (sela) | rocher / roc escarpé | |
| stronghold (ma'oz) / fortress (metsudah) | forteresse / forteresse, citadelle | |
| murmur (hagah) | méditer, murmurer, marmonner | as the English verse has it |
| goodness (tuv) | le bien, la bienveillance | keeps « bonté » for chesed |
| Words left in Hebrew | aréshet, ba‘alil, zoulloute, re'em, ségor, tigrat, olam (Psalm 139:24) | where the English leaves them |
| egennēsen (genealogies) / egennēthē | engendra / est né | Matthew 1: the change at 1:16 stays visible |
| magoi | les mages | not « sages » or « rois » |
| proskyneō | se prosterner | the gesture, in every mouth that uses it |
| anachōreō | se retirer | Matthew 2:12–14, 22 |
| akriboō | (préciser, s'informer) exactement | the same « exactement » at Matthew 2:7, 8, 16 |
| aiōn (« age ») | époque : « dans cette époque », « l'achèvement de l'époque » | never « siècle » (a reader hears “century”) or « monde » (kosmos) |
| synteleia tou aiōnos (« the completion of the age ») | l'achèvement de l'époque | Matthew 13:39, 40, 49; 24:3; 28:20 |
| baptized "into the name" (eis to onoma) | au nom | French has no natural "into the name"; same in Matthew 28:19 and Acts 8:16 |
| Romans: dikaiosynē theou, dikaioō | la justice de Dieu, justifier | follow the English "God's righteousness", "justified" |
| Romans: nomos, sarx | la loi (lower case where English has "law"), la chair | |
| Romans 3:25, hilastērion | lieu d'expiation | English "place of atonement" |
| chokmah / binah / tevunah / da'at (Proverbs) | la sagesse / l'intelligence / le discernement / la connaissance | four words, four French words |
| musar / tokhachat / torah of a parent / leqach | la discipline / la réprimande / l'enseignement / le savoir | |
| tushiyyah / mezimmah / sekhel | la sagesse pratique / la clairvoyance / le bon sens | « discrétion » means reticence in French |
| ormah / arum (Proverbs) | la ruse / l'homme rusé | keeps the serpent's word of Genesis 3:1 |
| peti / kesil / evil / lets / atsel | le simple / le sot / l'insensé / le moqueur / le paresseux | nabal is also « insensé » |
| ivvelet (folly) | la folie | |
| zarah / nokriyah (the woman) | la femme étrangère / la femme venue d'ailleurs | |
| orach, netivah / derekh / ma'gal | sentier / chemin / piste | |
| lev-lacking (chasar lev) | qui manque de cœur | literal, as in English |
| toevah | une abomination | |
| word / saying (davar / imrah, Psalm 119) | la parole / la déclaration | two words, kept apart as in English |
| law, testimonies, precepts, statutes, commandments, ordinances | la loi, les témoignages, les préceptes, les décrets, les commandements, les ordonnances | |
| Line breaks inside a verse | `<br>`, where the English has one | poetry |
| bene yisrael (Exodus on) | les fils d'Israël | also where the English says « children of Israel » |
| ger / foreigner | étranger résident / étranger | « étranger résident » where the English says sojourner |
| chartummim / lehatim | les prêtres-devins / les arts secrets | Exodus 7–9 |
| Pesach / matsot / Sukkot (place) | la Pâque / les pains sans levain / Soukkoth |  |
| chukkah / mishpatim / mitsvot | un décret / les ordonnances / les commandements |  |
| mishkan / ohel mo'ed / qodesh / qodesh haqodashim | le tabernacle / la tente de la rencontre / le Lieu saint / le Lieu très saint |  |
| kapporet / parokhet / masakh | le couvercle / le voile / le rideau |  |
| menorah / lechem happanim | le porte-lampes / le pain de la présence |  |
| yeri'ot / qerashim / adanim / beriach / qela'im | les tentures / les planches / les socles / les traverses / les toiles (du parvis) |  |
| tekhelet, argaman, tola'at shani / shesh mashzar | fil bleu, pourpre, écarlate / lin fin retors |  |
| tachash skins / shittim | peaux de tahash / bois d'acacia |  |
| ephod / choshen / me'il / kuttonet / mitsnefet / tsits | l'éphod / le pectoral / la robe / la tunique / le turban / la lame d'or | Urim and Thummim: l'Ourim et le Toummim |
| olah / shelamim / chattat / minchah / nesekh | holocauste / sacrifices de paix / sacrifice pour le péché / offrande de grain / libation |  |
| tenufah / terumah / isheh / reach nichoach | offrande balancée / contribution / offrande consumée par le feu / odeur apaisante |  |
| mille'im (ordination) | « remplir la main » ; le bélier de remplissage | kept literal as in English |
| edut / anan / kavod Yehovah | le témoignage / la nuée / la gloire de Jéhovah |  |
| qesheh oref / massekhah | à la nuque raide / métal fondu |  |
| asham / millu'im / chelev haelyah | sacrifice de culpabilité / sacrifice de remplissage / la queue grasse | Leviticus; hiqtir = « faire fumer » |
| tsara'at / netheq / bohaq / zav | maladie squameuse / teigne / bohaq / écoulement |  |
| azazel / se'irim / ob, yiddeoni | Azazel / démons-boucs / médiums et spirites |  |
| ezrach / toshav | l'autochtone / le résident |  |
| innah nefesh / shabbat shabbaton / nikhrat | affliger son âme / sabbat (repos) de repos complet / retranché de son peuple |  |
| mo'adim / miqra qodesh / atseret / avodah melakhah | les temps fixés / convocation sainte / assemblée solennelle / travail pénible |  |
| Yom Kippurim / Sukkot (feast) / yovel / go'el, geullah | le jour des Expiations / la fête des Huttes / le jubilé / proche parent qui a le droit de rachat, rachat |  |
| cherem (Lev 27) / halakh qeri | chose vouée, voué à la destruction / marcher en opposition avec |  |
| paqad (census) / nasi / degel / matteh (Numbers) | recenser, les recensés / chef / bannière / tribu |  |
| mishkan ha'edut / anan / chatsotserot, teru'ah | le tabernacle du témoignage / la nuée / les trompettes, sonner l'alarme |  |
| nazir / parah adumah / mei niddah / mayim chayyim | naziréen / la vache rousse / l'eau d'impureté / eau vive |  |
| seraphim (serpents) / kethoret pans / Sheol | serpents brûlants / les encensoirs / le shéol |  |
| neder, issar / nia (override) / hefer | vœu, engagement / s'opposer à, faire obstacle / annuler |  |
| go'el haddam / ir miqlat / rotseach / migrash | le racheteur du sang / ville de refuge / le meurtrier / pâturages |  |
| mille' acharei / yotsa'ot (borders) | suivre pleinement / les aboutissements |  |
| torah / "instruction" ; chuqqim ; mishpatim | l'instruction (la loi quand l'anglais dit « law ») ; les décrets ; les ordonnances ou les jugements | suivre l'anglais (Deutéronome) |
| shemittah / shaatnez / mamzer | la remise / shaatnez (laine et lin ensemble) / un mamzer | |
| the Rock / Jeshurun / wild ox | le Rocher / Yeshouroun / le bœuf sauvage | |
| seed / resident foreigner / the western sea | la descendance / l'étranger résident / la mer occidentale | « semence » pour le grain qu'on sème |
| Amalek | Amalek | jamais « Amalec » ; adjectif « Amalécite » |
| Shephelah / tableland / slopes | la Shephéla / le plateau / les pentes | Josué |
| devoted to destruction / ram's-horn trumpets / javelin | voué à la destruction / trompettes en corne de bélier / javelot | |
| lot / towns and villages / pasture-land / fathers' houses | le lot (ce qui échoit) ou le sort (on jette le sort) / bourgs et villages / pâturages / maisons paternelles | |
| Gibeon / Shiloh / Shechem / the Great Sea | Gabaon / Silo / Sichem / la Grande Mer | |
| sons of the east | fils de l'Orient | Judges 6-8 |
| empty / worthless men; sons of worthlessness | hommes de rien; vauriens | Judges 9, 19, 20 |
| judged Israel | jugea Israël | Judges |
| Nazirite | naziréen | Judges 13, 16 |
| strong drink | boisson forte | Judges 13 |
| Jephthah, Gideon, Samson, Delilah, Micah (of Ephraim) | Jephté, Gédéon, Samson, Dalila, Mika | Judges |
| Mizpah / Mizpeh | Mitspa / Mitspé | Judges 10-11, 20-21 |
| filled the hand (installed a priest) | remplit la main | Judges 17 |
| Saul (king), Jonathan, Samuel, Jesse, Goliath, Achish, Abigail, Nabal | Saül (Saul de Tarse keeps « Saul »), Jonathan, Samuel, Jessé, Goliath, Akish, Abigaïl, Nabal | 1 Samuel |
| Jerubbaal, Gilboa, En-dor, Shunem, Ziklag, Keilah, Michmash, En-gedi, Adullam | Yeroubbaal, Guilboa, En-Dor, Shounem, Tsiqlag, Qéïla, Mikmas, En-Guédi, Adoullam | 1 Samuel |
| leader (nagid) / the due of the king (mishpat) / seer / high place / lords vs commanders of the Philistines | chef / le droit du roi / voyant / haut lieu / princes vs chefs | 1 Samuel |
| spirit of Jehovah rushes on / guilt offering / lyre (kinnor), harp (nevel) / armour-bearer | l'esprit de Jéhovah fond sur / sacrifice de culpabilité / lyre, harpe / porteur d'armes | 1 Samuel |
| Ish-Bosheth / Mephibosheth / Bathsheba / Uriah / Ahithophel / Hushai / Ittai / Kidron / Cushite | Ish-Bosheth / Mephibosheth / Bath-Shéba / Urie / Ahitophel / Houshaï / Ittaï / Cédron / Koushite | 2 Samuel |
| recorder (mazkir) / scribe / forced labour / Cherethites and Pelethites / Gittite | archiviste / scribe / corvée / Kéréthiens et Péléthiens / Guittite | 2 Samuel |
| the Name is called over / Perez-uzzah / Lord Jehovah / the River | sur laquelle est invoqué le Nom / Pérets-Ouzza / Seigneur Jéhovah / le Fleuve | 2 Samuel |
| Queen of Sheba / Rehoboam / Jeroboam son of Nebat / Ahijah / Obadiah / Micaiah / Zedekiah / Shishak / Zarephath | la reine de Saba / Roboam / Jéroboam fils de Nebath / Ahiya / Obadia / Michée / Sédécias / Shishaq / Sarepta | 1 Kings |
| officers over districts / forced labour / consecrated man (qadesh) / urinates against the wall | préfets / corvée / homme consacré / urine contre le mur | 1 Kings |
| Ashtoreth, Milcom, Chemosh, Molech, Baals, Asherah(s) / vapors (idols) | Ashtoreth, Milkom, Kemosh, Molek, les Baals, Ashéra(s) / vapeurs | 1 Kings |
| Elisha / Gehazi / Naaman / Hazael / Jehu son of Nimshi / Athaliah / Jehoiada / Jehoash (Joash) / Amaziah / Azariah (Uzziah) / Jotham / Ahaz / Hezekiah / Manasseh / Amon / Josiah | Élisée / Guéhazi / Naaman / Hazaël / Jéhu fils de Nimshi / Athalie / Yehoyada / Yehoash (Joas) / Amatsia / Azaria (Ozias) / Yotham / Achaz / Ézéchias / Manassé / Amôn / Josias | 2 Kings |
| Hoshea (king) / Jehoahaz / Jehoiakim / Jehoiachin / Zedekiah / Gedaliah | Hoshéa / Yehoahaz / Yehoyaqim / Yehoyakîn / Sédécias / Guedalia | 2 Kings |
| Shalmaneser / Tiglath-pileser / Sennacherib / Pharaoh Necho / Nebuchadnezzar / Nebuzaradan / Rabshakeh | Salmanasar / Tiglath-Piléser / Sennachérib / Pharaon Néco / Nabuchodonosor / Nebouzaradân / Rabshaqé | 2 Kings |
| Tribe names: Issachar / Asher / Naphtali / Zebulun; Levi's sons Gershon (Gershom) / Kohath / Korah (Levite) | Issacar / Aser / Nephtali / Zabulon; Guershôn (Guershom) / Qehath / Coré | all books |
| Chronicles: fathers' houses / mighty men of valor | maisons paternelles / hommes forts et vaillants | |
| Chronicles: divisions (priests, Levites, army) / doorkeepers, gatekeepers | classes / portiers | |
| Chronicles: cities of refuge / pasture lands / dependent towns / Nethinim | villes de refuge / pâturages / villes dépendantes / les Nethinim | |
| Chronicles: bread of the arrangement / the Lowland / daric | le pain disposé en rangées / la Shephéla / darique | |
| *Proposed for later chapters:* | | |
| ekklēsia | assemblée | not « église » |
| tsela | côté | not « côte » (rib) |

## English points left out of the French

Dropped because they only make sense in English:

1. KJV "replenish the earth" (Genesis 1:28). Every French version already says « remplissez ».
2. KJV "meat" for food (1:29), and "after his kind".
3. The Geneva Bible's marginal notes.
4. All remarks about the TLB paraphrase.
5. The history of "only-begotten". French already says « unique »; one sentence remains.
6. KJV "sons of God" (John 1:12). Every French version already says « enfants ».
7. "Verily, verily". Replaced by « En vérité, en vérité ».

Shortened, not English-only: the list of versions on each side at John 1:34, and in Genesis 1 the Vulgate's *ferebatur* and
the TMN's doctrinal reasoning beyond one sentence.

Dropped because there is no French page yet: links to Ask Mr. Librarian posts, the library and the timeline; the
Ussher sentence; verse videos; narration.

**The pattern:** notes on the Hebrew and Greek carry over almost whole. The comparisons had to be rebuilt, because
the French Bibles succeed and fail in different places. French also needs a few notes English does not: « reptiles », « Croissez et
multipliez », tohu-bohu, « le Verbe », « sacrificateurs », « baptiser d'eau », tu and vous.

Two repeated paragraphs in the English Genesis 1 notes (verses 14 and 20) were not carried over, and have since been removed from the
English. The one on verse 6 (naming as ordering, and what "good" means) is in the French.

## Verses that match a French Bible word for word

Genesis 1:1 (Segond, Darby, Ostervald, Martin) and 1:3 (Darby, Ostervald, Martin); John 1:2 (Segond, Ostervald, Martin), 1:4 (Segond, Darby, Ostervald, Martin), 1:37 and 1:49
(néo-Crampon), 1:44 (Ostervald, Martin). Genesis 1:4 and 1:31 and John 1:26 come within a word or two. All are short sentences where the
literal French leaves little choice.

## Proposed order, with sizes

Counted from the source files on 2026-12-24. Words are the English words to be turned into French; the pilot came out at about the
same length.

| Step | What | Size |
|---|---|---|
| 1. Front page and menus (**published**, except the shared scripts and the English and Spanish language menus) | Header, tab bar, footer, `fr.html`, contents, search, about, contact, privacy, two testament pages. French in the shared scripts (nine handle Spanish today) and in the language menu on English and Spanish pages. | About 10,000 words. Mostly code: 69 lines in `build.py` test for Spanish. |
| 2. Verses | 1,189 chapters, 31,083 verses | 782,000 words |
| 2b. One-line chapter summaries | 1,189 | 150,000 words (Spanish count) |
| 3. Notes | 8,017 notes | 1,553,000 words |
| 3b. Book introductions | 66 | 87,000 words |
| 4. Dictionary | 3,212 entries | up to 538,000 words |
| 4b. Encyclopedia | 1,162 entries | up to 199,000 words |

Within steps 2 and 3, the suggested order is John, Genesis, the other Gospels, Psalms, then the rest.

- **The Spanish edition is a warning about notes.** Its verses are full length, but its notes come to 826,000 words, about half of the
  English. Shorter French notes would cut step 3 to that size.
- **Verses can go live before their notes**, if the page says the notes are coming and the "note" links are hidden until then.
- **The language menu changes every English and Spanish page once.** It should be done when no other session is editing Spanish.
- **A French-speaking reader should check a few chapters before step 2.** The checks prove that quotations are exact and nothing is missing.
  They cannot judge whether the French sounds natural.

## Choices French carries differently

- Genesis 13:2, "very heavy": « très chargé ». « Lourd » is not said of a man's wealth; « chargé » still sets up « porter » in 13:6.
- Genesis 14:19, 22, "Maker": « qui a fait le ciel et la terre ». The English rejects "Creator", and French has no natural noun for "maker".
- Genesis 22:14, "it is seen to": « il y sera vu », keeping the verb « voir » of 22:8.
- John 5:7, the water is "troubled" (the verb of 14:1): « agitée ». « Troublée » would mean muddy water.
- John 4:11, 15, 19, 49; 5:7; 9:36; 12:21; 20:15, *kyrie* from someone who does not (or may not) yet know Jesus: « Seigneur »;
  the one word carries both senses, and the note on 9:36 says so.
- John 11:27 and 20:31, the same two titles: « le Messie » in Martha's mouth (word list), « le Christ » in the narrator's.
- John 19:19–20, *titlos*, "title": « écriteau ». French « titre » would not say a placard.
- Job: the Accuser, Shaddai, Eliphaz, Bildad, Zophar (Temanite, Shuhite, Naamathite), Sheol, Abaddon, Leviathan, Rahab: « l'Accusateur, Shaddaï, Éliphaz, Bildad, Tsophar (le Témanite, le Shouhite, le Naamathite), le shéol, l'Abaddon, Léviathan, Rahab ».
- Isaiah: Isaiah, Amoz, Uzziah, Jotham, Ahaz, Hezekiah, the Holy One of Israel, the Mighty One of Israel, declaration of the Lord, seraphim, Rezin, Pekah, Remaliah, Shear-jashub, Tabeel, Immanuel, Maher-shalal-hash-baz, Shiloah: « Ésaïe, Amots, Ozias, Jotham, Achaz, Ézéchias, le Saint d'Israël, le Puissant d'Israël, déclaration du Seigneur, les séraphins, Retsin, Péqah, Remalia, Shear-Yashoub, Tabéel, Emmanuel, Maher-Shalal-Hash-Baz, Shiloah »; "worthless things" (elilim): « les choses sans valeur ».
- Isaiah 9-16: burden (massa), madhevah, Helel son of the dawn, Rephaim, Most High, Medes, Chaldeans, Ophir: « la charge, la madhéva, Hélel fils de l'aurore, les Rephaïm, le Très-Haut, les Mèdes, les Chaldéens, Ophir »; Jehovah of hosts in the English is also « Jéhovah des armées ».
- Isaiah 17-22: Asherah poles and incense altars, ram's horn, mediums (they who call up the dead), spiritists, Tartan, Cush, Zoan, Noph, Dumah, Dedanites, Kedar, Valley of Vision, Shebna, Eliakim: « les Ashéras et les autels à encens, la corne, ceux qui évoquent les morts, les devins, le Tartân, Koush, Tsoân, Noph, Douma, les Dedanites, Qédar, la vallée de la Vision, Shebna, Éliaqim ».
- Isaiah 23-27: Tyre, Kittim, Shihor, shades (rephaim where the English says shades), Jah: « Tyr, Kittim, le Shihor, les ombres, Yah ».
- Isaiah 28-33: black cumin, cumin, spelt, Mount Perazim, Ariel, Zoan, Hanes, Topheth, Sharon: « la nigelle, le cumin, l'épeautre, le mont Peratsim, Ariel, Tsoân, Hanès, Topheth, le Sharôn ».
- Isaiah 34-39: Edom, Bozrah, Lilith, Carmel, Bashan, Rabshakeh: « Édom, Botsra, Lilith, Carmel, Basan, Rabshaqé ». Isaiah 36-39 follows the French of 2 Kings 18-20 where the Hebrew is the same (Éliakim, Hilqiya).
- Isaiah 40-45: comfort, Jeshurun, Cyrus, carved image, molten image, redeemer: « consoler, Yeshouroun, Cyrus, image sculptée, image fondue, rédempteur » (« Rédempteur » when a title).
- Isaiah 46-53: Bel, Nebo, Sinim, Rahab, the sea-beast, arm of Jehovah, guilt offering: « Bel, Nebo, Sinim, Rahab, le monstre marin, le bras de Jéhovah, sacrifice de culpabilité ».
- Isaiah 54-66: kohl, eunuch, netzurim, Gad, Meni, Achor, Tarshish, Pul, Lud, Tubal, Javan, Nebaioth, Ephah: « le khôl, eunuque, netsourim, Gad, Meni, Acor, Tarsis, Poul, Loud, Toubal, Yavân, Nebayoth, Épha ».
- Jeremiah 1-3: Anathoth, Hilkiah, Josiah, Noph, Tahpanhes, Kittites, the Baals, apostasy, certificate of severance: « Anathoth, Hilqiya, Josias, Noph, Tahpanhès, Kittim, les Baals, apostasie, lettre de rupture ».
- Jeremiah 4-6: detestable things, shofar, Tekoa, Beth-hakkerem, tester: « choses détestables, shofar, Teqoa, Beth-Hakkérem, essayeur ».
- Jeremiah 7-10: Shiloh, Topheth, Hinnom, Gilead, Uphaz, queen of the heavens, kavvanim, ta'tu'im, kin'ah: « Silo, Topheth, Hinnom, Galaad, Ouphaz, la reine du ciel, kavvanim, ta'tou'im, kin'ah ».
- Jeremiah 11-14: ringing cry, the shameful thing, Perath, Cushite, detestable things: « cri, la honte, Perath, Koushite, choses détestables ».
- Jeremiah 15-18: winnowing fork, funeral feast, stylus, Asherim, sabbath, potter's two stones: « fourche à vanner, repas funèbre, stylet, ashérim, sabbat, les deux pierres ».
- Jeremiah 19-22: Potsherd Gate, stocks, Pashhur, Magor-Missaviv, Coniah, Jehoiakim, Shallum, Abarim: « porte des Tessons, entraves, Pashhour, Magor-Missabib, Konyahou, Yehoyaqim, Shalloum, Abarim ».
- Jeremiah 23-25: Sprout, "Jehovah is our Righteousness", burden of Jehovah, Sheshach, Uz: « Germe, Jéhovah est notre justice, fardeau de Jéhovah, Shéshak, Outs ».
- Jeremiah 26-29: straps and bars, yoke, Hananiah, stocks and collar, Shemaiah the Nehelamite: « courroies et barres, joug, Hanania, entraves et carcan, Shemaya le Néhélamite ».
- Jeremiah 30-32: sour grapes, new covenant, Tower of Hananel, Gareb, Goah, Hanamel, Baruch, Molech: « raisins verts, alliance nouvelle, tour de Hananéel, Gareb, Goah, Hanaméel, Baruch, Molek ».
- Jeremiah 33-36: Branch of righteousness, Lachish, Azekah, Rechabites, Jehonadab, brazier, scribe's knife: « germe de justice, Lakish, Azéqa, Rékabites, Yonadab, brasier, canif du scribe ».
- Jeremiah 37-41: Jehucal, Irijah, Ebed-melech, Cushite, Rab-saris, Rab-mag, Gedaliah at Mizpah, Ishmael, Johanan: « Yehoukal, Yiriya, Ébed-Mélek, Koushite, Rab-Saris, Rab-Mag, Guedalia à Mitspa, Ismaël, Yohanân ».
- Jeremiah 42-44: Azariah, Tahpanhes, Migdol, Noph, Pathros, Hophra, queen of the skies: « Azaria, Tahpanhès, Migdol, Noph, Pathros, Hophra, reine des cieux ».
- Jeremiah 45-47: Baruch, Necho, Carchemish, Cush, Put, Ludim, Tabor, Amon of No, Caphtor, gadfly: « Baruch, Néko, Karkémish, Koush, Pout, Loudim, Thabor, Amon de No, Kaphtor, taon ».
- Jeremiah 48-49: Kemosh, Heshbon, Malcam, Rabbah, Teman, Dedan, Bozrah, Kedar, Hazor, Elam, Sea of Reeds: « Kemosh, Heshbôn, Malkam, Rabba, Témân, Dedân, Botsra, Qédar, Hatsor, Élam, mer des Roseaux ».
- Jeremiah 50-52: Leb-kamai, Sheshach, Merathaim, Pekod, Evil-merodach: « Leb-Qamaï, Shéshak, Merataïm, Peqod, Évil-Mérodak ».
- Lamentations 1-5: daughter of Zion, appointed feast, acrostic letters, loving devotion: « fille de Sion, fête fixée, lettres de l'acrostiche, fidélité ».
- Ezekiel 1-3: living creatures, vault, chashmal, Chebar, Tel-abib, son of man, watchman: « êtres vivants, voûte, hashmal, Kebar, Tel-Abib, fils d'homme, guetteur ».
- Ezekiel 4-7: siege works, griddle, incense altars, terebinth, Diblah: « ouvrages de siège, plaque de fer, autels à encens, térébinthe, Dibla ».
- Ezekiel 8-11: image of jealousy, Tammuz, inkhorn, cherubim, wheelwork, El Shaddai: « image de la jalousie, Tammouz, encrier de scribe, chérubins, rouages, El Shaddaï ».
- Ezekiel 12-15: exile baggage, prince, whitewash, stumbling block, wood of the vine, trespass: « bagage d'exilé, prince, badigeon, pierre d'achoppement, bois de la vigne, infidélité ».
- Ezekiel 16-17: tachash, high places, harlot, everlasting covenant, riddle, great eagle: « tahash, hauts lieux, prostituée, alliance éternelle, énigme, grand aigle ».
- Ezekiel 18-20: proverb of sour grapes, dirge, glory of all lands, Bamah: « proverbe des raisins verts, complainte, joyau de tous les pays, Bama »; statutes and judgments « prescriptions, jugements ».
- Ezekiel 21-22: sword, teraphim, city of blood, dross, stand in the breach: « épée, téraphim, ville de sang, scories, se tenir dans la brèche ».
- Ezekiel 23-24: Oholah, Oholibah, cooking pot, delight of your eyes: « Ohola, Oholiba, marmite, délice de tes yeux ».
- Ezekiel 25-27: Ammon, Moab, Edom, Philistines, Tyre, dirge: « Ammon, Moab, Édom, Philistins, Tyr, complainte ».
- Ezekiel 28-30: prince of Tyre, covering cherub, Pathros: « prince de Tyr, chérubin protecteur, Pathrôs ».
- Ezekiel 31-33: cedar, pit, watchman: « cèdre, fosse, guetteur ».
- Ezekiel 34-36: shepherds, Mount Seir, new heart: « bergers, mont Séïr, cœur nouveau ».
- Ezekiel 37-39: dry bones, Gog, Magog: « os desséchés, Gog, Magog ».
- Ezekiel 40-41: gatehouse, vestibule, court, reed: « porte, vestibule, parvis, canne ».
- Ezekiel 42-44: chambers, altar hearth, Zadok: « chambres, foyer de l'autel, Tsadoq ».
- Ezekiel 45-48: portion, prince, Jehovah is there: « portion, prince, Jéhovah est là ».
- Daniel 1-2: Daniel's names, Shinar, Nebuchadnezzar's statue: « Beltshatsar, Shadrak, Méshak, Abed-Négo, Shinéar ».
- Daniel 3-6: Most High, mene tekel peres, Medes and Persians: « le Très-Haut, mené, teqel, pérès, les Mèdes et les Perses ».
- Daniel 7-9: Ancient of Days, seventy weeks: « l'Ancien des jours, soixante-dix semaines ».
- Daniel 10-12: Michael, Tigris, Kittim: « Michel, le Tigre, Kittim ».
