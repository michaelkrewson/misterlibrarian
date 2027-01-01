# The German edition: choices, word list and plan

Status: Michael gave the go-ahead after the pilot; verses are being added, New Testament first. Which chapters exist is whatever is in `source/de/`.

- Text: `source/de/<chapter>.html`; other pages: `source/de/pages/`, `search-de.js`
- Build: `python3 build_de.py` (writes only German pages and `verses-de/`; `build.py` runs it before the sitemap)
- Private shelf: `python3 tools/de_shelf_add.py GEN 1` (kept in `~/.cache/de-shelf/`, never in git)
- Check: `python3 tools/check_de.py` (must end `ALL OK`; read the identical verses it lists)

## Adding chapters

1. Branch from a fresh `origin/main`. `python3 tools/de_chapter.py show genesis-2` prints each verse with the Hebrew or Greek.
2. Translate from our English, checking each verse against the Hebrew or Greek, **with no German Bible open**. One verse per
   line in a text file, `⟦…⟧` where `show` had `{…}`.
3. `python3 tools/de_batch.py show <stem>…` also prints the bold lead-ins of the English notes: where they defend a wording or reject another, the German verse must carry that choice.
4. `python3 tools/de_batch.py make batch.txt` (several chapters; see its docstring). Read every `LOOK` line: a name from
   `tools/de_names.txt` is missing or the verse is much shorter or longer than the English. Add new names to that file.
5. `de_shelf_add.py`, then `build_de.py`, `build_fr.py` (French pages link their German twin), then `check_de.py`. Reword any long verse that matches a Bible under copyright.
6. `python3 -c "import build; build.build_sitemap(); build.check_canonicals()"`, look at the page at desktop and phone width,
   PR, merge, check the live page.

Heavy builds and checks on the dev box: `flock ~/.heavy-job.lock <command>` (another session shares the box).

## Choices that affect every page

| Choice | Decision | Why |
|---|---|---|
| Divine name | **Jehova** (Michael) | Matches Jehovah and Jehová in the other editions. |
| The name in the New Testament | Jehova where *kyrios* is plainly the God of Israel, „Herr“ where it is Jesus or open | The English rule. |
| du / ihr | By number only: one person is „du“, several are „ihr“. No polite „Sie“ in Scripture. Menus and pages address the reader as „du“. | The originals mark number, not politeness (John 1:50–51). |
| John 1:1c | „und das Wort war göttlich“ | Follows the English. |
| *Logos* | **das Wort**. It is neuter: „dieses“ in John 1:2–3 (a bare „durch es“ is not natural German); from verse 10, where the Greek pronoun turns masculine, „er“. | German grammar; English „he“ from verse 2 would force „er“ onto a neuter noun. |
| Style | Natural modern German, essentially literal. Story tense is the Präteritum; Greek historical presents stay present. | Same as English. |
| Quotation marks | „…“, and ‚…‘ inside them | German usage. |
| Numbers and dashes | Verse by verse as the English has them; a spaced en dash (–) for the English em dash | German usage. |
| Book names | Common Protestant names: 1. Mose … 5. Mose, Hesekiel, Sprüche, Prediger, Hoheslied, Offenbarung | What most readers know. |
| Person names | Common German forms: Moses, Elia, Jesaja, Kephas | |
| Site name | Die Mister-Übersetzung | |
| File names | `<page>.de.html`; the front page is `de.html` | |

## German Bibles compared (verbatim check)

Luther 1545 and 1912, Elberfelder 1905, unrevised Elberfelder, Schlachter 1951, Textbibel (Kautzsch/Weizsäcker), and the
Neue-Welt-Übersetzung (2018). **Not compared**: the older Neue-Welt reference edition, Luther 2017,
Einheitsübersetzung, Schlachter 2000, revised Elberfelder, Hoffnung für alle.

## Verses that match a German Bible word for word

Genesis 1: none. John 1:2 (Elberfelder, Schlachter; 6 words), 1:4 (Elberfelder, Schlachter, Textbibel), 1:11 (Luther, Schlachter) and 1:16 (Textbibel). All are short
sentences where the literal German leaves little choice. None matches the Neue-Welt-Übersetzung of 2018.

## Word list

| Hebrew / Greek | German |
|---|---|
| bereshit / en archē | im Anfang |
| shamayim | der Himmel |
| tohu vavohu | formlos und leer |
| tehom | die Tiefe |
| ruach Elohim | der Geist Gottes |
| raqia | Gewölbe |
| yom echad … yom hashishi | Tag eins, ein zweiter Tag … der sechste Tag |
| mo'adim | festgesetzte Zeiten |
| min | Art |
| tanninim | Seeungeheuer |
| nefesh chayah | lebende Wesen |
| of | fliegende Tiere |
| behemah / remes / chayyat ha'arets | Vieh / Kriechtiere / wilde Tiere |
| hineh / ide | sieh, seht |
| adam / anthrōpos | der Mensch / die Menschen |
| radah / kavash / mashal | herrschen über / untertan machen / herrschen |
| egeneto | entstehen, werden, auftreten |
| martyria, martyreō | Zeugnis ablegen, Zeuge |
| skēnoō | das Zelt aufschlagen |
| christos | follow our English word: „Christ“ → Christus (der Christus), „Messiah“ → Messias |
| proskyneō | sich niederbeugen vor (toward people and in the Gospel stories, also „vor ihm niederfallen“); „anbeten“ where God is worshipped, as in John 4 |
| thalassa / limnē | Meer for „sea“, See for „lake“, following our English |
| hē basileia tōn ouranōn | das Königreich der Himmel |
| euangelion | die gute Botschaft |
| metanoeō / metanoia | umkehren / Umkehr |
| anachōreō | sich zurückziehen |
| egennēsen (genealogies) | zeugte |
| peirazō / ekpeirazō | prüfen / auf die Probe stellen |
| hoi Ioudaioi (authorities) | die führenden Juden |
| pneuma hagion without the article | heiliger Geist (lower-case adjective) |
| amēn amēn | Amen, amen |
| amēn legō | „Amen, ich sage …“ where our English says „Amen“, „Wahrlich“ where it says „Truly“ |
| ekklēsia | die Versammlung |
| skandalizō / skandalon | zu Fall bringen, Anstoß nehmen / Stolperstein |
| paradidōmi | ausliefern (keep the chain; the notes depend on it) |
| exousia | Vollmacht (dynamis: Macht) |
