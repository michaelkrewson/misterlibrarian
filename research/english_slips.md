# Slips found in the English and Spanish pages

A running list, kept by the French sessions (Central Command fixes them in one batch, with Michael's OK). Nothing here has
been edited on the English or Spanish pages. Add rows; don't rewrite another session's.

## Mistake kinds that repeated in John (check these first in other books)

Added 2026-12-25 after all 87 John rows above were verified and fixed (the Spanish notes often carried the same claim).

1. **Counts of a word** ("ten times", "six times running"): count the forms in the page's own Greek lines, and keep verb and
   noun, or verb and adverb, apart.
2. **Distances** ("three verses later", "eight words apart", "nine chapters ago"): subtract the verse numbers, count the words.
3. **"Word for word", "the same words", "down to the word order"**: put both Greek lines side by side; one added word or one
   moved pronoun breaks the claim.
4. **"Only here", "never again", "the last time"**: say what is unique (this form, this verb, New Testament or whole Bible)
   and run `tools/grk_search.py` over the whole New Testament.
5. **"Every shelf version prints"**: often contradicted by the versions the same note goes on to quote. Check with
   `tools/shelf_text.py`.
6. **Numbers of things** (Greek words in a phrase, people named): count them again.
7. **Claims about the other Gospels** ("only Matthew has"): read the parallels.
8. **Summary boxes** repeat a note's claim, so fix both.
9. **Manuscript, dating and history claims made from memory** ("Sinaiticus and Vaticanus read", "on the most common
   datings"): find a source before repeating them.

| Page | Verse or note | What it says | What it should say | How checked |
|---|---|---|---|---|
| ✅ done (batch 1): mister_translation.html, John 4 | note on vv20–24 | *proskyneō* is used ten times in the passage | nine times | counted in the page's Greek lines, vv20–24 |
| ✅ done (batch 1): mister_translation.html, John 4 | note on vv31–38, and the chapter's "Left open" summary | verse 38 comes four verses after the woman goes to fetch the town | ten verses (she leaves at v28) | verse numbers |
| ✅ done (batch 1): mister_translation.html, John 6 | note on vv52–59 | *trōgō* comes "six times running (vv54, 56, 57, 58)" | four times | counted in the page's Greek lines |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv18–20 | the same verb was "used six times running" in John 6 | four times | same count |
| ✅ done (batch 1): mister_translation.html, John 7 | note on vv1–9 | Sinaiticus and Vaticanus read *ouk* at v8 | Vaticanus reads *oupō*, with P66 and P75; *ouk* is Sinaiticus, D, the Old Latin | general knowledge; source: thetextofthegospels.com (2019) on John 7:8, manuscripts listed |
| ✅ done (batch 1): mister_translation.html, John 7 | same note | Jesus goes up "nine verses later (v10)" | two verses later | verse numbers |
| ✅ done, verse kept, note fixed (batch 3): mister_translation.html, John 12 | note on vv20–26 | the translation keeps both "life" and "soul" for *psychē* in v25 | the verse prints "life" both times (and the second "life" in "everlasting life" is *zōē*); change the note or the verse | read the verse and its Greek |
| ✅ done (batch 3): mister_translation.html, John 12 and 18 | 12:33 and 18:32 | "to show by what kind of death" / "to signify by what kind of death" | the note at 18:28–32 calls it the same sentence word for word, so one verb in both | read both verses |
| ✅ done (batch 4): mister_translation.html, John 11, 20, 21 | 11:16, 20:24, 21:2 | Thomas "called Didymus" at 11:16 and 21:2, "called the Twin" at 20:24 | one form; the John 20 note says this translation prints "the Twin" | read the three verses and the note |
| ✅ done (batch 1): mister_translation.html, John 8 | note on vv48–53 | "the next eight verses answer it" (the question at v53) | six verses remain (vv54–59) | verse numbers |
| ✅ done (batch 2): mister_translation.html, John 9 | note on vv18–23 | "The parents answer three questions and dodge the fourth" | v19 asks three (your son? born blind? how does he see?); they answer two and dodge the third | read vv19–21 |
| ✅ done (batch 2): mister_translation.html, John 9 | note on vv18–23 | 16:2 is a prediction "to the Twelve themselves" | to the disciples: eleven, since Judas left at 13:30 | read 13:30 and 16:2 |
| ✅ done (batch 2): mister_translation.html, John 10 | note on vv7–10 | NWT on this shelf keeps "before me" at v8 | NWT 1984 prints "All those that have come in place of me" (2013: check the same verse) | read the archived NWT chapter |
| ✅ done (batch 2): mister_translation.html, John 10 | note on vv19–21 | "Each time the split runs along the identical fault line: behavior-to-origin against sign-to-origin" | true of 9:16 and 10:19–21; the 7:40–43 split is over Galilee and Bethlehem | read the three passages |
| ✅ done (batch 4): mister_translation.html, John 11 | note on vv1–6 | phileis (v3) and ēgapa (v5) are "three verses apart" | two verses | verse numbers |
| ✅ done (batch 4): mister_translation.html, John 11 | note on vv7–16 | "light of this world" (v9) repeats 8:12 and 9:5 "word for word" | 8:12 and 9:5 say "light of the world"; v9 adds "this" | read the Greek |
| ✅ done (batch 4): mister_translation.html, John 11 | note on vv28–32 | Mary's sentence matches Martha's "down to the word order" | the words match but mou moves: v32 ouk an mou apethanen ho adelphos, v21 ouk an apethanen ho adelphos mou | read the Greek of v21 and v32 |
| ✅ done (batch 4): mister_translation.html, John 11 | note on vv33–37, heading and text | two words for weeping "eight words apart"; the verb returns "three verses later (v38)" after v33; every shelf version prints "moved" | the klaiō and dakryō forms are about 17 words apart; v38 is five verses after v33; KJV, ASV and NWT print "groaned" (as the note itself says) | counted the Greek; read the note |
| ✅ done (batch 4): mister_translation.html, John 11 | summary box | Ephraim (v54) is "named once and never again in the whole Bible" | the town is named once in the NT; the name Ephraim is everywhere in the OT, and 2 Samuel 13:23 names a place near Ephraim | read 2 Samuel 13:23 |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv1–8 | John had assumed the anointing "two chapters earlier", as "a flat future-tense fact" at 11:2 | one chapter earlier; 11:2 is past tense ("was the one who anointed") | read 11:2 |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv12–16 (**a real error**) | Luke's crowd "never mentions a king in its own shout, saving 'king' for a separate line two verses later" | Luke 19:38 puts it inside the shout: "Blessed is the king who comes in the name of the Lord"; so John is not the only one with the title inside the psalm | read Luke 19:38 |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv12–16 | the disciples "remembered" the zeal psalm only once Jesus was raised | that is 2:22, about his saying; 2:17's remembering is not dated | read 2:17 and 2:22 |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv31–34 | 12:32 is the "third and final use" of hypsoō | the crowd uses it again at v34 (and 3:14 has it twice) | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv35–36 | these are Jesus's last public words; everything from ch.13 is private | vv44–50 follow as a public cry; say "last words to the crowd before he hides" | read vv36 and 44 |
| ✅ done (batch 3): mister_translation.html, John 12 | note on vv37–43 | Isaiah's halves are "decades apart in the traditional dating" | tradition dates the whole book to one prophet; critical scholarship separates them by more than a century | general knowledge; source: Wikipedia / encyclopedia.com on the dating of Isaiah (c.740–700 and c.550–539 BCE) |
| ✅ done (batch 3): mister_translation.html, John 12 | summary box | after the plot the text "never again mentions Lazarus by name" | v17 names him | read v17 |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv18–20 (**a real error**) | "the psalm's own next line... calls him 'my close friend, in whom I trusted'" | those words open the same verse, Psalm 41:9, before the line quoted | read Psalm 41:9 |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv21–30 and summary (**a real error**) | tarassō at 14:1 and 27 is used "of Jesus" | those two are about the disciples' hearts | read 14:1 and 27 |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv21–30 and summary | the beloved disciple title recurs "three more times" / "twice more" (the lists name four verses); "a identity" | four more verses: 19:26, 20:2, 21:7, 21:20; "an identity" | counted |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv36–38 | the group does not rise until 14:31, "three chapters later" | one chapter later (three chapters of speech follow it) | read 14:31 |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv36–38 (**a real error**) | placing Peter's denial at supper is distinct from the Synoptic timing | Luke 22:31–34 is also at the table | read Luke 22:14–39 |
| ✅ done (batch 1): mister_translation.html, John 13 | note on vv36–38 (**a real error**) | "lay down my life" is a verb "this chapter has not yet used of Jesus himself but soon will (15:13)" | Jesus has already used it of himself at 10:11–18 | read 10:11–18 |
| ✅ done (batch 2): mister_translation.html, John 14 | note on v1 | 13:21 is "ten verses before this one" | eighteen verses before (13:22–38, then 14:1) | counted |
| ✅ done (batch 2): mister_translation.html, John 14 | note on vv12–14 (**a real error**) | aiteō and erōtaō "never swap places"; when disciples ask it is aiteō | disciples use erōtaō at 16:19 and 16:23 (questioning) | read the Greek |
| ✅ done (batch 2): mister_translation.html, John 14 | note on vv18–24 | Judas "walked out thirteen verses earlier" | 13:30 is thirty verses before 14:22 | counted |
| ✅ done (batch 2): mister_translation.html, John 14 | note on vv28–31 | "The ruler of this world. Third and last time in John — 12:31, here, and 16:11" | 14:30 is the second of the three | the note's own list |
| ✅ done (batch 2): mister_translation.html, John 15 | note on vv1–3 | 1:29 is "eleven chapters earlier" | fourteen chapters | counted |
| ✅ done (batch 2): mister_translation.html, John 15 | note on vv4–8 and summary (**a real error**) | menō appears "eleven times in these five verses", all imperatives or conditions | eleven in the chapter; seven in vv4–8 | counted the Greek |
| ✅ done (batch 2): mister_translation.html, John 15 | note on vv22–25 (**a real error**) | dōrean occurs fourteen times in the New Testament | nine (Matt 10:8 twice, John 15:25, Rom 3:24, 2 Cor 11:7, Gal 2:21, 2 Thess 3:8, Rev 21:6, 22:17); Gal 2:21 means "for nothing" | searched the Greek on the site: 14 hits for the spelling, 5 of them the noun "gift" (John 4:10, Acts 2:38, 8:20, 11:17, Eph 3:7) |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv1–6 | skandalizō was last used "of the Twelve themselves" at 6:61 | 6:61 is said to the wider group of disciples | read 6:60–66 |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv7–11 | "the fourth of this Gospel's five uses of paraklētos (... and finally 1 John 2:1)" | four uses in the Gospel; the fifth in the New Testament is 1 John 2:1 | counted |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv7–11 | 12:31 was said "at the triumphal entry" | it was said after the Greeks asked to see him, days after the entry | read 12:20–31 |
| ✅ done (batch 2): mister_translation.html, John 15 and 16 | notes on 15:26 and 16:12–15, summary | ekeinos for the Spirit is used "three times in three chapters" | also at 16:8 and 16:14 (five in all) | read the Greek |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv16–19 | the disciples quote the saying "word for word" | v16 has ouketi ("no longer"), their quotation at vv17 and 19 has ou ("not") | read the Greek |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv20–22 (**a real error**) | nothing in the Greek links the woman in labor to the disciples' grief | v22 applies it: kai hymeis oun ("so you too") | read v22 |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv29–32 (**a real error**) | Jesus's "Do you believe now?" repeats the disciples' own word arti | the disciples said nyn (vv29, 30); Jesus says arti | read the Greek |
| ✅ done (batch 2): mister_translation.html, John 16 | note on vv29–32 | Zechariah 13:7 is quoted "at the moment of arrest" | on the way to the Mount of Olives, before the arrest | read Matthew 26:30–31 |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv1–5 | 13:1 has "the identical perfect tense" as 17:1 | 13:1 is ēlthen (aorist); 17:1 is elēlythen (perfect) | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv1–5 | 12:23 was said "at the triumphal entry" | said after the Greeks asked to see him | read 12:20–23 |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv1–5 | "eternal life" used "FOURTEEN times" before | fifteen | counted the Greek in John 3–12 |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv1–5 and summary | 17:3 is the "fifth" of nine uses of alēthinos | the eighth (1:9, 4:23, 4:37, 6:32, 7:28, 8:16, 15:1, 17:3; then 19:35) | counted the Greek |
| ✅ done (batch 3): mister_translation.html, John 17 | heading of vv11–16 | the fulfillment formula was used of Judas "three chapters earlier" | four (13:18) | counted |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv20–23 | the purpose is stated three times, at vv21, 22 and 23 | v22's purpose is "that they may be one"; "that the world may believe / know" is at vv21 and 23 | read vv21–23 |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv24–26 (**a real error**) | NIV's "creation" at v24 and "began" at v5 render "the identical Greek word" | v5 is pro tou ton kosmon einai; only v24 has katabolē | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 17 | note on vv24–26 | the prayer stops "on an unfinished clause" | v26 ends a complete sentence; say "without amen or comment" | read v26 |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv1–3 | David crossed the Kidron "weeping" (2 Sam 15:23) | at 15:23 the country weeps as he crosses; David weeps at 15:30 | read the passage |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv1–3 | three kings dumped idols "they tore out of the temple" | only Josiah's (2 Kgs 23) are all from the temple; Asa burned his mother's image; 2 Chr 30:14 is altars from Jerusalem | read the passages |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv1–3 | a chiliarchos "one verse later" (v12) | nine verses after v3 | counted |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv4–9 | ego eimi said three times "in five verses (vv5, 6, 8)" | vv5–8 is four verses | counted |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv4–9 (**a real error**) | the fulfillment formula is applied to Jesus's own word "for the only time in this book" | also at 18:32 (hina ho logos tou Iēsou plērōthē) | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 18 | heading of vv12–14 | Caiaphas's words are from "four chapters ago" | seven (11:50) | counted |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv12–14 | heis anthrōpos is "the same object" | it is the subject of the infinitive | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv19–23 (**a real error**) | openness was "withheld at the Feast of Tabernacles (7:26)" | at 7:26 people say he IS speaking openly; the reticence is 7:4, 7:10, 7:13 | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv24–27 | Luke "alone adds" the look AND that Peter wept bitterly | Matthew 26:75 and Mark 14:72 also have the weeping | read the passages |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv28–32 | 12:33 was said "at the triumphal entry" | said in the discourse after the Greeks asked to see him | read John 12 |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv33–38 (**a real error**) | basileia "five times in these six verses (v36 three times, 36–37)"; "three uses in twenty-one chapters" | three times here (all v36), five in the Gospel (3:3, 3:5, 18:36 ×3) | counted the Greek |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv33–38 | 18:38's verdict is repeated "word for word" at 19:4 and 19:6 | same sense, different word order; 19:6 has egō gar ouch heuriskō | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 18 | note on vv39–40 | "the Synoptic accounts" call the two crucified men lēstai | Matthew and Mark do; Luke says kakourgoi | read the passages |
| ✅ done (batch 3): mister_translation.html, John 18 | summary | v35 is listed among "the Jewish leaders" verses | v35 has no hoi Ioudaioi (it is Ioudaios, "a Jew") | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv1–3 (**a real error**) | crown, purple and salute all return "worn in earnest ... by the end of this very book" | John's Gospel has no such scene | read John 20–21 |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv8–11 | 10:18 was said "weeks earlier" | months (before the Dedication, 10:22) | read John 10 |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv12–16 (**a real error**) | Sejanus had fallen a few years before the trial "on the most common datings" | true for a 33 CE dating; 30 CE, the other common date, is before his fall in 31 | general knowledge; source: Wikipedia on Sejanus (executed AD 31) and the date of the crucifixion (30 or 33) |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv17–22 | only John reports the inscription in three languages | many manuscripts of Luke 23:38 (KJV) say so too | general knowledge; source: Open Bible Data apparatus notes (freely-given.org): clause in ℵ A D W Byz, absent from P75 B C |
| ✅ done, reworded: the Greek has seven words, not eight (batch 3): mister_translation.html, John 19 | note on vv17–22 | Pilate refuses to undo "six words on a sign" | the inscription is eight words in Greek and English | counted |
| ✅ done (batch 3): mister_translation.html, John 19 | heading of vv25–27 (**a real error**) | "the only two verses in this entire Gospel where Jesus's mother appears"; body names only Cana besides | also 2:1–12 and 6:42 | read the passages |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv25–27 | the beloved disciple "already identified at the arrest (18:15)" | 18:15 is "another disciple"; the title is at 13:23 | read the verses |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv25–27 | "four independent lists" of the women | Luke 23:49 names none | read the verse |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv28–30 (**a real error**) | "I am thirsty" and "It is finished" are the Gospel's only words from the cross | vv26–27 are also spoken from the cross | read the chapter |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv28–30 | hyssos / hyssōpō is "a one-letter difference" | two letters (ὑσσῷ / ὑσσώπῳ); the reading is very rare | read the Greek; rarity is general knowledge, source: one minuscule (476), per tips.translation.bible and a summary of Zeichmann/Metzger |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv28–30 and summary (**a real error**) | tetelestai is the verb already used at 4:34 and 17:4 | those are teleioō; tetelestai is teleō | read the Greek |
| ✅ done (batch 3): mister_translation.html, John 19 | note on vv31–37 | refers to v14's note for the lambs being slaughtered at that hour | that note says nothing about the lambs | read the note |
| ✅ done (batch 3): mister_translation.html, John 19 | summary | v40 is listed among "the Jewish leaders" verses | v40 is the Jews' burial custom, the people | read v40 |
| ✅ done (batch 4): mister_translation.html, John 20 | note on vv1–10 | "the same four Greek words that open Luke's resurrection chapter (tē de mia tōn sabbatōn)" | five words | counted |
| ✅ done (batch 4): mister_translation.html, John 20 | note on vv11–18 | "'My God' on Jesus's lips is rare... and then in Thomas's mouth" | Thomas's words are not on Jesus's lips; reword | read v28 |
| ✅ done (batch 4): mister_translation.html, John 21 | note on vv1–3 | seven disciples "five of them named" | three are named; the sons of Zebedee are designated, not named | read v2 |
| ✅ done (batch 4): mister_translation.html, John 21 | note on vv20–23 | v21's question "is, in the Greek, four words: houtos de ti" | the four include Kyrie | read the Greek |
| ✅ done (batch 4): mister_translation.html, John 21 | note and heading on vv24–25 | "I suppose" (oimai) "occurs only here in the New Testament" | the form only; the verb oiomai also at Phil 1:17 and Jas 1:7 | tools/grk_search.py over the whole SBLGNT: οἶμαι only John 21:25; οἰόμενοι Phil 1:17, οἰέσθω Jas 1:7 |
| mister_translation.html, Matthew 26 | verse 39 | the words-of-Jesus colouring covers the narration 'And going forward a little he fell on his face' | colour only the speech | read the verse and its Greek |
| mister_translation.html, Matthew 26 | verse 42 | the words-of-Jesus colouring covers the narration 'Again a second time he went off and prayed, saying' | colour only the speech | read the verse and its Greek |
| mister_translation.html, Matthew 26 | verse 55 | the words-of-Jesus colouring covers the narration 'In that hour Jesus said to the crowds' | colour only the speech | read the verse and its Greek |
| mister_translation.html, Mark 4 | verse 9 | the words-of-Jesus colouring covers the narration "And he said" | colour only the saying | read the verse and its Greek |
| mister_translation.html, Matthew 8 | note on vv5–13 and "Echoes planted" | "the weeping and the gnashing of teeth" occurs seven times in Matthew | six times (8:12; 13:42, 50; 22:13; 24:51; 25:30) | searched those chapters' verse lines |
| mister_translation.html, Matthew 8 | note on vv28–34 | "A herd of two thousand unclean animals" | Matthew gives no number ("a large herd", v30); two thousand is Mark 5:13 | read the verses |
| mister_translation.html, Matthew 11 | note on vv28–30 | praus: 5:5 and here are "the only two places in this Gospel the word appears" | three places: 5:5, 11:29, 21:5 | read 21:5 and its Greek |
| mister_translation.html, Matthew 11 | "Echoes planted" | 11:27 and 28:18 are "thirty-one chapters apart" | seventeen chapters | subtraction |
| mister_translation.html, Matthew 12 | note on vv9–14 | apolesōsin (12:14) is "the identical verb" used of what moths and rust do to treasure (6:19–20) | 6:19–20 uses aphanizō; apollymi/apōleia is at 5:29–30 and 7:13 | read the Greek of 6:19–20 and the French Matthew 6 note on aphanizei |
| mister_translation.html, Matthew 12 | note on vv43–45 | ponēros is "the same adjective John used of the fruit-tree audience three sections back" | it is Jesus who uses it (12:34–35); John's speech in 3:7–10 does not have it | read both passages |
| mister_translation.html, Matthew 13 | note on vv10–23 | Isaiah 6:9–10 is "invoked again at the sending of the Twelve into hostile territory (Mark 4)" and by Paul in Romans 11; "the same six verses" | Mark 4:12 is about the parables, not the sending of the Twelve; Paul quotes Isaiah 6 in Acts 28:26–27 (Romans 11:8 is Deuteronomy 29 and Isaiah 29); the quotation is two verses | read the passages |
| mister_translation.html, Matthew 13 | note on vv36–46 | "Weeping and gnashing of teeth": "This is its first appearance in this translation" | it first appears at 8:12 | read 8:12 |
| mister_translation.html, Matthew 13 | note on vv31–33 | sata is the Greek Old Testament measure Sarah uses at Genesis 18:6 | the Hebrew there has three se'ah; the Septuagint says tria metra (from knowledge of the Septuagint; no copy here to check) | Hebrew line of Genesis 18:6; please confirm the Greek |
| mister_translation.html, Matthew 13 | note on vv53–58 | Douay, "alone on the shelf", prints "brethren" | the King James does too ("and his brethren, James, and Joses…") | KJV text of 13:55 |
| mister_translation.html, Matthew 14 | note on vv1–2 | Herod the Great is "a decade dead"; Antipas "never lost the post"; "Nine verses later (v9)" | Herod the Great died about 4 BC, some thirty years earlier; Antipas was deposed and exiled in AD 39; v9 is eight verses after v1 | known history (not from a source in the repo); count |
| mister_translation.html, Matthew 14 | note on vv13–14 and closing box | "he withdrew" (anachōreō) is in its seventh appearance | the verb is also at 9:24, which the count leaves out, so this is at least the eighth | Greek lines of Matthew |
| mister_translation.html, Matthew 14 | note on vv15–21 and closing box | took, looked up, blessed, broke, gave: the identical sequence at 26:26 and 15:36 | 26:26 has no looking up; 15:36 has no looking up and says "gave thanks", not "blessed" | Greek lines of 15:36 and 26:26 |
| mister_translation.html, Matthew 14 | note on vv15–21 and closing box | the four thousand come "two chapters from now" | chapter 15, the next chapter | 15:32–39 |
| mister_translation.html, Matthew 14 | note on vv22–27 | "THE mountain" with the article recurs at the transfiguration; "two frightened boatloads" | 17:1 has "a high mountain", without the article; there is one boat | Greek of 17:1 (from knowledge for the article); vv22–32 |
| mister_translation.html, Matthew 14 | note on vv28–33 | "Come" is the shortest command Jesus gives in this Gospel | "Go" at 8:32 is also one word | read 8:32 |
| mister_translation.html, Matthew 14 | note on vv34–36 | KJV reads "were made whole" | KJV reads "were made perfectly whole" | KJV text (from knowledge) |
| mister_translation.html, Matthew 15 | note on vv12–14 | Matthew 23:16 and 23:24 pair "blind guides" "with the same self-inflicted pit" | chapter 23 has no pit | searched Matthew 23 |
| mister_translation.html, Matthew 15 | note on vv21–28 | the woman's bow is the first by a Gentile, and the last time in this Gospel the gesture goes with a request | the magi (2:11) were Gentiles; 20:20 bows with a request | read 2:11 and 20:20 |
| mister_translation.html, Matthew 15 | note on vv21–28 | "Have mercy on me… Son of David" is "word-for-word" the blind men's cry; "Canaanite" had been obsolete "for a thousand years"; an "eighth" withdrawal and bow | they say "have mercy on us"; coins and later writers still used "Canaan" for Phoenicia; the withdrawal count leaves out 9:24 | Greek of 9:27; known history (not from a source in the repo) |
| mister_translation.html, Matthew 15 | notes on vv32–39 and closing box | feeding the five thousand was "two chapters ago"; the four verbs match 14:19 "word for word"; 20:34 is a further use of splanchnizomai "in Jesus' own mouth" | it was in chapter 14, the chapter before; 14:19 says "blessed" where 15:36 says "gave thanks"; at 20:34 the narrator speaks, as the body of the note itself says | Greek of 14:19, 15:36, 20:34 |
| mister_translation.html, Matthew 16 | note on vv1–4 (title and body) | the Pharisee–Sadducee alliance was promised "three chapters ago" at 3:7; the fuller "sign of Jonah the prophet" comes from "three chapters earlier" | 3:7 is thirteen chapters back; 12:39 is four | count |
| mister_translation.html, Matthew 16 | note on vv13–15 | Caesarea Philippi "carried Caesar's own title twice over" | one half is Caesar, the other is Philip the tetrarch's name, not a title | the name itself |
| mister_translation.html, Matthew 16 | note on vv16–19 | 11:25 was "three chapters ago"; Revelation 1:18 is "centuries later in the story" | five chapters; decades | count; known history |
| mister_translation.html, Matthew 16 | note on vv21–23 | NWT reads "You will never…", a flat denial | NWT reads "Be kind to yourself, Lord" (the French NWT has "Sois bon avec toi") | French TMN text in the local shelf; English wording from knowledge |
| mister_translation.html, Matthew 16 | note on vv24–28 | the command to take up the cross names the execution before anyone has been told; "four verses after Peter's confession" comes v27 | 10:38 already says it; v27 is eleven verses after v16 | read 10:38; count |
